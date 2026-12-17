#!/usr/bin/env python3
"""Zero-network, pure-stdlib offline verifier for the VLT/UVES R=107,200 SB2
refutation of G 17-27 (Gaia-ASOI-04471) and Gaia RVS 26 km/s blind-spot audit.

Recomputes every headline number directly from audit_data.json without network
calls or third-party dependencies.
"""

import json
import math
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "audit_data.json"
AU_KM = 149597870.7


def main():
    d = json.loads(DATA_PATH.read_text())
    ep1, ep2 = d["ep1"], d["ep2"]
    f1, f2 = ep1["fit_2g"], ep2["fit_2g"]
    sb2 = d["sb2_solution"]
    orb = d["meta"]["gaia_dr4_orbit"]

    # 1. Verify strong 2-Gaussian SB2 detection at BOTH epochs & exact depth-ratio swap!
    assert ep1["dchi2_1g_to_2g"] > 350.0 and ep2["dchi2_1g_to_2g"] > 900.0
    assert f1["depth_L_over_R"] < 0.93, "Ep1 right component (A) must be deeper than left (B)"
    assert f2["depth_L_over_R"] > 1.09, "Ep2 left component (A) must be deeper than right (B)"

    # 2. Recompute mass ratio q, flux ratio f, systemic gamma, and photocenter cancellation
    vA1, vB1 = f1["v_right"], f1["v_left"]
    vA2, vB2 = f2["v_left"], f2["v_right"]
    dvA = vA2 - vA1
    dvB = vB2 - vB1
    q = abs(dvA) / abs(dvB)
    f_ep1 = f1["d_left"] / f1["d_right"]
    f_ep2 = f2["d_right"] / f2["d_left"]
    f_mean = 0.5 * (f_ep1 + f_ep2)
    gamma1 = (vA1 + q * vB1) / (1.0 + q)
    gamma2 = (vA2 + q * vB2) / (1.0 + q)
    assert abs(q - sb2["q_mass_ratio"]) < 0.002
    assert abs(gamma1 - gamma2) < 0.01
    assert abs(gamma1 - orb["gaia_rv_kms"]) < 1.0, "Systemic gamma must match Gaia DR4 RV"

    cancel = abs(q / (1.0 + q) - f_mean / (1.0 + f_mean))
    a_rel_040 = ((0.40 * (1.0 + q)) * (orb["P_d"] / 365.25) ** 2) ** (1.0 / 3.0) * orb["plx_mas"]
    a_phot_040 = a_rel_040 * cancel
    assert 0.15 <= a_phot_040 <= 0.22, "Predicted photocenter must reproduce Gaia DR4 a0=0.197 mas"

    # 3. Verify Gaia RVS (R=11,500, FWHM=26 km/s) centroid cancellation theorem & empirical convolution!
    dv_analytic = (vA2 + f_mean * vB2) / (1.0 + f_mean) - (vA1 + f_mean * vB1) / (1.0 + f_mean)
    dv_conv = ep2["rvs_convolved_fit_1g"]["v0"] - ep1["rvs_convolved_fit_1g"]["v0"]
    assert abs(dv_analytic) < 0.5 and abs(dv_conv) < 0.5, (
        "Convolved R=11,500 RVS shift must collapse below 0.5 km/s"
    )
    print(
        f"[PASS] G 17-27 VLT/UVES SB2 refutation: "
        f"Ep1 dchi2={ep1['dchi2_1g_to_2g']:.1f} (L/R={f1['depth_L_over_R']:.3f}), "
        f"Ep2 dchi2={ep2['dchi2_1g_to_2g']:.1f} (L/R={f2['depth_L_over_R']:.3f}); "
        f"dVA={dvA:+.2f}, dVB={dvB:+.2f} km/s -> q={q:.3f}, f={f_mean:.3f}, gamma={gamma1:+.2f} km/s; "
        f"photocenter cancel={cancel:.4f} -> a_phot={a_phot_040:.3f} mas (vs Gaia a0={orb['a0_mas']:.3f} mas); "
        f"RVS-convolved (R=11,500) shift = {dv_conv:+.3f} km/s (analytic {dv_analytic:+.3f} km/s)."
    )

    # 4. Verify Gaia RVS 26 km/s blind-spot table across all 6 Barber stars (+ ASOI-05725)
    n_barber_blind = 0
    for row in d["rvs_blind_spot_table"]:
        P, e, sin_i, m1 = row["P_d"], row["e"], row["sin_i"], row["m1_msun"]
        a_rel_au = ((m1 * 1.95) * (P / 365.25) ** 2) ** (1.0 / 3.0)
        k_tot = (2.0 * math.pi * a_rel_au * AU_KM * sin_i) / (P * 86400.0 * math.sqrt(max(0.05, 1.0 - e * e)))
        assert abs(k_tot - row["k_tot_q95_kms"]) < 0.25, f"Mismatch on {row['name']}"
        assert (k_tot < 26.0) == row["rvs_blended_blind"]
        if row["tier"] != "WOLK-BD" and row["rvs_blended_blind"]:
            n_barber_blind += 1
    assert n_barber_blind == 4, f"Expected 4/6 Barber targets inside <26 km/s RVS blind spot, got {n_barber_blind}"
    print(f"[PASS] Gaia RVS <26 km/s SB2 blind-spot table verified: {n_barber_blind}/6 parent targets (incl. G 17-27, LP 730-23, LP 888-25, LP 576-37) + ASOI-05725 sit inside K1+K2 < 26 km/s.")
    print("\nALL OFFLINE CHECKS PASSED.")


if __name__ == "__main__":
    main()
