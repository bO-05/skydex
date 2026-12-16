import json, os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PC_TO_M = 3.08567758e16
D_TX_M = 10.0
BEAM_OMEGA_5500 = np.pi * (0.61 * 5500e-10 / D_TX_M) ** 2  # 3.5324e-15 sr

def laser_power_watts(amp_norm, R_inst, V_mag, dist_pc, lam_ref=5500.0):
    f_lam_star = 3.631e-11 * (10.0 ** (-0.4 * V_mag))
    ew_A = 1.064467 * (lam_ref / R_inst) * amp_norm
    return float(f_lam_star * ew_A * BEAM_OMEGA_5500 * ((dist_pc * PC_TO_M) ** 2))

def main():
    ps = pd.read_csv(os.path.join(HERE, "catalog_12star_pulsed_duty_cycle.csv"))
    kr = pd.read_csv(os.path.join(HERE, "catalog_25planet_keplerian_limits.csv"))
    dp = pd.read_csv(os.path.join(HERE, "eso_1001_dp_ids.csv"))
    with open(os.path.join(HERE, "survey_and_airglow_summary.json")) as f:
        meta = json.load(f)

    assert len(dp) == 1001, f"Expected 1001 ESO dp_ids, got {len(dp)}"
    assert len(ps) == 12, f"Expected 12 systems, got {len(ps)}"
    assert len(kr) == 25, f"Expected 25 planets, got {len(kr)}"

    # Verify Tellis-Marcy 10 m laser power calculations for all 25 planets and 12 stars
    max_rel_orb = 0.0
    for _, r in kr.iterrows():
        R = 140000.0 if r["instrument"] == "ESPRESSO" else 115000.0
        p_calc = laser_power_watts(r["amp_orb_90"], R, r["V_mag"], r["dist_pc"])
        rel = abs(p_calc - r["P_orb_90_W"]) / max(r["P_orb_90_W"], 1.0)
        max_rel_orb = max(max_rel_orb, rel)

    max_rel_d95 = 0.0
    for _, r in ps.iterrows():
        d95 = (1.0 - (0.05 ** (1.0 / r["n_clean"]))) * 100.0
        max_rel_d95 = max(max_rel_d95, abs(d95 - r["D95_duty_cycle_pct"]) / r["D95_duty_cycle_pct"])

    tot_clean = int(ps["n_clean"].sum())
    ens_d95 = (1.0 - (0.05 ** (1.0 / tot_clean))) * 100.0
    print(f"Verified 1,001 ESO dp_ids ({tot_clean} clean spectra, {ps['total_hours'].sum():.2f} h)")
    print(f"Verified 25 planets: min P_orb90 = {kr['P_orb_90_W'].min():.1f} W ({kr.loc[kr['P_orb_90_W'].idxmin(),'planet']}), "
          f"median gain vs single-epoch = {kr['gain_vs_single_ep'].median():.2f}x")
    print(f"Verified min injection recovery: stars={ps['rec_max_pct'].min():.1f}%, planets={kr['rec_max_pct'].min():.1f}%")
    print(f"Verified ensemble pulsed duty-cycle D95 < {ens_d95:.3f}% (max_rel_d95={max_rel_d95:.2e}, max_rel_orb={max_rel_orb:.2e})")
    assert max_rel_orb < 5e-3, f"Orbital power mismatch {max_rel_orb}"
    assert max_rel_d95 < 1e-3, f"D95 mismatch {max_rel_d95}"
    assert ps["rec_max_pct"].min() >= 87.0, "Star injection recovery below 87%"
    assert kr["rec_max_pct"].min() >= 87.0, "Planet injection recovery below 87%"
    print("ALL VERIFICATION CHECKS PASSED.")

if __name__ == "__main__":
    main()
