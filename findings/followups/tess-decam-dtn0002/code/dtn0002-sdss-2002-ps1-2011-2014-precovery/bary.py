"""Barycentric two-body orbit fitting/prediction (Sun+planets mass at the solar-system barycentre).
Heliocentric two-body motion is wrong for TNOs at the tens-of-arcsec level over years (the Sun moves ~0.01 au about the barycentre)."""
import sys, os, json
import numpy as np, numba as nb
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom
GMS = 2.9591220828559115e-4
MU = GMS * (1 + 1 / 1047.348644 + 1 / 3497.9018 + 1 / 22902.98 + 1 / 19412.26 + 1 / 328900.56 + 1 / 408523.72 + 1 / 6023600. + 1 / 3098703.59)
C_AUD = 173.1446326846693
CEN = '500@0'


@nb.njit(cache=True)
def _stumpff(z):
    if z > 1e-8:
        s = np.sqrt(z)
        return (1 - np.cos(s)) / z, (s - np.sin(s)) / s ** 3
    if z < -1e-8:
        s = np.sqrt(-z)
        return (np.cosh(s) - 1) / (-z), (np.sinh(s) - s) / s ** 3
    return 0.5 - z / 24, 1 / 6 - z / 120


@nb.njit(cache=True)
def kep(r0, v0, dt, mu):
    rn = np.sqrt(r0[0] ** 2 + r0[1] ** 2 + r0[2] ** 2); vn2 = v0[0] ** 2 + v0[1] ** 2 + v0[2] ** 2
    alpha = 2 / rn - vn2 / mu
    sqmu = np.sqrt(mu)
    rv = r0[0] * v0[0] + r0[1] * v0[1] + r0[2] * v0[2]
    chi = sqmu * dt / rn
    for _ in range(50):
        z = alpha * chi * chi
        C, S = _stumpff(z)
        F = rv / sqmu * chi * chi * C + (1 - alpha * rn) * chi ** 3 * S + rn * chi - sqmu * dt
        dF = rv / sqmu * chi * (1 - z * S) + (1 - alpha * rn) * chi * chi * C + rn
        d = F / dF
        chi -= d
        if abs(d) < 1e-12 * max(1.0, abs(chi)):
            break
    z = alpha * chi * chi
    C, S = _stumpff(z)
    f = 1 - chi * chi / rn * C
    g = dt - chi ** 3 / sqmu * S
    return f * r0 + g * v0


@nb.njit(cache=True)
def direction(p, epoch, times, obs, mu):
    """unit vectors from obs to the body at times (light-time corrected)"""
    n = times.shape[0]; out = np.empty((n, 3))
    r0 = p[:3].copy(); v0 = p[3:].copy()
    for k in range(n):
        lt = 0.0; rho = np.zeros(3)
        for _ in range(3):
            r = kep(r0, v0, times[k] - lt - epoch, mu)
            rho = r - obs[k]
            lt = np.sqrt(rho[0] ** 2 + rho[1] ** 2 + rho[2] ** 2) / C_AUD
        out[k] = rho / np.sqrt(rho[0] ** 2 + rho[1] ** 2 + rho[2] ** 2)
    return out


def radec(p, epoch, times, obs, mu=MU):
    u = direction(np.asarray(p, float), float(epoch), np.asarray(times, float), np.asarray(obs, float), mu)
    return np.degrees(np.arctan2(u[:, 1], u[:, 0])) % 360, np.degrees(np.arcsin(u[:, 2]))


_OBS = {}


def observer(cmd, times, center=CEN, step='2h'):
    """positions of body cmd ('-95' TESS, '399' geocentre, '10' Sun) relative to center at times (JD TDB)"""
    times = np.atleast_1d(np.asarray(times, float)); out = np.zeros((len(times), 3))
    for i, t in enumerate(times):
        k = int(t // 100)
        key = (cmd, center, k, step)
        if key not in _OBS:
            _OBS[key] = geom.horizons_vectors(cmd, k * 100 - 1, k * 100 + 101, step, center=center)
        jd, xyz = _OBS[key]
        for c in range(3):
            out[i, c] = np.interp(t, jd, xyz[:, c])
    return out


def unit(ra, dec):
    ra = np.radians(ra); dec = np.radians(dec)
    return np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], -1)


