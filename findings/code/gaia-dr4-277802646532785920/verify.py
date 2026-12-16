#!/usr/bin/env python3
"""Pure-stdlib verification script for Gaia DR4 277802646532785920."""
import csv
import json
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with (HERE / "epoch_al.csv").open(encoding="utf-8") as f:
        al_rows = list(csv.DictReader(f))
    with (HERE / "epoch_rv.csv").open(encoding="utf-8") as f:
        rv_rows = list(csv.DictReader(f))
    with (HERE / "xp_ratio_vs_twins.csv").open(encoding="utf-8") as f:
        xp_rows = list(csv.DictReader(f))
    with (HERE / "lamost_mrs_veiling_bins.csv").open(encoding="utf-8") as f:
        veil_rows = list(csv.DictReader(f))

    by_survey = {}
    for r in rv_rows:
        by_survey.setdefault(r["survey"], []).append(float(r["rv_kms"]))
    assert len(al_rows) == 55
    assert len(by_survey["APOGEE_DR17_apo25m"]) == 3
    assert len(by_survey["GAIA_DR4_RVS"]) == 26
    assert len(by_survey["APOGEE_DR19_apo25m"]) == 1
    assert len(by_survey["LAMOST_DR7_MRS_APOGEEZP"]) == 1

    # Verify RV trough in 2015-2019 between 2012.8 and 2023.1 APOGEE anchors
    rv_2012 = statistics.mean(by_survey["APOGEE_DR17_apo25m"])
    rv_mid = statistics.median(by_survey["GAIA_DR4_RVS"])
    rv_lam = by_survey["LAMOST_DR7_MRS_APOGEEZP"][0]
    rv_2023 = by_survey["APOGEE_DR19_apo25m"][0]
    assert rv_mid < rv_2012 - 2.5 and rv_mid < rv_2023 - 3.0
    assert abs(rv_lam - rv_mid) < 0.8

    # Verify Balmer-jump excess peak in 366-394 nm over 20 matched twins
    bj_ratios = [float(r["target_over_twin"]) for r in xp_rows if 366.0 <= float(r["wavelength_nm"]) <= 394.0]
    nir_ratios = [float(r["target_over_twin"]) for r in xp_rows if 800.0 <= float(r["wavelength_nm"]) <= 950.0]
    assert statistics.median(bj_ratios) > 1.50 and abs(statistics.median(nir_ratios) - 1.0) < 0.03

    # Verify blue > red spectroscopic veiling in LAMOST MRS
    vb = [float(r["V_chem_corr"]) for r in veil_rows if r["arm"] == "B"]
    vr = [float(r["V_chem_corr"]) for r in veil_rows if r["arm"] == "R"]
    assert statistics.mean(vb) > 0.09 and statistics.mean(vr) < 0.03

    orb = summary["updated_orbit_with_lamost"]
    print(f"VERIFIED {summary['source_id']} (2MASS J04500139+5742539 / TYC 3745-875-1)")
    print(f"  AL transits: {len(al_rows)} | Multi-survey RVs: {len(rv_rows)} ({ {k: len(v) for k, v in by_survey.items()} })")
    print(f"  RV trough: 2012.8={rv_2012:.2f} -> 2015-19 RVS med={rv_mid:.2f} (LAMOST 2018.0={rv_lam:.2f}) -> 2023.1={rv_2023:.2f} km/s")
    print(f"  Orbit: M2 = {orb['m2_med_msun']:.2f} [95% CI: {orb['m2_ci95_msun'][0]:.2f}-{orb['m2_ci95_msun'][1]:.2f}, Wilks >= {orb['m2_wilks_min95_msun']:.2f}] Msun, P = {orb['p_yr_med']:.1f} yr")
    print(f"  Raw XP Balmer-jump (366-394 nm) median ratio = {statistics.median(bj_ratios):.3f} vs NIR = {statistics.median(nir_ratios):.3f}")
    print(f"  LAMOST MRS veiling: mean(B) = {100*statistics.mean(vb):.1f}%, mean(R) = {100*statistics.mean(vr):.1f}%")


if __name__ == "__main__":
    main()
