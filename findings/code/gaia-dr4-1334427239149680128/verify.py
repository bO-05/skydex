#!/usr/bin/env python3
"""Pure-stdlib verification script for Gaia DR4 1334427239149680128."""
import csv
import json
import math
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent


def solve_m2_from_f(f_msun: float, m1: float, inc_deg: float) -> float:
    """Solve (m2 * sin i)^3 / (m1 + m2)^2 = f_msun for m2 via Newton-Raphson."""
    s3 = math.sin(math.radians(inc_deg)) ** 3
    m2 = max(1.0, (f_msun / s3) ** (1.0 / 3.0) + m1)
    for _ in range(40):
        g = (m2 ** 3) * s3 - f_msun * ((m1 + m2) ** 2)
        dg = 3.0 * (m2 ** 2) * s3 - 2.0 * f_msun * (m1 + m2)
        m2 -= g / dg
    return m2


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with (HERE / "epoch_al.csv").open(encoding="utf-8") as f:
        al_rows = list(csv.DictReader(f))
    with (HERE / "epoch_rv.csv").open(encoding="utf-8") as f:
        rv_rows = list(csv.DictReader(f))
    with (HERE / "ephemeris_2026_2029.csv").open(encoding="utf-8") as f:
        eph_rows = list(csv.DictReader(f))
    with (HERE / "xp_ratio_vs_twins.csv").open(encoding="utf-8") as f:
        xp_rows = list(csv.DictReader(f))

    gaia_rvs = [r for r in rv_rows if r["survey"] == "GAIA_DR4_RVS"]
    lam_rvs = [r for r in rv_rows if r["survey"].startswith("LAMOST")]
    assert len(al_rows) == summary["epoch_stats"]["al"]["n_al"] == 75
    assert len(gaia_rvs) == 41 and len(lam_rvs) == 1

    # Verify Keplerian mass function consistency from fitted (P, e, K1, i, M1)
    fit = summary["fit_starhorse_plus_lamost"]
    P_sec = fit["p_yr_med"] * 365.25 * 86400.0
    K1_ms = fit["k1_med"] * 1000.0
    e = fit["e_med"]
    G_MSUN = 1.3271244e20
    f_msun = (P_sec * (K1_ms ** 3) * ((1.0 - e * e) ** 1.5)) / (2.0 * math.pi * G_MSUN)
    m2_from_f = solve_m2_from_f(f_msun, summary["starhorse_m1_msun"]["p50"], fit["inc_deg_med"])
    assert abs(m2_from_f - fit["m2_med"]) < 0.20, f"M2 mismatch: {m2_from_f:.3f} vs {fit['m2_med']}"

    # Verify GALEX double-kill margin
    assert fit["m2_p05"] > summary["galex_twin_ms_max_msun_sh50"]

    # Verify 2027.2 spectroscopic split against DPAC nss_two_body_orbit
    row_2027 = [r for r in eph_rows if r["epoch_yr"] == "2027.20"][0]
    split_2027 = abs(float(row_2027["delta_rv_lamost_minus_dpac_kms"]))
    assert split_2027 > 6.0

    # Verify raw XP UV/blue ratios show no hot excess
    uv_ratios = [float(r["target_over_twin"]) for r in xp_rows if 336.0 <= float(r["wavelength_nm"]) <= 364.0]
    med_uv = statistics.median(uv_ratios)
    assert abs(med_uv - 1.0) < 0.15

    print(f"VERIFIED {summary['source_id']} (2MASS J17101754+3251050 / TYC 2595-1148-1)")
    print(f"  AL transits: {len(al_rows)} | Gaia RVS: {len(gaia_rvs)} + LAMOST DR8: {len(lam_rvs)}")
    print(f"  Keplerian f(M) = {f_msun:.3f} Msun -> M2(M1=1.28, i={fit['inc_deg_med']:.1f} deg) = {m2_from_f:.2f} Msun (nested med={fit['m2_med']:.2f}, 95%>={fit['m2_p05']:.2f})")
    print(f"  GALEX NUV=20.53 -> MS <= {summary['galex_ms_max_msun_sh50']} Msun, Twin MS+MS <= {summary['galex_twin_ms_max_msun_sh50']} Msun (< M2_95={fit['m2_p05']:.2f})")
    print(f"  Raw XP 336-364 nm median target/twin ratio = {med_uv:.3f} (no UV excess)")
    print(f"  Decisive 2027.2 RV split (Calibrated vs DPAC): {row_2027['rv_sh_lamost_med_kms']} vs {row_2027['dpac_nss_rv_kms']} km/s (|dRV| = {split_2027:.2f} km/s)")


if __name__ == "__main__":
    main()
