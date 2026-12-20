#!/usr/bin/env python3
"""Offline pure-stdlib verifier for the 3-survey competing SN Ia host-standardization & SH0ES ΔH0 audit."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    data = json.loads((HERE / "summary_tables.json").read_text(encoding="utf-8"))

    # 1. Verify cross-survey zero-overlap OOS table totals and H_dual_origin dominance
    with (HERE / "cross_survey_oos.csv").open(encoding="utf-8") as f:
        oos_rows = list(csv.DictReader(f))
    assert len(oos_rows) == 8, f"Expected 8 cross-survey OOS pairs, got {len(oos_rows)}"

    models = [
        "H_null", "H_mass_step", "H_scatter_only", "H_dust_mean_only",
        "H_dust_RV", "H_age_stretch", "H_dual_origin", "H_joint_cal",
    ]
    sums = {m: sum(float(r[f"d2nll_{m}"]) for r in oos_rows) for m in models}
    for m, s_val in sums.items():
        assert abs(s_val - data["sum_oos_delta_2lnL"][m]) < 0.2, f"OOS sum mismatch for {m}"

    dual_wins = sum(
        1 for r in oos_rows
        if float(r["d2nll_H_dual_origin"]) > float(r["d2nll_H_dust_RV"])
    )
    assert dual_wins == 7, f"Expected H_dual_origin to beat H_dust_RV in 7/8 pairs, got {dual_wins}"
    assert sums["H_dual_origin"] > sums["H_dust_RV"] > sums["H_scatter_only"] > sums["H_mass_step"]
    scatter_frac = sums["H_scatter_only"] / sums["H_dual_origin"]
    print(
        f"[1] OOS 8-pair check OK: H_dual_origin={sums['H_dual_origin']:+.1f} > "
        f"H_dust_RV={sums['H_dust_RV']:+.1f} (beats pure dust in {dual_wins}/8 pairs); "
        f"red-scatter fraction={scatter_frac*100:.1f}%"
    )

    # 2. Recompute 3-survey inverse-variance meta-analysis for disjoint SNe (N=4,625)
    meta = data["disjoint_meta_bins"]
    for bname, min_snr in [("all", 10.0), ("blue_c_lt_0", 5.5), ("blue_c_lt_-0.05", 3.0), ("red_c_gt_0.05", 7.0)]:
        per = meta[bname]["per_survey"]
        w_sum = sum(1.0 / (v["err_mag"] ** 2) for v in per.values())
        mu = sum(v["step_mag"] / (v["err_mag"] ** 2) for v in per.values()) / w_sum
        err = 1.0 / math.sqrt(w_sum)
        snr = mu / err
        assert abs(mu - meta[bname]["step_mag"]) < 1e-4
        assert abs(err - meta[bname]["err_mag"]) < 1e-4
        assert snr > min_snr, f"{bname} SNR={snr:.2f} below {min_snr}"
    print(
        f"[2] 3-survey disjoint meta-analysis OK (N={meta['all']['N_tot']}): "
        f"blue(c<0)={meta['blue_c_lt_0']['step_mag']:+.4f}+/-{meta['blue_c_lt_0']['err_mag']:.4f} "
        f"({meta['blue_c_lt_0']['snr']:+.2f}s), "
        f"blue(c<-0.05)={meta['blue_c_lt_-0.05']['step_mag']:+.4f}+/-{meta['blue_c_lt_-0.05']['err_mag']:.4f} "
        f"({meta['blue_c_lt_-0.05']['snr']:+.2f}s), "
        f"red(c>0.05)={meta['red_c_gt_0.05']['step_mag']:+.4f}+/-{meta['red_c_gt_0.05']['err_mag']:.4f} "
        f"({meta['red_c_gt_0.05']['snr']:+.2f}s)"
    )

    # 3. Verify full-covariance SH0ES H0 & ΔH0 bounds
    with (HERE / "shoes_h0_models.csv").open(encoding="utf-8") as f:
        h0_rows = list(csv.DictReader(f))
    by_key = {(r["train_survey"], r["model"]): r for r in h0_rows}
    dual_p = by_key[("Pantheon+_HF", "H_dual_origin")]
    assert abs(float(dual_p["delta_H0_vs_null"])) < 0.05
    for tr in ["Pantheon+_HF", "DES_5YR", "ZTF_DR2_all", "ZTF_DR2_vol"]:
        dh = float(by_key[(tr, "H_dual_origin")]["delta_H0_vs_null"])
        assert abs(dh) < 0.15, f"Unexpected |ΔH0|={dh} for {tr} H_dual_origin"

    bounds = data["maximal_age_bounds"]
    max_down = abs(bounds["ZTF_local_gz_all_max_downward_dH0"])
    gap = bounds["Planck18_tension_gap_km_s_Mpc"]
    assert max_down < 1.1 and max_down / gap < 0.18
    print(
        f"[3] Full-cov SH0ES ΔH0 check OK: H_dual_origin ΔH0={float(dual_p['delta_H0_vs_null']):+.3f} "
        f"+/- {float(dual_p['delta_H0_boot_err']):.3f} km/s/Mpc; "
        f"worst-case 100%-SF local-age bound=-{max_down:.2f} km/s/Mpc ({100*max_down/gap:.1f}% of {gap:.2f} gap)"
    )

    # 4. Verify 180-world synthetic identifiability confusion matrix
    cm_mat = data["synthetic_confusion"]["matrix"]
    n_mc = data["synthetic_confusion"]["n_mc"]
    phys_truths = ["H_null", "H_mass_step", "H_dust_RV", "H_age_stretch", "H_dual_origin"]
    diag_hits = sum(cm_mat[t][t] for t in phys_truths)
    tot_phys = n_mc * len(phys_truths)
    assert cm_mat["H_mass_step"]["H_dust_RV"] == 0
    assert cm_mat["H_dust_RV"]["H_mass_step"] == 0
    assert cm_mat["H_cal_impostor"]["H_dual_origin"] == 0
    assert cm_mat["H_dual_origin"]["H_dual_origin"] >= 27
    print(
        f"[4] 180-world identifiability OK: physical recovery={diag_hits}/{tot_phys} ({100*diag_hits/tot_phys:.1f}%), "
        f"H_dual_origin={cm_mat['H_dual_origin']['H_dual_origin']}/{n_mc}, "
        f"H_dust<->H_mass cross-confusion=0/60, H_cal_impostor false-dual=0/{n_mc}"
    )

    # 5. Verify held-out DES z >= 0.8 Roman/Rubin proxy
    hiz = data["des_hiz_oos"]
    assert hiz["H_dust_RV"]["delta_2nll"] > 15.0 and hiz["H_dual_origin"]["delta_2nll"] > 12.0
    assert hiz["H_mass_step"]["delta_2nll"] < 0.0
    print(
        f"[5] DES z>=0.8 held-out check OK (N={hiz['H_null']['n']}): "
        f"H_dust_RV={hiz['H_dust_RV']['delta_2nll']:+.2f}, "
        f"H_dual_origin={hiz['H_dual_origin']['delta_2nll']:+.2f}, "
        f"H_mass_step={hiz['H_mass_step']['delta_2nll']:+.2f}"
    )
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
