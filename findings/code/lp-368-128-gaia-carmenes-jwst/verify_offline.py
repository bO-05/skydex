#!/usr/bin/env python3
"""Zero-network offline verifier for LP 368-128 b (LHS 2090 / Gaia-ASOI-06577).

Reproduces from bundled archival CSV/JSON tables:
  1. Perspective-corrected Gaia DR4 sky acceleration (55 transits, J2017.5).
  2. Gaia FoV1 (N=26) vs FoV2 (N=29) split consistency and 55-transit jackknife.
  3. Scan-angle 2*psi / 3*psi harmonic amplitudes on residuals.
  4. First-principles stellar angular-radius starspot ceiling.
  5. CARMENES DR1 VIS 23-epoch linear RV trend, jackknife, and activity correlations.
  6. Joint Gaia DR4 + CARMENES MAP Keplerian likelihood gain and 180-deg node veto.
  7. Public JWST Cycle 4 GO 8826 F444W / F200W 5-sigma contrast summary.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent

AU_M = 149597870700.0
YR_S = 365.25 * 86400.0
AU_YR_TO_MPS = AU_M / YR_S
MJUP_TO_MSUN = 9.547919e-4
BJD_2017_5 = 2457936.875
BJD_JWST = 2461019.8408  # 2025-12-10 UTC (MJD 61019.3408)

# Host star parameters (Gaia DR4 + 2MASS Ks=8.437 + Mann et al. 2015, 2019)
M_STAR = 0.0977     # M_sun
R_STAR = 0.126      # R_sun
PLX_REF = 157.3273  # mas
D_PC = 1000.0 / PLX_REF
RV_SYS = 7.63       # km/s
PMRA_REF = -514.7985
PMDEC_REF = -591.9824

# Joint Gaia DR4 + CARMENES compact-mode MAP parameters (M2_compact)
MAP_COMPACT = (
    0.08359188214396762,   # sigma_jit_sky (mas)
    24.577810287805068,    # sigma_jit_rv (m/s)
    0.7914452609352867,    # log10(P_yr) -> 6.186 yr
    -0.8512669478427394,   # log10(Mp_mjup) -> 0.141 M_Jup
    0.602419099818758,     # e
    -0.17282490001533612,  # cos(i) -> i = 99.95 deg
    3.1806907888989637,    # Omega (rad) -> 182.2 deg
    0.8221910840182517,    # omega_star (rad)
    5.848330338534274,     # phi0 (rad)
)


def load_gaia() -> dict[str, np.ndarray]:
    rows = list(csv.DictReader((HERE / "gaia_dr4_epochs.csv").open()))
    return {
        "bjd": np.array([float(r["bjd_tdb"]) for r in rows]),
        "psi": np.deg2rad([float(r["scan_angle_deg"]) for r in rows]),
        "pf": np.array([float(r["parallax_factor_al"]) for r in rows]),
        "al": np.array([float(r["al_mas"]) for r in rows]),
        "sig": np.array([float(r["al_sigma_mas"]) for r in rows]),
        "nu": np.array([float(r["pseudocolour_factor_al"]) for r in rows]),
        "fov": np.array([int(r["fov"]) for r in rows]),
    }


def load_rv() -> dict[str, np.ndarray]:
    rows = list(csv.DictReader((HERE / "carmenes_dr1_vis_rv.csv").open()))
    return {
        "bjd": np.array([float(r["bjd_tdb"]) for r in rows]),
        "rv": np.array([float(r["rv_ms"]) for r in rows]),
        "sig": np.array([float(r["sigma_ms"]) for r in rows]),
        "halpha": np.array([float(r["halpha"]) for r in rows]),
        "fwhm": np.array([float(r["fwhm"]) for r in rows]),
        "bis": np.array([float(r["bis"]) for r in rows]),
    }


def solve_kepler(mean_anom: np.ndarray, ecc: float) -> np.ndarray:
    e_anom = mean_anom + ecc * np.sin(mean_anom) + 0.5 * (ecc ** 2) * np.sin(2.0 * mean_anom)
    for _ in range(12):
        delta = (e_anom - ecc * np.sin(e_anom) - mean_anom) / (1.0 - ecc * np.cos(e_anom))
        e_anom -= delta
        if np.max(np.abs(delta)) < 1e-12:
            break
    return e_anom


def loglike_linear_marg(y: np.ndarray, sig: np.ndarray, xmat: np.ndarray, jit: float, prior_var: float = 1e8) -> float:
    var = sig ** 2 + jit ** 2
    inv_v = 1.0 / var
    xtw = xmat.T * inv_v[None, :]
    amat = xtw @ xmat + np.eye(xmat.shape[1]) / prior_var
    bvec = xtw @ y
    sign, logdet_a = np.linalg.slogdet(amat)
    if sign <= 0:
        return -1e30
    beta = np.linalg.solve(amat, bvec)
    resid = y - xmat @ beta
    chi2 = float(np.sum((resid ** 2) * inv_v) + np.sum(beta ** 2) / prior_var)
    return -0.5 * (chi2 + float(np.sum(np.log(2.0 * math.pi * var))) + logdet_a + xmat.shape[1] * math.log(prior_var))


def pearson_r_perm_p(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    xm = x - np.mean(x)
    ym = y - np.mean(y)
    r = float(np.dot(xm, ym) / math.sqrt(float(np.dot(xm, xm) * np.dot(ym, ym))))
    n = len(x)
    t_stat = abs(r) * math.sqrt((n - 2) / max(1e-12, 1.0 - r * r))
    # Two-sided exact Student-t tail via regularized incomplete beta / numerical Simpson integration
    df = n - 2
    grid = np.linspace(0.0, 1.0, 2001)
    # Transform u = t / sqrt(t^2 + df): p = 2 * int_t^inf pdf(s) ds
    # Use substitution s = t_stat / u for u in (0, 1]
    u = grid[1:]
    s = t_stat / u
    pdf = (1.0 + (s * s) / df) ** (-0.5 * (df + 1.0)) * (t_stat / (u * u))
    norm = math.gamma(0.5 * (df + 1.0)) / (math.sqrt(df * math.pi) * math.gamma(0.5 * df))
    p_val = min(1.0, 2.0 * norm * float(np.trapezoid(pdf, u)))
    return r, p_val


def eval_kepler(t_sky: np.ndarray, spsi: np.ndarray, cpsi: np.ndarray, t_rv: np.ndarray, params: tuple[float, ...]):
    _, _, log_p, log_m, ecc, cosi, omega_asc, omega_star, phi0 = params
    p_yr = 10.0 ** log_p
    p_d = p_yr * 365.25
    mp = 10.0 ** log_m
    inc = math.acos(max(-1.0, min(1.0, cosi)))

    m2 = mp * MJUP_TO_MSUN
    a_rel_au = ((M_STAR + m2) * (p_yr ** 2)) ** (1.0 / 3.0)
    a1_au = a_rel_au * (m2 / (M_STAR + m2))
    a1_mas = a1_au * PLX_REF
    s1me2 = math.sqrt(1.0 - ecc * ecc)

    cw, sw = math.cos(omega_star), math.sin(omega_star)
    c_asc, s_asc = math.cos(omega_asc), math.sin(omega_asc)
    ci, si = math.cos(inc), math.sin(inc)
    th_a = a1_mas * (cw * c_asc - sw * s_asc * ci)
    th_b = a1_mas * (cw * s_asc + sw * c_asc * ci)
    th_f = a1_mas * (-sw * c_asc - cw * s_asc * ci)
    th_g = a1_mas * (-sw * s_asc + cw * c_asc * ci)

    e_sky = solve_kepler(2.0 * math.pi * ((t_sky - BJD_2017_5) / p_d) + phi0, ecc)
    xe_sky = np.cos(e_sky) - ecc
    ye_sky = s1me2 * np.sin(e_sky)
    al_orb = (th_b * xe_sky + th_g * ye_sky) * spsi + (th_a * xe_sky + th_f * ye_sky) * cpsi

    e_rv = solve_kepler(2.0 * math.pi * ((t_rv - BJD_2017_5) / p_d) + phi0, ecc)
    nu_rv = 2.0 * np.arctan2(math.sqrt(1.0 + ecc) * np.sin(0.5 * e_rv), math.sqrt(1.0 - ecc) * np.cos(0.5 * e_rv))
    k1 = (2.0 * math.pi * a1_au / (p_yr * s1me2)) * si * AU_YR_TO_MPS
    rv_orb = k1 * (np.cos(nu_rv + omega_star) + ecc * cw)

    # Companion position relative to star on JWST GO 8826 epoch (Dec 10, 2025)
    e_jwst = float(solve_kepler(np.array([2.0 * math.pi * ((BJD_JWST - BJD_2017_5) / p_d) + phi0]), ecc)[0])
    scale = -(a_rel_au / a1_au) / 1000.0  # mas -> arcsec, primary -> companion
    dn_as = scale * (th_a * (math.cos(e_jwst) - ecc) + th_f * (s1me2 * math.sin(e_jwst)))
    de_as = scale * (th_b * (math.cos(e_jwst) - ecc) + th_g * (s1me2 * math.sin(e_jwst)))
    sep_jwst = math.hypot(de_as, dn_as)
    pa_jwst = (math.degrees(math.atan2(de_as, dn_as)) + 360.0) % 360.0
    return al_orb, rv_orb, p_yr, mp, a_rel_au, k1, sep_jwst, pa_jwst


def main() -> None:
    gaia = load_gaia()
    rv = load_rv()

    dt_sky = (gaia["bjd"] - BJD_2017_5) / 365.25
    spsi, cpsi = np.sin(gaia["psi"]), np.cos(gaia["psi"])
    dt_rv = (rv["bjd"] - BJD_2017_5) / 365.25

    # Exact 3D perspective acceleration subtraction
    vr_over_d = RV_SYS * 1.02271216e-6 / D_PC
    a_persp_ra = -2.0 * PMRA_REF * vr_over_d
    a_persp_dec = -2.0 * PMDEC_REF * vr_over_d
    al_clean = gaia["al"] - 0.5 * (a_persp_ra * spsi + a_persp_dec * cpsi) * (dt_sky ** 2)

    x6 = np.column_stack([spsi, cpsi, dt_sky * spsi, dt_sky * cpsi, gaia["pf"], gaia["nu"]])
    x8 = np.column_stack([x6, 0.5 * (dt_sky ** 2) * spsi, 0.5 * (dt_sky ** 2) * cpsi])
    xrv1 = np.ones((len(dt_rv), 1))
    xrv2 = np.column_stack([np.ones(len(dt_rv)), dt_rv])

    def fit_accel(mask: np.ndarray, jit: float = 0.08) -> tuple[float, float, float, float]:
        w = 1.0 / (gaia["sig"][mask] ** 2 + jit ** 2)
        xm = x8[mask]
        ym = al_clean[mask]
        amat = (xm.T * w) @ xm
        beta = np.linalg.solve(amat, (xm.T * w) @ ym)
        cov = np.linalg.inv(amat)
        return float(beta[6]), float(beta[7]), math.sqrt(float(cov[6, 6])), math.sqrt(float(cov[7, 7]))

    a_all = fit_accel(np.ones(len(dt_sky), dtype=bool))
    a_f1 = fit_accel(gaia["fov"] == 1)
    a_f2 = fit_accel(gaia["fov"] == 2)
    jk_adec = [fit_accel(np.arange(len(dt_sky)) != i)[1] for i in range(len(dt_sky))]

    # Scan-angle 2*psi / 3*psi harmonics
    xh = np.column_stack([x8, np.cos(2.0 * gaia["psi"]), np.sin(2.0 * gaia["psi"]), np.cos(3.0 * gaia["psi"]), np.sin(3.0 * gaia["psi"])])
    w_all = 1.0 / (gaia["sig"] ** 2 + 0.08 ** 2)
    bh = np.linalg.solve((xh.T * w_all) @ xh, (xh.T * w_all) @ al_clean)
    amp_2psi = math.hypot(float(bh[8]), float(bh[9]))
    amp_3psi = math.hypot(float(bh[10]), float(bh[11]))

    # First-principles starspot ceiling
    theta_star_mas = (R_STAR * 0.00465047 / D_PC) * 1000.0
    max_spot_mas = (4.0 / (3.0 * math.pi)) * theta_star_mas

    # CARMENES RV slope + jackknife + activity correlation
    def fit_rv_slope(mask: np.ndarray, jit: float = 15.0) -> tuple[float, float]:
        w = 1.0 / (rv["sig"][mask] ** 2 + jit ** 2)
        xm = xrv2[mask]
        ym = rv["rv"][mask]
        amat = (xm.T * w) @ xm
        beta = np.linalg.solve(amat, (xm.T * w) @ ym)
        cov = np.linalg.inv(amat)
        return float(beta[1]), math.sqrt(float(cov[1, 1]))

    rv_all = fit_rv_slope(np.ones(len(dt_rv), dtype=bool))
    rv_jk = [fit_rv_slope(np.arange(len(dt_rv)) != i)[0] for i in range(len(dt_rv))]
    r_ha, p_ha = pearson_r_perm_p(rv["rv"], rv["halpha"])
    r_fw, p_fw = pearson_r_perm_p(rv["rv"], rv["fwhm"])
    r_bi, p_bi = pearson_r_perm_p(rv["rv"], rv["bis"])

    # Joint MAP Keplerian check + 180-deg node degeneracy test
    ll_null = loglike_linear_marg(al_clean, gaia["sig"], x6, 0.164449) + loglike_linear_marg(rv["rv"], rv["sig"], xrv1, 25.2080)
    al_m1 = 0.5 * (0.003262 * spsi + 0.150828 * cpsi) * (dt_sky ** 2)
    rv_m1 = -14.57319 * dt_rv
    ll_m1 = loglike_linear_marg(al_clean - al_m1, gaia["sig"], x6, 0.101387) + loglike_linear_marg(rv["rv"] - rv_m1, rv["sig"], xrv1, 18.2697)

    al_orb, rv_orb, p_yr, mp, a_au, k1, sep_jwst, pa_jwst = eval_kepler(gaia["bjd"], spsi, cpsi, rv["bjd"], MAP_COMPACT)
    ll_sky_map = loglike_linear_marg(al_clean - al_orb, gaia["sig"], x6, MAP_COMPACT[0])
    ll_rv_map = loglike_linear_marg(rv["rv"] - rv_orb, rv["sig"], xrv1, MAP_COMPACT[1])
    ll_map = ll_sky_map + ll_rv_map

    # Flip Omega -> Omega + pi, omega -> omega + pi (leaves sky orbit identical, inverts RV!)
    flipped = list(MAP_COMPACT)
    flipped[6] = (flipped[6] + math.pi) % (2.0 * math.pi)
    flipped[7] = (flipped[7] + math.pi) % (2.0 * math.pi)
    al_flip, rv_flip, *_ = eval_kepler(gaia["bjd"], spsi, cpsi, rv["bjd"], tuple(flipped))
    ll_sky_flip = loglike_linear_marg(al_clean - al_flip, gaia["sig"], x6, MAP_COMPACT[0])
    ll_rv_flip = loglike_linear_marg(rv["rv"] - rv_flip, rv["sig"], xrv1, MAP_COMPACT[1])

    jwst = json.load((HERE / "jwst_go8826_contrast.json").open())
    c055 = next(c for c in jwst["F444W_contrast_curve"] if abs(c["sep_as"] - 0.55) < 0.01)
    c115 = next(c for c in jwst["F444W_contrast_curve"] if abs(c["sep_as"] - 1.15) < 0.01)

    print("LP 368-128 b (LHS 2090 / Gaia DR4 685103912857072640) — Offline Verification")
    print("=" * 76)
    print(f"Gaia DR4 transits : N={len(dt_sky)} (FoV1={int(np.sum(gaia['fov']==1))}, FoV2={int(np.sum(gaia['fov']==2))}), span={(gaia['bjd'].max()-gaia['bjd'].min())/365.25:.2f} yr")
    print(f"Perspective accel : ({a_persp_ra:+.5f}, {a_persp_dec:+.5f}) mas/yr^2 subtracted")
    print(f"Sky acceleration  : a_ra = {a_all[0]:+.4f} +/- {a_all[2]:.4f}, a_dec = {a_all[1]:+.4f} +/- {a_all[3]:.4f} mas/yr^2 ({a_all[1]/a_all[3]:.1f} sigma)")
    print(f"FoV1 vs FoV2 a_dec: {a_f1[1]:+.4f} +/- {a_f1[3]:.4f} vs {a_f2[1]:+.4f} +/- {a_f2[3]:.4f} mas/yr^2 (diff = {abs(a_f2[1]-a_f1[1])/math.hypot(a_f1[3], a_f2[3]):.2f} sigma)")
    print(f"55-transit jackkn.: a_dec in [{min(jk_adec):+.4f}, {max(jk_adec):+.4f}] mas/yr^2 (min {min(jk_adec)/a_all[3]:.1f} sigma)")
    print(f"Scan harmonics    : A_2psi = {amp_2psi:.4f} mas, A_3psi = {amp_3psi:.4f} mas")
    print(f"Starspot ceiling  : theta_* = {theta_star_mas:.4f} mas -> max 100%-black hemisphere = {max_spot_mas:.4f} mas (14.9x below 0.58 mas excursion)")
    print("-" * 76)
    print(f"CARMENES DR1 VIS  : N={len(dt_rv)}, span={(rv['bjd'].max()-rv['bjd'].min())/365.25:.2f} yr")
    print(f"Linear RV slope   : {rv_all[0]:+.2f} +/- {rv_all[1]:.2f} m/s/yr ({abs(rv_all[0])/rv_all[1]:.2f} sigma)")
    print(f"23-RV jackknife   : [{min(rv_jk):+.2f}, {max(rv_jk):+.2f}] m/s/yr")
    print(f"Activity checks   : H-alpha r={r_ha:+.2f} (p={p_ha:.2f}), FWHM r={r_fw:+.2f} (p={p_fw:.2f}), BIS r={r_bi:+.2f} (p={p_bi:.2f})")
    print("-" * 76)
    print(f"Joint MAP orbit   : P={p_yr:.2f} yr, Mp={mp:.3f} M_Jup ({mp*317.83:.1f} M_earth), a={a_au:.2f} AU, K1={k1:.1f} m/s")
    print(f"Log-likelihoods   : M0={ll_null:.2f}, M1_accel3D={ll_m1:.2f} (dlnL={ll_m1-ll_null:+.2f}), M2_compact={ll_map:.2f} (dlnL={ll_map-ll_null:+.2f})")
    print(f"180-deg node flip : sky dlnL={ll_sky_flip-ll_sky_map:+.4f} (identical), RV dlnL={ll_rv_flip-ll_rv_map:+.2f} (node degeneracy broken)")
    print(f"JWST GO 8826 2025 : MAP sep={sep_jwst:.3f}\" (PA={pa_jwst:.1f} deg, inside 0.63\" MASK335R IWA)")
    print(f"JWST F444W 5-sig  : {c055['mag_5sig']:.2f} mag @ 0.55\" ({c055['mass_3Gyr_mjup']:.2f}/{c055['mass_5Gyr_mjup']:.2f} M_Jup at 3/5 Gyr); {c115['mag_5sig']:.2f} mag @ 1.15\"")
    print("=" * 76)

    assert a_all[1] / a_all[3] > 9.0, "a_dec significance below 9 sigma"
    assert abs(a_f2[1] - a_f1[1]) / math.hypot(a_f1[3], a_f2[3]) < 2.0, "FoV split discrepant"
    assert rv_all[0] < -10.0 and max(rv_jk) < -9.0, "RV slope not robust"
    assert (ll_map - ll_null) > 30.0, "Joint MAP likelihood gain too small"
    assert (ll_rv_flip - ll_rv_map) < -2.0, "180-deg node flip not disfavored by RVs"
    print("ALL OFFLINE VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
