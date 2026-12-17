#!/usr/bin/env python3
"""Zero-network offline verifier for GJ 1128 (L 100-115 / LHS 271 / Gaia DR4 5243594081269535872).

Reproduces from bundled Gaia DR4 archival tables:
  1. Perspective-corrected 2D sky acceleration (78 transits, J2017.5).
  2. Gaia FoV1 (N=40) vs FoV2 (N=38) consistency and 78-transit jackknife.
  3. Scan-angle 2*psi / 3*psi harmonic amplitudes on acceleration residuals.
  4. First-principles stellar angular-radius starspot veto (5.2-yr sag vs black-hemisphere limit).
  5. 27-epoch Gaia DR4 RVS radial-velocity constancy and slope bound.
  6. Marginalized likelihood gain of constant acceleration (M1) over linear motion (M0).
  7. Minimum companion mass curve M_min(r) = a_perp * r^2 / G across 2-12 AU.
"""
from __future__ import annotations

import csv
import math
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent

G_SI = 6.67430e-11
AU_M = 149597870700.0
YR_S = 365.25 * 86400.0
M_JUP_KG = 1.89813e27
BJD_2017_5 = 2457936.875

# Host star parameters (Gaia DR4 + 2MASS Ks=7.037 + Mann et al. 2015, 2019)
M_STAR = 0.1753     # M_sun
R_STAR = 0.2054     # R_sun
PLX_REF = 153.7785  # mas
D_PC = 1000.0 / PLX_REF
RV_SYS = 29.9084    # km/s
PMRA_REF = -75.6515
PMDEC_REF = 1128.6494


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


def load_rvs() -> dict[str, np.ndarray]:
    rows = list(csv.DictReader((HERE / "gaia_dr4_rvs_epochs.csv").open()))
    return {
        "yr": np.array([float(r["epoch_yr"]) - 2017.5 for r in rows]),
        "rv": np.array([float(r["radial_velocity_kms"]) for r in rows]),
        "sig": np.array([float(r["radial_velocity_error_kms"]) for r in rows]),
    }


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


