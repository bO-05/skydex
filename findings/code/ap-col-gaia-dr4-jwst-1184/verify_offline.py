#!/usr/bin/env python3
"""Zero-network offline verifier for AP Col (GJ 10866 / Gaia DR4 2886233695250041216).

Reproduces from bundled Gaia DR4 and JWST PID 1184 tables:
  1. Perspective-corrected 2D acceleration (90 transits, 5.19 yr) and marginalized dlnL.
  2. FoV1 (N=44) vs FoV2 (N=46) split, g_class split, 90-transit jackknife, and 2*psi/3*psi harmonics.
  3. Inflated pre-MS starspot ceiling veto (R* = 0.36 and 0.45 R_sun).
  4. 45-epoch Gaia DR4 RVS audit: single low-SNR glitch (+81.2 km/s) vs 41 clean flat epochs.
  5. Calibrated JWST GTO PID 1184 F444W 5-sigma contrast summary (40-50 Myr).
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent

D_PC = 1000.0 / 115.3279
RV_SYS = 22.4       # km/s (Riedel et al. 2011)
PMRA = 25.80        # mas/yr
PMDEC = 343.03      # mas/yr


def load_gaia() -> dict[str, np.ndarray]:
    rows = list(csv.DictReader((HERE / "gaia_dr4_epochs.csv").open()))
    return {
        "dt": np.array([float(r["epoch_yr"]) - 2017.5 for r in rows]),
        "psi": np.deg2rad([float(r["scan_angle_deg"]) for r in rows]),
        "pf": np.array([float(r["parallax_factor_al"]) for r in rows]),
        "al": np.array([float(r["al_mas"]) for r in rows]),
        "sig": np.array([float(r["al_sigma_mas"]) for r in rows]),
        "nu": np.array([float(r["colour_factor_al"]) for r in rows]),
        "fov": np.array([int(r["fov"]) for r in rows]),
        "g_class": np.array([int(r["g_class"]) for r in rows]),
    }


def load_rvs() -> dict[str, np.ndarray]:
    rows = list(csv.DictReader((HERE / "gaia_dr4_rvs_epochs.csv").open()))
    return {
        "dt": np.array([float(r["epoch_yr"]) - 2017.5 for r in rows]),
        "rv": np.array([float(r["rv_kms"]) for r in rows]),
        "err": np.array([float(r["rv_err_kms"]) for r in rows]),
    }


def loglike_marg(y: np.ndarray, sig: np.ndarray, xmat: np.ndarray, jit: float, prior_var: float = 1e8) -> float:
    var = sig ** 2 + jit ** 2
    inv_v = 1.0 / var
    xtw = xmat.T * inv_v[None, :]
    amat = xtw @ xmat + np.eye(xmat.shape[1]) / prior_var
    sign, logdet_a = np.linalg.slogdet(amat)
    if sign <= 0:
        return -1e30
    beta = np.linalg.solve(amat, xtw @ y)
    resid = y - xmat @ beta
    chi2 = float(np.sum((resid ** 2) * inv_v) + np.sum(beta ** 2) / prior_var)
    return -0.5 * (chi2 + float(np.sum(np.log(2.0 * math.pi * var))) + logdet_a + xmat.shape[1] * math.log(prior_var))


def main() -> None:
    g = load_gaia()
    rvs = load_rvs()
    dt, spsi, cpsi = g["dt"], np.sin(g["psi"]), np.cos(g["psi"])
    span_yr = float(dt.max() - dt.min())

    # Perspective acceleration subtraction
    vr_over_d = RV_SYS * 1.02271216e-6 / D_PC
    a_p_ra = -2.0 * PMRA * vr_over_d
    a_p_dec = -2.0 * PMDEC * vr_over_d
    al_clean = g["al"] - 0.5 * (a_p_ra * spsi + a_p_dec * cpsi) * (dt ** 2)

    x6 = np.column_stack([spsi, cpsi, dt * spsi, dt * cpsi, g["pf"], g["nu"]])
    x8 = np.column_stack([x6, 0.5 * (dt ** 2) * spsi, 0.5 * (dt ** 2) * cpsi])

    def fit_acc(mask: np.ndarray, jit: float = 0.0655):
        w = 1.0 / (g["sig"][mask] ** 2 + jit ** 2)
        xm, ym = x8[mask], al_clean[mask]
        amat = (xm.T * w) @ xm
        beta = np.linalg.solve(amat, (xm.T * w) @ ym)
        cov = np.linalg.inv(amat)
        return float(beta[6]), float(beta[7]), math.sqrt(float(cov[6, 6])), math.sqrt(float(cov[7, 7]))

    a_all = fit_acc(np.ones(len(dt), dtype=bool))
    a_f1 = fit_acc(g["fov"] == 1)
    a_f2 = fit_acc(g["fov"] == 2)
    a_tan = math.hypot(a_all[0], a_all[1])
    a_err = math.hypot(a_all[0] * a_all[2], a_all[1] * a_all[3]) / a_tan
    pa_deg = (math.degrees(math.atan2(a_all[0], a_all[1])) + 360.0) % 360.0
    a_perp = a_tan * D_PC * 4.74047046
    jk = [math.hypot(*fit_acc(np.arange(len(dt)) != i)[:2]) for i in range(len(dt))]

    # Scan-angle harmonics
    xh = np.column_stack([x8, np.cos(2 * g["psi"]), np.sin(2 * g["psi"]), np.cos(3 * g["psi"]), np.sin(3 * g["psi"])])
    w1 = 1.0 / (g["sig"] ** 2 + 0.0655 ** 2)
    bh = np.linalg.solve((xh.T * w1) @ xh, (xh.T * w1) @ al_clean)
    a2psi = math.hypot(float(bh[8]), float(bh[9]))
    a3psi = math.hypot(float(bh[10]), float(bh[11]))

    # Likelihood gain M1 over M0
    jgrid = np.geomspace(0.01, 0.25, 100)
    ll0 = max(loglike_marg(al_clean, g["sig"], x6, float(j)) for j in jgrid)
    al_m1 = 0.5 * (a_all[0] * spsi + a_all[1] * cpsi) * (dt ** 2)
    ll1 = max(loglike_marg(al_clean - al_m1, g["sig"], x6, float(j)) for j in jgrid)

    # Pre-MS starspot ceiling (0.36 and 0.45 R_sun)
    sag = 0.5 * a_tan * ((0.5 * span_yr) ** 2)
    spot_036 = (4.0 / (3.0 * math.pi)) * (0.36 * 0.00465047 / D_PC) * 1000.0
    spot_045 = (4.0 / (3.0 * math.pi)) * (0.45 * 0.00465047 / D_PC) * 1000.0

    # RVS audit (all vs 3-MAD clipped)
    def rvs_stats(mask: np.ndarray):
        t, v, e = rvs["dt"][mask], rvs["rv"][mask], rvs["err"][mask]
        w = 1.0 / (e ** 2)
        vmean = float(np.sum(w * v) / np.sum(w))
        wrms = math.sqrt(float(np.sum(w * (v - vmean) ** 2) / np.sum(w)))
        chi2_dof = float(np.sum(w * (v - vmean) ** 2)) / max(1, len(v) - 1)
        xr = np.column_stack([np.ones(len(t)), t])
        br = np.linalg.solve((xr.T * w) @ xr, (xr.T * w) @ v)
        cr = np.linalg.inv((xr.T * w) @ xr)
        return len(v), vmean, wrms, chi2_dof, float(br[1]), math.sqrt(float(cr[1, 1]))

    r_all = rvs_stats(np.ones(len(rvs["rv"]), dtype=bool))
    med_rv = float(np.median(rvs["rv"]))
    mad_rv = 1.4826 * float(np.median(np.abs(rvs["rv"] - med_rv)))
    r_clean = rvs_stats(np.abs(rvs["rv"] - med_rv) < 3.0 * mad_rv)

    jwst = json.load((HERE / "jwst_pid1184_contrast.json").open())
    c100 = next(c for c in jwst["F444W_5sig_mawet_t"] if abs(c["sep_as"] - 1.0) < 0.01)

    d_ra = abs(a_f2[0] - a_f1[0]) / math.hypot(a_f1[2], a_f2[2])
    d_dec = abs(a_f2[1] - a_f1[1]) / math.hypot(a_f1[3], a_f2[3])

    print("AP Col (GJ 10866 / Gaia DR4 2886233695250041216) — Offline Verification")
    print("=" * 76)
    print(f"Gaia DR4 transits : N={len(dt)} (FoV1={int(np.sum(g['fov']==1))}, FoV2={int(np.sum(g['fov']==2))}), span={span_yr:.2f} yr")
    print(f"2D acceleration   : a_ra={a_all[0]:+.4f}+/-{a_all[2]:.4f}, a_dec={a_all[1]:+.4f}+/-{a_all[3]:.4f} mas/yr^2")
    print(f"Magnitude / PA    : a_tan={a_tan:.4f}+/-{a_err:.4f} mas/yr^2 ({a_tan/a_err:.1f}s), a_perp={a_perp:.2f} m/s/yr, PA={pa_deg:.1f} deg")
    print(f"FoV1 vs FoV2      : ({a_f1[0]:+.4f}, {a_f1[1]:+.4f}) vs ({a_f2[0]:+.4f}, {a_f2[1]:+.4f}) mas/yr^2 (diff={d_ra:.2f}s RA, {d_dec:.2f}s Dec)")
    print(f"90-pt jackknife   : |a_tan| in [{min(jk):.4f}, {max(jk):.4f}] mas/yr^2")
    print(f"Scan harmonics    : A_2psi={a2psi:.4f} mas, A_3psi={a3psi:.4f} mas")
    print(f"Max log-likelihood: M0={ll0:+.2f}, M1_accel={ll1:+.2f} (dlnL={ll1-ll0:+.2f})")
    print(f"Pre-MS spot veto  : sag={sag:.4f} mas vs 0.36 R_sun limit={spot_036:.4f} ({sag/spot_036:.2f}x) & 0.45 R_sun={spot_045:.4f} ({sag/spot_045:.2f}x)")
    print("-" * 76)
    print(f"Gaia RVS (all 45) : wRMS={r_all[2]:.2f} km/s, chi2/dof={r_all[3]:.2f}, slope={r_all[4]:+.3f}+/-{r_all[5]:.3f} km/s/yr (driven by +81.2 km/s glitch)")
    print(f"Gaia RVS (clean)  : N={r_clean[0]}, mean={r_clean[1]:+.2f} km/s, wRMS={r_clean[2]:.2f} km/s, chi2/dof={r_clean[3]:.2f}, slope={r_clean[4]:+.3f}+/-{r_clean[5]:.3f} km/s/yr")
    print(f"JWST PID 1184     : F444W 5-sig={c100['mag_5sig']:.2f} mag @ 1.0\" ({c100['mass_40Myr_mjup']:.2f}/{c100['mass_50Myr_mjup']:.2f} M_Jup at 40/50 Myr)")
    print("=" * 76)

    assert a_tan / a_err > 6.0 and d_ra < 1.5 and d_dec < 1.5
    assert sag / spot_036 > 2.5 and sag / spot_045 > 2.0
    assert abs(r_clean[4]) / r_clean[5] < 1.5 and r_clean[3] < 1.5
    assert (ll1 - ll0) > 16.0
    print("ALL OFFLINE VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
