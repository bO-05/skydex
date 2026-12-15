"""Build the timing sample: every system that passed an earlier frozen test.
Usage: uv run python -I etv/scripts/e01_sample.py
"""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[2]
R = ROOT / "results"
tg = pd.read_csv(ROOT / "data/catalogs/targets.csv", dtype={"source_id": "Int64"})
rows = {}
ta = pd.read_csv(R / "targets_tierA_annot.csv", dtype={"source_id": "int64"})
for r in ta[ta.tierA].itertuples():
    rows[r.source_id] = dict(source_id=r.source_id, freq=r.f_gaia, tier="A")
for fn, tier in (("tierA3_tess.csv", "A3"), ("tierA4_tess.csv", "A4")):
    a = pd.read_csv(R / fn, dtype={"source_id": "int64"})
    for r in a[a.tierA3.fillna(False).astype(bool)].itertuples():
        rows.setdefault(r.source_id, dict(source_id=r.source_id, freq=r.f_gaia_fit, tier=tier))
a2 = pd.read_csv(R / "tierA2_ps1.csv", dtype={"source_id": "int64"})
for r in a2[a2.p <= 0.002].itertuples():
    rows.setdefault(r.source_id, dict(source_id=r.source_id, freq=1 / r.P_gaia, tier="A2"))
s = pd.DataFrame(rows.values()).merge(tg[["source_id", "PNG", "Name", "ra", "dec", "phot_g_mean_mag", "Rel"]], on="source_id", how="left")
s["Name"] = s.Name.fillna("PN G" + s.PNG)
s["group"] = "binary"
s.loc[s.Name.isin(["WeBo 1", "Pa 27", "K 1-6"]), "group"] = "rotator"
s.loc[s.Name.isin(["H 1-29", "BRAN 229"]), "group"] = "other"
s["period"] = 1 / s.freq
s.to_csv(ROOT / "etv/sample.csv", index=False)
print(len(s), s.group.value_counts().to_dict(), s.tier.value_counts().to_dict())
