#!/usr/bin/env python3
"""Offline verification for euclid-decam-lv-resolved-dwarf-limits."""
import json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
d = json.loads((HERE / "limits_summary.json").read_text(encoding="utf-8"))

assert abs((d["euclid_dr1_area_deg2"] + d["decam_ls10_area_deg2"]) - d["total_area_deg2"]) < 1e-6
assert d["overlap_deg2"] == 0.0
assert d["positive_controls_recovered"] == [10, 10]
assert d["null_false_positives"] == [0, 97]
assert d["impostors_forensically_eliminated"] == [33, 33]
assert d["synthetic_injections_total"] == 864
# Verify exact Poisson 95% CL upper limit (ln(20) / Area)
assert abs(math.log(20.0) / d["joint_complete_d_le_2p1_deg2"] - d["ul_95_joint_d_le_2p1_mv_le_m8p5_deg2"]) < 0.001
assert abs(math.log(20.0) / d["euclid_dr1_area_deg2"] - d["ul_95_euclid_d_2p8_4p2_mv_le_m8p5_deg2"]) < 0.001

print(f"PASS: Joint {d['total_area_deg2']:.2f} deg^2 calibrated bounded null "
      f"(<{d['ul_95_joint_d_le_2p1_mv_le_m8p5_deg2']:.3f} deg^-2 at 95% CL; "
      f"10/10 controls, 0/97 nulls, 864 injections)")
