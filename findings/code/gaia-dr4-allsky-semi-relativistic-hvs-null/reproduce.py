#!/usr/bin/env python3
"""Offline verification for gaia-dr4-allsky-semi-relativistic-hvs-null."""
import json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
assert s["channelB_clean_stars"] > 240_000_000
assert len(s["channelB_blind_controls_recovered"]) == 3
assert s["channelA_ge1000"] == 0 and s["channelB_novel_ge1000_clean"] == 0
expected_ul = 2.9957 / s["sky_area_deg2"]
assert abs(s["sigma_95_allsky_deg2"] - expected_ul) / expected_ul < 0.01
print(f"PASS: Whole-sky Gaia DR4 SHS null across {s['channelB_clean_stars']:,} clean stars (D6-1/2/3 recovered, 0 novel >=1,000 km/s, Sigma_95 < {s['sigma_95_allsky_deg2']:.2e} deg^-2)")
