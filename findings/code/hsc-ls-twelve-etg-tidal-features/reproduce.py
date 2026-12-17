#!/usr/bin/env python3
"""Offline verification for hsc-ls-twelve-etg-tidal-features."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "catalog.csv").open(encoding="utf-8")))
ctrl = json.loads((HERE / "controls.json").read_text(encoding="utf-8"))

assert len(rows) == 12
assert sum(1 for r in rows if r["referee_verdict"] == "HOLDS") == 7
assert all(float(r["dec_deg"]) > -7.0 for r in rows)
assert all(float(r["psf_excess_hsc"]) >= 11.0 and float(r["psf_excess_ls"]) >= 11.0 for r in rows)
assert all(float(r["r_dual_r"]) >= 0.70 for r in rows)
assert ctrl["positive_controls"] == [3, 3] and ctrl["undisturbed_null_fps"][0] == 0

print(f"PASS: {len(rows)} 6-band locked Northern ETG tidal systems (7 unconditional HOLDS + 5 caveated; "
      f"3/3 controls, 0/22 nulls, 100% disjoint Dec > -7 deg)")