def tangent(ra, dec):
    ra = np.radians(ra); dec = np.radians(dec)
    east = np.stack([-np.sin(ra), np.cos(ra), np.zeros_like(ra)], -1)
    north = np.stack([-np.sin(dec) * np.cos(ra), -np.sin(dec) * np.sin(ra), np.cos(dec)], -1)
    return east, north


def residuals(p, epoch, times, obs, east, north, sig, mu=MU):
    u = direction(np.asarray(p, float), float(epoch), times, obs, mu)
    return np.r_[np.sum(u * east, 1) / sig, np.sum(u * north, 1) / sig]


def fit(times, ra, dec, sig_arcsec, obs, x0, epoch, mu=MU):
    """LM fit; sig in arcsec. Returns state, chi2, covariance, residual vector (sigma units)"""
    times = np.asarray(times, float); east, north = tangent(np.asarray(ra, float), np.asarray(dec, float))
    sig = np.radians(np.asarray(sig_arcsec, float) / 3600.)
    fun = lambda p: residuals(p, epoch, times, obs, east, north, sig, mu)
    sol = least_squares(fun, np.asarray(x0, float), x_scale=np.r_[np.ones(3), np.full(3, 1e-3)], method='lm', max_nfev=600, xtol=1e-14, ftol=1e-14)
    cov = np.linalg.inv(sol.jac.T @ sol.jac)
    return sol.x, float(np.sum(sol.fun ** 2)), cov, sol.fun


def elements(state, mu=MU):
    """barycentric osculating elements, ecliptic J2000"""
    r = np.asarray(state[:3], float); v = np.asarray(state[3:], float)
    eps = np.radians(23.4392911); R = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]])
    r = R @ r; v = R @ v
    rn = np.linalg.norm(r); h = np.cross(r, v); hn = np.linalg.norm(h)
    evec = np.cross(v, h) / mu - r / rn; e = np.linalg.norm(evec)
    en = v @ v / 2 - mu / rn; a = -mu / (2 * en)
    inc = np.degrees(np.arccos(h[2] / hn))
    node = np.array([-h[1], h[0], 0.0]); nn = np.linalg.norm(node)
    Om = np.degrees(np.arctan2(node[1], node[0])) % 360
    w = np.degrees(np.arctan2(np.dot(np.cross(node, evec), h) / hn, np.dot(node, evec))) % 360
    nu = np.arctan2(np.dot(np.cross(evec, r), h) / hn, np.dot(evec, r))
    E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2)); M = np.degrees(E - e * np.sin(E)) % 360
    return dict(a=float(a), e=float(e), i=float(inc), Om=float(Om), w=float(w), M=float(M), q=float(a * (1 - e)), Q=float(a * (1 + e)), r=float(rn),
                P=float(a ** 1.5 * np.sqrt(GMS / mu)))


SITES = {'PS1': (-156.2559, 0.936241, 0.351543), 'ZTF': (-116.8597, 0.836327, 0.546877), 'DECam': (-70.8065, 0.864981, -0.500958), 'SDSS': (-105.8203, 0.841946, 0.538560)}  # F51, I41, W84, 645


def site(lab, jd_tdb):
    """geocentric position (au, equatorial) of a ground site, by label (PS1, ZTF, DECam); zeros for unknown labels"""
    jd_tdb = np.atleast_1d(np.asarray(jd_tdb, float))
    if lab not in SITES:
        return np.zeros((len(jd_tdb), 3))
    lon, rc, rs = SITES[lab]
    jd_ut = jd_tdb - 69.184 / 86400; T = (jd_ut - 2451545.0) / 36525.
    lst = np.radians((280.46061837 + 360.98564736629 * (jd_ut - 2451545.0) + 0.000387933 * T ** 2 + lon) % 360)
    return np.stack([rc * np.cos(lst), rc * np.sin(lst), rs * np.ones_like(lst)], 1) * 6378.137 / 149597870.7
