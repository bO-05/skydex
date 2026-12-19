#!/usr/bin/env python3
"""Zero-network pure-stdlib verification script for hi-uv-extended-disk-multiwavelength-couplings.
Checks all headline conditioning-ladder metrics, forward-simulated selection/PSF/EIV impostor nulls,
full-footprint censoring gains, Spring->Fall generalization, inclination/BPT stratification, and shifted-sky FMRs."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main() -> None:
    res = json.loads((HERE / "audited_results.json").read_text(encoding="utf-8"))
    with (HERE / "audit_summary.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    assert len(rows) == 24, f"Expected 24 summary rows, got {len(rows)}"

    sc = res["sample_counts"]
    assert sc["sdss_alfalfa_footprint_total"] == 95868
    assert sc["alfalfa_velocity_confirmed_hi"] == 17810
    assert sc["hi_code1_with_galex_fuv_nuv_snr3"] == 8147
    assert sc["footprint_galex_censoring_frame"] == 38001

    # 1. Verify Z2 -> Z4 -> Z5 conditioning ladder & UV-phot collapse vs UV-extent survival
    lad = res["conditioning_ladder_uv_to_hi"]
    assert lad["Z2_uv_all"]["R2_resid_HGB"] > 0.17
    assert lad["Z3_env_uv_all"]["R2_resid_HGB"] > 0.15
    assert lad["Z4_global_uv_phot"]["R2_resid_HGB"] < 0.020, "Integrated UV phot should collapse under Z4_global"
    assert lad["Z4_global_uv_str"]["R2_resid_HGB"] > 0.060, "Spatial UV extent must dominate under Z4_global"
    assert lad["Z4_mir_uv_all"]["z_ML"] >= 18.0
    assert lad["Z5_optgrad_uv_all"]["R2_HGB"] > 0.030 and lad["Z5_optgrad_uv_all"]["z_ML"] >= 10.0
    assert lad["Z5_optgrad_mir_uv_all"]["R2_HGB"] > 0.030 and lad["Z5_optgrad_mir_uv_all"]["z_ML"] >= 11.0
    assert lad["Z5_resolved_10as_uv_all"]["R2_HGB"] > 0.045, "Resolved th50_r>=10\" disks must strengthen post-Z5"
    assert lad["Z5_resolved_12as_uv_all"]["R2_HGB"] > 0.045, "Resolved th50_r>=12\" disks must hold post-Z5"

    # 2. Verify full-footprint censoring (N=38,001) & Mid-IR orthogonality
    cens = res["full_footprint_censoring"]
    assert cens["Z4_uv_all"]["dLL_HGB_bits"] > 0.020
    assert cens["Z5_uv_all"]["dLL_bits"] > 0.012
    assert abs(cens["Z4_uv_mir_NULL"]["dLL_HGB_bits"]) < 0.002

    # 3. Verify all 3 forward-simulated zero-coupling impostor benchmarks yield <= 0 false positives!
    imp = res["forward_simulated_impostor_benchmark"]
    assert imp["MockA_ALFALFA_GALEX_flux_selection"]["UV_to_HI"]["R2_resid_HGB"] < 0.0
    assert imp["MockA_ALFALFA_GALEX_flux_selection"]["UV_to_HIdet"]["dLL_HGB_bits"] < 0.0
    assert imp["MockB_GALEX_PSF_only"]["R50_psf_to_HI"]["R2_resid_HGB"] < 0.0
    assert imp["MockC_ErrorsInVariables_plus_FluxSelection"]["UV_to_HI"]["R2_resid_HGB"] < 0.0
    assert imp["MockC_ErrorsInVariables_plus_FluxSelection"]["UV_to_HIdet"]["dLL_HGB_bits"] <= 0.0

    # 4. Verify Two-Regime orthogonality & positive controls
    rev = res["reverse_and_orthogonal_channels"]
    assert rev["HI_to_R50FUV_Z4"]["z_ML"] >= 15.0
    assert rev["HI_to_R50FUV_Z5"]["z_ML"] >= 8.0
    assert rev["MIR_to_HI_Z4_NULL"]["R2_resid_HGB"] < 0.0
    assert rev["HI_to_1p4GHz_Z4_NULL"]["R2_resid_HGB"] < 0.005
    assert rev["MIR_to_1p4GHz_Z4_POS"]["R2_resid_HGB"] > 0.050 and rev["MIR_to_1p4GHz_Z4_POS"]["z_ML"] >= 10.0
    assert rev["MIR_to_4XMM_Lx_Z4"]["z_ML"] >= 6.0
    assert rev["MIR_to_CSC21_Lx_Z4"]["z_ML"] >= 4.0
    assert rev["UV_to_CSC21_Lx_Z4_NULL"]["R2_resid_HGB"] < 0.0

    # 5. Verify disjoint Spring->Fall hemisphere generalization & post-Z5 partial correlation
    ch = res["cross_hemisphere_generalization"]
    assert ch["Z4"]["UV_ALL_DEC -> log_MHI | Z4+MIR"]["Spring_to_Fall"]["R2_resid_HGB"] > 0.040
    assert ch["Z4"]["MIR -> log_MHI | Z4_global (NULL)"]["Spring_to_Fall"]["R2_resid_HGB"] < 0.0
    assert ch["Z5"]["UV_to_HI_Z5"]["p"] < 1e-4
    assert ch["Z5"]["HI_to_R50FUV_Z5"]["p"] < 2e-3
    pc5 = res["partial_residual_correlations"]["Z5_mhi_vs_r50fuv"]
    assert pc5["pearson_r"] > 0.15 and pc5["p_spearman"] < 1e-40

    # 6. Verify inclination invariance & SF-vs-AGN split
    st = res["physical_stratification_Z4"]
    for k in ["Inclination: Face-on (b/a >= 0.70)", "Inclination: Intermediate (0.45 <= b/a < 0.70)", "Inclination: Edge-on (b/a < 0.45)"]:
        assert st[k]["R2_resid_HGB"] > 0.040, f"{k} failed inclination invariance"
    assert st["BPT: Pure Star-Forming (bptclass==1)"]["R2_resid_HGB"] > 3.5 * st["BPT: AGN/LINER (bptclass in 4,5)"]["R2_resid_HGB"]

    # 7. Verify CSV <-> JSON exact agreement on key metrics
    csv_map = {(r["category"], r["channel"]): float(r["R2_resid_HGB"]) for r in rows}
    assert math.isclose(csv_map[("Ladder-Z4+MIR", "UV_ALL_DEC -> log M_HI")], lad["Z4_mir_uv_all"]["R2_resid_HGB"], abs_tol=1e-4)
    assert math.isclose(csv_map[("Ladder-Z5+MIR", "UV_ALL_DEC -> log M_HI")], lad["Z5_optgrad_mir_uv_all"]["R2_HGB"], abs_tol=1e-4)
    assert math.isclose(csv_map[("Impostor-A", "Mock A: ALFALFA+GALEX Flux")], imp["MockA_ALFALFA_GALEX_flux_selection"]["UV_to_HI"]["R2_resid_HGB"], abs_tol=1e-4)

    print("ALL CHECKS PASSED: 24 summary rows, Z2->Z5 ladder, 3/3 zero-coupling impostors, censoring (N=38,001), Spring->Fall generalization, and two-regime orthogonality verified.")

if __name__ == "__main__":
    main()
