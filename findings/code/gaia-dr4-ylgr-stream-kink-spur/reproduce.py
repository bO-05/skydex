#!/usr/bin/env python3
"""Offline verification of Ylgr-Kink-Spur-0 step-kink significance, DR4 RVS giants, and flat controls."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main() -> None:
    d = json.loads((HERE / "ylgr_kink_spur_summary.json").read_text(encoding="utf-8"))
    ks = d["kink_and_spur_statistics"]
    rv = d["rvs_and_metallicity"]
    ctrl = d["anti_artifact_controls"]

    z_kink = math.sqrt(ks["delta_chi2_step_kink"])
    assert abs(z_kink - ks["z_kink_equiv"]) < 0.05
    assert len(ks["frames_verified"]) == 2
    assert rv["n_dr4_rvs_giants"] == 16
    assert rv["n_ap_rvs_metal_poor"] == rv["n_ap_rvs_with_mh"] == 6
    assert rv["ap_rvs_mh_range"][1] < -1.0

    # Check spur vs mirror completeness & scan-law balance
    n_ratio = ctrl["spur_n_all_r0p8"] / ctrl["mirror_n_all_r0p8"]
    mt_ratio = ctrl["spur_mean_mt"] / ctrl["mirror_mean_mt"]
    assert 0.90 <= n_ratio <= 1.10, f"Unexpected spur/mirror N ratio: {n_ratio}"
    assert 0.95 <= mt_ratio <= 1.06, f"Unexpected spur/mirror mt ratio: {mt_ratio}"
    assert abs(ctrl["spur_ebv"] - ctrl["mirror_ebv"]) < 0.01

    print(f"OK  Ylgr-Kink-Spur-0: dchi2={ks['delta_chi2_step_kink']:.1f} (Z={z_kink:.2f}), verified in {', '.join(ks['frames_verified'])}")
    print(f"OK  7D DR4 RVS giants: {rv['n_dr4_rvs_giants']} members (RV={rv['rv_range_kms'][0]}..{rv['rv_range_kms'][1]} km/s), {rv['n_ap_rvs_metal_poor']}/{rv['n_ap_rvs_with_mh']} metal-poor ([M/H]={rv['ap_rvs_mh_range'][0]}..{rv['ap_rvs_mh_range'][1]})")
    print(f"OK  Spur/mirror controls: N_ratio={n_ratio:.3f}, mt_ratio={mt_ratio:.3f}, dE(B-V)={abs(ctrl['spur_ebv']-ctrl['mirror_ebv']):.4f}")
    print("ALL CHECKS PASSED.")

if __name__ == "__main__":
    main()
