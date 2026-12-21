#!/usr/bin/env python3
"""Offline pure-stdlib verification for decam-lsdr10-five-model-lv-resolved-dwarf-limits.
Recomputes and asserts every published footprint total, benchmark recovery/FPR,
random-sky null tally, synthetic injection count, and Poisson 95% CL upper limit."""
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = json.loads((HERE / "results_summary.json").read_text(encoding="utf-8"))
POISSON_95 = -math.log(0.05)

# 1. Footprint & zero-overlap checks
ft = DATA["footprint_totals"]
fields = DATA["fields"]
assert ft["n_fields"] == len(fields) == 3
assert ft["n_bricks"] == sum(f["n_bricks"] for f in fields.values()) == 160
assert abs(ft["gross_area_deg2"] - sum(f["gross_area_deg2"] for f in fields.values())) < 1e-6
assert abs(ft["clean_interior_area_deg2"] - sum(f["clean_interior_area_deg2"] for f in fields.values())) < 1e-6
assert ft["overlap_with_prior_skydex_deg2"] == 0.0
assert ft["n_surviving_candidates"] == sum(f["n_surviving_candidates"] for f in fields.values()) == 0
assert ft["n_tractor_sources"] == sum(f["n_tractor_sources"] for f in fields.values()) == 2383773

# 2. 25-object real-population benchmark checks
bm = DATA["benchmark_summary"]
assert bm["n_real_dwarfs"] == len(bm["positives"]) == 10
assert bm["n_real_dwarfs_lt2p1mpc"] == 4
assert bm["n_real_dwarfs_lt2p1mpc_recovered"] == 4
assert bm["n_real_dwarfs_total_recovered_cat"] == 5
assert bm["n_real_dwarfs_lsb_10sig"] == 10
assert bm["n_real_impostors"] == len(bm["impostors"]) == 15
assert bm["n_real_impostor_fps"] == 0
max_imp = max(x["delta_bic_ufd"] for x in bm["impostors"])
min_rec = min(x["delta_bic_ufd"] for x in bm["positives"] if x["recovered_cat_gate"])
assert abs((min_rec - max_imp) - bm["bic_separation_gap"]) < 0.02
assert bm["bic_separation_gap"] > 45.0

# 3. 45 interior random-sky null controls
rn = DATA["random_nulls_summary"]
assert rn["n_total"] == sum(f["n_random_nulls"] for f in fields.values()) == 45
assert rn["n_fp"] == sum(f["n_random_null_fps"] for f in fields.values()) == 0

# 4. 540 real-sky synthetic injections & exact Poisson 95% CL upper limits
n_inj = sum(cell["n_tot"] for f in fields.values() for cell in f["injection_grid"].values())
assert n_inj == DATA["synthetic_injections_total"] == 540

a_sb = fields["Sextans_B"]["clean_interior_area_deg2"]
a_e4 = fields["ESO_410_005"]["clean_interior_area_deg2"]
assert abs((a_sb + a_e4) - ft["lt2mpc_clean_interior_area_deg2"]) < 1e-6

for fk, f in fields.items():
    ai = f["clean_interior_area_deg2"]
    for mv_k, row in f["limits_95cl"].items():
        if row["ul95_deg2_interior_mean"] is not None:
            calc = round(POISSON_95 / (ai * row["c_mean_100_500pc"]), 3)
            assert abs(calc - row["ul95_deg2_interior_mean"]) <= 0.002, (fk, mv_k, calc, row)

comb = DATA["combined_lt2mpc_limits_95cl"]
for mv_k, row in comb.items():
    eff = (a_sb * fields["Sextans_B"]["limits_95cl"][mv_k]["c_mean_250_500pc"]
           + a_e4 * fields["ESO_410_005"]["limits_95cl"][mv_k]["c_mean_250_500pc"])
    assert abs(round(POISSON_95 / eff, 3) - row["ul95_deg2_250_500pc"]) <= 0.002

# 5. Forensic runners-up check
vet = DATA["top_runners_up_forensic_vetting"]
assert len(vet) == 12
assert all(not v["passed_all_gates"] for v in vet)

print(f"VERIFIED OK: {ft['n_bricks']} bricks ({ft['gross_area_deg2']} deg2 gross / {ft['clean_interior_area_deg2']} deg2 interior), "
      f"{ft['n_tractor_sources']:,} sources, 0 surviving dwarfs")
print(f"  Benchmark : {bm['n_real_dwarfs_lt2p1mpc_recovered']}/4 (<2.1 Mpc) & {bm['n_real_dwarfs_total_recovered_cat']}/10 cat, "
      f"{bm['n_real_dwarfs_lsb_10sig']}/10 LSB>=10sig, {bm['n_real_impostor_fps']}/15 impostor FP (gap={bm['bic_separation_gap']:.1f} BIC)")
print(f"  Nulls/Inj : {rn['n_fp']}/{rn['n_total']} random-sky FPs | {n_inj} crowding-calibrated injections")
print(f"  95% CL UL (<2 Mpc, {ft['lt2mpc_clean_interior_area_deg2']} deg2 interior): "
      f"<{comb['MV_-10']['ul95_deg2_250_500pc']:.2f} deg^-2 (M_V<=-10), "
      f"<{comb['MV_-9']['ul95_deg2_250_500pc']:.2f} deg^-2 (M_V<=-9, r_h=250-500pc), "
      f"<{fields['Sextans_B']['limits_95cl']['MV_-8']['ul95_deg2_interior_mean']:.2f} deg^-2 (Sextans B, M_V<=-8)")
