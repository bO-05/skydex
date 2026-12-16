"""Propagate the catalog solution without optimizing it against photometry. See methods.md."""
import numpy as np, csv
from astropy.time import Time
from astropy.io import fits
from astropy.coordinates import SkyCoord, get_body_barycentric, get_sun
from pathlib import Path
O = Path(__file__).resolve().parent
pos = SkyCoord(89.081825, 16.223863, unit='deg')

def bt(t):
    return t.tdb.jd - 2457000 + get_body_barycentric('earth', t.tdb).xyz.to_value('au').T @ pos.cartesian.xyz.value * 499.005 / 86400
dates = Time(['2012-12-30T15:41:00', '2019-01-05T14:43:00'], scale='utc')
d = next(csv.DictReader(open(O / 'gaia.csv')))
ref = Time(2457936.875, format='jd', scale='tcb').tdb.jd - 2457000
names = 'period t_periastron eccentricity arg_periastron inclination center_of_mass_velocity semi_amplitude_primary'.split()
x = np.array([float(d[k]) for k in names])
sig = np.array([float(d[k + '_error']) for k in names])

def predict(x):
    p, t, e, w, i, g, k = x
    w = np.radians(w)

    def conj(angle):
        f = angle - w
        E = np.arctan2(np.sqrt(1 - e ** 2) * np.sin(f), e + np.cos(f))
        return ref + t + p * (3 + (E - e * np.sin(E)) / (2 * np.pi))

    def vel(time):
        M = (time - ref - t) * 2 * np.pi / p
        E = M.copy()
        for j in range(15):
            E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        f = np.arctan2(np.sqrt(1 - e ** 2) * np.sin(E), np.cos(E) - e)
        return g + k * (np.cos(f + w) + e * np.cos(w))
    a, b = (conj(np.pi / 2), conj(3 * np.pi / 2))
    u, v = map(vel, bt(dates))
    return np.array([a, b, b - a, u, v, v - u])
print('Columns: shallow, deep, spacing (days), RV 2012, RV 2019, difference (km/s)')
print(dates, bt(dates), predict(x))
R = np.eye(14)
R[np.tril_indices(14, -1)] = np.fromstring(d['correlations'][1:-1], sep=',')
R = R + R.T - np.eye(14)
print(np.linalg.eigvalsh(R))
idx = [12, 13, 11, 6, 8, 10, 9]
C = R[np.ix_(idx, idx)] * np.outer(sig, sig)
rng = np.random.default_rng(981)
samples = rng.multivariate_normal(x, C, 200000).T

def report(s):
    r = predict(s)
    print(len(s.T), np.percentile(r, [16, 50, 84], axis=1).round(2))
    print('joint distance', np.sqrt((np.array([2209.136, 2273.47]) - r[:2].mean(1)) @ np.linalg.inv(np.cov(r[:2])) @ (np.array([2209.136, 2273.47]) - r[:2].mean(1))))
print('All draws then within 2 degrees of edge-on. Rows are p16, median and p84.')
report(samples)
report(samples[:, abs(samples[4] - 90) < 2])
from scipy.optimize import minimize_scalar
p, t, e, w, i, g, k = x
w, i = np.radians([w, i])

def project(angle, inc):

    def rho(f):
        return (1 - e ** 2) / (1 + e * np.cos(f)) * np.hypot(np.cos(f + w), np.cos(inc) * np.sin(f + w))
    z = minimize_scalar(rho, bounds=(angle - w - 0.4, angle - w + 0.4), method='bounded')
    f = z.x
    E = np.arctan2(np.sqrt(1 - e ** 2) * np.sin(f), e + np.cos(f))
    return (ref + t + p * (3 + (E - e * np.sin(E)) / (2 * np.pi)), z.fun)
grid = np.genfromtxt(O / 'geometry.csv', delimiter=',', names=True)
radii = (1 + grid['RB_over_RA']) / grid['a_over_RA']
print('radius sum / a', radii.min(), radii.max())
for angle in [np.pi / 2, 3 * np.pi / 2]:
    print('nominal / 88 degrees', project(angle, i), project(angle, np.radians(88)))
    assert abs(project(angle, np.pi / 2)[0] - predict(x)[int(angle > np.pi)]) < 0.001
print('observed window shifts', np.genfromtxt(O / 'windows.csv', delimiter=',', names=True)['delta'])
print('nominal dates', Time(predict(x)[:2] + 2457000, format='jd', scale='tdb').iso)
print('early deep', predict(x)[1] - 2 * p)
print('period and two centers joint distance')
for s in [samples, samples[:, abs(samples[4] - 90) < 2]]:
    r = np.vstack([s[0], predict(s)[:2]])
    delta = np.array([390.074077, 2209.13649, 2273.46656]) - r.mean(1)
    print(np.sqrt(delta @ np.linalg.solve(np.cov(r), delta)))
s = samples[:, abs(samples[4] - 90) < 2]
P, T, E, W, I, G, K = s
W, I = np.radians([W, I])

def minimum(angle):
    f = angle - W

    def deriv(f):
        u = f + W
        return E * np.sin(f) / (1 + E * np.cos(f)) * (1 - np.sin(I) ** 2 * np.sin(u) ** 2) - np.sin(I) ** 2 * np.sin(u) * np.cos(u)
    for _ in range(5):
        f -= deriv(f) * 2e-06 / (deriv(f + 1e-06) - deriv(f - 1e-06))
    assert np.max(abs(deriv(f))) < 1e-08
    q = np.arctan2(np.sqrt(1 - E ** 2) * np.sin(f), E + np.cos(f))
    return ref + T + P * (3 + (q - E * np.sin(q)) / (2 * np.pi))
A, B = (minimum(np.pi / 2), minimum(3 * np.pi / 2))
out = np.vstack([A, B, B - A, B - 2 * P, predict(s)[3:]])
print('Projected near edge-on. Extra column 4 gives the earlier deep event.', np.percentile(out, [16, 50, 84], axis=1).round(3))
print('observed dates', Time(np.array([2209.13649, 2273.46656]) + 2457000, format='jd', scale='tdb').iso)
