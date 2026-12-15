#!/usr/bin/env python3
"""
SENSITIVITY DIAGNOSTIC ONLY - NOT the frozen gate, NOT headline.
Frozen GATES.md says choose nearest oid. ZTF oids are per field/ccd/qid, so
the same source has multiple oids at ~identical position (median sep
difference chosen-vs-richest 0.02 arcsec); literal nearest-oid often picks a
sparse overlapping-field fragment (46/180 chosen oid <100 clean-ish epochs
while another oid within 5 arcsec has >=100).
This diagnostic merges epochs of ALL oids whose median position is within
1.0 arcsec of the Chen position (same-source fragments), then applies the
identical clean/fold/credible logic via lc_fold.analyse(df_override=...).
Output: lc_fold_sensitivity_merged1arcsec.csv
"""
import importlib.util
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("lf", BASE / "lc_fold.py")
lf = importlib.util.module_from_spec(spec); spec.loader.exec_module(lf)

sample = pd.read_csv(BASE / "sample.csv", dtype={"ID": str})
rows = []
for _, r in sample.iterrows():
    df = pd.read_csv(BASE / "lc_cache" / f"{r.ID}.csv")
    keep, seps = [], []
    for oid, g in df.groupby("oid"):
        sep = lf.sep_arcsec(r.RAJ2000, r.DEJ2000,
                            float(g["ra"].median()), float(g["dec"].median()))
        if sep <= 1.0:
            keep.append(g); seps.append(sep)
    merged = pd.concat(keep) if keep else df.iloc[0:0]
    res, waived = lf.analyse(r.to_dict(), None, "", df_override=merged,
                             oid_label=f"merged_{len(keep)}oids",
                             sep_override=min(seps) if seps else None)
    res["n_oids_merged"] = len(keep)
    rows.append(res)
out = pd.DataFrame(rows)
out.to_csv(BASE / "lc_fold_sensitivity_merged1arcsec.csv", index=False)
for (stratum, typ), g in out.groupby(["stratum", "Type"], sort=True):
    meas = g[g["unmeasurable_reason"] == ""]
    print(f"{stratum} {typ}: n={len(g)} measurable={len(meas)} "
          f"credible={int(g['credible'].sum())} unmeasurable={len(g)-len(meas)} "
          f"alias={int(g['alias_flag'].sum())} median_n_clean={g['n_clean'].median():.0f}")
for typ, g in out.groupby("Type", sort=True):
    meas = g[g["unmeasurable_reason"] == ""]
    print(f"Type {typ}: credible {int(g['credible'].sum())}/{len(meas)} measurable")
print("unmeasurable reasons:",
      out.loc[out.unmeasurable_reason != "", "unmeasurable_reason"]
         .value_counts().to_dict())
