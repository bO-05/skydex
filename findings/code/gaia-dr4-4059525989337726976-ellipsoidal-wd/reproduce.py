#!/usr/bin/env python3
"""Offline verification of Gaia DR4 4059525989337726976 mass function, Roche filling, and 3-instrument phase lock."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
G_SI = 6.67430e-11
M_SUN = 1.98847e30
R_SUN = 6.957e8
DAY_S = 86400.0

def solve_m2(m1: float, fm: float, inc_deg: float) -> float:
    s3 = math.sin(math.radians(inc_deg)) ** 3
    lo, hi = 0.01, 20.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if (mid ** 3) * s3 / ((m1 + mid) ** 2) < fm:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

def eggleton_rl1_over_a(q_inv: float) -> float:
    # q_inv = M1 / M2
    x = q_inv ** (1.0 / 3.0)
    return 0.49 * x * x / (0.6 * x * x + math.log(1.0 + x))

def main() -> None:
    d = json.loads((HERE / "target_and_controls.json").read_text(encoding="utf-8"))
    t = d["target"]

    # 1. Exact circular spectroscopic mass function f(M) = P * K1^3 / (2 pi G)
    fm_calc = (t["period_d"] * DAY_S) * ((t["k1_kms"] * 1000.0) ** 3) / (2.0 * math.pi * G_SI * M_SUN)
    assert abs(fm_calc - t["f_m_msun"]) < 0.002, f"f(M) mismatch: {fm_calc:.4f} vs {t['f_m_msun']}"

    # 2. Companion mass M2 and Roche-lobe filling f_RL for M1 = 0.97..1.24 M_sun at i = 60..80 deg
    m2_i80 = solve_m2(0.971, fm_calc, 80.0)
    m2_i60 = solve_m2(0.874, fm_calc, 60.0)
    m2_flame_90 = solve_m2(t["m1_flame_msun"], fm_calc, 90.0)
    a_i80_rsun = ((G_SI * (0.971 + m2_i80) * M_SUN * ((t["period_d"] * DAY_S) / (2.0 * math.pi)) ** 2) ** (1.0 / 3.0)) / R_SUN
    rl1_i80 = a_i80_rsun * eggleton_rl1_over_a(0.971 / m2_i80)
    f_rl_i80 = t["r1_flame_rsun"] / rl1_i80

    assert 0.95 <= m2_i80 <= 1.05, f"Unexpected M2(i=80): {m2_i80}"
    assert 1.10 <= m2_i60 <= 1.25, f"Unexpected M2(i=60): {m2_i60}"
    assert 0.85 <= f_rl_i80 <= 1.05, f"Unexpected f_RL(i=80): {f_rl_i80}"
    assert abs(t["teff_xp_k"] - t["teff_rvs_k"]) < 20.0, "XP vs RVS Teff mismatch"
    assert t["gaia_bp_over_rp_a2_ratio"] > 1.20, "Expected blue-enhanced ellipsoidal chromaticity"
    assert abs(t["gaia_g_dphi_cyc"]) <= 0.05 and abs(t["ztf_zr_dphi_cyc"]) <= 0.05
    assert t["gaia_g_a4_over_a2"] <= 0.15 and t["ztf_zr_a4_over_a2"] <= 0.15
    assert t["tesscut_s12_offset_px"] <= 1.0
    assert d["search_and_bounded_null"]["positive_controls_recovered"] == 3

    print(f"OK  f(M) = {fm_calc:.4f} M_sun (exact)")
    print(f"OK  M2(i=80 deg, M1=0.97) = {m2_i80:.3f} M_sun (f_RL = {f_rl_i80:.3f}); M2(i=60 deg, M1=0.87) = {m2_i60:.3f} M_sun; M2_min(M1=1.24) = {m2_flame_90:.3f} M_sun")
    print(f"OK  3-instrument lock: Gaia G dphi={t['gaia_g_dphi_cyc']:+.4f}, ZTF zr dphi={t['ztf_zr_dphi_cyc']:+.4f}, TESSCut S12 offset={t['tesscut_s12_offset_px']:.2f} px")
    print("ALL CHECKS PASSED.")

if __name__ == "__main__":
    main()