def main() -> None:
    gaia = load_gaia()
    rvs = load_rvs()

    dt_yr = (gaia["bjd"] - BJD_2017_5) / 365.25
    span_yr = float((gaia["bjd"].max() - gaia["bjd"].min()) / 365.25)
    spsi, cpsi = np.sin(gaia["psi"]), np.cos(gaia["psi"])

    # Exact 3D perspective acceleration subtraction
    vr_over_d = RV_SYS * 1.02271216e-6 / D_PC
    a_persp_ra = -2.0 * PMRA_REF * vr_over_d
    a_persp_dec = -2.0 * PMDEC_REF * vr_over_d
    al_clean = gaia["al"] - 0.5 * (a_persp_ra * spsi + a_persp_dec * cpsi) * (dt_yr ** 2)

    x6 = np.column_stack([spsi, cpsi, dt_yr * spsi, dt_yr * cpsi, gaia["pf"], gaia["nu"]])
    x8 = np.column_stack([x6, 0.5 * (dt_yr ** 2) * spsi, 0.5 * (dt_yr ** 2) * cpsi])

    def fit_accel(mask: np.ndarray, jit: float = 0.064) -> tuple[float, float, float, float]:
        w = 1.0 / (gaia["sig"][mask] ** 2 + jit ** 2)
        xm = x8[mask]
        ym = al_clean[mask]
        amat = (xm.T * w) @ xm
        beta = np.linalg.solve(amat, (xm.T * w) @ ym)
        cov = np.linalg.inv(amat)
        return float(beta[6]), float(beta[7]), math.sqrt(float(cov[6, 6])), math.sqrt(float(cov[7, 7]))

    a_all = fit_accel(np.ones(len(dt_yr), dtype=bool))
    a_f1 = fit_accel(gaia["fov"] == 1)
    a_f2 = fit_accel(gaia["fov"] == 2)
    a_tan = math.hypot(a_all[0], a_all[1])
    a_tan_err = math.hypot(a_all[0] * a_all[2], a_all[1] * a_all[3]) / a_tan
    pa_deg = (math.degrees(math.atan2(a_all[0], a_all[1])) + 360.0) % 360.0
    a_perp_mps_yr = a_tan * (D_PC * 4.74047046)

    jk_mag = [math.hypot(*fit_accel(np.arange(len(dt_yr)) != i)[:2]) for i in range(len(dt_yr))]

    # Scan-angle 2*psi / 3*psi harmonics
    xh = np.column_stack([x8, np.cos(2.0 * gaia["psi"]), np.sin(2.0 * gaia["psi"]), np.cos(3.0 * gaia["psi"]), np.sin(3.0 * gaia["psi"])])
    w_all = 1.0 / (gaia["sig"] ** 2 + 0.064 ** 2)
    bh = np.linalg.solve((xh.T * w_all) @ xh, (xh.T * w_all) @ al_clean)
    amp_2psi = math.hypot(float(bh[8]), float(bh[9]))
    amp_3psi = math.hypot(float(bh[10]), float(bh[11]))

    # First-principles starspot veto
    theta_star_mas = (R_STAR * 0.00465047 / D_PC) * 1000.0
    max_spot_mas = (4.0 / (3.0 * math.pi)) * theta_star_mas
    sag_mas = 0.5 * a_tan * ((0.5 * span_yr) ** 2)
    spot_ratio = sag_mas / max_spot_mas

    # Gaia DR4 RVS 27-epoch constancy
    wr = 1.0 / (rvs["sig"] ** 2)
    rv_mean = float(np.sum(wr * rvs["rv"]) / np.sum(wr))
    rv_wrms = math.sqrt(float(np.sum(wr * (rvs["rv"] - rv_mean) ** 2) / np.sum(wr)))
    rv_chi2 = float(np.sum(wr * (rvs["rv"] - rv_mean) ** 2))
    xr = np.column_stack([np.ones(len(rvs["yr"])), rvs["yr"]])
    br = np.linalg.solve((xr.T * wr) @ xr, (xr.T * wr) @ rvs["rv"])
    cr = np.linalg.inv((xr.T * wr) @ xr)
    rv_slope, rv_slope_err = float(br[1]), math.sqrt(float(cr[1, 1]))

    # Marginalized log-likelihood comparison (optimize jitter on 1D grid)
    jgrid = np.geomspace(0.01, 0.25, 120)
    ll_m0 = max(loglike_linear_marg(al_clean, gaia["sig"], x6, float(j)) for j in jgrid)
    al_m1 = 0.5 * (a_all[0] * spsi + a_all[1] * cpsi) * (dt_yr ** 2)
    ll_m1 = max(loglike_linear_marg(al_clean - al_m1, gaia["sig"], x6, float(j)) for j in jgrid)

    # Minimum physical companion mass M_min(r) = a_perp * r^2 / G
    a_si = a_perp_mps_yr / YR_S
    m_min = {r_au: (a_si * ((r_au * AU_M) ** 2) / G_SI) / M_JUP_KG for r_au in (3.0, 5.0, 7.0, 10.0)}

    diff_ra = abs(a_f2[0] - a_f1[0]) / math.hypot(a_f1[2], a_f2[2])
    diff_dec = abs(a_f2[1] - a_f1[1]) / math.hypot(a_f1[3], a_f2[3])

    print("GJ 1128 (L 100-115 / LHS 271 / Gaia DR4 5243594081269535872) — Offline Verification")
    print("=" * 80)
    print(f"Gaia DR4 transits : N={len(dt_yr)} (FoV1={int(np.sum(gaia['fov']==1))}, FoV2={int(np.sum(gaia['fov']==2))}), span={span_yr:.2f} yr")
    print(f"Perspective accel : ({a_persp_ra:+.5f}, {a_persp_dec:+.5f}) mas/yr^2 subtracted")
    print(f"2D acceleration   : a_ra = {a_all[0]:+.4f} +/- {a_all[2]:.4f}, a_dec = {a_all[1]:+.4f} +/- {a_all[3]:.4f} mas/yr^2")
    print(f"Magnitude / PA    : a_tan = {a_tan:.4f} +/- {a_tan_err:.4f} mas/yr^2 ({a_tan/a_tan_err:.1f} sigma), a_perp = {a_perp_mps_yr:.2f} m/s/yr, PA = {pa_deg:.1f} deg")
    print(f"FoV1 vs FoV2      : ({a_f1[0]:+.4f}, {a_f1[1]:+.4f}) vs ({a_f2[0]:+.4f}, {a_f2[1]:+.4f}) mas/yr^2 (diff = {diff_ra:.2f}s RA, {diff_dec:.2f}s Dec)")
    print(f"78-pt jackknife   : |a_tan| in [{min(jk_mag):.4f}, {max(jk_mag):.4f}] mas/yr^2")
    print(f"Scan harmonics    : A_2psi = {amp_2psi:.4f} mas, A_3psi = {amp_3psi:.4f} mas")
    print(f"Starspot veto     : theta_* = {theta_star_mas:.4f} mas -> max black hemisphere = {max_spot_mas:.4f} mas vs sag = {sag_mas:.4f} mas ({spot_ratio:.2f}x larger)")
    print("-" * 80)
    print(f"Gaia DR4 RVS      : N={len(rvs['yr'])}, mean={rv_mean:+.2f} km/s, wRMS={rv_wrms:.2f} km/s, chi2/dof={rv_chi2/(len(rvs['yr'])-1):.2f}, slope={rv_slope:+.3f} +/- {rv_slope_err:.3f} km/s/yr")
    print(f"Max log-likelihood: M0_null={ll_m0:+.2f}, M1_accel={ll_m1:+.2f} (dlnL={ll_m1-ll_m0:+.2f})")
    print("Minimum mass M_min: " + ", ".join(f"{r:.0f} AU ({r/D_PC:.2f}\") -> {m:.2f} M_Jup" for r, m in m_min.items()))
    print("=" * 80)

    assert a_tan / a_tan_err > 6.5, "Acceleration significance too low"
    assert diff_ra < 2.0 and diff_dec < 2.0, "FoV split inconsistent"
    assert spot_ratio > 4.0, "Starspot veto ratio below 4x"
    assert (ll_m1 - ll_m0) > 18.0, "Likelihood gain too small"
    assert rv_chi2 / (len(rvs["yr"]) - 1) < 1.5, "RVS not consistent with constant RV"
    print("ALL OFFLINE VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
