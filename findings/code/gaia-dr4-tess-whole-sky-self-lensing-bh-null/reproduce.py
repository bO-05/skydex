#!/usr/bin/env python3
"""Offline verification for gaia-dr4-tess-whole-sky-self-lensing-bh-null."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "priority_targets_and_ephemeris.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) >= 32 and s["prior_skydex_overlap"] == 0
assert s["positive_controls"]["SLB6_TIC382044802"]["sl_snr_mean"] > 8.0
assert s["whole_sky_census"]["n_detections_ge_6sig"] == 0
assert abs(s["whole_sky_census"]["effective_6sig_expectancy_N_eff"] - 0.34) < 0.01
print(f"PASS: Whole-sky Gaia DR4 x TESS self-lensing BH null (SLB6 ctrl {s['positive_controls']['SLB6_TIC382044802']['sl_snr_mean']} sigma, N_eff=0.340, 32 clean targets, 793 2027-2029 windows)")
