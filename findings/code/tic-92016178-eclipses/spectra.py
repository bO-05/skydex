from pathlib import Path
import sys, csv, hashlib
O = Path(__file__).resolve().parent
root = Path(sys.argv[1])
import numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
c = 299792.458
dv = c * np.log(10) * 0.0001

def spectrum(p):
    h = fits.getheader(p)
    d = fits.getdata(p)[0]
    x = d['WAVELENGTH'].astype(float)
    f = d['FLUX'].astype(float)
    assert h['VACUUM'] and h['HELIO'] and (h['COEFF0'] == 3.5682)
    good = (d['IVAR'] > 0) & np.isfinite(f)
    f = np.interp(x, x[good], f[good])
    return (x, f / gaussian_filter1d(f, 16) - 1, h)
for name, digest in {'lamost.fits': '709fbdfe5e44debeecd37eff277377b12447caf844742f93766a564122b505fe', 'second.fits': 'aefdc54e7b57f12dee42a272c053a13d214b041aafc8c25f440b193b3c9f579e'}.items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest
X, U, H = spectrum(root / 'lamost.fits')
_, V, G = spectrum(root / 'second.fits')

def shift(u, v, l, r):
    j = np.where((X > l) & (X < r))[0]
    k = np.arange(j[0] - 6, j[-1] + 7)
    spl = CubicSpline(k, v[k])

    def fun(a):
        return -np.corrcoef(u[j], spl(j + a / dv))[0, 1]
    m = minimize_scalar(fun, bounds=(-220, 220), method='bounded')
    return (m.x, -m.fun)
windows = [('blue', 4200, 4900), ('Mg', 4900, 5300), ('green', 5300, 5600), ('red', 6000, 6800), ('CN1', 7025, 7190), ('CN2', 7790, 8065), ('Ca', 8400, 8800)]
print(H['DATE-OBS'], G['DATE-OBS'], 'header change', c * (G['Z'] - H['Z']))
rows = list(csv.DictReader(open(O / 'windows.csv')))
assert len(rows) == len(windows)
for (name, l, r), row in zip(windows, rows):
    d, cc = shift(U, V, l, r)
    test = shift(U, CubicSpline(np.arange(len(U)), U)(np.arange(len(U)) - 48.42 / dv), l, r)[0]
    np.testing.assert_allclose([d, cc, test], [float(row[key]) for key in ('delta', 'corr', 'injected')], atol=0.001)
    print(name, d, cc, test)
