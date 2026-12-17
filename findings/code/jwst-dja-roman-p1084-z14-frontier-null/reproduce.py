#!/usr/bin/env python3
"""Offline verification for jwst-dja-roman-p1084-z14-frontier-null."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "fields_and_audit.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) >= 11 and s["disjoint_dja_vetted_survivors"] == 0 and s["roman_p1084_vetted_z14_survivors"] == 0
assert s["roman_sole_dropout_raw_l2_snr_f129"] > 7.0
assert s["roman_95cl_limit_deep_per_arcmin2"] < 0.002
print(f"PASS: 11 disjoint DJA fields ({s['disjoint_dja_area_arcmin2']} arcmin^2, <{s['dja_95cl_limit_26p5_per_arcmin2']:.4f}/arcmin^2) + Roman P1084 ({s['roman_p1084_deep_area_arcmin2']} arcmin^2, <{s['roman_95cl_limit_deep_per_arcmin2']}/arcmin^2; J173636 refuted F129=+{s['roman_sole_dropout_raw_l2_snr_f129']} sigma)")
