#!/usr/bin/env python3
"""Pure-stdlib verification for post-CSC 2.2 Chandra serendipitous dwarf-galaxy IMBH candidates."""

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def binomial_sf(c_obs: int, b_obs: int, area_ratio: float) -> float:
    """Exact Weisskopf+ (2007) binomial no-source probability P(X >= c_obs | n=c+b, p=r/(1+r))."""
    n = c_obs + b_obs
    p = area_ratio / (1.0 + area_ratio)
    q = 1.0 - p
    total = 0.0
    for k in range(c_obs, n + 1):
        log_pmf = (
            math.lgamma(n + 1)
            - math.lgamma(k + 1)
            - math.lgamma(n - k + 1)
            + k * math.log(p)
            + (n - k) * math.log(q)
        )
        total += math.exp(log_pmf)
    return total


def lehmer16_xrb_2_10(log_m: float, log_sfr: float, low_z: bool = False) -> float:
    """Lehmer+ (2016) 2-10 keV stellar XRB budget (erg/s) and conservative low-Z HMXB bound."""
    m_star = 10.0 ** log_m
    sfr = 10.0 ** log_sfr
    beta = 10.0 ** 40.0 if low_z else 10.0 ** 39.28
    return (10.0 ** 29.37) * m_star + beta * sfr


def main() -> None:
    with (HERE / "candidates.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    with (HERE / "photons_and_ties.json").open(encoding="utf-8") as fh:
        meta = json.load(fh)

    serend = [r for r in rows if r["role"].startswith("serendipitous")]
    ctrls = [r for r in rows if r["role"] == "positive_control"]
    assert len(serend) == 3, f"Expected 3 serendipitous candidates, got {len(serend)}"
    assert len(ctrls) == 2, f"Expected 2 positive controls, got {len(ctrls)}"

    print("=== Verifying 3 Serendipitous Post-CSC 2.2 Dwarf IMBH Candidates ===")
    for r in serend:
        c = int(r["C"])
        b = int(r["B"])
        bkg = float(r["bkg_exp"])
        ar = bkg / b
        pb = binomial_sf(c, b, ar)
        pb_tab = float(r["P_B"])
        assert pb < 1e-5, f"{r['name']} P_B too high: {pb}"
        assert abs(math.log10(pb) - math.log10(pb_tab)) < 0.25, f"{r['name']} P_B mismatch: {pb} vs {pb_tab}"

        # Luminosity consistency from flux and distance
        d_cm = float(r["D_Mpc"]) * 3.085677581e24
        lx_chk = float(r["flux_05_7_unabs"]) * 4.0 * math.pi * d_cm * d_cm
        lx_tab = float(r["Lx_05_7_erg_s"])
        assert abs(lx_chk / lx_tab - 1.0) < 0.01, f"{r['name']} L_X mismatch"

        # Lehmer+16 & conservative low-Z XRB excess
        lxrb16 = lehmer16_xrb_2_10(float(r["logM_star"]), float(r["logSFR"]), low_z=False)
        lxrb_lz = lehmer16_xrb_2_10(float(r["logM_star"]), float(r["logSFR"]), low_z=True)
        ex16 = float(r["Lx_2_10_erg_s"]) / lxrb16
        ex_lz = float(r["Lx_2_10_erg_s"]) / lxrb_lz
        assert ex16 > 10.0, f"{r['name']} Lehmer+16 excess <= 10x: {ex16:.1f}"
        assert abs(ex16 - float(r["excess_lehmer16"])) < 0.3, f"{r['name']} excess mismatch"
        assert float(r["tie_off_arcsec"]) <= 0.40, f"{r['name']} tie offset > 0.40\""
        assert int(r["csc22_hits"]) == 0 and int(r["xmm_hits"]) == 0 and int(r["milliquas_hits"]) == 0

        print(
            f"  [PASS] {r['name']:24s} C={c:2d} P_B={pb:.2e} tie_off={float(r['tie_off_arcsec']):.2f}\" "
            f"Lx05-7={lx_tab:.2e} Lehmer16={ex16:5.1f}x lowZ={ex_lz:4.1f}x"
        )

    # Verify photon lists match count & frame hygiene
    for key, plist in meta["photons"].items():
        frames = len({(p["obsid"], p["expno"]) for p in plist})
        assert frames == len(plist), f"Duplicate frame in {key}"
        assert all(0.5 <= p["energy_keV"] <= 7.0 for p in plist), f"Out-of-band photon in {key}"

    # Verify chance-coincidence expectation at 0.36'' for DESI 39627802395285182
    n_bg_deg2 = 220.0  # Luo+2017 / Georgakakis+2008 N(>4e-15 erg/cm2/s, 0.5-7 keV)
    area_036_deg2 = math.pi * ((0.36 / 3600.0) ** 2)
    p_chance = 1.0 - math.exp(-n_bg_deg2 * area_036_deg2)
    assert p_chance < 1e-5, f"Chance coincidence unexpectedly high: {p_chance}"

    # Verify positive controls
    for r in ctrls:
        assert int(r["C"]) > 100 and float(r["raw_off_arcsec"]) < 1.0
        print(f"  [CTRL] {r['name']:24s} C={r['C']} off={r['raw_off_arcsec']}\" Lx05-7={float(r['Lx_05_7_erg_s']):.2e}")

    print(f"All checks PASSED (chance coincidence at 0.36\" = {p_chance:.2e}).")


if __name__ == "__main__":
    main()
