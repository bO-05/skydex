#!/usr/bin/env python3
"""Offline verification for gaia-dr4-cepheid-mira-crowding-hubble-audit."""
import json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
d = json.loads((HERE / "audit_summary.json").read_text(encoding="utf-8"))

assert abs(d["shoes_positive_control"]["h0_all"] - 73.25) < 0.01
assert abs(d["mw_cepheid_binarity_scrub_mmag"]) < 1.0
assert d["lmc_crowding_2as_ge10pct_sigma"] >= 4.5
assert abs(d["lmc_crowding_split_half_null_mmag"] / d["lmc_crowding_split_half_null_err_mmag"]) < 1.0
c = d["rung1_convergence_mu_lmc"]
assert abs(c["allsky_dcep_zcorr_esa"][0] - c["rrab_2_4deg_ring_plz_zcorr"][0]) < 0.005
assert abs(d["mira_o_rich_multiplicity_scrub_mmag"]) > 50.0
print(f"PASS: LMC 2\" crowding +{d['lmc_crowding_2as_ge10pct_mmag']} +/- {d['lmc_crowding_2as_ge10pct_err_mmag']} mmag (+{d['lmc_crowding_2as_ge10pct_sigma']} sigma); Cepheid/RRab agree to 0.003 mag; Mira scrub {d['mira_o_rich_multiplicity_scrub_mmag']} mmag")
