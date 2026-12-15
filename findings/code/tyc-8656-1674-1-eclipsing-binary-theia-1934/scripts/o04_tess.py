"""Stage 3: TESS light curves (TESScut) and a box-least-squares eclipse search for stars kept by stage 2.

Usage: uv run --project ../pn-binaries python -I scripts/o04_tess.py [threads]
Writes data/tess/<source_id>_s<sector>.txt and results/stage3.csv.
"""
import sys, warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
warnings.filterwarnings("ignore")
import astropy.units as u, numpy as np, pandas as pd
from astropy.coordinates import SkyCoord
from astropy.timeseries import BoxLeastSquares
from astroquery.mast import Tesscut
from scipy.ndimage import median_filter

ROOT = Path(__file__).resolve().parents[1]
TDIR = ROOT / "data/tess"; TDIR.mkdir(parents=True, exist_ok=True)
s2 = pd.read_csv(ROOT / "results/stage2.csv", dtype={"source_id": "int64"})
s2 = s2[s2.keep.fillna(False).astype(bool)].reset_index(drop=True)
print("stars for TESS:", len(s2), flush=True)

def lightcurve(hd):
    d = hd[1].data
    t, fl, q = d["TIME"], d["FLUX"], d["QUALITY"]
    ok = (q == 0) & np.isfinite(t) & np.isfinite(fl).all(axis=(1, 2))
    t, fl = t[ok], fl[ok]
    if len(t) < 200:
        return None
    bkg = np.percentile(fl.reshape(len(t), -1), 20, axis=1)
    ap = fl[:, 5:8, 5:8].sum(axis=(1, 2)) - 9 * bkg
    cad = np.median(np.diff(t))
    trend = median_filter(ap, size=int(round(3.0 / cad)) | 1, mode="nearest")
    with np.errstate(divide="ignore", invalid="ignore"):
        r = ap / trend - 1
    k = np.isfinite(r); t, r = t[k], r[k]
    mad = 1.4826 * np.median(np.abs(r - np.median(r)))
    k = (r - np.median(r)) < 5 * mad                      # clip bright outliers only: eclipses must survive
    for g in np.r_[t[0], t[1:][np.diff(t) > 0.5]]:
        k &= ~((t >= g) & (t < g + 0.5))
    return t[k], r[k]

def fetch(r):
    done = TDIR / f"{r.source_id}.done"
    if done.exists():
        return
    c = SkyCoord(r.ra * u.deg, r.dec * u.deg)
    try:
        secs = [int(x) for x in Tesscut.get_sectors(coordinates=c)["sector"]][:4]
    except Exception as e:  # noqa: BLE001
        (TDIR / f"{r.source_id}.err").write_text(str(e)[:200]); return
    for sec in secs:
        fn = TDIR / f"{r.source_id}_s{sec:03d}.txt"
        if fn.exists():
            continue
        for k in range(2):
            try:
                lc = lightcurve(Tesscut.get_cutouts(coordinates=c, size=13, sector=sec)[0])
                if lc is not None:
                    np.savetxt(fn, np.c_[lc[0], lc[1]], fmt="%.6f %.6e")
                break
            except Exception:  # noqa: BLE001
                continue
    done.write_text(str(secs))

with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 3) as ex:
    for i, _ in enumerate(ex.map(fetch, s2.itertuples())):
        if i % 25 == 0:
            print("tess", i, len(s2), flush=True)

DUR = np.array([0.04, 0.07, 0.1, 0.15, 0.2, 0.3])
def bls_one(t, y):
    """BLS on one sector. Returns period, t0, duration, depth, SDE."""
    span = t.max() - t.min()
    pmax = min(13.0, span / 2)
    freq = np.arange(1 / pmax, 1 / 0.3, 0.02 / span)       # frequency step: a 2% phase slip over the sector
    b = BoxLeastSquares(t, y)
    res = b.power(1 / freq, DUR, objective="snr")
    p = res.power
    i = int(np.nanargmax(p))
    sde = float((p[i] - np.nanmean(p)) / np.nanstd(p))
    return float(res.period[i]), float(res.transit_time[i]), float(res.duration[i]), float(res.depth[i]), sde

rows = []
for r in s2.itertuples():
    files = sorted(TDIR.glob(f"{r.source_id}_s*.txt"))
    row = dict(source_id=r.source_id, n_sectors=len(files))
    best = None; lcs = []
    for fn in files:
        d = np.loadtxt(fn)
        if d.ndim != 2 or len(d) < 300:
            continue
        t, y = d[:, 0], d[:, 1]
        lcs.append((int(fn.stem[-3:]), t, y))
        try:
            per, t0, dur, dep, sde = bls_one(t, y)
        except Exception:  # noqa: BLE001
            continue
        if best is None or sde > best[0]:
            best = (sde, per, t0, dur, dep, int(fn.stem[-3:]))
    if best is None:
        row["note"] = "no usable TESS sector"; rows.append(row); continue
    sde, per, t0, dur, dep, sec = best
    # count eclipses seen in all sectors at this ephemeris, and total time span
    tall = np.concatenate([x[1] for x in lcs]); yall = np.concatenate([x[2] for x in lcs])
    ph = ((tall - t0 + 0.5 * per) % per) - 0.5 * per
    inn = np.abs(ph) < 0.5 * dur
    cyc = np.round((tall[inn] - t0) / per)
    n_ecl = int(len(np.unique(cyc)))
    scat = 1.4826 * np.median(np.abs(yall - np.median(yall)))
    # secondary eclipse at phase 0.5?
    ph2 = ((tall - t0) % per) / per
    sec_in = np.abs(ph2 - 0.5) < 0.5 * dur / per
    out_k = (~inn) & (~sec_in)
    sec_depth = float(np.median(yall[out_k]) - np.median(yall[sec_in])) if sec_in.sum() >= 5 else np.nan
    sec_sig = float(sec_depth / (scat / np.sqrt(max(1, sec_in.sum())))) if np.isfinite(sec_depth) else np.nan
    row.update(period=per, t0_btjd=t0, duration=dur, depth=dep, sde=sde, best_sector=sec, n_eclipses=n_ecl, t_span=float(tall.max() - tall.min()),
               scatter=float(scat), sec_depth=sec_depth, sec_sig=sec_sig, tess_detect=bool(sde >= 8 and n_ecl >= 2))
    rows.append(row)
out = s2.merge(pd.DataFrame(rows), on="source_id", how="left")
out.to_csv(ROOT / "results/stage3.csv", index=False)
print(out.groupby("role").agg(n=("source_id", "size"), tess=("n_sectors", lambda x: int((x > 0).sum())), detect=("tess_detect", lambda x: int(x.fillna(False).sum()))))
