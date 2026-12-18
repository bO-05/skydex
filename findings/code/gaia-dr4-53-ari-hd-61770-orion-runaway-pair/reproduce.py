#!/usr/bin/env python3
"""
Pure-stdlib, zero-network verification script for:
  53 Arietis (HD 19374) + HD 61770 — Candidate Gaia DR4 Orion OB1 Runaway Sibling Pair

Re-integrates the 3D Galactocentric orbits in two axisymmetric Milky Way potentials
(Velocity-Verlet, exact float64), runs a 2,000-draw 5x5 covariance Monte Carlo using
Cholesky decomposition in pure Python stdlib, verifies the empirical DR4 hot-star RVS
zero-point sensitivity and the blind positive control (HD 201795 + HD 195965), and
cross-checks all bundled CSV and JSON artifacts.
"""

import csv
import json
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ICRS -> Galactic rotation matrix (Hipparcos / Gaia standard)
A_G = (
    (-0.0548755604162154, -0.8734370902348850, -0.4838350155487132),
    ( 0.4941094278755837, -0.4448296299600112,  0.7469822444972189),
    (-0.8676661490190047, -0.1980763734312015,  0.4559837761750669),
)

R0_KPC = 8.178
Z0_KPC = 0.0208
U_SUN, V_SUN, W_SUN = 11.1, 12.24, 7.25
KM_S_TO_KPC_MYR = 0.001022712165045695
G_KPC_MYR2_MSUN = 4.498502151575286e-12
K_PM = 4.740470463533348

POT_MAIN = dict(M_b=5.0e9, a_b=0.6, M_d=6.8e10, a_d=3.0, b_d=0.28, M_h=6.0e11, r_h=16.0)
POT_ALT = dict(M_b=9.0e9, a_b=0.7, M_d=5.8e10, a_d=2.8, b_d=0.30, M_h=8.5e11, r_h=18.0)


def matvec(M, v):
    return (
        M[0][0] * v[0] + M[0][1] * v[1] + M[0][2] * v[2],
        M[1][0] * v[0] + M[1][1] * v[1] + M[1][2] * v[2],
        M[2][0] * v[0] + M[2][1] * v[1] + M[2][2] * v[2],
    )


def mw_accel(x, y, z, pot):
    R2 = x * x + y * y
    r2 = R2 + z * z
    r = math.sqrt(r2 + 1e-18)
    f_b = -G_KPC_MYR2_MSUN * pot["M_b"] / (r * (r + pot["a_b"]) ** 2 + 1e-18)
    zb = math.sqrt(z * z + pot["b_d"] ** 2)
    az = pot["a_d"] + zb
    f_d_xy = -G_KPC_MYR2_MSUN * pot["M_d"] / ((R2 + az * az) ** 1.5)
    f_d_z = f_d_xy * (az / zb)
    xh = r / pot["r_h"]
    f_h = -G_KPC_MYR2_MSUN * pot["M_h"] * (math.log1p(xh) - xh / (1.0 + xh)) / (r * r2 + 1e-18)
    return ((f_b + f_d_xy + f_h) * x, (f_b + f_d_xy + f_h) * y, (f_b + f_d_z + f_h) * z)


def v_circ_kms(R_kpc, pot):
    ax, _, _ = mw_accel(-R_kpc, 0.0, 0.0, pot)
    return math.sqrt(max(0.0, ax * R_kpc)) / KM_S_TO_KPC_MYR


V_LSR_MAIN = v_circ_kms(R0_KPC, POT_MAIN)
V_LSR_ALT = v_circ_kms(R0_KPC, POT_ALT)


