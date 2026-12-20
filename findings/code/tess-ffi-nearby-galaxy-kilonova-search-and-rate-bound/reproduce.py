#!/usr/bin/env python3
"""Pure-stdlib offline verifier for the 248-sector TESS FFI nearby-galaxy kilonova search & rate bound."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    cal = json.loads((HERE / "summary_calibration.json").read_text(encoding="utf-8"))
    with (HERE / "survey_sectors.csv").open(encoding="utf-8") as f:
        sectors = list(csv.DictReader(f))
    with (HERE / "forensic_22_triggers.csv").open(encoding="utf-8") as f:
        triggers = list(csv.DictReader(f))
    with (HERE / "distance_efficiency.csv").open(encoding="utf-8") as f:
        dist_eff = list(csv.DictReader(f))

    assert len(sectors) == cal["n_valid_onchip"] == 248, f"Expected 248 valid sectors, got {len(sectors)}"
    galaxies = set(r["galaxy"] for r in sectors)
    assert len(galaxies) == cal["n_galaxies"] == 41, f"Expected 41 galaxies, got {len(galaxies)}"

    tot_days = sum(float(r["dur_days"]) for r in sectors)
    raw_mweg_yr = sum(float(r["lk_lstar"]) * float(r["span_days"]) / 365.25 for r in sectors)
    e_s1_fid = sum(float(r["lk_lstar"]) * (float(r["span_days"]) / 365.25) * float(r["eff_fid"]) for r in sectors)
    e_s1_pol = sum(float(r["lk_lstar"]) * (float(r["span_days"]) / 365.25) * float(r["eff_pol"]) for r in sectors)
    e_s1_eq = sum(float(r["lk_lstar"]) * (float(r["span_days"]) / 365.25) * float(r["eff_eq"]) for r in sectors)

    eta_f = float(cal["forensic_calibration"]["eta_forensic"])
    n_mweg = float(cal["n_mweg_per_gpc3"])

    assert abs(tot_days - cal["total_clean_galaxy_days"]) < 0.2
    assert abs(raw_mweg_yr - cal["raw_lk_weighted_mweg_yr"]) < 0.05

    for label, e_s1 in [
        ("fiducial_AT2017gfo", e_s1_fid),
        ("polar_bright_m0p5", e_s1_pol),
        ("equatorial_faint_p0p5", e_s1_eq),
    ]:
        e_e2e = e_s1 * eta_f
        r90_mweg = 2.3026 / e_e2e
        r95_mweg = 2.9957 / e_e2e
        r95_gpc3 = r95_mweg * n_mweg
        rep = cal["final_e2e_rate_bounds"][label]
        assert abs(e_e2e - rep["E_eff_e2e_mweg_yr"]) < 0.05, f"E_eff mismatch on {label}"
        assert abs(r95_gpc3 - rep["R95_gpc3_yr"]) / rep["R95_gpc3_yr"] < 0.005, f"R95 mismatch on {label}"
        print(
            f"OK {label:22s}: E_eff={e_e2e:5.2f} MWEG-yr | "
            f"R90 < {r90_mweg:.4f} / R95 < {r95_mweg:.4f} MWEG^-1 yr^-1 "
            f"(R95 < {r95_gpc3/1e6:.2f}e6 Gpc^-3 yr^-1)"
        )

    # Verify 0 surviving kilonovae across all 22 forensic triggers & positive controls passed
    assert len(triggers) == 22
    assert all(r["final_status"] == "REJECTED" for r in triggers), "Unexpected unvetted survivor"
    assert cal["controls"]["SN_2018fhw_S01"]["winner"] == "H_SN"
    assert cal["controls"]["NGC4993_S64_AT2017gfo_40p7Mpc"]["passes_kn"] is True
    assert len(dist_eff) == 24
    print(f"ALL CHECKS PASSED: 248 sectors ({len(galaxies)} galaxies, {tot_days:.1f} clean days), 0/22 forensic survivors, controls verified.")


if __name__ == "__main__":
    main()
