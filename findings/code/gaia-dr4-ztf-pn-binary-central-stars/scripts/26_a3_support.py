"""Support for Amendment 3: (a) Gaia permutation FAP for every star that passed the TESS test,
(b) build the control-star Tier B list (same definition as for targets) so 25_tierA3_tess.py can run on it.

Usage: uv run python -I scripts/26_a3_support.py
"""
import sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pandas as pd
import pnlib
ROOT = Path(__file__).resolve().parent.parent

def perm(sid):
    t, m, e = pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{sid}.csv", "g")
    return sid, pnlib.permutation_fap(t, m, e, 1000, seed=1)

if __name__ == "__main__":
    pk = pd.read_csv(ROOT / "results/peaks_controls.csv", dtype={"source_id": "int64"})
    g = pk[(pk.series == "gaia_g") & pk.f1.notna()]
    z = set(pk[pk.series.isin(["ztf_g", "ztf_r"]) & pk.f1.notna()].source_id)
    b = g[(~g.source_id.isin(z)) & (g.fap1 < 1e-6)]
    c = pd.read_csv(ROOT / "data/catalogs/controls.csv", dtype={"source_id": "int64"})
    out = b.merge(c[["source_id", "ra", "dec", "phot_g_mean_mag"]], on="source_id")
    out = out.assign(f_gaia=out.f1, fap_gaia=out.fap1, Name=out.source_id.astype(str), status="control", Rel=0.0)
    out[["source_id", "Name", "status", "f_gaia", "fap_gaia", "ra", "dec", "phot_g_mean_mag", "Rel"]].to_csv(ROOT / "results/controls_tierB.csv", index=False)
    print("control Tier B:", len(out), "| P<1.2 d:", int((1 / out.f_gaia < 1.2).sum()))
    a = pd.read_csv(ROOT / "results/tierA3_tess.csv", dtype={"source_id": "int64"})
    ids = a[a.tierA3.fillna(False)].source_id.tolist()
    with Pool(12) as pool:
        res = pool.map(perm, ids)
    pd.DataFrame(res, columns=["source_id", "perm_fap_gaia"]).to_csv(ROOT / "results/tierA3_perm.csv", index=False)
    print(pd.DataFrame(res, columns=["source_id", "perm_fap_gaia"]).perm_fap_gaia.describe())
