"""Second batch: annotate the two-survey matches that are new since the first run (stars whose Gaia light curves
arrived after ESA's server recovered), and build the shuffle-test list. Run from the v2 directory.

Usage: uv run --project ../pn-binaries python -I scripts/h10_annot_v2.py <first-run dir>
Reads results/hsd_screen.csv (v2 match output), <first>/results/hsd_screen.csv, <first>/results/vsx.csv, <first>/results/stage1.csv.
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
FIRST = Path(sys.argv[1])
s = pd.read_csv(ROOT / "results/hsd_screen.csv", dtype={"source_id": "int64"})
old = pd.read_csv(FIRST / "results/hsd_screen.csv", dtype={"source_id": "int64"})
pk_old = pd.read_csv(FIRST / "results/peaks.csv", dtype={"source_id": "int64"})
had_gaia = set(pk_old[(pk_old.series == "gaia_g") & pk_old.f1.notna()].source_id)
s = s[~s.source_id.isin(had_gaia)]                      # only stars not analysed in the first run
v = pd.read_csv(FIRST / "results/vsx.csv", dtype={"source_id": "int64"}, keep_default_na=False)
s1 = pd.read_csv(FIRST / "results/stage1.csv", dtype={"source_id": "Int64"})
a = s.merge(v[["source_id", "ra", "dec", "Gmag", "BP-RP", "vsx_name", "vsx_type", "vsx_period"]], on="source_id").merge(
    s1[["source_id", "phot_variable_best_class", "in_vari_eclipsing_binary", "std_dev_mag_g_fov"]], on="source_id", how="left")
a["P"] = 1 / a.f_gaia
a["in_vsx"] = a.vsx_name.str.len() > 0
a["vp"] = pd.to_numeric(a.vsx_period, errors="coerce")
r = a.P / a.vp
a["vsx_period_match"] = (abs(r - 1) < 0.01) | (abs(r - 2) < 0.02) | (abs(r - 0.5) < 0.005)
a.to_csv(ROOT / "results/screen_annot.csv", index=False)
n = a[~a.in_vsx]; b = a[a.vp.notna()]
b = b.sample(n=min(30, len(b)), random_state=20261216) if len(b) else b
pd.concat([n.assign(role="uncatalogued"), b.assign(role="benchmark")])[list(s.columns) + ["role"]].to_csv(ROOT / "results/perm_list.csv", index=False)
print("new screen passes:", len(a), "| in VSX:", int(a.in_vsx.sum()), "| VSX with period:", int(a.vp.notna().sum()), "| period matches VSX:", int(a.vsx_period_match.sum()),
      "| not in VSX:", len(n), "| old screen size:", len(old))
