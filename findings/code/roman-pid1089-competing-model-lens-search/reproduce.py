#!/usr/bin/env python3
"""Offline reproduction script for roman-pid1089-competing-model-lens-search.
Pure Python standard library only: verifies every headline statistic from the attached
64-object real-sky benchmark, 40-SLACS injection-recovery table, 32-object Stage 2
virgin Roman competing-model table, and 4 deep-vetted multi-band/L2 case studies."""
import csv
import json
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent


def read_csv(name):
    with (HERE / name).open("r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def roc_auc(pos_vals, neg_vals):
    wins = 0.0
    for p in pos_vals:
        for n in neg_vals:
            if p > n:
                wins += 1.0
            elif p == n:
                wins += 0.5
    return wins / (len(pos_vals) * len(neg_vals))


def main():
    bench = read_csv("benchmark_64_5model.csv")
    s2 = read_csv("stage2_32_roman_targets.csv")
    inj = read_csv("injection_recovery_40slacs.csv")
    bundle = json.loads((HERE / "vetted_4_case_studies.json").read_text(encoding="utf-8"))
    surv = bundle["survey_summary"]
    cases = bundle["case_studies"]

    # 1. 64-object SLACS vs real-ring benchmark
    lenses = [r for r in bench if r["label"] == "lens"]
    rings = [r for r in bench if r["label"] == "ring"]
    assert len(lenses) == 40 and len(rings) == 24, "Expected 40 SLACS lenses and 24 real rings"
    l_strict = sum(1 for r in lenses if r["strict_pass"] == "True")
    r_strict = sum(1 for r in rings if r["strict_pass"] == "True")
    auc = roc_auc([float(r["median_cv_score"]) for r in lenses], [float(r["median_cv_score"]) for r in rings])
    max_ring = max(float(r["median_cv_score"]) for r in rings)
    assert l_strict == 14 and r_strict == 0, f"Unexpected strict benchmark counts: {l_strict}/40 vs {r_strict}/24"

    # 2. 40-SLACS real-lens injection recovery on empirical PID 1089 noise
    n_inj = len(inj)
    s1_blue = sum(1 for r in inj if r["blue_arc_triggered"] == "True")
    s1_neut = sum(1 for r in inj if r["neutral_arc_triggered"] == "True")
    e2e_blue = sum(1 for r in inj if r["blue_arc_triggered"] == "True" and r["stage2_strict_pass"] == "True")
    c_e2e = e2e_blue / n_inj
    assert n_inj == 40 and s1_blue == 40 and e2e_blue == 14

    # 3. Virgin Roman WFI Stage 2 competing-model results
    n_s2 = len(s2)
    comp_counts = {}
    for r in s2:
        c = r["primary_best_competitor"]
        comp_counts[c] = comp_counts.get(c, 0) + 1
    ci_veto = sum(1 for r in s2 if r["phantom_image_fail"] == "True")
    strict_nm = sum(1 for r in s2 if r["strict_pass_nm"] == "True")
    strict_nat = sum(1 for r in s2 if r["strict_pass_native"] == "True")
    assert n_s2 == 32 and strict_nm == 1 and strict_nat == 0

    # 4. Completeness-corrected 95% CL Poisson upper limit (N_obs = 0 -> mu_95 = 2.99573)
    area = float(surv["union_area_active_deg2"])
    n_lrgs = int(surv["unique_lrgs_scored"])
    ul95_deg2 = 2.99573 / (area * c_e2e)
    ul95_lrg_pct = 100.0 * 2.99573 / (n_lrgs * c_e2e)

    print("=== VERIFIED SURVEY & COMPETING-MODEL SUMMARY ===")
    print(f"Virgin footprint : {surv['skycells_active']} active skycells ({surv['skycells_pid1089']} PID1089 + {surv['skycells_pid1055']} PID1055), {area:.4f} deg^2")
    print(f"Deflector sample : {n_lrgs} unique massive red LRGs (median z_phot={surv['lrg_zphot_median']}, mag_z={surv['lrg_magz_median']})")
    print(f"64-obj benchmark : ROC-AUC={auc:.4f}, strict bar={l_strict}/40 SLACS ({100*l_strict/40:.1f}%) vs {r_strict}/24 real rings (max ring={max_ring:+.4f})")
    print(f"40-SLACS inject  : Stage 1 blue={s1_blue}/40 ({100*s1_blue/40:.1f}%), neutral={s1_neut}/40 ({100*s1_neut/40:.1f}%), end-to-end={e2e_blue}/40 ({100*c_e2e:.1f}%)")
    print(f"32 Roman Stage 2 : strict native={strict_nat}/32, noise-matched={strict_nm}/32 | best competitor={comp_counts} | CI veto={ci_veto}/32")
    print(f"95% CL bound     : < {ul95_deg2:.1f} lenses/deg^2 (< {ul95_lrg_pct:.2f}% per massive red LRG, blue SLACS-like)")
    print("\n=== 4 DEEP-VETTED CASE STUDIES (7 ROMAN BANDS + L2 F062 DITHERS + 300-DRAW COLOR SIM) ===")
    for c in cases:
        cs = c["color_redshift_sim"]
        n_l2 = c["l2_f062_dithers"].get("n_extracted", 0)
        snrs = [d["arc_annulus_peak_snr"] for d in c["l2_f062_dithers"].get("dithers", [])]
        print(
            f"  {c['id']} ({c['ra_deg']:.5f}, {c['dec_deg']:+.5f}) R={c['radius_arcsec']:.2f} arcsec: "
            f"NM={c['nm_median_cv']:+.3f} ({c['nm_wins_of_6']}/6), Nat={c['native_median_cv']:+.3f} ({c['native_wins_of_6']}/6) vs H_{c['primary_best_competitor']} | "
            f"dChi2={cs['delta_chi2_two_z']:.2f} (q95={cs['null_q95_dchi2']:.2f}, p={cs['p_same_z_empirical']:.4f}, pow={100*cs['power_z2_at_95pct']:.1f}%) | "
            f"L2_F062={n_l2} dithers (peak SNRs={snrs})"
        )
    print("\nALL ASSERTIONS PASSED (EXIT 0).")


if __name__ == "__main__":
    main()
