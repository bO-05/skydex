#!/usr/bin/env python3
"""Offline verification for roman-j143800-p1023-strong-lens."""
import json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
d = json.loads((HERE / "audit_summary.json").read_text(encoding="utf-8"))

assert d["prior_lens_matches"] == 0
assert d["l2_wfi16_f062_dithers"] >= 2 and d["l2_f062_dq0_min_frac"] >= 0.95
assert min(d["l2_f062_snrs"]) >= 10.0
assert d["detA_ne"] > 0.0 and d["detA_sw"] < 0.0, "Opposite Jacobian parity required"
assert abs(d["delta_pa_deg"] - 180.0) <= 10.0
assert d["delta_f062_f158_pm_mag"] <= -2.0
assert d["positive_controls"] == [3, 3]
assert d["null_false_positives"][0] == 0 and d["null_false_positives"][1] == 60

print(f"PASS: {d['designation']} (P{d['program']}, theta_E={d['theta_E_3band_arcsec']:.3f} arcsec, "
      f"mu={d['mu_3band']:.2f}x, parity=+/{d['detA_sw']:.3f}, L2={d['l2_f062_snrs']}, 0/60 nulls)")
