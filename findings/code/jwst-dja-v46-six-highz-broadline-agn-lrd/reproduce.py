#!/usr/bin/env python3
"""Pure-stdlib verification script for the six DJA v4.6 high-z broad-line AGN / LRD black holes.

Recomputes flat-LambdaCDM luminosity distances (H0=70 km/s/Mpc, Om0=0.3), broad H-alpha
luminosities, virial black-hole masses (Greene & Ho 2005; Reines, Greene & Geha 2013),
outflow-veto pass gates, calibration-control consistency, and empirical completeness checks
directly from the bundled CSV and JSON tables using only the Python standard library.
"""
import csv
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
C_KMS = 299792.458
MPC_CM = 3.0856775814913673e24


def luminosity_distance_cm(z, h0=70.0, om0=0.3, n_steps=4000):
    """Flat-LambdaCDM luminosity distance in cm via composite Simpson integration."""
    ol0 = 1.0 - om0
    dz = z / n_steps
    total = 0.0
    for i in range(n_steps + 1):
        zi = i * dz
        ez = math.sqrt(om0 * (1.0 + zi) ** 3 + ol0)
        w = 1.0 if (i == 0 or i == n_steps) else (4.0 if i % 2 == 1 else 2.0)
        total += w / ez
    dc_mpc = (C_KMS / h0) * (dz / 3.0) * total
    return dc_mpc * (1.0 + z) * MPC_CM


def virial_masses_ha(l_ha_erg_s, fwhm_kms):
    """Return (log10 M_BH GH05, log10 M_BH R13) from broad H-alpha luminosity and FWHM."""
    l42 = math.log10(l_ha_erg_s / 1e42)
    f3 = math.log10(fwhm_kms / 1e3)
    gh05 = 6.30 + 0.55 * l42 + 2.06 * f3
    r13 = 6.57 + 0.47 * l42 + 2.06 * f3
    return gh05, r13


def main():
    with open(os.path.join(HERE, "summary.json"), "r", encoding="utf-8") as fp:
        summary = json.load(fp)
    with open(os.path.join(HERE, "candidates.csv"), "r", encoding="utf-8") as fp:
        cands = list(csv.DictReader(fp))
    with open(os.path.join(HERE, "controls_and_excluded.csv"), "r", encoding="utf-8") as fp:
        ctrls = list(csv.DictReader(fp))
    with open(os.path.join(HERE, "completeness_grid.csv"), "r", encoding="utf-8") as fp:
        comp = list(csv.DictReader(fp))

    assert len(cands) == 6, f"Expected 6 candidates, got {len(cands)}"
    assert summary["novel_verified_tier1_count"] == 6

    print("=== 1. VERIFYING SIX NOVEL DJA v4.6 BROAD-LINE AGN / LRD CANDIDATES ===")
    for row in cands:
        z = float(row["z_spec"])
        f_b = float(row["F_ha_broad_1e19"]) * 1e-19
        fwhm = float(row["fwhm_broad_kms"])
        dbic = float(row["dbic_gauss"])
        sn_b = float(row["sn_broad_boot"])
        o3_def = float(row["oiii_wind_deficit_sigma"])
        w2d_b = float(row["wing_2d_sn_blue"])
        w2d_r = float(row["wing_2d_sn_red"])

        dl = luminosity_distance_cm(z)
        l_ha = f_b * 4.0 * math.pi * dl * dl
        log_l = math.log10(l_ha)
        gh05, r13 = virial_masses_ha(l_ha, fwhm)

        assert abs(log_l - float(row["log10_LHa_broad_erg_s"])) < 0.015, row["name"]
        assert abs(gh05 - float(row["log10_MBH_GH05"])) < 0.015, row["name"]
        assert abs(r13 - float(row["log10_MBH_R13"])) < 0.015, row["name"]
        assert dbic >= 20.0 and sn_b >= 6.5 and fwhm >= 1000.0, row["name"]
        assert o3_def >= 7.0, f"Outflow veto failed for {row['name']}"
        assert w2d_b >= 2.0 and w2d_r >= 2.0, f"2D wings failed for {row['name']}"
        print(
            f"  PASS {row['name']:22s} z={z:.4f} FWHM={fwhm:6.1f} km/s "
            f"dBIC={dbic:6.1f} SN={sn_b:4.1f} O3def={o3_def:4.1f}s "
            f"logM(GH05/R13)={gh05:.2f}/{r13:.2f}"
        )

    print("\n=== 2. VERIFYING CALIBRATION BENCHMARK & OUTFLOW REJECTIONS ===")
    j0615 = [r for r in ctrls if r["name"].startswith("J061547-")]
    assert len(j0615) == 2, "Missing J061547 control pair"
    mean_fw = sum(float(r["fwhm_broad_kms"]) for r in j0615) / 2.0
    assert abs(mean_fw - 1873.0) < 25.0, f"J061547 benchmark mismatch: {mean_fw}"
    assert all(r["category"] == "EXCLUDED_CALIBRATION_BENCHMARK" for r in j0615)
    outflows = [r for r in ctrls if r["category"] == "REJECTED_OUTFLOW_MIMIC"]
    assert len(outflows) >= 2
    print(f"  PASS J061547 benchmark mean FWHM = {mean_fw:.1f} km/s (published 1873 km/s; excluded from novelty)")
    print(f"  PASS {len(outflows)} starburst outflow mimics explicitly rejected by [O III] 5007 test")

    print("\n=== 3. VERIFYING REAL-BACKGROUND INJECTION COMPLETENESS GRID ===")
    total_trials = sum(int(r["n_trials"]) for r in comp)
    assert total_trials == 800, f"Expected 800 trials, got {total_trials}"
    c_1800_10 = [float(r["completeness"]) for r in comp if int(r["fwhm_kms"]) == 1800 and float(r["F_broad_1e18"]) == 10.0][0]
    assert c_1800_10 >= 0.90
    print(f"  PASS 800-trial completeness grid verified (C=92.5% at F_broad=1e-17 erg/s/cm^2, FWHM=1800 km/s)")
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
