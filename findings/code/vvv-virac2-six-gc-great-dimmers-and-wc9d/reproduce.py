#!/usr/bin/env python3
"""Offline verification for vvv-virac2-six-gc-great-dimmers-and-wc9d."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "catalog.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 7
assert s["vvv_neighbor_vetted_pass"] == 6 and s["prior_skydex_overlap"] == 0
assert s["gaia_sdor_wr_controls_recovered"] == 14
assert s["gaia_wc9d_dimmer_dG"] > 1.4
print(f"PASS: 6 neighbor-vetted VVV GC dimmers (eff-corr rate {s['vvv_eff_corr_rate_range_per_star_yr'][0]:.2e}-{s['vvv_eff_corr_rate_range_per_star_yr'][1]:.2e} star^-1 yr^-1) + WC9d IRAS 15332-5603 (dG={s['gaia_wc9d_dimmer_dG']} mag)")
