#!/usr/bin/env python3
"""Offline verification for gaia-dr4-accreted-halo-substellar-companions."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "catalog.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

gold = [r for r in rows if r["tier"].startswith("GOLD")]
silver = [r for r in rows if r["tier"] == "SILVER"]
assert len(gold) == 6 and len(silver) == 9
assert s["prior_skydex_overlap"] == 0
lead = s["lead_planet_candidate"]
assert lead["m2_dark_mjup"] <= 13.0 and lead["fov_ti_cos"] >= 0.80
assert all(float(r["fov_ti_cos"]) >= 0.80 for r in gold)
print(f"PASS: {len(gold)} Gold (lead {lead['designation']} M2={lead['m2_dark_mjup']} M_Jup, FoV={lead['fov_ti_cos']}) + {len(silver)} Silver accreted-halo substellar systems (0% prior overlap)")
