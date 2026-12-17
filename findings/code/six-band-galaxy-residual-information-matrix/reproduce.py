#!/usr/bin/env python3
"""
Offline pure-stdlib verification script for:
  six-band-galaxy-residual-information-matrix

Reads derived tables (`crossband_matrix.csv` and `physical_audit.json`) from this
directory, independently recomputes residual variance fractions and Shannon
conditional mutual information (in bits), and verifies all positive controls,
stratified permutation nulls, BPT decompositions, and hard-vs-soft X-ray checks.

Zero external dependencies; zero network access.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import sys


def gauss_mi_bits(r2_resid: float) -> float:
    r = max(0.0, min(0.999999, r2_resid))
    return -0.5 * math.log2(1.0 - r)


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    csv_path = here / "crossband_matrix.csv"
    json_path = here / "physical_audit.json"

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    audit = json.loads(json_path.read_text(encoding="utf-8"))

    assert len(rows) == 144, f"Expected 144 matrix entries, found {len(rows)}"

    # 1. Independently verify algebraic identities across all 144 entries
    max_r2res_err = 0.0
    max_mi_err = 0.0
    by_key: dict[tuple[str, str, str], dict[str, str]] = {}
    for row in rows:
        key = (row["regime"], row["src"], row["tgt"])
        by_key[key] = row
        r2_z = float(row["r2_z"])
        r2_az = float(row["r2_az"])
        dr2 = float(row["delta_r2"])
        r2_res = float(row["r2_resid"])
        mi_g = float(row["mi_gauss_bits"])

        assert abs((r2_az - r2_z) - dr2) < 0.0006, f"dR2 mismatch on {key}"
        recalc_res = dr2 / max(1.0 - r2_z, 1e-6)
        max_r2res_err = max(max_r2res_err, abs(recalc_res - r2_res))
        recalc_mi = gauss_mi_bits(recalc_res)
        max_mi_err = max(max_mi_err, abs(recalc_mi - mi_g))

    assert max_r2res_err < 0.002, f"R2_resid mismatch: {max_r2res_err}"
    assert max_mi_err < 0.002, f"MI_Gauss mismatch: {max_mi_err}"

    # 2. Verify Cross-Survey Calibrations (Positive Controls)
    cal = audit["cross_survey_calibrations"]
    assert cal["radio_lotss_vs_first"]["n"] == 2523
    assert cal["radio_lotss_vs_first"]["pearson_r_logL"] > 0.80
    assert cal["xray_erass1_vs_4xmm_soft"]["n"] == 73
    assert cal["xray_erass1_vs_4xmm_soft"]["pearson_r_logLx"] > 0.90

    # 3. Verify Jespersen+25 Optical-IR Positive Control (Level 1 & Level 2)
    pos_l1 = by_key[("Level1_Z1", "OptSpec", "MidIR")]
    pos_l2 = by_key[("Level2_Z2", "OptSpec", "MidIR")]
    opt_p_l2 = by_key[("Level2_Z2", "OptPhot", "MidIR")]
    assert float(pos_l1["r2_resid"]) > 0.75 and float(pos_l1["mi_gauss_bits"]) > 1.0
    assert float(pos_l2["r2_resid"]) > 0.40 and float(pos_l2["ksg_zscore"]) > 15.0
    assert float(pos_l2["mi_gauss_bits"]) > 5.0 * float(opt_p_l2["mi_gauss_bits"])

    # 4. Verify Negative Controls (Stratified ML Permutation Nulls)
    l2_core_nulls = [
        float(r["null_ml_dr2_mean"])
        for r in rows
        if r["regime"] == "Level2_Z2" and int(r["n"]) >= 10000
    ]
    assert len(l2_core_nulls) == 30
    assert max(l2_core_nulls) <= 0.002 and min(l2_core_nulls) >= -0.005

    # 5. Verify Discovery 1: Mid-IR <-> Radio (144 MHz) across Z2, Complete-5, Vol-Lim, Z3, and BPT
    mir_rad_z2 = by_key[("Level2_Z2", "MidIR", "Radio144")]
    rad_mir_z2 = by_key[("Level2_Z2", "Radio144", "MidIR")]
    mir_rad_c5 = by_key[("Sens_Complete5_Z2", "MidIR", "Radio144")]
    mir_rad_vl = by_key[("Sens_VolLim_Z2", "MidIR", "Radio144")]
    assert float(mir_rad_z2["r2_resid"]) > 0.24 and float(mir_rad_z2["mi_ksg_bits"]) > 0.25
    assert float(rad_mir_z2["r2_resid"]) > 0.35 and float(rad_mir_z2["ksg_zscore"]) > 40.0
    assert float(mir_rad_c5["r2_resid"]) > 0.24 and float(mir_rad_vl["r2_resid"]) > 0.24

    l3 = audit["level3_beyond_all_optspec_Z3"]
    assert l3["MidIR->Radio144 | Z3 (All)"]["r2_resid"] > 0.17
    assert l3["MidIR->Radio144 | Z3 (Pure SF)"]["r2_resid"] > 0.27
    bpt_mr = audit["bpt_stratification_Z2"]["MidIR->Radio144"]
    assert bpt_mr["Composite"]["r2_resid"] > 0.43
    assert bpt_mr["Quiescent"]["r2_resid"] < 0.03  # Radio-mode jet decoupling in ellipticals

    # 6. Verify Discovery 2: Mid-IR -> Hard X-ray (2-12 keV) vs Soft (0.2-2 keV) & Blind eRASS1
    xd = audit["xray_hard_vs_soft_dissection_Z2"]
    ser_xmm = by_key[("Sens_4XMM_Serend_Z2", "MidIR", "X_4XMM")]
    r2_hard = xd["4XMM_Hard(2-12keV)_from_MidIR"]["r2_resid"]
    r2_soft = xd["4XMM_Soft(0.2-2keV)_from_MidIR"]["r2_resid"]
    r2_er_pt = xd["eRASS1_PointOnly(EXT=0)_from_MidIR"]["r2_resid"]
    r2_er_all = xd["eRASS1_All(0.2-2.3keV)_from_MidIR"]["r2_resid"]
    assert r2_hard > 2.2 * r2_soft, "Expected Hard X-ray > 2.2x Soft X-ray"
    assert abs(r2_soft - r2_er_pt) < 0.015, "Expected 4XMM Soft and Blind eRASS1 Point-Only to agree"
    assert r2_er_pt > 2.0 * r2_er_all, "Removing extended ICM halos more than doubles eRASS1 coupling"
    assert float(ser_xmm["r2_resid"]) > 0.30
    assert l3["MidIR->X_4XMM_Hard(2-12) | Z3"]["r2_resid"] > 0.16

    # Feature attribution & nonlinearity checks
    fi_xh = audit["feature_attribution_Z2"]["MidIR->X_4XMM_Hard"]["feature_importance_dr2"]
    assert next(iter(fi_xh.keys())) == "col_W1_W2"
    mf_xh = audit["model_family_crosscheck_Z2"]["MidIR->X_4XMM_Hard"]
    assert mf_xh["hgb"]["r2_resid"] > 1.6 * mf_xh["ridge"]["r2_resid"]

    # 7. Verify Radio Spectral Index Predictability & NIR Negative Control
    ar = audit["radio_spectral_index_Z2"]
    assert ar["MidIR"]["ci95"][0] > 0.02
    assert ar["OptSpec"]["ci95"][0] > 0.01
    assert abs(ar["NIR"]["delta_r2"]) < 0.005

    inv = audit["sample_inventory"]
    print("=== VERIFICATION PASSED: six-band-galaxy-residual-information-matrix ===")
    print(f"Samples: {inv['northern_cap_total_galaxies']:,} Northern Cap (13,983 complete 5-band; 28,289 LoTSS 144 MHz)")
    print(f"         {inv['xray_master_total_sdss_galaxies']:,} X-ray galaxies (920 blind eRASS1, 1,228 4XMM-DR14, 514 complete 6-band)")
    print(f"Algebraic checks: 144/144 rows verified (max |dR2_resid|={max_r2res_err:.5f}, max |dMI|={max_mi_err:.5f} bits)")
    print(f"Positive control (OptSpec->MidIR | Z2): R2_resid={pos_l2['r2_resid']}, MI_G={pos_l2['mi_gauss_bits']}b, KSG={pos_l2['mi_ksg_bits']}b (z={pos_l2['ksg_zscore']})")
    print(f"Null controls (30 core Z2 pairs): ML stratified-perm dR2 in [{min(l2_core_nulls):+.4f}, {max(l2_core_nulls):+.4f}]")
    print(f"Discovery 1 (MidIR<->Radio144 | Z2): R2_resid={mir_rad_z2['r2_resid']}/{rad_mir_z2['r2_resid']}, KSG={mir_rad_z2['mi_ksg_bits']}b (z={mir_rad_z2['ksg_zscore']}); SF | Z3: R2_resid={l3['MidIR->Radio144 | Z3 (Pure SF)']['r2_resid']}")
    print(f"Discovery 2 (MidIR->X-ray | Z2): 4XMM Hard={r2_hard:.3f} (Serend={ser_xmm['r2_resid']}, Z3={l3['MidIR->X_4XMM_Hard(2-12) | Z3']['r2_resid']:.3f}) vs 4XMM Soft={r2_soft:.3f} ≈ Blind eRASS1 Pt={r2_er_pt:.3f}")
    print(f"Discovery 3 (alpha_144_1400 | Z2, N=2,520): MidIR dR2={ar['MidIR']['delta_r2']:+.4f}, OptSpec dR2={ar['OptSpec']['delta_r2']:+.4f}, NIR null={ar['NIR']['delta_r2']:+.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
