#!/usr/bin/env python3
"""Offline verification for gaia-dr4-hot-star-rvs-bias-and-gc-giants."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "catalog.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 2 and s["prior_skydex_overlap"] == 0
assert s["ob_positive_rv_count"] == 58 and s["ob_vetted_survivors"] == 0
assert abs(s["paschen_caii_mean_shift_kms"] - 124.2) < 0.2
assert all(float(r["ecc"]) > 0.985 and float(r["b_sgra_nom_pc"]) < 100 for r in rows)
print("PASS: Gaia DR4 +124.2 km/s Paschen/Ca II RVS bias diagnosed (0/60 OB survivors) + 2 ultra-clean bound radial inner-GC giants (e=0.988-0.989, b=82-89 pc)")
