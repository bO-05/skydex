"""Pre-registered model-independent band indices (FROZEN.md, test statistic 1).

index = weighted mean over band channels of (depth - linear continuum), where the continuum is a
weighted straight line fitted to the two side windows. All windows of a band lie on one detector,
so no NRS1/NRS2 offset enters. Formal error propagates channel errors and the line-fit covariance.

Usage: python src/band_index.py spectrum.csv [more.csv ...]   (CSV from fit_lc.py)
"""
import sys
import numpy as np

BANDS = {  # name: (band, [continuum windows]) in micron
    "CO2": ((4.22, 4.38), [(4.00, 4.15), (4.48, 4.55)]),
    "CH4": ((3.20, 3.45), [(2.90, 3.05), (3.55, 3.71)]),
    "CO": ((4.58, 4.82), [(4.48, 4.55), (4.95, 5.10)]),
}


def inside(wc, lo, hi):
    return (wc >= lo) & (wc <= hi)


def index(wc, d, e, band, conts):
    c = np.zeros_like(wc, bool)
    for lo, hi in conts:
        c |= inside(wc, lo, hi)
    b = inside(wc, *band)
    ok = np.isfinite(d) & np.isfinite(e) & (e > 0)
    c &= ok; b &= ok
    if c.sum() < 3 or b.sum() < 2:
        return np.nan, np.nan
    A = np.vstack([np.ones(c.sum()), wc[c]]).T
    W = np.diag(1 / e[c] ** 2)
    cov = np.linalg.inv(A.T @ W @ A)
    p = cov @ A.T @ W @ d[c]
    wb = 1 / e[b] ** 2
    Ab = np.vstack([np.ones(b.sum()), wc[b]]).T
    cont_b = Ab @ p
    val = np.sum(wb * (d[b] - cont_b)) / wb.sum()
    g = (wb / wb.sum()) @ Ab                       # d(mean continuum)/dp
    var = 1 / wb.sum() + g @ cov @ g
    return val, np.sqrt(var)


def run(path):
    s = np.genfromtxt(path, delimiter=",", names=True)
    wc = 0.5 * (s["wave_lo"] + s["wave_hi"])
    out = {}
    for k, (band, conts) in BANDS.items():
        out[k] = index(wc, s["depth_ppm"], s["err_ppm"], band, conts)
    return out


if __name__ == "__main__":
    for p in sys.argv[1:]:
        r = run(p)
        print(p, "  ".join(f"{k}: {v:+.0f} +- {e:.0f} ppm ({v / e:+.1f}s)" for k, (v, e) in r.items() if np.isfinite(v)))
