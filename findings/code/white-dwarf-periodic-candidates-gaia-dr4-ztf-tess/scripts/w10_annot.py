"""Label the two-survey matches and the Gaia-only periods with their VSX entries; build the shuffle-test list and the TESS list.
Usage: uv run --project ../pn-binaries python -I scripts/w10_annot.py
"""
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
v = pd.read_csv(ROOT / "results/vsx.csv", dtype={"source_id": "int64"}, keep_default_na=False)
s1 = pd.read_csv(ROOT / "results/stage1.csv", dtype={"source_id": "Int64"})
s1 = s1[s1.source_id.notna()].astype({"source_id": "int64"})
meta = v.merge(s1[["source_id", "WDJname", "Pwd", "TeffH", "MassH", "phot_variable_best_class", "in_vari_eclipsing_binary", "std_dev_mag_g_fov"]], on="source_id", how="left")
meta["vp"] = pd.to_numeric(meta.vsx_period, errors="coerce"); meta.loc[~(meta.vp > 0), "vp"] = np.nan
def status(name, vp, P):
    if not name: return "unlisted"
    if not vp == vp: return "known_noperiod"
    return "known_recovered" if min(abs(P / (vp * k) - 1) for k in (1, 2, 0.5)) < 0.01 else "known_other_period"
s = pd.read_csv(ROOT / "results/wd_screen.csv", dtype={"source_id": "int64"}).merge(meta, on="source_id")
s["P"] = 1 / s.f_gaia; s["status"] = [status(n, p, P) for n, p, P in zip(s.vsx_name, s.vp, s.P)]
s.to_csv(ROOT / "results/screen_annot.csv", index=False)
base = list(pd.read_csv(ROOT / "results/wd_screen.csv", nrows=1).columns)
n = s[s.vp.isna()]; b = s[s.vp.notna()]; b = b.sample(n=min(60, len(b)), random_state=20261217)
pd.concat([n.assign(role="uncatalogued"), b.assign(role="benchmark")])[base + ["role"]].to_csv(ROOT / "results/perm_list.csv", index=False)
print("two-survey matches:", len(s), s.status.value_counts().to_dict(), "| shuffle-test list:", len(n), "+", len(b))
t = pd.read_csv(ROOT / "results/wd_tierB.csv", dtype={"source_id": "int64"}).merge(meta, on="source_id")
t["status"] = [status(n, p, 1 / f) for n, p, f in zip(t.vsx_name, t.vp, t.f_gaia)]
o = pd.DataFrame(dict(source_id=t.source_id, Name=t.source_id.astype(str), status=t.status, f_gaia=t.f_gaia, fap_gaia=t.fap_gaia, ra=t.ra, dec=t.dec,
                      phot_g_mean_mag=t.Gmag, Rel=1.0, vsx_name=t.vsx_name, vsx_type=t.vsx_type, vsx_period=t.vsx_period))
o.to_csv(ROOT / "results/tierB.csv", index=False)
print("Gaia-only strong periods:", len(o), o.status.value_counts().to_dict(), "| period under 4 d:", int((1 / o.f_gaia < 4).sum()), "| dec > -31:", int((o.dec > -31).sum()))
