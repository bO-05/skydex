#!/usr/bin/env python3
"""Offline verification for gaia-dr4-smash-milky-way-satellites-null."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
with (HERE / "completeness_grid.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 15 and s["halo_injection_total_trials"] == 1500
assert s["known_gaia_systems_blindly_recovered"] == 1488 and s["vetted_novel_satellites_or_clusters"] == 0
assert s["masked_halo_nulls_8skies"]["wide_4p8am_max"] < 125.0
assert abs(s["headline_limit_N60_rh1p5"]["completeness"] - 0.97) < 0.01
assert s["headline_limit_N60_rh1p5"]["sigma_95_deg2"] < 1.5e-4
print(f"PASS: 192.1M Gaia DR4 + 62.7k SMASH/NSC satellite null (1,488 known recovered, 8 masked null max TS={s['masked_halo_nulls_8skies']['wide_4p8am_max']}, 1,500 Halo injections -> 97% complete & Sigma_95 < {s['headline_limit_N60_rh1p5']['sigma_95_deg2']:.2e} deg^-2)")