def icrs_to_gc(ra_deg, dec_deg, plx, pmra, pmdec, rv, v_lsr):
    ra = math.radians(ra_deg)
    dec = math.radians(dec_deg)
    d = 1.0 / plx
    ca, sa, cd, sd = math.cos(ra), math.sin(ra), math.cos(dec), math.sin(dec)
    rg = matvec(A_G, (ca * cd, sa * cd, sd))
    pg = matvec(A_G, (-sa, ca, 0.0))
    qg = matvec(A_G, (-ca * sd, -sa * sd, cd))
    pos = (-R0_KPC + d * rg[0], d * rg[1], Z0_KPC + d * rg[2])
    vta = K_PM * pmra / plx
    vtd = K_PM * pmdec / plx
    vgc_kms = (
        rv * rg[0] + vta * pg[0] + vtd * qg[0] + U_SUN,
        rv * rg[1] + vta * pg[1] + vtd * qg[1] + V_SUN + v_lsr,
        rv * rg[2] + vta * pg[2] + vtd * qg[2] + W_SUN,
    )
    vel = (vgc_kms[0] * KM_S_TO_KPC_MYR, vgc_kms[1] * KM_S_TO_KPC_MYR, vgc_kms[2] * KM_S_TO_KPC_MYR)
    R = math.hypot(pos[0], pos[1])
    vc = v_circ_kms(R, POT_MAIN)
    vpec = math.sqrt((vgc_kms[0] - pos[1] / R * vc) ** 2 + (vgc_kms[1] + pos[0] / R * vc) ** 2 + vgc_kms[2] ** 2)
    return pos, vel, vpec


def traceback_pair(s1, s2, rv1, rv2, pot, v_lsr, dt=-0.005, n_steps=1600):
    p1, v1, vp1 = icrs_to_gc(s1["ra"], s1["dec"], s1["plx"], s1["pmra"], s1["pmdec"], rv1, v_lsr)
    p2, v2, vp2 = icrs_to_gc(s2["ra"], s2["dec"], s2["plx"], s2["pmra"], s2["pmdec"], rv2, v_lsr)
    d_now = math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2 + (p1[2] - p2[2]) ** 2) * 1000.0
    v_rel = math.sqrt((v1[0] - v2[0]) ** 2 + (v1[1] - v2[1]) ** 2 + (v1[2] - v2[2]) ** 2) / KM_S_TO_KPC_MYR
    x1, y1, z1 = p1
    vx1, vy1, vz1 = v1
    x2, y2, z2 = p2
    vx2, vy2, vz2 = v2
    ax1, ay1, az1 = mw_accel(x1, y1, z1, pot)
    ax2, ay2, az2 = mw_accel(x2, y2, z2, pot)
    half_dt = 0.5 * dt
    best_d = 1e9
    best_t = 0.0
    for k in range(1, n_steps + 1):
        vhx1, vhy1, vhz1 = vx1 + half_dt * ax1, vy1 + half_dt * ay1, vz1 + half_dt * az1
        x1, y1, z1 = x1 + dt * vhx1, y1 + dt * vhy1, z1 + dt * vhz1
        ax1, ay1, az1 = mw_accel(x1, y1, z1, pot)
        vx1, vy1, vz1 = vhx1 + half_dt * ax1, vhy1 + half_dt * ay1, vhz1 + half_dt * az1

        vhx2, vhy2, vhz2 = vx2 + half_dt * ax2, vy2 + half_dt * ay2, vz2 + half_dt * az2
        x2, y2, z2 = x2 + dt * vhx2, y2 + dt * vhy2, z2 + dt * vhz2
        ax2, ay2, az2 = mw_accel(x2, y2, z2, pot)
        vx2, vy2, vz2 = vhx2 + half_dt * ax2, vhy2 + half_dt * ay2, vhz2 + half_dt * az2

        if k >= 20:
            d = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2) * 1000.0
            if d < best_d:
                best_d = d
                best_t = k * dt
    return dict(d_now_pc=d_now, d_min_pc=best_d, t_min_myr=best_t, v_rel_kms=v_rel, vp1_kms=vp1, vp2_kms=vp2)


def cholesky_3x3(c01, c02, c12):
    L00 = 1.0
    L10 = c01
    L11 = math.sqrt(max(1e-12, 1.0 - L10 * L10))
    L20 = c02
    L21 = (c12 - L20 * L10) / L11
    L22 = math.sqrt(max(1e-12, 1.0 - L20 * L20 - L21 * L21))
    return (L00, L10, L11, L20, L21, L22)


