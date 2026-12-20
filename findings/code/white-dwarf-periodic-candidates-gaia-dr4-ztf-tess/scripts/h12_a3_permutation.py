"""Gaia shuffle test for stars that pass the TESS sector rule (Amendment 3: "Also Gaia permutation FAP < 1e-2").
Uses pfap from h04_permutation.py unchanged (two-stage compute rule of Amendment 1, seed 1 as there).
Usage: uv run --project ../pn-binaries python -I scripts/h12_a3_permutation.py results/tierA3_tess.csv results/tierB.csv results/a3_perm.csv [nproc]
"""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT.parent / "pn-binaries/scripts"))
import pandas as pd
import pnlib
from h04_permutation import pfap

def one(a):
    sid, fap = a
    try:
        t, m, e = pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{sid}.csv", "g")
        p, n = pfap(t, m, e, fap, 1)
        return dict(source_id=sid, perm_fap_gaia=p, nperm_gaia=n)
    except Exception as ex:  # noqa: BLE001
        return dict(source_id=sid, note=str(ex)[:100])

if __name__ == "__main__":
    a = pd.read_csv(sys.argv[1], dtype={"source_id": "int64"})
    b = pd.read_csv(sys.argv[2], dtype={"source_id": "int64"}, keep_default_na=False)
    a = a[a.n_sectors_pass.fillna(0) >= 1].merge(b[["source_id", "fap_gaia"]], on="source_id")   # >= 1 so a retried sector cannot leave a passer untested
    jobs = [(int(r.source_id), float(r.fap_gaia)) for r in a.itertuples()]
    with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 12) as pool:
        res = list(pool.imap_unordered(one, jobs))
    out = a[["source_id", "status", "fap_gaia", "n_sectors_pass"]].merge(pd.DataFrame(res), on="source_id", how="left")
    out.to_csv(sys.argv[3], index=False)
    print("tested", len(out), "| perm FAP < 1e-2:", int((out.perm_fap_gaia < 1e-2).sum()), "| fast path:", int((out.nperm_gaia == 100).sum()))
    print(out[~(out.perm_fap_gaia < 1e-2)].to_string(index=False))
