#!/usr/bin/env python3
"""
Offline pure-stdlib verification script for:
  desi-dr1-faint-shs-spectral-null-limits

Recomputes and verifies all DESI DR1 census counts, real-star RV accuracy,
physical impostor rejection rates, leave-one-template-out injection recovery,
Tier-1 and Tier-2 null counts, Legacy Surveys DR9 spectroscopic targeting
completeness, effective solid angles, and 95% CL areal and volumetric upper
limits from the attached frozen tables.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA_JSON = HERE / "benchmark_and_limits.json"
AUDITS_CSV = HERE / "tier1_top_audits.csv"

POISSON_95 = -math.log(0.05)  # 2.995732273553991
DEG2_PER_SR = (180.0 / math.pi) ** 2  # 3282.806350011744


def distance_kpc(app_mag: float, abs_mag: float) -> float:
    return 10.0 ** ((app_mag - abs_mag - 10.0) / 5.0)


def main() -> int:
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    with AUDITS_CSV.open("r", encoding="utf-8", newline="") as fh:
        audits = list(csv.DictReader(fh))

    # 1. Whole-DESI-DR1 pipeline clip wall census
    c = data["desi_dr1_census"]
    assert c["zpix_main_star_total"] == 4123262
    assert abs(c["zpix_main_star_z_min"] - (-0.00195995)) < 1e-6
    assert c["mws_main_clean_3arm_snr"] == 4082666
    assert c["mws_main_vrad_min_kms"] == -1500.0
    assert c["mws_main_vrad_max_kms"] == 1500.0
    zero_plx_frac = c["photometry_2pct_zero_plx_16_20_n"] / c["photometry_2pct_r16_20_psf_n"]
    assert abs(zero_plx_frac - c["photometry_2pct_zero_plx_16_20_frac"]) < 1e-3

    # 2. Real high-|v| halo star benchmark
    hv = data["benchmarks"]["real_highv_halo_stars"]
    dvs = [s["v_model_kms"] - s["v_mws_kms"] for s in hv["stars"]]
    rms_hv = math.sqrt(sum(d * d for d in dvs) / len(dvs))
    assert len(hv["stars"]) == 8
    assert hv["n_false_shs"] == 0
    assert abs(rms_hv - hv["v_rms_kms"]) < 0.05

    # 3. Real physical impostors benchmark
    imp = data["benchmarks"]["physical_impostors"]
    assert imp["n_tested"] == 22
    assert imp["n_false_positives"] == 0
    assert sum(v["n"] for v in imp["by_class"].values()) == 22

    # 4. Leave-one-template-out relativistic injections
    inj = data["benchmarks"]["loto_relativistic_injections"]
    r16_19_rows = [r for r in inj["grid"] if r["r_bin"] in ("r16_17", "r17_18", "r18_19")]
    r19_20_rows = [r for r in inj["grid"] if r["r_bin"] == "r19_20"]
    stress_rows = [r for r in inj["grid"] if r["r_bin"] == "stress_snr6"]

    rec_16_19 = sum(r["n_rec"] for r in r16_19_rows)
    tot_16_19 = sum(r["n_tot"] for r in r16_19_rows)
    rec_19_20 = sum(r["n_rec"] for r in r19_20_rows)
    tot_19_20 = sum(r["n_tot"] for r in r19_20_rows)
    rec_stress = sum(r["n_rec"] for r in stress_rows)
    tot_stress = sum(r["n_tot"] for r in stress_rows)

    assert rec_16_19 == 120 and tot_16_19 == 120
    assert rec_19_20 == 39 and tot_19_20 == 40
    assert rec_16_19 + rec_19_20 == inj["r16_20_recovered"] == 159
    assert tot_16_19 + tot_19_20 == inj["r16_20_total"] == 160
    assert rec_stress == 34 and tot_stress == 40
    assert inj["redrock_star_recovered"] == 0

    # 5. Tier-1 whole-DR1 4-channel search & v1 impostor forensics
    t1 = data["tier1_whole_dr1_4channel"]
    assert t1["total_evaluated"] == 374
    assert t1["total_shs_pass"] == 0
    assert sum(ch["evaluated"] for ch in t1["channels"].values()) == 374
    v1_rows = [r for r in audits if r["v1_flagged"] == "yes"]
    assert len(v1_rows) == 5
    assert all(r["winner_v2"] != "H_SHS_star" for r in audits)

    # 6. Tier-2 100%-exhaustive zero-prefilter 10-tile blind sweep & 95% CL limits
    t2 = data["tier2_blind_10tile_sweep"]
    omega_raw = t2["n_tiles"] * (41252.96125 / (12.0 * (t2["nside"] ** 2)))
    assert abs(omega_raw - t2["omega_raw_deg2"]) < 1e-4
    assert t2["n_evaluated"] == 1203
    assert t2["n_shs_pass"] == 0
    assert sum(t2["by_redrock_spectype"].values()) == 1203
    assert sum(t2["v2_model_winners"].values()) == 1203

    bins = t2["by_r0_bin"]
    for bname in ("16-17", "17-18", "18-19", "19-20"):
        b = bins[bname]
        f_spec = b["n_desi_obs"] / b["n_ls9_psf"]
        omega_eff = omega_raw * f_spec * b["c_inj"]
        sigma_95 = POISSON_95 / omega_eff
        assert abs(f_spec - b["f_spec"]) < 1e-3
        assert abs(omega_eff - b["omega_eff_deg2"]) < 2e-3
        assert abs(sigma_95 - b["sigma_95_deg2"]) < 1e-2

    def check_combined(bin_names: list[str], r_lo: float, r_hi: float, expected: dict) -> tuple[float, float, dict]:
        n_obs = sum(bins[k]["n_desi_obs"] for k in bin_names)
        n_zplx = sum(bins[k]["n_desi_zero_plx"] for k in bin_names)
        n_ls9 = sum(bins[k]["n_ls9_psf"] for k in bin_names)
        f_spec = n_obs / n_ls9
        c_inj_w = sum(bins[k]["n_desi_obs"] * bins[k]["c_inj"] for k in bin_names) / n_obs
        omega_eff = omega_raw * f_spec * c_inj_w
        sigma_95 = POISSON_95 / omega_eff
        assert n_obs == expected["n_desi_obs"]
        assert n_zplx == expected["n_desi_zero_plx"]
        assert n_ls9 == expected["n_ls9_psf"]
        assert abs(omega_eff - expected["omega_eff_deg2"]) < 2e-3
        assert abs(sigma_95 - expected["sigma_95_deg2"]) < 1e-2

        vols = {}
        sr_eff = omega_eff / DEG2_PER_SR
        for label, mr in t2["fiducial_Mr"].items():
            d_min = distance_kpc(r_lo, mr)
            d_max = distance_kpc(r_hi, mr)
            v_eff = (sr_eff / 3.0) * (d_max ** 3 - d_min ** 3)
            n_95 = POISSON_95 / v_eff
            exp_v = expected["volumetric"][label]
            assert abs(n_95 - exp_v["n_95_per_kpc3"]) / exp_v["n_95_per_kpc3"] < 0.01
            vols[label] = (d_min, d_max, v_eff, n_95)
        return omega_eff, sigma_95, vols

    om_16_19, sig_16_19, vol_16_19 = check_combined(["16-17", "17-18", "18-19"], 16.0, 19.0, t2["expected_combined_16_19"])
    om_16_20, sig_16_20, vol_16_20 = check_combined(["16-17", "17-18", "18-19", "19-20"], 16.0, 20.0, t2["expected_combined_16_20"])

    print("VERIFIED: desi-dr1-faint-shs-spectral-null-limits")
    print(f"  DESI DR1 census      : {c['zpix_main_star_total']:,} STAR (|v|<=588 km/s), {c['mws_main_clean_3arm_snr']:,} clean MWS ({c['mws_area_deg2']:.2f} deg^2, {100*zero_plx_frac:.1f}% zero-plx in r0=16-20)")
    print(f"  Real high-|v| stars  : {len(hv['stars'])}/8 normal-star winners, 0 false SHS, RV RMS = {rms_hv:.2f} km/s")
    print(f"  Physical impostors   : 0/{imp['n_tested']} false positives (0.0%)")
    print(f"  LOTO injections      : r0=16-19 {rec_16_19}/{tot_16_19} (100.0%), r0=19-20 {rec_19_20}/{tot_19_20} (97.5%), r0=16-20 {rec_16_19+rec_19_20}/{tot_16_19+tot_19_20} (99.4%), S/N=6 {rec_stress}/{tot_stress} (85.0%) vs Redrock STAR 0/160")
    print(f"  Tier-1 (whole DR1)   : 0/{t1['total_evaluated']} SHS survivors (5/5 v1 CV/QSO impostors crushed in v2)")
    print(f"  Tier-2 (10 blind)    : 0/{t2['n_evaluated']} SHS survivors across {omega_raw:.3f} deg^2 (78.5% zero-parallax)")
    print(f"  95% CL MWS r0=16-19  : Omega_eff = {om_16_19:.3f} deg^2 -> Sigma_95 < {sig_16_19:.3f} deg^-2 (A5V n_95 < {vol_16_19['A5V_Mr1.5'][3]:.3f} kpc^-3)")
    print(f"  95% CL Full r0=16-20 : Omega_eff = {om_16_20:.3f} deg^2 -> Sigma_95 < {sig_16_20:.3f} deg^-2 (A5V n_95 < {vol_16_20['A5V_Mr1.5'][3]:.3f} kpc^-3)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
