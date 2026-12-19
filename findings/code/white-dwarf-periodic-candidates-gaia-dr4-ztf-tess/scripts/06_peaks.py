"""Compute top-3 Lomb-Scargle peaks for every Gaia G and ZTF g/r series.

Usage: uv run python -I scripts/06_peaks.py <ids csv> <idcol> <gaia dir> <ztf dir> <out csv> [nproc]
Output: one row per (source_id, series) with n points, time span, median error, rms and the peaks.
"""
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import pnlib  # noqa: E402


def one(args):
    sid, gdir, zdir = args
    rows = []
    series = {}
    gp = Path(gdir) / f"{sid}.csv"
    if gp.exists():
        try:
            series["gaia_g"] = pnlib.load_gaia(gp, "g")
        except Exception as e:  # noqa: BLE001
            rows.append(dict(source_id=sid, series="gaia_g", n=0, note=str(e)[:80]))
    zp = Path(zdir) / f"{sid}.csv"
    if zp.exists():
        try:
            for b, v in pnlib.load_ztf(zp).items():
                series[f"ztf_{b}"] = v
        except Exception as e:  # noqa: BLE001
            rows.append(dict(source_id=sid, series="ztf", n=0, note=str(e)[:80]))
    for name, (t, m, e) in series.items():
        need = pnlib.MIN_GAIA if name == "gaia_g" else pnlib.MIN_ZTF
        row = dict(source_id=sid, series=name, n=len(t))
        if len(t) >= need and (t.max() - t.min()) > 100:
            row.update(span=float(t.max() - t.min()), med_err=float(np.median(e)), rms=float(np.std(m)))
            try:
                pk = pnlib.top_peaks(t, m, e)
                for i, (f, p, a) in enumerate(pk, 1):
                    row[f"f{i}"], row[f"p{i}"], row[f"fap{i}"] = f, p, a
            except Exception as ex:  # noqa: BLE001
                row["note"] = str(ex)[:80]
        rows.append(row)
    return rows


if __name__ == "__main__":
    src, idcol, gdir, zdir, dst = sys.argv[1:6]
    nproc = int(sys.argv[6]) if len(sys.argv) > 6 else 6
    ids = pd.read_csv(src, dtype={idcol: "Int64"})[idcol].dropna().astype("int64").unique().tolist()
    jobs = [(i, gdir, zdir) for i in ids]
    out = []
    with Pool(nproc) as pool:
        for k, rows in enumerate(pool.imap_unordered(one, jobs, chunksize=4)):
            out.extend(rows)
            if k % 200 == 0:
                print(k, len(jobs), flush=True)
    pd.DataFrame(out).to_csv(dst, index=False)
    print("wrote", dst, len(out))
