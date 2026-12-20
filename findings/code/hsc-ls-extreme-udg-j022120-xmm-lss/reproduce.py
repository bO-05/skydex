#!/usr/bin/env python3
"""
Offline verification script for HSC-UDG J022120.8-052708 (XMM-LSS HSC-Deep x DECam LS-DR10).
Pure Python standard library; zero network calls or external dependencies.
Recomputes extinction-corrected photometry, dual-facility radial-profile consistency,
physical size/luminosity scenarios, real-image completeness depth, and surface-density limits.
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((HERE / "survey_summary.json").read_text(encoding="utf-8"))

    # 1. Verify extinction-corrected photometry & cross-telescope agreement
    ebv = summary["dust_and_cirrus"]["ebv_sandf"]
    ag = 3.303 * ebv
    ar = 2.285 * ebv
    ai = 1.698 * ebv
    az = 1.263 * ebv

    hsc = summary["hsc_g_sersic"]
    hsc_r = summary["hsc_r_indep_sersic"]
    ls = summary["ls_forced_griz"]
    nulls = summary["ls_100_shifted_sky_nulls"]

    mu0_hsc0 = hsc["mu0_g"] - ag
    mue_hsc0 = hsc["mean_mue_g"] - ag
    mg_hsc0 = hsc["m_g"] - ag
    gr_hsc0 = hsc["g_r"] - (ag - ar)
    rz_hsc0 = hsc["r_z"] - (ar - az)

    mu0_ls0 = ls["g"]["mu0"] - ag
    gr_ls0 = -2.5 * math.log10(ls["g"]["ie"] / ls["r"]["ie"]) - (ag - ar)
    ri_ls0 = -2.5 * math.log10(ls["r"]["ie"] / ls["i"]["ie"]) - (ar - ai)
    iz_ls0 = -2.5 * math.log10(ls["i"]["ie"] / ls["z"]["ie"]) - (ai - az)

    assert abs(mu0_hsc0 - mu0_ls0) < 0.15, f"HSC vs LS mu0_g0 mismatch: {mu0_hsc0:.2f} vs {mu0_ls0:.2f}"
    assert abs(gr_hsc0 - gr_ls0) < 0.08, f"HSC vs LS (g-r)0 mismatch: {gr_hsc0:.3f} vs {gr_ls0:.3f}"
    assert abs(hsc["re_arcsec"] - hsc_r["re_arcsec"]) < 0.40, "HSC g vs r Re mismatch"
    assert abs(hsc["q"] - hsc_r["q"]) < 0.05, "HSC g vs r axis-ratio mismatch"
    assert summary["controls_and_nulls"]["sign_inverted_dual_null_fps"] == 0, "Non-zero null FP rate"
    assert nulls["snr_emp_gr_comb"] >= 20.0, "Low empirical LS detection SNR"

    # 2. Verify dual-facility radial SB profile consistency
    with (HERE / "radial_profiles.csv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    hsc_prof = [r for r in rows if r["survey"] == "HSC-DR3"]
    ls_prof = [r for r in rows if r["survey"] == "LS-DR10"]
    max_r_hsc = max(float(r["r_arcsec"]) for r in hsc_prof)
    faintest_mu_hsc = max(float(r["mu_g0_dered"]) for r in hsc_prof)
    mod_resids = [abs(float(r["mu_g0_dered"]) - float(r["mu_model_g0"])) for r in hsc_prof if float(r["r_arcsec"]) <= 13.0]
    med_prof_resid = sorted(mod_resids)[len(mod_resids) // 2]
    assert med_prof_resid < 0.12, f"Radial profile median residual too large: {med_prof_resid:.3f} mag"

    # 3. Verify 480-injection completeness matrix & 50% completeness depth at Re = 7.5"
    with (HERE / "injection_completeness.csv").open("r", encoding="utf-8") as f:
        crows = list(csv.DictReader(f))
    total_inj = sum(int(r["n_injections"]) for r in crows)
    assert total_inj == 480, f"Expected 480 injections, got {total_inj}"
    re75 = sorted(
        [(float(r["mu0_g"]), float(r["c_dual_forced_ls"])) for r in crows if abs(float(r["re_arcsec"]) - 7.5) < 0.01]
    )
    # Linear interpolation of 50% completeness depth along Re = 7.5"
    mu50_re75 = None
    for (m1, c1), (m2, c2) in zip(re75[:-1], re75[1:]):
        if c1 >= 0.50 >= c2 and c1 != c2:
            mu50_re75 = m1 + (0.50 - c1) * (m2 - m1) / (c2 - c1)
            break
    assert mu50_re75 is not None and 26.3 < mu50_re75 < 26.8

    c_at_disc = [c for m, c in re75 if abs(m - 26.3) < 0.05][0]
    area_forced = summary["survey_area"]["forced_ls_area_deg2"]
    area_total = summary["survey_area"]["total_unique_area_deg2"]
    # Exact 95% Garwood Poisson interval for N=1 event: [0.0253, 5.5716]
    eff_area = area_forced * c_at_disc
    surf_dens = 1.0 / eff_area
    ci_lo, ci_hi = 0.0253 / eff_area, 5.5716 / eff_area

    print(f"=== Offline Verification: {summary['object_name']} ===")
    print(f"Coordinates (ICRS): RA = {summary['ra_deg']:.6f} deg, Dec = {summary['dec_deg']:+.6f} deg ({summary['field']})")
    print(f"Galactic Dust (SandF11): E(B-V) = {ebv:.4f} mag (A_g = {ag:.3f} mag), IRAS 100um = {summary['dust_and_cirrus']['iras_100um_mjysr']:.2f} MJy/sr")
    print(f"HSC-DR3 g-band (PSF {summary['psf']['hsc_fwhm_arcsec']:.3f}\"): Re = {hsc['re_arcsec']:.2f} +/- {hsc['re_err']:.2f}\", n = {hsc['n']:.2f}, q = {hsc['q']:.2f}, mu0_g0 = {mu0_hsc0:.2f}, <mu>e_g0 = {mue_hsc0:.2f}, m_g0 = {mg_hsc0:.2f}")
    print(f"HSC-DR3 r-band indep:  Re = {hsc_r['re_arcsec']:.2f} +/- {hsc_r['re_err']:.2f}\", n = {hsc_r['n']:.2f}, q = {hsc_r['q']:.2f}, RMS(<2Re) = {hsc['resid_rms_2re_sig']:.2f} sigma")
    print(f"DECam LS-DR10 forced:  mu0_g0 = {mu0_ls0:.2f} (dmu0 = {abs(mu0_hsc0 - mu0_ls0):.2f} mag), (g-r)0 = {gr_ls0:.3f} vs HSC {gr_hsc0:.3f}, (r-i)0 = {ri_ls0:.3f}, (i-z)0 = {iz_ls0:.3f}")
    print(f"DECam 100-null SNR:    g = {nulls['snr_emp_g']:.2f}s, r = {nulls['snr_emp_r']:.2f}s, combined (g+r) = {nulls['snr_emp_gr_comb']:.2f}s")
    print(f"Radial SB profile:     {len(hsc_prof)} HSC annuli out to R = {max_r_hsc:.1f}\" (mu_g0 = {faintest_mu_hsc:.2f}), {len(ls_prof)} LS annuli; median model residual = {med_prof_resid:.3f} mag")
    print(f"Survey controls:       {area_total:.3f} deg^2 ({summary['survey_area']['total_unique_tiles']} tiles), 0/{summary['controls_and_nulls']['sign_inverted_dual_null_tiles']} dual sign-inverted null FPs, {len(summary['controls_and_nulls']['blind_known_udg_recoveries_excluded'])} blind known UDGs excluded")
    print(f"Injection completeness ({total_inj} real-sky injections): dRe = {summary['controls_and_nulls']['injection_bias_re_arcsec']:+.2f}\", dmu0 = {summary['controls_and_nulls']['injection_bias_mu0_mag']:+.2f} mag, C(7.5\", 26.3) = {c_at_disc:.3f}, mu0_50(7.5\") = {mu50_re75:.2f}")
    print(f"Uncataloged surface density (forced-LS {area_forced:.2f} deg^2, C={c_at_disc:.2f}): {surf_dens:.2f} deg^-2 (95% Poisson CI: [{ci_lo:.2f}, {ci_hi:.2f}] deg^-2)")
    print("\nDistance Scenarios (assuming HSC Re = 7.44\", m_g0 = 20.53):")
    for sc in summary["distance_scenarios"]:
        d_mpc = sc["d_mpc"]
        dm = 5.0 * math.log10(d_mpc * 1e6) - 5.0
        re_kpc = hsc["re_arcsec"] * d_mpc * 1000.0 / 206265.0
        M_g0 = mg_hsc0 - dm
        assert abs(re_kpc - sc["re_kpc"]) < 0.03
        print(f"  - {sc['env']:42s} | D = {d_mpc:5.1f} Mpc | Re = {re_kpc:4.2f} kpc | M_g0 = {M_g0:6.2f}")
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
