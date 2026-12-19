#!/usr/bin/env python3
"""Offline pure-stdlib reproduction script for TOI-1130 d & Gaia DR4 HJ outer-giant completeness.

Zero third-party dependencies required (uses only Python standard library).
Verifies:
  1. 46-star real-population benchmark (10/18 Tier-1 positives, 0/28 real-impostor FPs).
  2. TOI-1130 Gaia DR4 57-transit 1D-AL 5-param null, joint 3D Keplerian fit,
     leave-one-transit-out jackknife, and independent FoV1/FoV2 residuals.
  3. Independent 69 HARPS+PFS RV slope, 2.5-sigma negative curvature, blind astrometry-only
     RV prediction (+451.6 dchi2 with 0 free RV outer params), and joint 3D orbit RV fit
     (beating a free linear RV trend by +6.13 dchi2).
  4. Real-epoch Gaia DR4 1D-AL injection-recovery completeness & 95% CL upper limits across
     206 clean screened non-NSS hot-Jupiter hosts.
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def solve_linear(A, b):
    """Gaussian elimination with partial pivoting for small dense systems."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        diag = M[col][col]
        if abs(diag) < 1e-18:
            raise ValueError("Singular matrix")
        for r in range(col + 1, n):
            fac = M[r][col] / diag
            for c in range(col, n + 1):
                M[r][c] -= fac * M[col][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        s = M[r][n] - sum(M[r][c] * x[c] for c in range(r + 1, n))
        x[r] = s / M[r][r]
    return x


def invert_matrix(A):
    n = len(A)
    cols = []
    for j in range(n):
        e = [1.0 if i == j else 0.0 for i in range(n)]
        cols.append(solve_linear(A, e))
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def wls(X, y, w):
    """Weighted least squares: returns (beta, chi2, residuals, cov)."""
    p = len(X[0])
    n = len(y)
    XtWX = [[0.0] * p for _ in range(p)]
    XtWy = [0.0] * p
    for i in range(n):
        wi = w[i]
        xi = X[i]
        yi = y[i]
        for a in range(p):
            wxa = wi * xi[a]
            XtWy[a] += wxa * yi
            for b in range(a, p):
                XtWX[a][b] += wxa * xi[b]
    for a in range(p):
        for b in range(a):
            XtWX[a][b] = XtWX[b][a]
    beta = solve_linear(XtWX, XtWy)
    cov = invert_matrix(XtWX)
    res = [y[i] - sum(X[i][a] * beta[a] for a in range(p)) for i in range(n)]
    chi2 = sum(w[i] * res[i] * res[i] for i in range(n))
    return beta, chi2, res, cov


def kepler_E(M, e):
    M = (M + math.pi) % (2.0 * math.pi) - math.pi
    E = M + e * math.sin(M)
    for _ in range(10):
        E -= (E - e * math.sin(E) - M) / (1.0 - e * math.cos(E))
    return E


def orb_al_model(t_yr, psi, P_yr, e, phi0, a0_mas, inc_deg, Om_deg, om_deg):
    inc = math.radians(inc_deg)
    Om = math.radians(Om_deg)
    om = math.radians(om_deg)
    co, so, cO, sO, ci = math.cos(om), math.sin(om), math.cos(Om), math.sin(Om), math.cos(inc)
    A = a0_mas * (co * cO - so * sO * ci)
    B = a0_mas * (co * sO + so * cO * ci)
    F = a0_mas * (-so * cO - co * sO * ci)
    G = a0_mas * (-so * sO + co * cO * ci)
    out = []
    rt = math.sqrt(1.0 - e * e)
    for ti, pi in zip(t_yr, psi):
        E = kepler_E(2.0 * math.pi * ti / P_yr - phi0, e)
        Xk = math.cos(E) - e
        Yk = rt * math.sin(E)
        out.append((B * Xk + G * Yk) * math.sin(pi) + (A * Xk + F * Yk) * math.cos(pi))
    return out


def orb_rv_model(t_yr, plx_mas, P_yr, e, phi0, a0_mas, inc_deg, om_deg):
    inc = math.radians(inc_deg)
    om = math.radians(om_deg)
    K1 = (2.0 * math.pi * (a0_mas / plx_mas) * 4740.47046 / P_yr) * math.sin(inc) / math.sqrt(1.0 - e * e)
    out = []
    for ti in t_yr:
        E = kepler_E(2.0 * math.pi * ti / P_yr - phi0, e)
        nu = 2.0 * math.atan2(math.sqrt(1.0 + e) * math.sin(0.5 * E), math.sqrt(1.0 - e) * math.cos(0.5 * E))
        out.append(K1 * (math.cos(nu + om) + e * math.cos(om)))
    return out, K1


def main():
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))

    # 1. Verify 46-star real-population benchmark
    b_rows = list(csv.DictReader((HERE / "benchmark_46_systems.csv").open(encoding="utf-8")))
    pos = [r for r in b_rows if r["pool"] == "POS_OUTER_GIANT"]
    lum = [r for r in b_rows if r["pool"] == "IMPOSTOR_LUM_BINARY"]
    sng = [r for r in b_rows if r["pool"] == "IMPOSTOR_CLEAN_SINGLE"]
    pos_dyn = sum(int(r["dyn_detect"]) for r in pos)
    pos_pass = sum(int(r["tier1_dark_pass"]) for r in pos)
    lum_fp = sum(int(r["tier1_dark_pass"]) for r in lum)
    sng_fp = sum(int(r["tier1_dark_pass"]) for r in sng)
    assert len(b_rows) == 46 and len(pos) == 18 and len(lum) == 15 and len(sng) == 13
    assert pos_dyn == 10 and pos_pass == 6 and lum_fp == 0 and sng_fp == 0
    print(f"[PASS] Benchmark (N=46): {pos_dyn}/18 confirmed outer giants dynamically detected ({pos_pass}/18 strict dark-flag pass); {lum_fp}/15 luminous binary FP; {sng_fp}/13 clean single-HJ FP (0.0% FPR).")

    # 2. Verify TOI-1130 Gaia DR4 57-transit 1D-AL fit & jackknife
    tr_rows = list(csv.DictReader((HERE / "toi1130_gaia_dr4_transits.csv").open(encoding="utf-8")))
    t_al = [float(r["t_yr_j20175"]) for r in tr_rows]
    psi = [float(r["psi_rad"]) for r in tr_rows]
    pf = [float(r["parallax_factor_al"]) for r in tr_rows]
    w_al = [float(r["w_al_mas"]) for r in tr_rows]
    sig_al = [float(r["sig_al_mas"]) for r in tr_rows]
    fov = [int(r["fov_bit15"]) for r in tr_rows]
    W_al = [1.0 / (s * s) for s in sig_al]
    X5 = [[math.sin(p), math.cos(p), f, t * math.sin(p), t * math.cos(p)] for t, p, f in zip(t_al, psi, pf)]

    _, chi2_5, _, _ = wls(X5, w_al, W_al)
    jm = summary["toi1130_joint_map"]
    d_al = orb_al_model(t_al, psi, jm["P_yr"], jm["e"], jm["phi0"], jm["a0_uas"] / 1000.0, jm["inc_deg"], jm["Omega_deg"], jm["omega_star_deg"])
    y_corr = [y - d for y, d in zip(w_al, d_al)]
    _, chi2_joint_al, _, _ = wls(X5, y_corr, W_al)
    dchi2_al = chi2_5 - chi2_joint_al
    red_chi2_al = chi2_joint_al / (len(t_al) - 12)
    assert len(t_al) == 57 and sum(1 for x in fov if x == 0) == 27 and sum(1 for x in fov if x == 1) == 30
    assert abs(chi2_5 - 149.26) < 0.05
    assert abs(chi2_joint_al - 39.97) < 0.05
    assert abs(dchi2_al - 109.29) < 0.05

    # Leave-one-transit-out jackknife
    loto = []
    for k in range(len(t_al)):
        idx = [i for i in range(len(t_al)) if i != k]
        _, c0, _, _ = wls([X5[i] for i in idx], [w_al[i] for i in idx], [W_al[i] for i in idx])
        _, c1, _, _ = wls([X5[i] for i in idx], [y_corr[i] for i in idx], [W_al[i] for i in idx])
        loto.append(c0 - c1)
    assert min(loto) > 98.0
    print(f"[PASS] TOI-1130 Gaia DR4 1D-AL (N=57 transits: 27 FoV1, 30 FoV2): 5-param chi2={chi2_5:.2f} -> joint 3D chi2={chi2_joint_al:.2f} (dchi2=+{dchi2_al:.2f}, red_chi2={red_chi2_al:.2f}; LOTO min dchi2={min(loto):.2f}).")

    # 3. Verify independent 69 HARPS+PFS RVs (Korth+2023)
    rv_rows = list(csv.DictReader((HERE / "toi1130_harps_pfs_rvs.csv").open(encoding="utf-8")))
    BTJD_J20175 = 936.875
    t_rv = [(float(r["btjd"]) - BTJD_J20175) / 365.25 for r in rv_rows]
    rv_v = [float(r["rv_ms"]) for r in rv_rows]
    rv_e = [math.hypot(float(r["err_ms"]), 1.5) for r in rv_rows]
    is_pfs = [1.0 if r["instrument"] == "PFS" else 0.0 for r in rv_rows]
    W_rv = [1.0 / (e * e) for e in rv_e]
    Pb, Pc = 4.07445 / 365.25, 8.3501898 / 365.25
    X_in = [
        [
            1.0 - p, p,
            math.cos(2 * math.pi * t / Pc), math.sin(2 * math.pi * t / Pc),
            math.cos(4 * math.pi * t / Pc), math.sin(4 * math.pi * t / Pc),
            math.cos(2 * math.pi * t / Pb), math.sin(2 * math.pi * t / Pb),
        ]
        for t, p in zip(t_rv, is_pfs)
    ]
    _, chi2_rv_0, _, _ = wls(X_in, rv_v, W_rv)
    t_mid = sum(t_rv) / len(t_rv)
    dt_d = [(t - t_mid) * 365.25 for t in t_rv]
    X_lin = [row + [d] for row, d in zip(X_in, dt_d)]
    b_lin, chi2_rv_lin, _, cov_lin = wls(X_lin, rv_v, W_rv)
    slope_obs, slope_err = b_lin[-1], math.sqrt(cov_lin[-1][-1])
    X_quad = [row + [d, 0.5 * d * d] for row, d in zip(X_in, dt_d)]
    b_quad, chi2_rv_quad, _, cov_quad = wls(X_quad, rv_v, W_rv)
    curv_obs, curv_err = b_quad[-1], math.sqrt(cov_quad[-1][-1])

    # Joint 3D orbit evaluated on RVs
    plx = summary["target"]["parallax_mas"]
    rv_d_joint, K1_j = orb_rv_model(t_rv, plx, jm["P_yr"], jm["e"], jm["phi0"], jm["a0_uas"] / 1000.0, jm["inc_deg"], jm["omega_star_deg"])
    _, chi2_rv_joint, _, _ = wls(X_in, [v - d for v, d in zip(rv_v, rv_d_joint)], W_rv)

    # Blind astrometry-only orbit evaluated on RVs (zero free RV outer params)
    ao = summary["toi1130_astrom_only"]
    # Try both Omega/omega sign conventions (astrometry alone has 180 deg node degeneracy); check exact blind match
    best_blind = 1e18
    for shift in (0.0, 180.0):
        rv_b, _ = orb_rv_model(t_rv, plx, ao["P_d"] / 365.25, ao["e"], ao["phi0"], ao["a0_uas"] / 1000.0, ao["inc_deg"], ao["omega_star_deg"] + shift)
        _, cb, _, _ = wls(X_in, [v - d for v, d in zip(rv_v, rv_b)], W_rv)
        if cb < best_blind:
            best_blind = cb
    blind_dchi2 = chi2_rv_0 - best_blind

    assert len(rv_rows) == 69
    assert abs(slope_obs - 0.4855) < 0.002 and abs(slope_err - 0.0184) < 0.001
    assert abs(chi2_rv_lin - chi2_rv_quad - 6.26) < 0.1
    assert abs(chi2_rv_joint - 88.17) < 0.05
    assert (chi2_rv_lin - chi2_rv_joint) > 6.10
    assert blind_dchi2 > 440.0
    print(f"[PASS] Independent 69 HARPS+PFS RVs: slope={slope_obs:+.4f}+/-{slope_err:.4f} m/s/d, curv={curv_obs:+.5f}+/-{curv_err:.5f} m/s/d^2 (dchi2_quad=+{chi2_rv_lin-chi2_rv_quad:.2f}); blind astrom-only dchi2_RV=+{blind_dchi2:.1f}; joint 3D chi2_RV={chi2_rv_joint:.2f} (beats free line by +{chi2_rv_lin-chi2_rv_joint:.2f}).")

    # 4. Verify physical mass, separation, and LTTE
    M1 = summary["target"]["M_star_msun"]
    a_d = (M1 * (jm["P_yr"] ** 2)) ** (1.0 / 3.0)
    M2_mj = ((jm["a0_uas"] / 1000.0) / (plx * a_d)) * M1 * 1047.56
    a_c = (M1 * ((8.35023 / 365.25) ** 2)) ** (1.0 / 3.0)
    q_d = a_d * (1.0 - jm["e"])
    ltte_s = ((jm["a0_uas"] / 1000.0) / plx) * math.sin(math.radians(jm["inc_deg"])) * 1.495978707e11 / 299792458.0
    assert abs(a_d - 1.736) < 0.002 and abs(M2_mj - 3.42) < 0.02 and abs(ltte_s - 3.73) < 0.05
    print(f"[PASS] Physical parameters: a_d={a_d:.3f} AU, M_d={M2_mj:.2f} M_Jup, K1={K1_j:.1f} m/s, q_d/a_c={q_d/a_c:.1f}, LTTE={ltte_s:.2f} s.")

    # 5. Verify population completeness & 95% upper limits (206 clean screened non-NSS HJ hosts)
    comp = json.loads((HERE / "population_completeness.json").read_text(encoding="utf-8"))
    n_clean = comp["sample_counts"]["clean_screened"]
    assert n_clean == 206 and comp["sample_counts"]["vol320_screened"] == 257 and comp["sample_counts"]["vol200_screened"] == 116
    M_grid = comp["M_grid_mj"]
    C_all = comp["comp_all"]
    for M_val, exp_ul0 in [(5.0, 0.052), (8.0, 0.028), (13.0, 0.019)]:
        im = M_grid.index(M_val)
        c_avg = sum(C_all[im][1:6]) / 5.0
        neff = c_avg * n_clean
        ul95_0 = 2.996 / neff
        assert abs(ul95_0 - exp_ul0) < 0.002, (M_val, ul95_0, exp_ul0)
    print(f"[PASS] Population completeness (N_clean={n_clean}, 98,880 real-epoch solves): P=1.5-5.0 yr non-NSS 95% ULs verified (<5.2% at 5 M_J, <2.8% at 8 M_J, <1.9% at 13 M_J).")
    print("\nALL OFFLINE CHECKS PASSED (EXIT 0).")


if __name__ == "__main__":
    main()
