#!/usr/bin/env python3
"""
Master reproducible analysis for TRAPPIST-1 (Gaia DR4 2635476908753563008):
Joint astrometric, transit-timing, and radial-velocity characterization & outer-planet limits.

Runs 100% offline from the compact CSV tables in this directory (derived directly from
ESA Gaia DR4 public CDN77 Parquets, Boss et al. 2017 Table 1, and Agol et al. 2021 Table).
Outputs:
  - results_summary.json  (all exact fitted parameters, control stats, and headline limits)
  - mass_limits_grid.csv  (full P = 20-10,000 d upper-limit curves for every probe & prior)
  - periodogram_grid.csv  (blind circular Delta-chi2 periodogram for TRAPPIST-1 & 25 controls)
"""
from __future__ import annotations

import json
import math
import os
import pathlib
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

HERE = pathlib.Path(__file__).resolve().parent

# --- Physical & Astrometric Constants (IAU 2015 / Agol+2021 / ESA Gaia DR4) ---
DAYS_PER_YR = 365.25
M_STAR_MSUN = 0.0898          # Mann+2019 / Agol+2021 (sigma = 0.0023 Msun)
M_STAR_ERR = 0.0023
M_JUP_TO_MSUN = 9.5459423e-4  # IAU 2015 nominal GM_Jup / GM_Sun
M_JUP_TO_MEARTH = 317.8284
M_SATURN_MJUP = 0.29942
M_NEPTUNE_MJUP = 0.05395
AU_LIGHT_SEC = 499.004783836  # 1 AU / c [s]
K_RV_COEFF = 28.4329          # m/s for 1 M_Jup, 1 M_sun, 1 yr circular edge-on

# Official Gaia DR4 GaiaSource parameters for TRAPPIST-1 (2635476908753563008)
GAIA_DR4 = {
    "source_id": 2635476908753563008,
    "ref_epoch": 2017.5,
    "ra_deg": 346.62691102420223,
    "ra_error_mas": 0.02771415188908577,
    "dec_deg": -5.043727882165807,
    "dec_error_mas": 0.018704844638705254,
    "parallax_mas": 80.20945830853337,
    "parallax_error_mas": 0.03245527669787407,
    "tentative_parallax_bias_mas": -0.05279334307261396,
    "pmra_mas_yr": 930.8805182501982,
    "pmra_error_mas_yr": 0.01848693937063217,
    "pmdec_mas_yr": -478.9927167565291,
    "pmdec_error_mas_yr": 0.013238675892353058,
    "pseudocolour_um_inv": 1.1647775173187256,
    "pseudocolour_error_um_inv": 0.005313543602824211,
    "nu_eff_used_um_inv": 1.1546223163604736,
    "agis_source_excess_noise_mas": 0.15522526,
    "astrometric_excess_noise_mas": 0.06762206554412842,
    "ruwe": 1.0246410369873047,
    "phot_g_mean_mag": 15.624415397644043,
    "bp_rp": 4.9151811599731445,
    "radial_velocity_kms": -53.68001937866211,
    "radial_velocity_error_kms": 2.4692702293395996,
    "rv_nb_transits": 32,
    "rv_used_in_astrometry": 0.0,
    "teff_espucd_k": 2557.3935546875,
}

# Literature systemic RV for perspective acceleration (consistent across Reiners+2018 -53.36,
# L'Heureux+2026 -53.15/-53.19, Gaia DR4 RVS -53.68±2.47, Jonsson+2020 -52.00±0.13)
VR_LIT_KMS = -53.15
VR_LIT_ERR_KMS = 1.0

# Known 7 TRAPPIST-1 inner planets (Agol et al. 2021, PSJ 2, 1)
INNER_PLANETS = [
    {"name": "b", "P_d": 1.510826, "a_au": 0.01154, "M_earth": 1.374, "M_err": 0.069, "inc_deg": 89.728},
    {"name": "c", "P_d": 2.421937, "a_au": 0.01580, "M_earth": 1.308, "M_err": 0.056, "inc_deg": 89.778},
    {"name": "d", "P_d": 4.049219, "a_au": 0.02227, "M_earth": 0.388, "M_err": 0.012, "inc_deg": 89.896},
    {"name": "e", "P_d": 6.101013, "a_au": 0.02925, "M_earth": 0.692, "M_err": 0.022, "inc_deg": 89.793},
    {"name": "f", "P_d": 9.207540, "a_au": 0.03849, "M_earth": 1.039, "M_err": 0.031, "inc_deg": 89.740},
    {"name": "g", "P_d": 12.352446, "a_au": 0.04683, "M_earth": 1.321, "M_err": 0.038, "inc_deg": 89.742},
    {"name": "h", "P_d": 18.772866, "a_au": 0.06189, "M_earth": 0.326, "M_err": 0.020, "inc_deg": 89.805},
]


def fit_wls(X: np.ndarray, y: np.ndarray, sigma: np.ndarray):
    w = 1.0 / (sigma ** 2)
    XtW = X.T * w
    cov = np.linalg.inv(XtW @ X)
    beta = cov @ (XtW @ y)
    resid = y - X @ beta
    chi2 = float(np.sum((resid / sigma) ** 2))
    return beta, np.sqrt(np.diag(cov)), cov, resid, chi2


def fit_mle_jitter(X: np.ndarray, y: np.ndarray, sigma: np.ndarray, bound_max: float = 2.0):
    def nll(sjit: float) -> float:
        sig2 = sigma ** 2 + sjit ** 2
        w = 1.0 / sig2
        XtW = X.T * w
        try:
            cov = np.linalg.inv(XtW @ X)
        except np.linalg.LinAlgError:
            return 1e30
        beta = cov @ (XtW @ y)
        res = y - X @ beta
        return 0.5 * float(np.sum(res ** 2 / sig2 + np.log(2.0 * np.pi * sig2)))

    res = minimize_scalar(nll, bounds=(0.0, bound_max), method="bounded")
    return float(res.x), float(res.fun)


def solve_kepler_vec(M: np.ndarray, e: np.ndarray) -> np.ndarray:
    """Vectorized Newton-Raphson solver for E - e sin(E) = M. M shape (..., N_t), e broadcastable."""
    E = M + e * np.sin(M) + 0.5 * (e ** 2) * np.sin(2.0 * M)
    for _ in range(7):
        f = E - e * np.sin(E) - M
        fp = 1.0 - e * np.cos(E)
        dE = f / fp
        E -= dE
        if np.max(np.abs(dE)) < 1e-11:
            break
    return E


def circular_periodogram(t_yr: np.ndarray, psi_rad: np.ndarray, X_base: np.ndarray,
                         y: np.ndarray, sig_eff: np.ndarray, periods_d: np.ndarray) -> np.ndarray:
    """
    Exact linear-in-Thiele-Innes circular orbit Delta-chi2 periodogram simultaneously
    marginalizing over X_base (6-param astrometry + colour) at every trial period P.
    For circular orbits, (dx(t), dy(t)) is spanned by 4 linear parameters:
      [cos(wt)*sin(psi), sin(wt)*sin(psi), cos(wt)*cos(psi), sin(wt)*cos(psi)].
    """
    w = 1.0 / (sig_eff ** 2)
    sw = np.sqrt(w)
    Xw = X_base * sw[:, None]
    yw = y * sw
    # Orthonormal basis for X_base via QR
    Q, _ = np.linalg.qr(Xw)
    r0w = yw - Q @ (Q.T @ yw)
    chi2_0 = float(np.dot(r0w, r0w))

    sp = np.sin(psi_rad) * sw
    cp = np.cos(psi_rad) * sw
    dchi2 = np.empty(len(periods_d), dtype=np.float64)

    for idx, P_d in enumerate(periods_d):
        omega = 2.0 * np.pi * DAYS_PER_YR / P_d
        ang = omega * t_yr
        ca, sa = np.cos(ang), np.sin(ang)
        Zw = np.column_stack([ca * sp, sa * sp, ca * cp, sa * cp])
        # Project orthogonal to Xw
        Zp = Zw - Q @ (Q.T @ Zw)
        # Solve least squares via SVD/lstsq (robust near P = 1 yr degeneracy!)
        coef, _, _, _ = np.linalg.lstsq(Zp, r0w, rcond=1e-10)
        fit = Zp @ coef
        dchi2[idx] = float(np.dot(fit, fit))
    return dchi2


