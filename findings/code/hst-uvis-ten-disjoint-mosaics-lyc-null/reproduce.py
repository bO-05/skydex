#!/usr/bin/env python3
"""Offline verification for hst-uvis-ten-disjoint-mosaics-lyc-null."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "mosaics_and_audit.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert s["n_disjoint_mosaics"] == 10 and s["total_galaxy_filter_tests"] == 858
assert s["sunburst_positive_ctrl_peak_snr20"] > 500.0
assert s["n_vetted_lyc_leakers"] == 0
assert s["hudf_95cl_f_lyc_upper_limit"] < 0.012 and s["combined_95cl_f_lyc_upper_limit"] <= 0.005
print(f"PASS: 10 disjoint HST UVIS mosaics ({s['total_galaxy_filter_tests']} tests, Sunburst ctrl +{s['sunburst_positive_ctrl_peak_snr20']} sigma, 0 vetted; HUDF f_LyC < {100*s['hudf_95cl_f_lyc_upper_limit']:.2f}%, combined < {100*s['combined_95cl_f_lyc_upper_limit']:.2f}%)")