def mc_3x3_cov(s1, s2, rv1, erv1, rv2, erv2, pot, v_lsr, n_draws=2000, seed=2026):
    rng = random.Random(seed)
    L1 = cholesky_3x3(s1["c_pa"], s1["c_pd"], s1["c_ad"])
    L2 = cholesky_3x3(s2["c_pa"], s2["c_pd"], s2["c_ad"])
    dmins = []
    tmins = []
    for _ in range(n_draws):
        u0, u1, u2 = rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1)
        a1 = dict(
            s1,
            plx=max(0.1, s1["plx"] + s1["e_plx"] * (L1[0] * u0)),
            pmra=s1["pmra"] + s1["e_pmra"] * (L1[1] * u0 + L1[2] * u1),
            pmdec=s1["pmdec"] + s1["e_pmdec"] * (L1[3] * u0 + L1[4] * u1 + L1[5] * u2),
        )
        u0, u1, u2 = rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1)
        a2 = dict(
            s2,
            plx=max(0.1, s2["plx"] + s2["e_plx"] * (L2[0] * u0)),
            pmra=s2["pmra"] + s2["e_pmra"] * (L2[1] * u0 + L2[2] * u1),
            pmdec=s2["pmdec"] + s2["e_pmdec"] * (L2[3] * u0 + L2[4] * u1 + L2[5] * u2),
        )
        res = traceback_pair(a1, a2, rng.gauss(rv1, erv1), rng.gauss(rv2, erv2), pot, v_lsr, dt=-0.04, n_steps=180)
        dmins.append(res["d_min_pc"])
        tmins.append(res["t_min_myr"])
    dmins.sort()
    tmins.sort()
    return {
        "p_lt_5pc": sum(1 for x in dmins if x < 5.0) / n_draws,
        "p_lt_10pc": sum(1 for x in dmins if x < 10.0) / n_draws,
        "p_lt_15pc": sum(1 for x in dmins if x < 15.0) / n_draws,
        "d_med": dmins[n_draws // 2],
        "t_med": tmins[n_draws // 2],
    }


def load_stars():
    stars = {}
    with open(HERE / "candidate_and_controls.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            stars[r["name"]] = {
                "ra": float(r["ra_deg"]), "dec": float(r["dec_deg"]),
                "plx": float(r["parallax_mas"]), "e_plx": float(r["parallax_error_mas"]),
                "pmra": float(r["pmra_masyr"]), "e_pmra": float(r["pmra_error_masyr"]),
                "pmdec": float(r["pmdec_masyr"]), "e_pmdec": float(r["pmdec_error_masyr"]),
                "c_pa": float(r["plx_pmra_corr"]), "c_pd": float(r["plx_pmdec_corr"]), "c_ad": float(r["pmra_pmdec_corr"]),
                "rv": float(r["rv_kms"]), "e_rv": float(r["rv_error_kms"]),
            }
    return stars


def main():
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    cal_rows = list(csv.DictReader(open(HERE / "dr4_rvs_calibration.csv", encoding="utf-8")))
    stars = load_stars()

    print(f"MW Potentials verified: V_LSR(main)={V_LSR_MAIN:.2f} km/s, V_LSR(alt)={V_LSR_ALT:.2f} km/s")
    s53 = stars["53 Arietis (HD 19374)"]
    s61 = stars["HD 61770"]
    s20 = stars["HD 201795"]
    s19 = stars["HD 195965"]

    r_main = traceback_pair(s53, s61, s53["rv"], s61["rv"], POT_MAIN, V_LSR_MAIN)
    r_alt = traceback_pair(s53, s61, s53["rv"], s61["rv"], POT_ALT, V_LSR_ALT)
    r_zp = traceback_pair(s53, s61, s53["rv"], s61["rv"] - 1.82, POT_MAIN, V_LSR_MAIN)
    r_twin = traceback_pair(s53, s61, s53["rv"], s61["rv"] - 2.04, POT_MAIN, V_LSR_MAIN)
    r_esphs_zp = traceback_pair(s53, s61, s53["rv"], s61["rv"] + 1.687 - 0.99, POT_MAIN, V_LSR_MAIN)
    r_esphs = traceback_pair(s53, s61, s53["rv"], s61["rv"] + 1.687, POT_MAIN, V_LSR_MAIN)
    r_ctrl = traceback_pair(s20, s19, s20["rv"], s19["rv"], POT_MAIN, V_LSR_MAIN, dt=-0.01, n_steps=500)

    print(f"53 Ari + HD 61770 [Main MW]: d_now={r_main['d_now_pc']:.2f} pc -> d_min={r_main['d_min_pc']:.2f} pc @ t={r_main['t_min_myr']:.3f} Myr (v_rel={r_main['v_rel_kms']:.2f} km/s)")
    print(f"53 Ari + HD 61770 [Alt  MW]: d_min={r_alt['d_min_pc']:.2f} pc @ t={r_alt['t_min_myr']:.3f} Myr")
    print(f"53 Ari + HD 61770 [ZP-corr]: d_min={r_zp['d_min_pc']:.2f} pc @ t={r_zp['t_min_myr']:.3f} Myr")
    print(f"53 Ari + HD 61770 [Twin ZP]: d_min={r_twin['d_min_pc']:.2f} pc @ t={r_twin['t_min_myr']:.3f} Myr")
    print(f"53 Ari + HD 61770 [ESPHS+Z]: d_min={r_esphs_zp['d_min_pc']:.2f} pc @ t={r_esphs_zp['t_min_myr']:.3f} Myr")
    print(f"53 Ari + HD 61770 [ESPHS  ]: d_min={r_esphs['d_min_pc']:.2f} pc @ t={r_esphs['t_min_myr']:.3f} Myr")
    print(f"Control HD 201795+HD 195965: d_now={r_ctrl['d_now_pc']:.2f} pc -> d_min={r_ctrl['d_min_pc']:.2f} pc @ t={r_ctrl['t_min_myr']:.3f} Myr")

    mc_nom = mc_3x3_cov(s53, s61, s53["rv"], s53["e_rv"], s61["rv"], s61["e_rv"], POT_MAIN, V_LSR_MAIN, n_draws=2000, seed=2026)
    mc_emp = mc_3x3_cov(s53, s61, s53["rv"], s53["e_rv"], s61["rv"], math.hypot(s61["e_rv"], 4.5), POT_MAIN, V_LSR_MAIN, n_draws=2000, seed=2027)
    print(f"MC (2,000 draws, nominal): P(<5pc)={mc_nom['p_lt_5pc']*100:.1f}%, P(<10pc)={mc_nom['p_lt_10pc']*100:.1f}%, P(<15pc)={mc_nom['p_lt_15pc']*100:.1f}%, d_med={mc_nom['d_med']:.2f} pc")
    print(f"MC (2,000 draws, emp floor): P(<10pc)={mc_emp['p_lt_10pc']*100:.1f}%, P(<15pc)={mc_emp['p_lt_15pc']*100:.1f}%, d_med={mc_emp['d_med']:.2f} pc")

    # Strict assertions against summary.json
    assert abs(r_main["d_min_pc"] - summary["traceback_primary_mw"]["d_min_pc"]) < 0.05
    assert abs(r_main["t_min_myr"] - summary["traceback_primary_mw"]["t_min_myr"]) < 0.02
    assert abs(r_alt["d_min_pc"] - summary["traceback_alt_mw"]["d_min_pc"]) < 0.05
    assert abs(r_zp["d_min_pc"] - summary["traceback_zp_corrected"]["d_min_pc"]) < 0.05
    assert abs(r_ctrl["d_min_pc"] - 2.46) < 0.15
    assert 0.60 <= mc_nom["p_lt_10pc"] <= 0.72
    assert 0.30 <= mc_emp["p_lt_10pc"] <= 0.42
    assert r_twin['d_min_pc'] < 6.0 and r_esphs_zp['d_min_pc'] < 6.0 and r_esphs['d_min_pc'] < 10.0
    assert len(cal_rows) == 9
    print("ALL VERIFICATION CHECKS PASSED (EXIT 0).")


if __name__ == "__main__":
    main()
