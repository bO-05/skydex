import os
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    aud = pd.read_csv(os.path.join(HERE, "desi_81_forensic_audit_catalog.csv"))
    b_exp = pd.read_csv(os.path.join(HERE, "backup_26_exposures_telemetry.csv"))
    assert len(aud) == 81 and aud["TARGETID"].nunique() == 80

    # 1. Bright G<15 LBNL r/z camera asymmetry
    br = aud[(aud["GAIA_G"] > 0) & (aud["GAIA_G"] < 15.0)]
    n_b, n_r, n_z = int((br["CAM"] == "b").sum()), int((br["CAM"] == "r").sum()), int((br["CAM"] == "z").sum())
    p_b_exp = (2751 * 0.96) / (2751 * 0.96 + 2326 * 0.64 + 2881 * 0.50)
    p_cam = stats.binomtest(n_b, n_b + n_r + n_z, p_b_exp, alternative="less").pvalue

    # 2. Sub-LSF width ratio vs faint/galaxy lines
    faint = aud[(aud["GAIA_G"] == 0) | (aud["GAIA_G"] >= 19.5)]
    _, p_mw = stats.mannwhitneyu(br["WIDTH_RATIO"], faint["WIDTH_RATIO"], alternative="less")

    # 3. Sharp EFFTIME_SPEC > 60 s cliff across all 26 sampled backup exposures
    hi = b_exp[b_exp["EFFTIME_SPEC"] > 60.0]
    lo = b_exp[b_exp["EFFTIME_SPEC"] <= 60.0]
    _, p_fisher = stats.fisher_exact([
        [int((hi["n_bright_cands"] > 0).sum()), int((hi["n_bright_cands"] == 0).sum())],
        [int((lo["n_bright_cands"] > 0).sum()), int((lo["n_bright_cands"] == 0).sum())],
    ])

    # 4. Doublet redshift check on 39627832204204173 ([O II] 3727.09 / 3729.88)
    z1 = 8124.8 / 3727.09 - 1.0
    z2 = 8130.4 / 3729.88 - 1.0
    # H-alpha + [N II] check on 39633411261859323
    z_ha = 7786.4 / 6564.61 - 1.0
    lam_nii = 6585.27 * (1.0 + z_ha)

    print(f"Verified 81 lines / 80 hosts:")
    print(f"  Camera split (G<15): b={n_b}, r={n_r}, z={n_z} -> binomial p={p_cam:.2e}")
    print(f"  Width ratio: bright med={br['WIDTH_RATIO'].median():.3f} vs faint med={faint['WIDTH_RATIO'].median():.3f} -> MW p={p_mw:.2e}")
    print(f"  Backup EFFTIME>60s cliff: {int((hi['n_bright_cands']>0).sum())}/{len(hi)} vs {int((lo['n_bright_cands']>0).sum())}/{len(lo)} -> Fisher p={p_fisher:.2e}")
    print(f"  39627832204204173 [O II] doublet: z1={z1:.5f}, z2={z2:.5f} (dz={abs(z1-z2):.5f})")
    print(f"  39633411261859323 Ha+[N II] spiral: z={z_ha:.5f}, predicted [N II] 6585 = {lam_nii:.1f} A")
    print("  Verdict tally:", dict(aud["FORENSIC_VERDICT"].value_counts()))
    assert n_b == 0 and n_r + n_z == 49
    assert p_cam < 1e-13 and p_mw < 1e-4 and p_fisher < 2e-5
    print("ALL FORENSIC AUDIT CHECKS PASSED.")

if __name__ == "__main__":
    main()
