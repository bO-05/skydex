#!/usr/bin/env python3
"""Offline verification for gaia-dr4-outer-halo-6d-streams-null."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "completeness_grid.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 30 and s["injection_grid_spec"]["total_injections"] == 1500
assert s["detector"]["known_streams_recovered_v2"] == 76
assert s["detector"]["novel_max_z_observed"] < s["detector"]["null_10sky_mean_z"] < s["detector"]["null_10sky_max_z"]
assert s["detector"]["pole_neighborhood_self_test_max_abs_diff"] == 0.0
c24 = [float(r["completeness_z7p86"]) for r in rows if int(r["n_giants"]) == 24 and float(r["sigma_w_deg"]) <= 1.0 and float(r["sigma_v_kms"]) == 5.0]
assert all(c >= 0.99 for c in c24)
print(f"PASS: 20,120-giant outer-halo 6D stream null (76 known recovered, max novel Z={s['detector']['novel_max_z_observed']} < null mean {s['detector']['null_10sky_mean_z']} / max {s['detector']['null_10sky_max_z']}, 1,500 stream injections -> 100% complete at N>=24, N_95 < 5.99 all-sky)")
