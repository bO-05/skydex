#!/usr/bin/env python3
"""Pure-stdlib verification script for Gaia DR4 6108504974611129088."""
import csv
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def solve_m2_from_f(f_msun: float, m1: float, inc_deg: float) -> float:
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

    assert len(al_rows) == 61 and len(rv_rows) == 12
    rvs = [float(r["rv_kms"]) for r in rv_rows]
    assert max(rvs) - min(rvs) > 20.0

    orb = summary["orbit_starhorse_calibrated"]
    P_sec = orb["p_yr_med"] * 365.25 * 86400.0
    K1_ms = orb["k1_med_kms"] * 1000.0
    e = orb["e_med"]
    G_MSUN = 1.3271244e20
    f_msun = (P_sec * (K1_ms ** 3) * ((1.0 - e * e) ** 1.5)) / (2.0 * math.pi * G_MSUN)
    m2_check = solve_m2_from_f(f_msun, summary["starhorse_m1_msun"]["p50"], orb["inc_deg_med"])
    assert abs(m2_check - orb["m2_cal_msun"]) < 0.35

    print(f"VERIFIED {summary['source_id']} (Halo/Thick-Disk Lower Mass-Gap Candidate)")
    print(f"  AL transits: {len(al_rows)} | Gaia RVS: {len(rv_rows)} (Delta RV = {max(rvs)-min(rvs):.2f} km/s)")
    print(f"  P = {orb['p_yr_med']:.2f} yr, e = {orb['e_med']:.3f}, i = {orb['inc_deg_med']:.1f} deg, f(M) = {f_msun:.3f} Msun")
    print(f"  StarHorse M1 = {summary['starhorse_m1_msun']['p50']:.2f} Msun -> M2_cal = {orb['m2_cal_msun']:.2f} [95% >= {orb['m2_95_cal_msun']:.2f}] Msun (check={m2_check:.2f})")
    print(f"  Halo orbit: v_pec = {summary['kinematics']['v_pec_kms']} km/s, Z_max = {summary['galactic_orbit']['Z_max']} kpc | GALEX: {summary['galex_status']}")


if __name__ == "__main__":
    main()
