"""Download TESScut light curves for every available sector of each sample star.
Usage: uv run python -I etv/scripts/e02_get_tess.py [threads]
Cache: data/tess_etv/<source_id>_s<sector>.txt (BTJD, relative flux)
"""
import sys, warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
warnings.filterwarnings("ignore")
import astropy.units as u, numpy as np, pandas as pd
from astropy.coordinates import SkyCoord
from astroquery.mast import Tesscut
from scipy.ndimage import median_filter
ROOT = Path(__file__).resolve().parents[2]
tdir = ROOT / "data/tess_etv"; tdir.mkdir(parents=True, exist_ok=True)
s = pd.read_csv(ROOT / "etv/sample.csv", dtype={"source_id": "int64"})

def lightcurve(hd, win_days):
    d = hd[1].data
    t, fl, q = d["TIME"], d["FLUX"], d["QUALITY"]
    ok = (q == 0) & np.isfinite(t) & np.isfinite(fl).all(axis=(1, 2))
    t, fl = t[ok], fl[ok]
    if len(t) < 200:
        return None
    bkg = np.percentile(fl.reshape(len(t), -1), 20, axis=1)
    ap = fl[:, 5:8, 5:8].sum(axis=(1, 2)) - 9 * bkg
    cad = np.median(np.diff(t))
    trend = median_filter(ap, size=int(round(win_days / cad)) | 1, mode="nearest")
    with np.errstate(divide="ignore", invalid="ignore"):
        r = ap / trend - 1
    k = np.isfinite(r); t, r = t[k], r[k]
    mad = 1.4826 * np.median(np.abs(r - np.median(r)))
    k = np.abs(r - np.median(r)) < 5 * mad
    for g in np.r_[t[0], t[1:][np.diff(t) > 0.5]]:
        k &= ~((t >= g) & (t < g + 0.5))
    return t[k], r[k]

def fetch(r):
    done = tdir / f"{r.source_id}.done"
    if done.exists():
        return
    c = SkyCoord(r.ra * u.deg, r.dec * u.deg)
    try:
        secs = [int(x) for x in Tesscut.get_sectors(coordinates=c)["sector"]]
    except Exception as e:  # noqa: BLE001
        (tdir / f"{r.source_id}.err").write_text(str(e)[:200]); return
    win = 2.0 if r.period < 0.8 else 2.5 * r.period
    got = 0
    for sec in secs:
        fn = tdir / f"{r.source_id}_s{sec:03d}.txt"
        if fn.exists():
            got += 1; continue
        for k in range(2):
            try:
                lc = lightcurve(Tesscut.get_cutouts(coordinates=c, size=13, sector=sec)[0], win)
                if lc is not None:
                    np.savetxt(fn, np.c_[lc[0], lc[1]], fmt="%.6f %.6e")
                got += 1; break
            except Exception:  # noqa: BLE001
                continue
    done.write_text(f"{len(secs)} sectors, {got} fetched")
    print("fetched", r.Name, len(secs), got, flush=True)

with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 3) as ex:
    list(ex.map(fetch, s.itertuples()))
print("done", flush=True)