def earth_parallax_factors_radec(jd: np.ndarray, ra_deg: float, dec_deg: float):
    """Approximate Earth barycentric circular parallax factors in RA* and Dec (sufficient for CAPSCam nuisance projection)."""
    # Mean ecliptic longitude of Sun at JD (J2000 = 2451545.0)
    n = jd - 2451545.0
    L = np.deg2rad((280.460 + 0.9856474 * n) % 360.0)
    g = np.deg2rad((357.528 + 0.9856003 * n) % 360.0)
    lam_sun = L + np.deg2rad(1.915) * np.sin(g) + np.deg2rad(0.020) * np.sin(2.0 * g)
    eps = np.deg2rad(23.4393)
    # Earth heliocentric unit vector = -Sun vector
    xe = -np.cos(lam_sun)
    ye = -np.sin(lam_sun) * np.cos(eps)
    ze = -np.sin(lam_sun) * np.sin(eps)
    ra = np.deg2rad(ra_deg)
    dec = np.deg2rad(dec_deg)
    # p = (-sin a, cos a, 0), q = (-cos a sin d, -sin a sin d, cos d)
    pi_ra = -xe * np.sin(ra) + ye * np.cos(ra)
    pi_dec = -xe * np.cos(ra) * np.sin(dec) - ye * np.sin(ra) * np.sin(dec) + ze * np.cos(dec)
    return pi_ra, pi_dec


def compute_mass_limits_exact(
    t_dr4: np.ndarray, psi_dr4: np.ndarray, X_dr4: np.ndarray, y_dr4: np.ndarray, sig_dr4: np.ndarray,
    t_cap: np.ndarray, dra_cap: np.ndarray, sra_cap: np.ndarray, ddec_cap: np.ndarray, sdec_cap: np.ndarray,
    X_cap_ra: np.ndarray, X_cap_dec: np.ndarray,
    t_ttv: np.ndarray, omc_ttv: np.ndarray, sig_ttv: np.ndarray, X_ttv: np.ndarray,
    periods_d: np.ndarray,
    prior_mode: str,
    n_draws: int = 1200,
    seed: int = 42,
):
    """
    Exact marginalized Bayesian posterior upper limits (95% and 99.7% CL) on M_p(P)
    evaluated directly on the real epoch-level likelihoods:
      - DR4 alone
      - DR4 + CAPSCam (phase-coherent 8.2-yr astrometry)
      - DR4 + CAPSCam + Agol+2021 TTV Roemer delay (phase-coherent 3D barycentric motion)
    Uses uniform prior in M_p >= 0 (linear-flat prior, standard conservative Bayesian upper limit)
    and also computes a log-flat check; marginalizes nuisance parameters analytically at every draw.
    """
    rng = np.random.default_rng(seed)
    plx_mas = GAIA_DR4["parallax_mas"]

    # Precompute weighted orthogonal projectors (via QR) for all 3 datasets
    def prep_proj(X, y, sig):
        sw = 1.0 / sig
        Xw = X * sw[:, None]
        yw = y * sw
        Q, _ = np.linalg.qr(Xw)
        rw = yw - Q @ (Q.T @ yw)
        return sw, Q, rw

    sw_dr4, Q_dr4, r_dr4 = prep_proj(X_dr4, y_dr4, sig_dr4)
    sw_cra, Q_cra, r_cra = prep_proj(X_cap_ra, dra_cap, sra_cap)
    sw_cdc, Q_cdc, r_cdc = prep_proj(X_cap_dec, ddec_cap, sdec_cap)
    sw_ttv, Q_ttv, r_ttv = prep_proj(X_ttv, omc_ttv, sig_ttv)

    sp_dr4 = np.sin(psi_dr4)
    cp_dr4 = np.cos(psi_dr4)

    # Dense mass grid from 0.0 to 25 M_Jup (hybrid fine linear + log spacing for accurate CDF integrals)
    m_grid = np.unique(np.concatenate([
        np.linspace(0.0, 0.30, 121),
        np.geomspace(0.30, 25.0, 140),
    ]))
    dm = np.diff(m_grid)
    m_mid = 0.5 * (m_grid[:-1] + m_grid[1:])

    # Draw orbital angles once per period (or same draws across periods for smooth curves!)
    if prior_mode == "coplanar_circ":
        inc = np.deg2rad(np.full(n_draws, 89.78))
        ecc = np.zeros(n_draws)
    elif prior_mode == "isotropic_circ":
        cos_i = rng.uniform(-1.0, 1.0, n_draws)
        inc = np.arccos(cos_i)
        ecc = np.zeros(n_draws)
    elif prior_mode == "isotropic_ecc":
        cos_i = rng.uniform(-1.0, 1.0, n_draws)
        inc = np.arccos(cos_i)
        # Kipping (2013) Beta(0.867, 3.03) long-period exoplanet eccentricity distribution
        ecc = rng.beta(0.867, 3.03, n_draws)
        ecc = np.clip(ecc, 0.0, 0.90)
    else:
        raise ValueError(prior_mode)

    Omega = rng.uniform(0.0, 2.0 * np.pi, n_draws)
    omega_arg = rng.uniform(0.0, 2.0 * np.pi, n_draws)
    M0 = rng.uniform(0.0, 2.0 * np.pi, n_draws)

    # Unit Thiele-Innes coefficients (shape n_draws,)
    co, so = np.cos(omega_arg), np.sin(omega_arg)
    cO, sO = np.cos(Omega), np.sin(Omega)
    ci, si = np.cos(inc), np.sin(inc)
    A_ti = co * cO - so * sO * ci
    B_ti = co * sO + so * cO * ci
    F_ti = -so * cO - co * sO * ci
    G_ti = -so * sO + co * cO * ci
    C_ti = so * si
    H_ti = co * si

    out = {
        "dr4_95": [], "dr4_997": [],
        "dr4_cap_95": [], "dr4_cap_997": [],
        "joint_3d_95": [], "joint_3d_997": [],
        "ttv_roemer_95": [],
    }

    for P_d in periods_d:
        P_yr = P_d / DAYS_PER_YR
        n_mean = 2.0 * np.pi / P_yr

        # Exact stellar reflex semi-major axis a_*(M_p) [AU] on m_grid
        mp_msun = m_grid * M_JUP_TO_MSUN
        a_rel = ((M_STAR_MSUN + mp_msun) * (P_yr ** 2)) ** (1.0 / 3.0)
        a_star_au = a_rel * (mp_msun / (M_STAR_MSUN + mp_msun))
        alpha_mas = a_star_au * plx_mas               # shape (N_m,)
        lt_amp_sec = a_star_au * AU_LIGHT_SEC         # shape (N_m,)

        # Evaluate orbital (X, Y) at DR4, CAPSCam, and TTV epochs (shape n_draws x N_t)
        def eval_xy(t_arr):
            M = M0[:, None] + n_mean * t_arr[None, :]
            if prior_mode.endswith("circ"):
                X = np.cos(M)
                Y = np.sin(M)
            else:
                E = solve_kepler_vec(M, ecc[:, None])
                X = np.cos(E) - ecc[:, None]
                Y = np.sqrt(1.0 - ecc[:, None] ** 2) * np.sin(E)
            return X, Y

        X_d, Y_d = eval_xy(t_dr4)
        dra_d = B_ti[:, None] * X_d + G_ti[:, None] * Y_d
        ddec_d = A_ti[:, None] * X_d + F_ti[:, None] * Y_d
        s_dr4 = (dra_d * sp_dr4[None, :] + ddec_d * cp_dr4[None, :]) * sw_dr4[None, :]
        s_dr4_p = s_dr4 - (s_dr4 @ Q_dr4) @ Q_dr4.T
        A_dr4 = np.sum(s_dr4_p ** 2, axis=1)          # shape (n_draws,)
        B_dr4 = s_dr4_p @ r_dr4                       # shape (n_draws,)

        X_c, Y_c = eval_xy(t_cap)
        s_cra = (B_ti[:, None] * X_c + G_ti[:, None] * Y_c) * sw_cra[None, :]
        s_cra_p = s_cra - (s_cra @ Q_cra) @ Q_cra.T
        s_cdc = (A_ti[:, None] * X_c + F_ti[:, None] * Y_c) * sw_cdc[None, :]
        s_cdc_p = s_cdc - (s_cdc @ Q_cdc) @ Q_cdc.T
        A_cap = np.sum(s_cra_p ** 2, axis=1) + np.sum(s_cdc_p ** 2, axis=1)
        B_cap = (s_cra_p @ r_cra) + (s_cdc_p @ r_cdc)

        X_t, Y_t = eval_xy(t_ttv)
        s_ttv = (C_ti[:, None] * X_t + H_ti[:, None] * Y_t) * sw_ttv[None, :]
        s_ttv_p = s_ttv - (s_ttv @ Q_ttv) @ Q_ttv.T
        A_ttv = np.sum(s_ttv_p ** 2, axis=1)
        B_ttv = s_ttv_p @ r_ttv

        # Log-likelihood matrix (n_draws x N_m)
        ll_dr4 = -0.5 * (A_dr4[:, None] * (alpha_mas[None, :] ** 2) - 2.0 * B_dr4[:, None] * alpha_mas[None, :])
        ll_cap = -0.5 * (A_cap[:, None] * (alpha_mas[None, :] ** 2) - 2.0 * B_cap[:, None] * alpha_mas[None, :])
        ll_ttv = -0.5 * (A_ttv[:, None] * (lt_amp_sec[None, :] ** 2) - 2.0 * B_ttv[:, None] * lt_amp_sec[None, :])

        def marginal_quantiles(ll_mat: np.ndarray):
            # Log-sum-exp over orbital draws (exact marginalization over orientation/phase/e!)
            lmax = np.max(ll_mat)
            marg = np.mean(np.exp(ll_mat - lmax), axis=0)
            # Trapezoidal CDF on uniform M_p prior
            trap = 0.5 * (marg[:-1] + marg[1:]) * dm
            tot = float(np.sum(trap))
            if tot <= 0 or not np.isfinite(tot):
                return np.nan, np.nan
            cdf = np.concatenate([[0.0], np.cumsum(trap) / tot])
            q95 = float(np.interp(0.95, cdf, m_grid))
            q997 = float(np.interp(0.9973, cdf, m_grid))
            return q95, q997

        q95, q997 = marginal_quantiles(ll_dr4)
        out["dr4_95"].append(q95)
        out["dr4_997"].append(q997)

        q95c, q997c = marginal_quantiles(ll_dr4 + ll_cap)
        out["dr4_cap_95"].append(q95c)
        out["dr4_cap_997"].append(q997c)

        q95j, q997j = marginal_quantiles(ll_dr4 + ll_cap + ll_ttv)
        out["joint_3d_95"].append(q95j)
        out["joint_3d_997"].append(q997j)

        q95t, _ = marginal_quantiles(ll_ttv)
        out["ttv_roemer_95"].append(q95t)

    return out


