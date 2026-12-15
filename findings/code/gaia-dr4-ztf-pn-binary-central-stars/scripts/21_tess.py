"""TESS full-frame-image check at a fixed position: simple aperture light curve per sector from TESScut,
high-pass filtered, then a Lomb-Scargle periodogram. Reports the top peaks and the power at given test frequencies.

Usage: uv run python -I scripts/21_tess.py <name> <ra> <dec> <outdir> <f_test1,f_test2,...> [max_sectors]
"""
import sys, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
import astropy.units as u, numpy as np
from astropy.coordinates import SkyCoord
from astropy.timeseries import LombScargle
from astroquery.mast import Tesscut
from scipy.ndimage import median_filter

name, ra, dec, outdir = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), Path(sys.argv[4])
ftest = [float(x) for x in sys.argv[5].split(",")]
maxsec = int(sys.argv[6]) if len(sys.argv) > 6 else 6
outdir.mkdir(parents=True, exist_ok=True)
c = SkyCoord(ra * u.deg, dec * u.deg)
secs = Tesscut.get_sectors(coordinates=c)
print(name, "sectors:", list(secs["sector"]))
allt, allf = [], []
for s in list(secs["sector"])[:maxsec]:
    try:
        hd = Tesscut.get_cutouts(coordinates=c, size=13, sector=int(s))[0]
    except Exception as e:  # noqa: BLE001
        print("  sector", s, "failed", str(e)[:80]); continue
    d = hd[1].data
    t, fl, q = d["TIME"], d["FLUX"], d["QUALITY"]
    ok = (q == 0) & np.isfinite(t) & np.isfinite(fl).all(axis=(1, 2))
    t, fl = t[ok], fl[ok]
    if len(t) < 200:
        continue
    bkg = np.percentile(fl.reshape(len(t), -1), 20, axis=1)
    ap = fl[:, 5:8, 5:8].sum(axis=(1, 2)) - 9 * bkg
    cad = np.median(np.diff(t))
    win = int(round(2.0 / cad)) | 1                      # 2-day running median
    trend = median_filter(ap, size=win, mode="nearest")
    r = ap / trend - 1
    k = np.abs(r - np.median(r)) < 5 * 1.4826 * np.median(np.abs(r - np.median(r)))
    # drop 0.5 d after each gap > 0.5 d (scattered light / thermal settling)
    gaps = np.r_[t[0], t[1:][np.diff(t) > 0.5]]
    for g in gaps:
        k &= ~((t >= g) & (t < g + 0.5))
    t, r = t[k], r[k]
    np.savetxt(outdir / f"{name.replace(' ', '_')}_s{int(s):03d}.txt", np.c_[t, r], fmt="%.6f %.6e")
    freq = np.arange(0.3, 12, 1.0 / (10 * (t.max() - t.min())))
    ls = LombScargle(t, r); p = ls.power(freq)
    j = np.argsort(p)[::-1]
    tops = []
    for i in j:
        if all(abs(freq[i] - a) > 0.05 for a, _ in tops):
            tops.append((round(float(freq[i]), 4), round(float(p[i]), 4)))
        if len(tops) >= 4:
            break
    amp = lambda f: float(np.hypot(*np.linalg.lstsq(np.c_[np.ones_like(t), np.cos(2*np.pi*f*t), np.sin(2*np.pi*f*t)], r, rcond=None)[0][1:]))
    msg = " | ".join(f"f={f:.4f}: power={float(ls.power(np.array([f]))[0]):.4f} amp={1e3*amp(f):.2f} ppt" for f in ftest)
    print(f"  sector {int(s)}: n={len(t)} cadence={cad*1440:.0f} min rms={1e3*np.std(r):.2f} ppt | top peaks {tops} | {msg}")
    allt.append(t); allf.append(r)
if allt:
    t, r = np.concatenate(allt), np.concatenate(allf)
    for f in ftest:
        # widen the search slightly around each test frequency
        ff = np.linspace(f * 0.99, f * 1.01, 2001)
        p = LombScargle(t, r).power(ff)
        print(f"  all sectors: near f={f:.4f} best f={ff[np.argmax(p)]:.5f} (P={1/ff[np.argmax(p)]:.5f} d) power={p.max():.4f}")
