#!/usr/bin/env python3
"""Offline verification for jwst-pyflip-below-stability-contrast-and-ap-col."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "contrast_and_controls.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 9 and s["distinct_targets_analyzed"] == 8
assert s["positive_ctrl_hip65426b_snr_flip_1ref"] > 9.0
assert s["max_contrast_gain_037"] >= 3.8
assert s["gaia_dr4_nss_accelerators"] == 22
assert s["n_discovery_wrong_sign_null_fps"] == 0
print(f"PASS: 9 GPU pyflip reductions (HIP 65426 b ctrl {s['positive_ctrl_hip65426b_snr_flip_1ref']} sigma; max gain {s['max_contrast_gain_037']}x on {s['max_contrast_gain_target']}; AP Col r < {s['vapcol_jwst_min_excluded_sep_au']} AU; 0/7 wrong-sign nulls)")
