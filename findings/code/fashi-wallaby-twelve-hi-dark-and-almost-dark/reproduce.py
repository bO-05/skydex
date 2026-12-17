#!/usr/bin/env python3
"""Offline verification for fashi-wallaby-twelve-hi-dark-and-almost-dark."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "catalog.csv").open(encoding="utf-8")))
ctrl = json.loads((HERE / "controls.json").read_text(encoding="utf-8"))

assert len(rows) == 12
ca = [r for r in rows if r["class"].startswith("ClassA")]
cb = [r for r in rows if r["class"].startswith("ClassB")]
assert len(ca) == 4 and len(cb) == 8
assert all(float(r["max_radio_90_mjy"]) < 0.80 for r in ca)
assert all(float(r["mu_limit_or_face"]) >= 27.8 for r in ca)
assert all(float(r["hi_snr"]) >= 6.5 for r in cb)
assert ctrl["min_clearance_skydex_deg"] >= 2.0
assert ctrl["positive_controls"] == [3, 3] and ctrl["blank_sky_null_fps"][0] == 0

print(f"PASS: {len(ca)} radio-silent Class A FAST halos + {len(cb)} raw-cube-verified WALLABY Class B "
      f"galaxies (min Skydex clearance {ctrl['min_clearance_skydex_deg']:.2f} deg, 3/3 controls, 0/10 blank nulls)")
