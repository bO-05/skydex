"""Shuffle test with the two-stage compute rule of Amendment 1.
Usage: uv run --project ../pn-binaries python -I scripts/h04_permutation.py results/perm_list.csv results/hsd_tierA.csv [nproc]
"""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "pn-binaries/scripts"))
import numpy as np, pandas as pd
import pnlib

def pfap(t, m, e, baluev, seed):
    rng = np.random.default_rng(seed); freq = pnlib.freq_grid(t); real = pnlib.max_power(t, m, e, freq)
    n = 0
    for i in range(1000):
        k = rng.permutation(len(m))
        n += pnlib.max_power(t, m[k], e[k], freq) >= real
        if i == 99 and n == 0 and baluev < 1e-8:
            return 0.0099, 100                      # accepted by the fast path: recorded as just under 1%
        if n >= 20:
            return (n + 1) / (i + 2), i + 1
    return (n + 1) / 1001, 1000

def one(a):
    sid, band, fg, fz = a
    out = dict(source_id=sid)
    try:
        t, m, e = pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{sid}.csv", "g")
        out["perm_fap_gaia"], out["nperm_gaia"] = pfap(t, m, e, fg, 1)
        t, m, e = pnlib.load_ztf(ROOT / "data/ztf" / f"{sid}.csv")[band.replace("ztf_", "")]
        out["perm_fap_ztf"], out["nperm_ztf"] = pfap(t, m, e, fz, 2)
    except Exception as ex:  # noqa: BLE001
        out["note"] = str(ex)[:100]
    return out

if __name__ == "__main__":
    s = pd.read_csv(sys.argv[1], dtype={"source_id": "int64"})
    jobs = [(int(r.source_id), r.band, float(r.fap_gaia), float(r.fap_ztf)) for r in s.itertuples()]
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 18) as pool:
        res = []
        for i, r in enumerate(pool.imap_unordered(one, jobs)):
            res.append(r)
            if i % 20 == 0:
                print(i, len(jobs), flush=True)
    out = s.merge(pd.DataFrame(res), on="source_id", how="left")
    out["tierA"] = (out.perm_fap_gaia < 1e-2) & (out.perm_fap_ztf < 1e-2)
    out.to_csv(sys.argv[2], index=False)
    print(out.groupby("role").agg(n=("tierA", "size"), tierA=("tierA", "sum"), fast_both=("nperm_ztf", lambda x: int((x == 100).sum()))))
