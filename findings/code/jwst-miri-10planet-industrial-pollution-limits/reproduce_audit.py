import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    prim = pd.read_csv(os.path.join(HERE, "jwst_miri10_primary_limits.csv"))
    ctrl = pd.read_csv(os.path.join(HERE, "positive_controls_so2.csv"))
    h2h  = pd.read_csv(os.path.join(HERE, "k218b_ltt3780c_head_to_head.csv"))
    inj  = pd.read_csv(os.path.join(HERE, "injection_recovery_cfc12.csv"))

    # 1. Positive controls: SO2 recovery on WASP-107 b (4 pipelines) & WASP-39 b (3 pipelines)
    w107 = ctrl[ctrl["planet"] == "WASP-107 b"]
    w39  = ctrl[ctrl["planet"] == "WASP-39 b"]
    assert len(w107) == 4 and w107["so2_sigma"].min() > 14.0
    assert len(w39) == 3 and w39["so2_sigma"].min() > 4.3

    # 2. 10 planets x 5 industrial gases primary matrix
    assert prim["planet"].nunique() == 10 and len(prim) == 50
    # Verify K2-18 b & LTT 3780 c CFC-12 = 0.00 sigma across all pipelines
    k2_cfc12 = h2h[(h2h["planet"] == "K2-18 b") & (h2h["gas"] == "CFC-12")]
    ltt_cfc12 = h2h[(h2h["planet"] == "LTT 3780 c") & (h2h["gas"] == "CFC-12")]
    k2_dms = h2h[(h2h["planet"] == "K2-18 b") & (h2h["gas"] == "DMS")]
    assert len(k2_cfc12) == 3 and k2_cfc12["sigma"].max() == 0.0
    assert len(ltt_cfc12) == 2 and ltt_cfc12["sigma"].max() == 0.0

    # 3. Injection-recovery calibration check
    gj_3ppb = inj[(inj["planet"] == "GJ 1214 b") & (inj["vmr_ppb"] > 3.0) & (inj["vmr_ppb"] < 4.0)].iloc[0]
    assert gj_3ppb["rec_5sig"] == 1.0

    print("Verified 10-planet JWST MIRI LRS industrial technosignature survey:")
    print(f"  Positive controls (SO2): WASP-107 b = {w107['so2_sigma'].min():.2f}-{w107['so2_sigma'].max():.2f} sigma (4/4); WASP-39 b = {w39['so2_sigma'].min():.2f}-{w39['so2_sigma'].max():.2f} sigma (3/3)")
    print(f"  K2-18 b (3 pipelines): CFC-12 max sigma = {k2_cfc12['sigma'].max():.2f}, 95% UL = {k2_cfc12['ul95_ppb'].min():.1f}-{k2_cfc12['ul95_ppb'].max():.1f} ppb; DMS = {k2_dms['sigma'].min():.2f}-{k2_dms['sigma'].max():.2f} sigma")
    print(f"  LTT 3780 c (2 pipelines): CFC-12 max sigma = {ltt_cfc12['sigma'].max():.2f}, 95% UL = {ltt_cfc12['ul95_ppb'].min():.1f}-{ltt_cfc12['ul95_ppb'].max():.1f} ppb")
    print(f"  GJ 1214 b MC recovery at 3.16 ppb CFC-12: med_sig = {gj_3ppb['med_sigma']:.2f} sigma, 5-sigma completeness = {gj_3ppb['rec_5sig']*100:.0f}%")
    print("ALL JWST INDUSTRIAL TECHNOSIGNATURE CHECKS PASSED.")

if __name__ == "__main__":
    main()
