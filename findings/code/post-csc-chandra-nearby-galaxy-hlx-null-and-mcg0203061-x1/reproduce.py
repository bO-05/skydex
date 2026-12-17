#!/usr/bin/env python3
"""Pure-stdlib verification for post-CSC 2.2 Chandra nearby-galaxy HLX null bound and MCG -02-03-061 X-1."""

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def binomial_sf(c_obs: int, b_obs: int, area_ratio: float) -> float:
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


def main() -> None:
    with (HERE / "sensitivity_curve.csv").open(encoding="utf-8") as fh:
        sens = list(csv.DictReader(fh))
    with (HERE / "in_galaxy_and_control_sources.csv").open(encoding="utf-8") as fh:
        srcs = list(csv.DictReader(fh))
    with (HERE / "summary.json").open(encoding="utf-8") as fh:
        summ = json.load(fh)

    sv = summ["survey"]
    assert sv["verified_onchip_unique_galaxies"] == 456
    assert sv["in_galaxy_ge_1e41_novel_imbh_hlx"] == 0

    # Verify Poisson 95% CL upper bounds (-ln(0.05) = 2.995732) across sensitivity grid
    poiss_95 = -math.log(0.05)
    for row in sens:
        lx = float(row["L_X"])
        neff = float(row["N_eff"])
        f_gal = poiss_95 / neff
        assert abs(f_gal - float(row["f_95CL_per_gal"])) < 1e-4, f"f_gal mismatch at {lx}"
        m_eff = float(row["M_eff_Msun"])
        f_m10 = poiss_95 / (m_eff / 1e10)
        assert abs(f_m10 - float(row["f_95CL_per_1e10Msun"])) < 1e-4, f"f_m10 mismatch at {lx}"
        if abs(lx - 1e41) < 1e39:
            print(
                f"  [PASS] HLX 1e41 bound: N_eff={neff:.1f}/456, f_95 < {f_gal*100:.2f}%/gal, "
                f"M_eff={m_eff:.2e} Msun (< {f_m10:.4f} / 10^10 Msun)"
            )

    # Verify empirical in-galaxy vs control-annulus counts and background expectation
    in_gal = [r for r in srcs if r["region"] == "in_galaxy_lt_1p15R25"]
    ctl = [r for r in srcs if r["region"] == "control_annulus_1p8_3p0R25"]
    assert len(in_gal) == 9 and len(ctl) == 9
    exp_bg = len(ctl) * (sv["multiepoch_area_gal_arcmin2"] / sv["multiepoch_area_ctl_arcmin2"])
    assert abs(exp_bg - sv["expected_random_interlopers_ge_2e40"]) < 0.05
    survivors = [r for r in in_gal if r["disposition"].startswith("SURVIVOR")]
    assert len(survivors) == 1 and survivors[0]["gal_name"] == "PGC003584"
    print(f"  [PASS] Empirical control check: in_gal={len(in_gal)}, ctl={len(ctl)}, expected_bg={exp_bg:.2f}, novel_survivors=1")

    # Verify MCG -02-03-061 (PGC 3584) X-1 photometry, binomial P_B, luminosity, and log(f_X/f_O)
    x1 = summ["mcg0203061_x1"]
    pb = binomial_sf(x1["C_1p5"], x1["B"], x1["bkg_exp"] / x1["B"])
    assert pb < 1e-20, f"MCG -02-03-061 X-1 P_B too high: {pb}"
    d_cm = x1["D_Mpc"] * 3.085677581e24
    lx_chk = x1["flux_05_7_unabs"] * 4.0 * math.pi * d_cm * d_cm
    assert abs(lx_chk / x1["Lx_05_7_erg_s"] - 1.0) < 0.01
    # Check local-arm-subtracted log(f_X / f_O) using absorbed flux (~0.962 * unabs at NH=3e20)
    f_abs = x1["flux_05_7_unabs"] * 0.962
    log_fxfo = math.log10(f_abs) + 0.4 * x1["ls_dr10_local_arm_sub_r"] + 5.5
    assert abs(log_fxfo - x1["log_fx_fo_arm_sub"]) < 0.08
    frames = len({p["expno"] for p in x1["photons_2arcsec"]})
    assert frames == len(x1["photons_2arcsec"]) == 13
    print(
        f"  [PASS] MCG -02-03-061 X-1: C={x1['C_1p5']} (13 in 2\"), P_B={pb:.2e}, "
        f"Lx={lx_chk:.2e} erg/s, log(fX/fO)={log_fxfo:+.2f}, KS_p={x1['ks_uniform_p']}"
    )
    print("All checks PASSED.")


if __name__ == "__main__":
    main()