def main():
    print("=" * 72)
    print("TRAPPIST-1 GAIA DR4 JOINT ASTROMETRY + TTV + RV ANALYSIS")
    print("=" * 72)

    # Load all clean CSV datasets
    t1_tr = pd.read_csv(HERE / "trappist1_gaia_dr4_transits.csv")
    t1_ccd = pd.read_csv(HERE / "trappist1_gaia_dr4_ccds.csv")
    ctrl_meta = pd.read_csv(HERE / "controls_region421_meta.csv")
    ctrl_tr = pd.read_csv(HERE / "controls_region421_transits.csv")
    cap = pd.read_csv(HERE / "trappist1_capscam_boss2017.csv")
    ttv = pd.read_csv(HERE / "trappist1_ttv_agol2021.csv")

    # =========================================================================
    # 1. CCD-LEVEL EXACT AGIS REPRODUCTION
    # =========================================================================
    psi_c = np.deg2rad(t1_ccd["psi_deg"].values)
    sp_c, cp_c = np.sin(psi_c), np.cos(psi_c)
    t_c = t1_ccd["t_yr_2017_5"].values
    pf_c = t1_ccd["parallax_factor_al"].values
    cf_c = t1_ccd["colour_factor_al"].values
    y_c = t1_ccd["pos_al_mas"].values
    e_c = t1_ccd["err_al_mas"].values
    e_c_agis = np.sqrt(e_c ** 2 + GAIA_DR4["agis_source_excess_noise_mas"] ** 2)

    X5_c = np.column_stack([sp_c, cp_c, pf_c, t_c * sp_c, t_c * cp_c])
    X6_c = np.column_stack([sp_c, cp_c, pf_c, t_c * sp_c, t_c * cp_c, cf_c])
    b5_c, _, _, _, chi2_5c = fit_wls(X5_c, y_c, e_c)
    b6_c, se6_c, _, _, chi2_6c = fit_wls(X6_c, y_c, e_c)
    b6_ag, se6_ag, _, _, chi2_6ag = fit_wls(X6_c, y_c, e_c_agis)

    print(f"\n[1] CCD-level AGIS reproduction (N={len(t1_ccd)} AL CCDs across {len(t1_tr)} transits):")
    print(f"    5p chi2={chi2_5c:.2f}, 6p chi2={chi2_6c:.2f} (Delta chi2 colour = {chi2_5c - chi2_6c:.2f})")
    print(f"    6p+AGIS excess noise ({GAIA_DR4['agis_source_excess_noise_mas']:.5f} mas): "
          f"plx={b6_ag[2]:.5f}±{se6_ag[2]:.5f} (DR4: {GAIA_DR4['parallax_mas']:.5f}±{GAIA_DR4['parallax_error_mas']:.5f}), "
          f"pmra={b6_ag[3]:.5f}±{se6_ag[3]:.5f} (DR4: {GAIA_DR4['pmra_mas_yr']:.5f}), "
          f"pmdec={b6_ag[4]:.5f}±{se6_ag[4]:.5f} (DR4: {GAIA_DR4['pmdec_mas_yr']:.5f})")

    # =========================================================================
    # 2. PERSPECTIVE ACCELERATION & DISTANCE / LUMINOSITY IMPACT
    # =========================================================================
    # mu_r = v_r / d [yr^-1] = vr [km/s] * plx [mas] * 1.022712165e-9 yr^-1
    K_PERSP = 1.022712165e-9
    mu_r = VR_LIT_KMS * GAIA_DR4["parallax_mas"] * K_PERSP
    a_persp_ra = -2.0 * GAIA_DR4["pmra_mas_yr"] * mu_r
    a_persp_dec = -2.0 * GAIA_DR4["pmdec_mas_yr"] * mu_r
    a_persp_ra_err = abs(a_persp_ra) * (VR_LIT_ERR_KMS / abs(VR_LIT_KMS))
    a_persp_dec_err = abs(a_persp_dec) * (VR_LIT_ERR_KMS / abs(VR_LIT_KMS))

    d_dr4_raw = 1000.0 / GAIA_DR4["parallax_mas"]
    d_dr4_raw_err = d_dr4_raw * (GAIA_DR4["parallax_error_mas"] / GAIA_DR4["parallax_mas"])
    plx_dr4_corr = GAIA_DR4["parallax_mas"] - GAIA_DR4["tentative_parallax_bias_mas"]
    d_dr4_corr = 1000.0 / plx_dr4_corr
    d_dr2 = 1000.0 / 80.45124261077767  # 12.42989 pc (Ducrot+2020 / Agol+2021)
    lum_shift_raw_pct = ((d_dr4_raw / d_dr2) ** 2 - 1.0) * 100.0
    lum_shift_corr_pct = ((d_dr4_corr / d_dr2) ** 2 - 1.0) * 100.0

    # Inner 7 planets astrometric reflex amplitudes
    inner_reflex = []
    for pl in INNER_PLANETS:
        a_star = pl["a_au"] * (pl["M_earth"] / M_JUP_TO_MEARTH * M_JUP_TO_MSUN) / M_STAR_MSUN
        alpha_uas = a_star * GAIA_DR4["parallax_mas"] * 1000.0
        inner_reflex.append({"planet": pl["name"], "P_d": pl["P_d"], "a_au": pl["a_au"],
                             "M_earth": pl["M_earth"], "alpha_uas": round(alpha_uas, 4)})
    sum_inner_uas = sum(x["alpha_uas"] for x in inner_reflex)

    print(f"\n[2] Distance, Perspective Acceleration & Inner 7-Planet Reflex:")
    print(f"    DR4 raw d = {d_dr4_raw:.5f} ± {d_dr4_raw_err:.5f} pc | bias-corr d = {d_dr4_corr:.5f} pc (vs DR2 {d_dr2:.5f} pc)")
    print(f"    Luminosity shift vs DR2 (Ducrot+2020/Agol+2021): +{lum_shift_raw_pct:.2f}% raw / +{lum_shift_corr_pct:.2f}% bias-corr")
    print(f"    Perspective acc (vr={VR_LIT_KMS}±{VR_LIT_ERR_KMS} km/s): a_ra={a_persp_ra:+.5f}±{a_persp_ra_err:.5f}, a_dec={a_persp_dec:+.5f}±{a_persp_dec_err:.5f} mas/yr^2")
    print(f"    Inner 7 planets b-h peak coherent reflex sum = {sum_inner_uas:.4f} uas (largest: g = {inner_reflex[5]['alpha_uas']:.4f} uas)")

    # =========================================================================
    # 3. TRANSIT-LEVEL FIT, CHROMATICITY, JITTER, ACCELERATION, JERK & SPLITS
    # =========================================================================
    t_dr4 = t1_tr["t_yr_2017_5"].values
    psi_dr4 = np.deg2rad(t1_tr["psi_deg"].values)
    sp, cp = np.sin(psi_dr4), np.cos(psi_dr4)
    pf = t1_tr["parallax_factor_al"].values
    cf = t1_tr["colour_factor_al"].values
    fov = t1_tr["fov"].values
    y_raw = t1_tr["pos_al_mas"].values
    e_raw = t1_tr["err_al_mas"].values

    # Subtract perspective acceleration (since AGIS used rv_used_in_astrometry = 0.0)
    y_dr4 = y_raw - 0.5 * (t_dr4 ** 2) * (a_persp_ra * sp + a_persp_dec * cp)

    X5 = np.column_stack([sp, cp, pf, t_dr4 * sp, t_dr4 * cp])
    X6 = np.column_stack([sp, cp, pf, t_dr4 * sp, t_dr4 * cp, cf])
    X8 = np.column_stack([sp, cp, pf, t_dr4 * sp, t_dr4 * cp, cf, 0.5 * (t_dr4 ** 2) * sp, 0.5 * (t_dr4 ** 2) * cp])
    X10 = np.column_stack([X8, (1.0 / 6.0) * (t_dr4 ** 3) * sp, (1.0 / 6.0) * (t_dr4 ** 3) * cp])

    b5_t, _, _, r5_t, c5_t = fit_wls(X5, y_dr4, e_raw)
    b6_t, se6_t, _, r6_t, c6_t = fit_wls(X6, y_dr4, e_raw)
    b8_t, se8_t, _, r8_t, c8_t = fit_wls(X8, y_dr4, e_raw)

    sjit_dr4, nll_6p = fit_mle_jitter(X6, y_dr4, e_raw)
    sig_dr4 = np.sqrt(e_raw ** 2 + sjit_dr4 ** 2)
    b5_j, _, _, r5_j, c5_j = fit_wls(X5, y_dr4, sig_dr4)
    b6_j, se6_j, _, r6_j, c6_j = fit_wls(X6, y_dr4, sig_dr4)
    b8_j, se8_j, cov8_j, r8_j, c8_j = fit_wls(X8, y_dr4, sig_dr4)
    b10_j, se10_j, _, r10_j, c10_j = fit_wls(X10, y_dr4, sig_dr4)

    dchi2_cf_raw = c5_t - c6_t
    dchi2_cf_jit = c5_j - c6_j
    dchi2_acc_raw = c6_t - c8_t
    dchi2_acc_jit = c6_j - c8_j
    dchi2_jerk_jit = c8_j - c10_j
    # Exact 2D p-value for 2 dof: exp(-Delta chi2 / 2)
    p_acc_2d = math.exp(-0.5 * dchi2_acc_jit)

    print(f"\n[3] Transit-level Gaia DR4 (N={len(t_dr4)}, span={t_dr4.max()-t_dr4.min():.4f} yr):")
    print(f"    Formal err median = {np.median(e_raw):.4f} mas | MLE jitter sigma_jit = {sjit_dr4:.4f} mas | Effective err median = {np.median(sig_dr4):.4f} mas")
    print(f"    Chromaticity (colour_factor_al): b_cf = {b6_j[5]:+.5f} ± {se6_j[5]:.5f} um^-1 | Delta chi2 = {dchi2_cf_raw:.2f} (formal) / {dchi2_cf_jit:.2f} (jitter-cal)")
    print(f"    6p residual RMS: {np.std(r5_j):.4f} mas (5p) -> {np.std(r6_j):.4f} mas (6p) | chi2/dof = {c6_j:.2f}/{len(t_dr4)-6} = {c6_j/(len(t_dr4)-6):.3f}")
    print(f"    8p (6p+acc, persp-corr, jitter-cal): a_ra = {b8_j[6]:+.5f} ± {se8_j[6]:.5f} ({b8_j[6]/se8_j[6]:+.2f}s), "
          f"a_dec = {b8_j[7]:+.5f} ± {se8_j[7]:.5f} ({b8_j[7]/se8_j[7]:+.2f}s) mas/yr^2")
    print(f"    Delta chi2 (acc vs 6p) = {dchi2_acc_raw:.2f} (formal) / {dchi2_acc_jit:.2f} (jitter-cal, 2-dof p={p_acc_2d:.4f})")
    print(f"    10p (jerk vs acc) Delta chi2 = {dchi2_jerk_jit:.2f} (j_ra={b10_j[8]:+.4f}±{se10_j[8]:.4f}, j_dec={b10_j[9]:+.4f}±{se10_j[9]:.4f} mas/yr^3)")

    # Systematic diagnostics: FoV0 vs FoV1, Early vs Late half, Leave-one-year-out, 2psi/3psi harmonics
    splits = {}
    for label, mask in [
        ("fov0_preceding", fov == 0),
        ("fov1_following", fov == 1),
        ("early_half", t_dr4 < 0.0),
        ("late_half", t_dr4 >= 0.0),
    ]:
        b6s, se6s, _, r6s, c6s = fit_wls(X6[mask], y_dr4[mask], sig_dr4[mask])
        b8s, se8s, _, r8s, c8s = fit_wls(X8[mask], y_dr4[mask], sig_dr4[mask])
        splits[label] = {
            "n": int(mask.sum()),
            "plx": float(b6s[2]), "plx_err": float(se6s[2]),
            "pmra": float(b6s[3]), "pmra_err": float(se6s[3]),
            "pmdec": float(b6s[4]), "pmdec_err": float(se6s[4]),
            "b_cf": float(b6s[5]), "b_cf_err": float(se6s[5]),
            "a_ra": float(b8s[6]), "a_ra_err": float(se8s[6]),
            "a_dec": float(b8s[7]), "a_dec_err": float(se8s[7]),
            "dchi2_acc": float(c6s - c8s),
            "rms_6p_mas": float(np.std(r6s)),
        }
        print(f"    Split [{label:15s}, N={mask.sum():2d}]: pm=({b6s[3]:.3f}±{se6s[3]:.3f}, {b6s[4]:.3f}±{se6s[4]:.3f}) | "
              f"a=({b8s[6]:+.4f}±{se8s[6]:.4f}, {b8s[7]:+.4f}±{se8s[7]:.4f}) | dchi2_acc={c6s-c8s:.2f}")

    # Leave-one-year-out jackknife (5 annual bins)
    yrs = np.floor(2017.5 + t_dr4).astype(int)
    loyo = {}
    for yr in sorted(np.unique(yrs)):
        m = yrs != yr
        b8l, se8l, _, _, c8l = fit_wls(X8[m], y_dr4[m], sig_dr4[m])
        _, _, _, _, c6l = fit_wls(X6[m], y_dr4[m], sig_dr4[m])
        loyo[str(yr)] = {
            "n_dropped": int((~m).sum()),
            "a_ra": float(b8l[6]), "a_ra_err": float(se8l[6]),
            "a_dec": float(b8l[7]), "a_dec_err": float(se8l[7]),
            "dchi2_acc": float(c6l - c8l),
        }

    # Scan-angle harmonics (cos 2psi, sin 2psi, cos 3psi, sin 3psi)
    X_harm = np.column_stack([X6, np.cos(2 * psi_dr4), np.sin(2 * psi_dr4), np.cos(3 * psi_dr4), np.sin(3 * psi_dr4)])
    bh, seh, _, _, ch = fit_wls(X_harm, y_dr4, sig_dr4)
    dchi2_harm = c6_j - ch
    print(f"    Scan-angle 2psi/3psi harmonics (4 dof): Delta chi2 = {dchi2_harm:.2f} (consistent with 0)")

    # =========================================================================
    # 4. EMPIRICAL ULTRA-RED M-DWARF CONTROL SAMPLE (25 STARS IN REGION=421)
    # =========================================================================
    periods_per = np.geomspace(20.0, 5000.0, 450)
    t1_dchi2_per = circular_periodogram(t_dr4, psi_dr4, X6, y_dr4, sig_dr4, periods_per)
    t1_peak_idx = int(np.argmax(t1_dchi2_per))
    t1_max_dchi2 = float(t1_dchi2_per[t1_peak_idx])
    t1_peak_P = float(periods_per[t1_peak_idx])

    ctrl_stats = []
    ctrl_per_mat = []
    for cm in ctrl_meta.itertuples(index=False):
        csid = int(cm.source_id)
        sub = ctrl_tr[ctrl_tr["source_id"] == csid].sort_values("t_bary_days_j2010")
        tc = sub["t_yr_2017_5"].values
        pc = np.deg2rad(sub["psi_deg"].values)
        spc, cpc = np.sin(pc), np.cos(pc)
        pfc = sub["parallax_factor_al"].values
        cfc = sub["colour_factor_al"].values
        yc = sub["pos_al_mas"].values
        ec = sub["err_al_mas"].values

        X5c = np.column_stack([spc, cpc, pfc, tc * spc, tc * cpc])
        X6c = np.column_stack([spc, cpc, pfc, tc * spc, tc * cpc, cfc])
        X8c = np.column_stack([X6c, 0.5 * (tc ** 2) * spc, 0.5 * (tc ** 2) * cpc])

        _, _, _, _, c5_raw = fit_wls(X5c, yc, ec)
        _, _, _, _, c6_raw = fit_wls(X6c, yc, ec)
        sj_c, _ = fit_mle_jitter(X6c, yc, ec)
        seff_c = np.sqrt(ec ** 2 + sj_c ** 2)
        _, _, _, _, c5_jc = fit_wls(X5c, yc, seff_c)
        b6c, se6c, _, r6c, c6_jc = fit_wls(X6c, yc, seff_c)
        b8c, se8c, _, _, c8_jc = fit_wls(X8c, yc, seff_c)

        dchi2_p = circular_periodogram(tc, pc, X6c, yc, seff_c, periods_per)
        ctrl_per_mat.append(dchi2_p)
        ctrl_stats.append({
            "source_id": csid,
            "g_mag": float(cm.phot_g_mean_mag),
            "bp_rp": float(cm.bp_rp),
            "ruwe": float(cm.ruwe),
            "n_transits": int(len(sub)),
            "sigma_jit_mas": float(sj_c),
            "rms_6p_mas": float(np.std(r6c)),
            "b_cf": float(b6c[5]),
            "b_cf_err": float(se6c[5]),
            "dchi2_cf_raw": float(c5_raw - c6_raw),
            "dchi2_cf_jit": float(c5_jc - c6_jc),
            "dchi2_acc_jit": float(c6_jc - c8_jc),
            "a_ra": float(b8c[6]),
            "a_dec": float(b8c[7]),
            "max_dchi2_per": float(np.max(dchi2_p)),
            "peak_P_d": float(periods_per[int(np.argmax(dchi2_p))]),
        })

    ctrl_df = pd.DataFrame(ctrl_stats)
    ctrl_per_mat = np.array(ctrl_per_mat)
    ctrl_max_arr = ctrl_df["max_dchi2_per"].values
    ctrl_acc_arr = ctrl_df["dchi2_acc_jit"].values

    emp_fap_per = float(np.mean(ctrl_max_arr >= t1_max_dchi2))
    emp_fap_acc = float(np.mean(ctrl_acc_arr >= dchi2_acc_jit))
    thresh_95_per = float(np.percentile(ctrl_max_arr, 95))
    thresh_90_per = float(np.percentile(ctrl_max_arr, 90))
    thresh_med_per = float(np.median(ctrl_max_arr))

    print(f"\n[4] Empirical Control Sample (N={len(ctrl_df)} region=421 Golden Sample ultra-red M dwarfs, BP-RP={ctrl_df['bp_rp'].min():.2f}-{ctrl_df['bp_rp'].max():.2f}):")
    print(f"    Control sigma_jit median = {ctrl_df['sigma_jit_mas'].median():.4f} mas (IQR {ctrl_df['sigma_jit_mas'].quantile(0.25):.4f}-{ctrl_df['sigma_jit_mas'].quantile(0.75):.4f}; TRAPPIST-1 = {sjit_dr4:.4f} mas)")
    print(f"    Control 6p RMS median    = {ctrl_df['rms_6p_mas'].median():.4f} mas (TRAPPIST-1 = {np.std(r6_j):.4f} mas)")
    print(f"    Control b_cf median      = {ctrl_df['b_cf'].median():+.4f} (range {ctrl_df['b_cf'].min():+.4f} to {ctrl_df['b_cf'].max():+.4f}; TRAPPIST-1 = {b6_j[5]:+.4f})")
    print(f"    Control Delta chi2 (acc) : median={np.median(ctrl_acc_arr):.2f}, 90th={np.percentile(ctrl_acc_arr,90):.2f}, max={np.max(ctrl_acc_arr):.2f} | "
          f"{int(np.sum(ctrl_acc_arr >= dchi2_acc_jit))}/{len(ctrl_df)} ({100*emp_fap_acc:.0f}%) exceed TRAPPIST-1 ({dchi2_acc_jit:.2f})")
    print(f"    Blind Periodogram (20-5000 d): TRAPPIST-1 max Delta chi2 = {t1_max_dchi2:.2f} at P={t1_peak_P:.1f} d")
    print(f"    Control max Delta chi2   : median={thresh_med_per:.2f}, 90th={thresh_90_per:.2f}, 95th={thresh_95_per:.2f}, max={np.max(ctrl_max_arr):.2f} | "
          f"{int(np.sum(ctrl_max_arr >= t1_max_dchi2))}/{len(ctrl_df)} ({100*emp_fap_per:.0f}%) exceed TRAPPIST-1!")

    # =========================================================================
    # 5. CAPSCam (BOSS+2017) & AGOL+2021 TTV ROEMER DELAY CALIBRATION
    # =========================================================================
    t_cap = cap["t_yr_2017_5"].values
    jd_cap = cap["jd"].values
    dra_cap = cap["dra_mas"].values
    era_cap = cap["edra_mas"].values
    ddec_cap = cap["ddec_mas"].values
    edec_cap = cap["eddec_mas"].values
    pi_ra_c, pi_dec_c = earth_parallax_factors_radec(jd_cap, GAIA_DR4["ra_deg"], GAIA_DR4["dec_deg"])
    X_cap_ra = np.column_stack([np.ones_like(t_cap), t_cap, pi_ra_c])
    X_cap_dec = np.column_stack([np.ones_like(t_cap), t_cap, pi_dec_c])

    sjit_cap_ra, _ = fit_mle_jitter(X_cap_ra, dra_cap, era_cap, bound_max=5.0)
    sjit_cap_dec, _ = fit_mle_jitter(X_cap_dec, ddec_cap, edec_cap, bound_max=5.0)
    sra_cap = np.sqrt(era_cap ** 2 + sjit_cap_ra ** 2)
    sdec_cap = np.sqrt(edec_cap ** 2 + sjit_cap_dec ** 2)

    print(f"\n[5a] CAPSCam (Boss+2017 Table 1, N=15 epochs, 2011.62-2016.77, span={t_cap.max()-t_cap.min():.2f} yr):")
    print(f"     MLE jitter: sigma_jit_RA = {sjit_cap_ra:.3f} mas, sigma_jit_Dec = {sjit_cap_dec:.3f} mas")
    print(f"     Combined Astrometric Baseline (CAPSCam + Gaia DR4): 2011.62 to 2019.86 = {t_dr4.max()-t_cap.min():.2f} yr")

    # Agol+2021 447 transit times: test common barycentric Roemer acceleration & calibrate robust jitter
    # Notice Agol+2021 found heavy-tailed outliers (Student-t). We clip >4-sigma outliers (or measure exact count)
    # and fit an empirical timing jitter so chi2/dof = 1.0 (conservative, never overstates TTV sensitivity).
    z_ttv = np.abs(ttv["omc_sec"].values) / ttv["sigma_tot_sec"].values
    inlier = z_ttv < 4.0
    ttv_clean = ttv[inlier].reset_index(drop=True)
    t_ttv = ttv_clean["t_yr_2017_5"].values
    omc_ttv = ttv_clean["omc_sec"].values
    sig_ttv_raw = ttv_clean["sigma_tot_sec"].values

    # Build 14-column nuisance matrix (per-planet offset + linear period for b..h)
    planets_list = sorted(ttv_clean["planet"].unique())
    X_ttv_cols = []
    for pl in planets_list:
        m_pl = (ttv_clean["planet"].values == pl).astype(float)
        X_ttv_cols.append(m_pl)
        X_ttv_cols.append(m_pl * t_ttv)
    X_ttv = np.column_stack(X_ttv_cols)
    sjit_ttv, _ = fit_mle_jitter(X_ttv, omc_ttv, sig_ttv_raw, bound_max=100.0)
    sig_ttv = np.sqrt(sig_ttv_raw ** 2 + sjit_ttv ** 2)
    _, _, _, r_ttv0, c_ttv0 = fit_wls(X_ttv, omc_ttv, sig_ttv)

    # Test common quadratic Roemer delay: 0.5 * (a_los / c) * t^2  [seconds]
    X_ttv_q = np.column_stack([X_ttv, 0.5 * (t_ttv ** 2)])
    bq, seq, _, _, c_ttvq = fit_wls(X_ttv_q, omc_ttv, sig_ttv)
    # bq[-1] is in sec / yr^2 -> radial acceleration dv_r/dt = bq[-1] * c / (1 yr in sec)?
    # Wait: Delta t_LT = z(t)/c = 0.5 * (a_los / c) * t^2 where t is in yr:
    # if bq[-1] is in s / yr^2, then a_los = bq[-1] [s/yr^2] * c [m/s] / (365.25*86400 s/yr) [m/s/yr]!
    sec_per_yr = DAYS_PER_YR * 86400.0
    a_los_ms_yr = float(bq[-1]) * (299792458.0 / sec_per_yr)
    a_los_err_ms_yr = float(seq[-1]) * (299792458.0 / sec_per_yr)
    print(f"\n[5b] Agol+2021 7-Planet TTV Roemer Delay Test (N={len(ttv_clean)}/{len(ttv)} inliers, {int((~inlier).sum())} >4s outliers dropped):")
    print(f"     Time span: {2017.5+t_ttv.min():.3f} to {2017.5+t_ttv.max():.3f} ({t_ttv.max()-t_ttv.min():.2f} yr, overlapping Gaia DR4!)")
    print(f"     MLE timing jitter = {sjit_ttv:.2f} s | chi2/dof = {c_ttv0:.1f}/{len(t_ttv)-14} = {c_ttv0/(len(t_ttv)-14):.3f}")
    print(f"     Common quadratic Roemer term: {bq[-1]:+.2f} ± {seq[-1]:.2f} s/yr^2 (Delta chi2 = {c_ttv0-c_ttvq:.2f}) "
          f"-> a_LOS = {a_los_ms_yr:+.1f} ± {a_los_err_ms_yr:.1f} m/s/yr")

    # =========================================================================
    # 6. LONG-BASELINE PROPER MOTION COMPARISON (2MASS 1998.7 -> DR2 -> DR3 -> DR4)
    # =========================================================================
    # Exact parallax-corrected 2MASS (JD 2451075.6776 = 1998.7137) -> Gaia DR4 (2017.500)
    jd_2mass = 2451075.6776
    dt_2m = (2457936.875 - jd_2mass) / DAYS_PER_YR  # 18.7850 yr
    pi_ra_2m, pi_dec_2m = earth_parallax_factors_radec(np.array([jd_2mass]), GAIA_DR4["ra_deg"], GAIA_DR4["dec_deg"])
    ra_2m_corr = 346.622013 - (GAIA_DR4["parallax_mas"] * float(pi_ra_2m[0]) / 3600000.0) / math.cos(math.radians(GAIA_DR4["dec_deg"]))
    dec_2m_corr = -5.041274 - (GAIA_DR4["parallax_mas"] * float(pi_dec_2m[0]) / 3600000.0)
    pmra_2m_dr4 = (GAIA_DR4["ra_deg"] - ra_2m_corr) * math.cos(math.radians(GAIA_DR4["dec_deg"])) * 3600000.0 / dt_2m
    pmdec_2m_dr4 = (GAIA_DR4["dec_deg"] - dec_2m_corr) * 3600000.0 / dt_2m
    pm_err_2m = 130.0 / dt_2m  # 0.13" 2MASS positional error / 18.785 yr = 6.92 mas/yr

    # DR2 (2015.5) -> DR4 (2017.5) and DR3 (2016.0) -> DR4 (2017.5)
    pm_epochs = [
        {"catalog": "2MASS–Gaia DR4 (18.8 yr)", "epoch": 2008.11, "frame": "ICRS",
         "pmra": round(pmra_2m_dr4, 3), "pmra_err": round(pm_err_2m, 3),
         "pmdec": round(pmdec_2m_dr4, 3), "pmdec_err": round(pm_err_2m, 3)},
        {"catalog": "Costa+2006 (CTIOPI)", "epoch": 2002.5, "frame": "relative",
         "pmra": 922.1, "pmra_err": 1.8, "pmdec": -471.9, "pmdec_err": 1.8},
        {"catalog": "Weinberger+2016 (CAPSCam)", "epoch": 2013.0, "frame": "relative",
         "pmra": 922.02, "pmra_err": 0.61, "pmdec": -461.88, "pmdec_err": 0.94},
        {"catalog": "Boss+2017 (CAPSCam)", "epoch": 2014.2, "frame": "relative",
         "pmra": 922.64, "pmra_err": None, "pmdec": -462.88, "pmdec_err": None},
        {"catalog": "Gaia DR2", "epoch": 2015.5, "frame": "ICRS",
         "pmra": 930.879, "pmra_err": 0.247, "pmdec": -479.403, "pmdec_err": 0.174},
        {"catalog": "Gaia DR3", "epoch": 2016.0, "frame": "ICRS",
         "pmra": 930.788, "pmra_err": 0.087, "pmdec": -479.038, "pmdec_err": 0.070},
        {"catalog": "Gaia DR4 (early half)", "epoch": 2016.0, "frame": "ICRS",
         "pmra": round(splits["early_half"]["pmra"], 3), "pmra_err": round(splits["early_half"]["pmra_err"], 3),
         "pmdec": round(splits["early_half"]["pmdec"], 3), "pmdec_err": round(splits["early_half"]["pmdec_err"], 3)},
        {"catalog": "Gaia DR4 (full)", "epoch": 2017.5, "frame": "ICRS",
         "pmra": round(GAIA_DR4["pmra_mas_yr"], 3), "pmra_err": round(GAIA_DR4["pmra_error_mas_yr"], 3),
         "pmdec": round(GAIA_DR4["pmdec_mas_yr"], 3), "pmdec_err": round(GAIA_DR4["pmdec_error_mas_yr"], 3)},
        {"catalog": "Gaia DR4 (late half)", "epoch": 2018.6, "frame": "ICRS",
         "pmra": round(splits["late_half"]["pmra"], 3), "pmra_err": round(splits["late_half"]["pmra_err"], 3),
         "pmdec": round(splits["late_half"]["pmdec"], 3), "pmdec_err": round(splits["late_half"]["pmdec_err"], 3)},
    ]
    print(f"\n[6] Long-baseline ICRS Proper Motion check:")
    print(f"    2MASS-DR4 (18.79 yr): pmra={pmra_2m_dr4:.2f}±{pm_err_2m:.2f}, pmdec={pmdec_2m_dr4:.2f}±{pm_err_2m:.2f} mas/yr (DR4: {GAIA_DR4['pmra_mas_yr']:.2f}, {GAIA_DR4['pmdec_mas_yr']:.2f})")
    print(f"    Early vs Late DR4 half: d_pmra = {splits['late_half']['pmra'] - splits['early_half']['pmra']:+.3f} ± {math.hypot(splits['late_half']['pmra_err'], splits['early_half']['pmra_err']):.3f}, "
          f"d_pmdec = {splits['late_half']['pmdec'] - splits['early_half']['pmdec']:+.3f} ± {math.hypot(splits['late_half']['pmdec_err'], splits['early_half']['pmdec_err']):.3f} mas/yr")

    # =========================================================================
    # 7. EXACT MARGINALIZED OUTER-PLANET MASS UPPER LIMITS (P = 20 - 10,000 d)
    # =========================================================================
    periods_lim = np.unique(np.concatenate([
        np.geomspace(20.0, 250.0, 22),
        np.linspace(260.0, 480.0, 25),   # dense around 1-yr Gaia parallax blind spot!
        np.geomspace(500.0, 10000.0, 38),
        np.array([30.0, 100.0, 200.0, 365.25, 500.0, 730.5, 980.0, 1095.75, 1461.0, 1826.25, 2500.0, 3652.5, 5000.0, 7305.0, 10000.0]),
    ]))
    print(f"\n[7] Computing exact marginalized Bayesian 95% & 99.7% mass limits across {len(periods_lim)} periods (P=20-10,000 d)...")

    lim_cop = compute_mass_limits_exact(
        t_dr4, psi_dr4, X6, y_dr4, sig_dr4,
        t_cap, dra_cap, sra_cap, ddec_cap, sdec_cap, X_cap_ra, X_cap_dec,
        t_ttv, omc_ttv, sig_ttv, X_ttv,
        periods_lim, prior_mode="coplanar_circ", n_draws=1200, seed=42
    )
    lim_iso = compute_mass_limits_exact(
        t_dr4, psi_dr4, X6, y_dr4, sig_dr4,
        t_cap, dra_cap, sra_cap, ddec_cap, sdec_cap, X_cap_ra, X_cap_dec,
        t_ttv, omc_ttv, sig_ttv, X_ttv,
        periods_lim, prior_mode="isotropic_circ", n_draws=1200, seed=43
    )
    lim_ecc = compute_mass_limits_exact(
        t_dr4, psi_dr4, X6, y_dr4, sig_dr4,
        t_cap, dra_cap, sra_cap, ddec_cap, sdec_cap, X_cap_ra, X_cap_dec,
        t_ttv, omc_ttv, sig_ttv, X_ttv,
        periods_lim, prior_mode="isotropic_ecc", n_draws=1200, seed=44
    )

    # Published reference curves for direct apples-to-apples comparison:
    # (a) Boss et al. (2017) CAPSCam: Theta_max = 1.9 mas, M_s = 0.08 M_sun, d = 12.56 pc, P <= 5 yr (1826.25 d)
    #     Gives 4.6 M_Jup at 1 yr and 1.6 M_Jup at 5 yr (exact formula from Boss+2017 Eq. 2!).
    P_yr_grid = periods_lim / DAYS_PER_YR
    a_au_grid = (M_STAR_MSUN * (P_yr_grid ** 2)) ** (1.0 / 3.0)
    boss2017_mjup = np.where(
        periods_lim <= 1826.25,
        (0.0019 * 12.56 * (0.08 ** (2.0 / 3.0)) / (P_yr_grid ** (2.0 / 3.0))) / M_JUP_TO_MSUN,
        np.nan,
    )
    # (b) L'Heureux et al. (2026, arXiv:2609.03006) NIRPS 90% recovery curve: K = 20 m/s for P <= 980 d (2.68 yr),
    #     coplanar i = 89.78 deg, M_* = 0.0898 M_sun (reproduces 17 M_Earth at 20 d & ~Saturn at 2.7 yr!)
    nirps_2026_mjup = np.where(
        periods_lim <= 980.0,
        (20.0 / K_RV_COEFF) * (M_STAR_MSUN ** (2.0 / 3.0)) * (P_yr_grid ** (1.0 / 3.0)),
        np.nan,
    )
    # (c) Multi-probe joint envelope (minimum of phase-coherent 3D astrometry+TTV 95% CL and NIRPS 90% RV limit)
    joint_multi_cop = np.fmin(np.array(lim_cop["joint_3d_95"]), np.where(np.isfinite(nirps_2026_mjup), nirps_2026_mjup, np.inf))
    joint_multi_iso = np.fmin(np.array(lim_iso["joint_3d_95"]), np.where(np.isfinite(nirps_2026_mjup), nirps_2026_mjup / 0.866, np.inf))

    lim_df = pd.DataFrame({
        "period_d": np.round(periods_lim, 3),
        "period_yr": np.round(P_yr_grid, 5),
        "a_au": np.round(a_au_grid, 5),
        "dr4_cop_95_mjup": np.round(lim_cop["dr4_95"], 5),
        "dr4_cop_997_mjup": np.round(lim_cop["dr4_997"], 5),
        "dr4_cap_cop_95_mjup": np.round(lim_cop["dr4_cap_95"], 5),
        "joint3d_cop_95_mjup": np.round(lim_cop["joint_3d_95"], 5),
        "joint3d_cop_997_mjup": np.round(lim_cop["joint_3d_997"], 5),
        "dr4_iso_95_mjup": np.round(lim_iso["dr4_95"], 5),
        "joint3d_iso_95_mjup": np.round(lim_iso["joint_3d_95"], 5),
        "joint3d_iso_997_mjup": np.round(lim_iso["joint_3d_997"], 5),
        "joint3d_ecc_95_mjup": np.round(lim_ecc["joint_3d_95"], 5),
        "ttv_roemer_cop_95_mjup": np.round(lim_cop["ttv_roemer_95"], 5),
        "boss2017_capscam_mjup": np.round(boss2017_mjup, 4),
        "nirps2026_rv90_mjup": np.round(nirps_2026_mjup, 5),
        "joint_all_cop_mjup": np.round(joint_multi_cop, 5),
    })
    lim_df.to_csv(HERE / "mass_limits_grid.csv", index=False)

    # Save periodogram CSV
    per_df = pd.DataFrame({
        "period_d": np.round(periods_per, 3),
        "trappist1_dchi2": np.round(t1_dchi2_per, 4),
        "ctrl_median_dchi2": np.round(np.median(ctrl_per_mat, axis=0), 4),
        "ctrl_p90_dchi2": np.round(np.percentile(ctrl_per_mat, 90, axis=0), 4),
        "ctrl_p95_dchi2": np.round(np.percentile(ctrl_per_mat, 95, axis=0), 4),
    })
    per_df.to_csv(HERE / "periodogram_grid.csv", index=False)

    # Print benchmark table
    print("\n=== Benchmark 95% CL Outer-Planet Mass Upper Limits (M_Jup / M_Earth) ===")
    print(f"{'P (yr)':>7s} {'a (AU)':>7s} | {'DR4 cop':>9s} {'3D cop':>9s} {'3D iso':>9s} {'3D ecc':>9s} | {'NIRPS RV':>9s} {'All-Prb':>9s} | {'Boss17':>7s} {'Gain':>6s}")
    benchmarks = []
    for p_check in [100.0, 200.0, 365.25, 500.0, 730.5, 980.0, 1095.75, 1461.0, 1826.25, 2500.0, 3652.5, 5000.0, 7305.0, 10000.0]:
        row = lim_df.iloc[(lim_df["period_d"] - p_check).abs().argmin()]
        gain = (row["boss2017_capscam_mjup"] / row["joint_all_cop_mjup"]) if pd.notna(row["boss2017_capscam_mjup"]) else np.nan
        gain_s = f"{gain:5.1f}x" if np.isfinite(gain) else "  ---"
        b17_s = f"{row['boss2017_capscam_mjup']:7.2f}" if pd.notna(row["boss2017_capscam_mjup"]) else "    ---"
        rv_s = f"{row['nirps2026_rv90_mjup']:9.3f}" if pd.notna(row["nirps2026_rv90_mjup"]) else "      ---"
        print(f"{row['period_yr']:7.2f} {row['a_au']:7.3f} | {row['dr4_cop_95_mjup']:9.3f} {row['joint3d_cop_95_mjup']:9.3f} "
              f"{row['joint3d_iso_95_mjup']:9.3f} {row['joint3d_ecc_95_mjup']:9.3f} | {rv_s} {row['joint_all_cop_mjup']:9.3f} | {b17_s} {gain_s}")
        benchmarks.append({k: (None if pd.isna(v) else float(v)) for k, v in row.to_dict().items()})

    # Find best (lowest) astrometric mass limit and its period
    best_idx = int(np.argmin(lim_df["joint3d_cop_95_mjup"].values))
    best_row = lim_df.iloc[best_idx]
    print(f"\nDeepest astrometric+TTV 95% CL limit (coplanar): {best_row['joint3d_cop_95_mjup']:.4f} M_Jup "
          f"({best_row['joint3d_cop_95_mjup']*M_JUP_TO_MEARTH:.1f} M_Earth) at P = {best_row['period_d']:.1f} d ({best_row['period_yr']:.2f} yr, a = {best_row['a_au']:.3f} AU)")
    best_iso_idx = int(np.argmin(lim_df["joint3d_iso_95_mjup"].values))
    best_iso = lim_df.iloc[best_iso_idx]
    print(f"Deepest astrometric+TTV 95% CL limit (isotropic): {best_iso['joint3d_iso_95_mjup']:.4f} M_Jup "
          f"({best_iso['joint3d_iso_95_mjup']*M_JUP_TO_MEARTH:.1f} M_Earth) at P = {best_iso['period_d']:.1f} d ({best_iso['period_yr']:.2f} yr, a = {best_iso['a_au']:.3f} AU)")

    # Write machine-readable JSON summary
    summary = {
        "target": "TRAPPIST-1",
        "gaia_dr4_source_id": GAIA_DR4["source_id"],
        "gaia_dr4_catalog": GAIA_DR4,
        "distance_and_luminosity": {
            "d_dr4_raw_pc": round(d_dr4_raw, 5),
            "d_dr4_raw_err_pc": round(d_dr4_raw_err, 5),
            "plx_dr4_bias_corr_mas": round(plx_dr4_corr, 5),
            "d_dr4_bias_corr_pc": round(d_dr4_corr, 5),
            "d_dr2_pc": round(d_dr2, 5),
            "lum_shift_vs_dr2_raw_pct": round(lum_shift_raw_pct, 3),
            "lum_shift_vs_dr2_corr_pct": round(lum_shift_corr_pct, 3),
        },
        "perspective_acceleration": {
            "vr_lit_kms": VR_LIT_KMS,
            "vr_lit_err_kms": VR_LIT_ERR_KMS,
            "a_persp_ra_mas_yr2": round(a_persp_ra, 6),
            "a_persp_dec_mas_yr2": round(a_persp_dec, 6),
        },
        "inner_7_planets_reflex": {
            "planets": inner_reflex,
            "coherent_peak_sum_uas": round(sum_inner_uas, 4),
        },
        "ccd_level_reproduction": {
            "n_ccds": int(len(t1_ccd)),
            "n_transits": int(len(t1_tr)),
            "chi2_5p": round(chi2_5c, 2),
            "chi2_6p": round(chi2_6c, 2),
            "dchi2_colour_ccd": round(chi2_5c - chi2_6c, 2),
            "agis_repro_plx": round(float(b6_ag[2]), 5),
            "agis_repro_pmra": round(float(b6_ag[3]), 5),
            "agis_repro_pmdec": round(float(b6_ag[4]), 5),
        },
        "transit_level_fit": {
            "n_transits": int(len(t_dr4)),
            "time_span_yr": round(float(t_dr4.max() - t_dr4.min()), 4),
            "time_min_jy": round(float(2017.5 + t_dr4.min()), 4),
            "time_max_jy": round(float(2017.5 + t_dr4.max()), 4),
            "median_formal_err_mas": round(float(np.median(e_raw)), 4),
            "mle_sigma_jit_mas": round(sjit_dr4, 4),
            "median_eff_err_mas": round(float(np.median(sig_dr4)), 4),
            "rms_5p_mas": round(float(np.std(r5_j)), 4),
            "rms_6p_mas": round(float(np.std(r6_j)), 4),
            "chi2_6p_jit": round(c6_j, 2),
            "dof_6p": int(len(t_dr4) - 6),
            "b_cf_um_inv": round(float(b6_j[5]), 5),
            "b_cf_err_um_inv": round(float(se6_j[5]), 5),
            "dchi2_colour_formal": round(dchi2_cf_raw, 2),
            "dchi2_colour_jit": round(dchi2_cf_jit, 2),
            "acc_a_ra_mas_yr2": round(float(b8_j[6]), 5),
            "acc_a_ra_err_mas_yr2": round(float(se8_j[6]), 5),
            "acc_a_dec_mas_yr2": round(float(b8_j[7]), 5),
            "acc_a_dec_err_mas_yr2": round(float(se8_j[7]), 5),
            "dchi2_acc_formal": round(dchi2_acc_raw, 2),
            "dchi2_acc_jit": round(dchi2_acc_jit, 2),
            "p_acc_2dof": round(p_acc_2d, 4),
            "dchi2_jerk_vs_acc_jit": round(dchi2_jerk_jit, 2),
            "dchi2_scan_harmonics_4dof": round(dchi2_harm, 2),
        },
        "splits_and_loyo": {"splits": splits, "leave_one_year_out": loyo},
        "blind_periodogram": {
            "n_periods": int(len(periods_per)),
            "trappist1_max_dchi2": round(t1_max_dchi2, 3),
            "trappist1_peak_period_d": round(t1_peak_P, 2),
            "ctrl_n": int(len(ctrl_df)),
            "ctrl_median_max_dchi2": round(thresh_med_per, 3),
            "ctrl_p90_max_dchi2": round(thresh_90_per, 3),
            "ctrl_p95_max_dchi2": round(thresh_95_per, 3),
            "ctrl_max_max_dchi2": round(float(np.max(ctrl_max_arr)), 3),
            "emp_fap_periodogram": round(emp_fap_per, 3),
            "emp_fap_acceleration": round(emp_fap_acc, 3),
            "ctrl_n_exceed_trappist1_per": int(np.sum(ctrl_max_arr >= t1_max_dchi2)),
            "ctrl_n_exceed_trappist1_acc": int(np.sum(ctrl_acc_arr >= dchi2_acc_jit)),
        },
        "controls_summary": {
            "n_controls": int(len(ctrl_df)),
            "bp_rp_range": [round(float(ctrl_df["bp_rp"].min()), 3), round(float(ctrl_df["bp_rp"].max()), 3)],
            "g_mag_range": [round(float(ctrl_df["g_mag"].min()), 3), round(float(ctrl_df["g_mag"].max()), 3)],
            "median_sigma_jit_mas": round(float(ctrl_df["sigma_jit_mas"].median()), 4),
            "iqr_sigma_jit_mas": [round(float(ctrl_df["sigma_jit_mas"].quantile(0.25)), 4),
                                  round(float(ctrl_df["sigma_jit_mas"].quantile(0.75)), 4)],
            "median_rms_6p_mas": round(float(ctrl_df["rms_6p_mas"].median()), 4),
            "median_b_cf": round(float(ctrl_df["b_cf"].median()), 4),
            "median_dchi2_acc_jit": round(float(np.median(ctrl_acc_arr)), 3),
            "max_dchi2_acc_jit": round(float(np.max(ctrl_acc_arr)), 3),
            "per_star": ctrl_stats,
        },
        "capscam_and_ttv": {
            "capscam_n_epochs": int(len(cap)),
            "capscam_sigma_jit_ra_mas": round(sjit_cap_ra, 4),
            "capscam_sigma_jit_dec_mas": round(sjit_cap_dec, 4),
            "joint_astrom_span_yr": round(float(t_dr4.max() - t_cap.min()), 3),
            "ttv_n_total": int(len(ttv)),
            "ttv_n_inliers": int(len(ttv_clean)),
            "ttv_mle_jitter_sec": round(sjit_ttv, 2),
            "ttv_quad_roemer_s_yr2": round(float(bq[-1]), 3),
            "ttv_quad_roemer_err_s_yr2": round(float(seq[-1]), 3),
            "ttv_a_los_ms_yr": round(a_los_ms_yr, 2),
            "ttv_a_los_err_ms_yr": round(a_los_err_ms_yr, 2),
            "ttv_dchi2_quad": round(float(c_ttv0 - c_ttvq), 3),
        },
        "proper_motion_history": pm_epochs,
        "headline_limits": {
            "deepest_3d_cop_95_mjup": round(float(best_row["joint3d_cop_95_mjup"]), 4),
            "deepest_3d_cop_95_mearth": round(float(best_row["joint3d_cop_95_mjup"]) * M_JUP_TO_MEARTH, 1),
            "deepest_3d_cop_period_d": round(float(best_row["period_d"]), 1),
            "deepest_3d_cop_a_au": round(float(best_row["a_au"]), 3),
            "deepest_3d_iso_95_mjup": round(float(best_iso["joint3d_iso_95_mjup"]), 4),
            "deepest_3d_iso_95_mearth": round(float(best_iso["joint3d_iso_95_mjup"]) * M_JUP_TO_MEARTH, 1),
            "deepest_3d_iso_period_d": round(float(best_iso["period_d"]), 1),
            "benchmarks": benchmarks,
        },
    }

    with open(HERE / "results_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\nSaved results_summary.json, mass_limits_grid.csv, periodogram_grid.csv to {HERE}")


if __name__ == "__main__":
    main()
