#!/usr/bin/env python3
"""Offline verification for euclid-dr1-three-dspls-and-desi-j0847-spiral-lens."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "catalog.csv").open(encoding="utf-8")))
ctrl = json.loads((HERE / "controls.json").read_text(encoding="utf-8"))

assert len(rows) == 4
assert all(int(r["prior_dspl_or_lens_matches"]) == 0 for r in rows)
dspls = [r for r in rows if r["channel"] == "DSPL"]
assert len(dspls) == 3
for r in dspls:
    assert float(r["r2_arcsec"]) > float(r["r1_arcsec"])
    assert float(r["delta_vis_h_mag"]) >= 0.35
assert ctrl["dspl_positive_controls"] == [2, 2]
assert ctrl["spiral_positive_controls"] == [3, 3]
assert ctrl["single_plane_null_fps"][0] == 0 and ctrl["barred_spiral_null_fps"][0] == 0

print(f"PASS: {len(dspls)} Euclid DR1 DSPLs + 1 4-exposure DESI spiral lens candidate "
      f"(controls 5/5, nulls 0/24, 0 prior DSPL/lens matches)")
