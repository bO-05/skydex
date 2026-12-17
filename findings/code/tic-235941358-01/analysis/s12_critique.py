"""Skydex entry, step 12: freeze the numbers adopted from the independent critique of 2026-12-16 into one small file.

The critique (an AI referee asked to break the candidate, not confirm it) ran its own scripts c01-c21 on public data in
out/critique/.  This step copies the measurements the entry adopts, together with the raw catalogue rows they rest on, so
the entry can quote them and verify.py can re-derive the ones that are recomputable offline.  Each block names its source.
reads  out/critique/c03_search2min.json, c03b_sap_short.json, c03c_sap_trim.json, c04_summary.json, c05_ffi_test.json,
       c05_null_max.npy, c06_pixels.json, c07_common.json, c08_shape.json, c09_rv.json, c10_companions.json, c12_tri.json,
       c15_s119.json, c16_sector14.json, c18_s17_dip.json; out/skydex/raw/hgca.tsv, dvr.xml
writes out/skydex/export/independent_review.json
usage: python skydex/tic235941358/s12_critique.py
"""
import json, re
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; C = HERE.parent / "critique"; EX = HERE / "export"
J = lambda f: json.load(open(C / f))
R = lambda x, n=3: round(float(x), n)
out = dict(note="Numbers measured by the independent critique of 2026-12-16 (an AI referee asked to break the candidate; its own code on "
                "public data), plus the raw rows they rest on. 'source' names the critique script or archive file.")

# verdict: section 1 of the critique report (a scenario Monte Carlo plus judgment, not a formal validation)
out["verdict"] = dict(source="critique report, section 1 (scenario Monte Carlo c20 + judgment)", false_alarm=0.003, false_alarm_max=0.01,
                      astrophysical_fp=0.032, astrophysical_fp_range=[0.01, 0.08], planet_on_target=0.965, planet_on_target_range=[0.91, 0.99])

s = J("c03_search2min.json"); sb = J("c03b_sap_short.json"); st = J("c03c_sap_trim.json")
out["blind_search_2min"] = dict(source="c03_search2min.py: BLS on SPOC 2-min PDCSAP S17-26, 2-45 d, 150 block-scrambled copies",
                                P=R(s["pdc"]["P"], 4), snr=R(s["pdc"]["depth_snr"], 2), snr_on_scramble_grid=R(s["scramble"]["real_max_snr"], 3),
                                next_peaks=[[R(p, 2), R(q, 2)] for p, q in s["pdc"]["top_peaks"][1:4]], inverted_top_snr=R(s["pdc_inverted"]["depth_snr"], 2),
                                scramble_null_max=[R(x, 3) for x in s["scramble"]["null_max_list"]], n_stars_in_survey=19427)
out["sap_search"] = dict(source="c03b_sap_short.py, c03c_sap_trim.py: same search on SAP flux",
                         top_P=R(sb["sap"]["P"], 2), top_snr=R(sb["sap"]["snr"], 1), top_T0_btjd=R(sb["sap"]["T0"], 2), snr_at_15p96=R(sb["sap"]["snr_at_15p96"], 1),
                         trimmed_top_P=R(st["sap"]["P"], 1), trimmed_top_snr=R(st["sap"]["snr"], 1), trimmed_snr_at_15p96=R(st["sap"]["snr_at_15p96"], 1),
                         trimmed_rank_distinct=6)

f = J("c05_ffi_test.json"); nm = np.load(C / "c05_null_max.npy")
edges = np.arange(-1.0, 6.01, 0.25)
out["ffi_recovery"] = dict(source="c05_ffi_test.py: ephemerides allowed by the 2-min data only, applied to TESS-SPOC PDCSAP S40-86, 20,000 null ephemerides",
                           n_allowed=f["search"]["n_allowed"], real_single=R(f["tess_spoc_s40_86"]["single"]["S"], 2), real_max=R(f["tess_spoc_s40_86"]["max"]["S"], 2),
                           depth_ppm=R(f["tess_spoc_s40_86"]["max"]["depth_ppm"], 0), z_single_vs_nulls=R(f["tess_spoc_s40_86"]["null_single"]["z_of_real"], 1),
                           n_null=int(nm.size), null_max_max=R(nm.max(), 2), n_null_ge_real=int((nm >= f["tess_spoc_s40_86"]["max"]["S"]).sum()),
                           null_max_hist_edges=[R(x, 2) for x in edges], null_max_hist=np.histogram(np.clip(nm, edges[0], edges[-1] - 1e-9), edges)[0].tolist(),
                           other_reductions={k: dict(max=R(f[k]["max"]["S"], 2), n_null=f[k]["null_max"]["n"], n_ge=f[k]["null_max"]["n_ge"]) for k in ("tess_spoc_sap", "qlp_s40_86", "tars_s40_86")},
                           inverted_max=R(f["tess_spoc_inverted"]["max"]["S"], 2))

p = J("c04_summary.json")["products"]
out["per_transit_by_reduction"] = dict(source="c04_pertransit.py: each transit fitted with the shape fixed, errors rescaled on null phases",
                                       rows={k: dict(n=v["n"], n_pos=v["n_pos"], depth_ppm=R(v["depth_ppm"], 0), err_ppm=R(v["err_ppm"], 0))
                                             for k, v in p.items() if k in ("SPOC PDCSAP", "SPOC SAP", "TESS-SPOC PDCSAP", "TESS-SPOC SAP", "QLP KSPSAP/DET", "TARS FLUX", "TASOC-TPF CORR")})

cm = J("c07_common.json")
out["neighbour_stars"] = dict(source="c07_common.py: 12 stars on the same CCDs folded on the target ephemeris",
                              n=cm["comparison_ensemble_pdc"]["n_stars"], pdc_ppm=[R(cm["comparison_ensemble_pdc"]["wmean_depth_ppm"], 0), R(cm["comparison_ensemble_pdc"]["err_ppm"], 0)],
                              sap_ppm=[R(cm["comparison_ensemble_sap"]["wmean_depth_ppm"], 0), R(cm["comparison_ensemble_sap"]["err_ppm"], 0)])
d = J("c18_s17_dip.json")
out["s17_common_dip"] = dict(source="c18_s17_dip.py: dip at BTJD ~1780.05 (6-10 h before transit -60)", btjd=1780.05,
                             target_pdc_ppm=[R(d["target"]["SPOC pdc"][0], 0), R(d["target"]["SPOC pdc"][1], 0)], target_sap_ppm=[R(d["target"]["SPOC sap"][0], 0), R(d["target"]["SPOC sap"][1], 0)],
                             n_neighbours=d["others_summary"]["n"], n_neighbours_negative_sap=d["others_summary"]["sap_negative"], neighbour_median_sap_ppm=R(d["others_summary"]["sap_median"], 0))

sh = J("c08_shape.json"); e = sh["ephemeris"]; ps = sh["phase_scan"]
out["shape_and_phase"] = dict(source="c08_shape.py: combined fit, trapezoid scan, density profile, odd/even, all-phase scan, per-transit times",
                              depth_ppm=[R(e["depth_ppm"], 0), R(e["depth_err_ppm"], 0)], snr_calibrated=R(e["snr"], 1), P=e["P"], P_err=e["P_err"],
                              dchi2_by_ingress_fraction={k: R(v, 1) for k, v in sh["trapezoid"]["dchi2_by_t12frac"].items()},
                              density_profile_target=[dict(rho=r["rho"], dchi2=R(r["dchi2"], 2), b=R(r["b"], 2), k=R(r["k"], 3)) for r in sh["density_profile_target"] if r["rho"] in (0.6, 1.5, 2.34, 2.8, 3.5)],
                              companion_eclipse_dchi2_vs_target=[R(r["dchi2_vs_best_target"], 2) for r in sh["density_profile_companion"]],
                              odd_ppm=[R(sh["aliases"]["odd"]["depth_ppm"], 0), R(sh["aliases"]["odd"]["err_ppm"], 0)], even_ppm=[R(sh["aliases"]["even"]["depth_ppm"], 0), R(sh["aliases"]["even"]["err_ppm"], 0)],
                              transit_times_min=[[int(n), R(x, 2)] for n, x in sh["ttv_minutes"]],
                              phase_scan_1p3h=dict(n_phases=ps["1.3"]["n_phases"], max_other_depth_ppm=R(ps["1.3"]["max_other_depth_ppm"], 0), max_other_S=R(ps["1.3"]["max_other_S"], 1),
                                                   half_phase_ppm=[R(ps["1.3"]["at_half_phase"]["depth_ppm"], 0), R(ps["1.3"]["at_half_phase"]["err_ppm"], 0)],
                                                   at_plus_1p97d_ppm=R(ps["1.3"]["at_plus_1p97d"]["depth_ppm"], 0), at_plus_1p97d_S=R(ps["1.3"]["at_plus_1p97d"]["S"], 1)),
                              half_phase_4h_ppm=[R(ps["4.0"]["at_half_phase"]["depth_ppm"], 0), R(ps["4.0"]["at_half_phase"]["err_ppm"], 0)])

px = J("c06_pixels.json")
out["pixels_2min_only"] = dict(source="c06_pixels.py: PRF fit to the 9 two-minute transits only (our pixel test uses 35 transits incl. FFI)",
                               n=px["localisation"]["n_images"], target_e_s=[R(px["three_star_fit"]["target"]["dip_e_s"], 1), R(px["three_star_fit"]["target"]["err"], 1)],
                               target_z=R(px["three_star_fit"]["target"]["z"], 1), radius_3sigma_arcsec=R(px["localisation"]["max_sep_within_3sig"], 0),
                               nb43_e_s=[R(px["three_star_fit"]["nb43"]["dip_e_s"], 2), R(px["three_star_fit"]["nb43"]["err"], 2)], nb43_needed_e_s=[27, 80],
                               giant_e_s=[R(px["three_star_fit"]["giant"]["dip_e_s"], 1), R(px["three_star_fit"]["giant"]["err"], 1)], giant_needed_e_s=[290, 1100])

rv = J("c09_rv.json")
out["rv_cross_check"] = dict(source="c09_rv.py (same Gaia/CfA/HIRES velocities)", gaia_cfa_circular_mjup=R(rv["Gaia + CfA | my ephemeris"]["mjup3"], 2),
                             hires_shared_zero_point_mjup=R(rv["Gaia + CfA + HIRES (one zero point for the 2 HIRES nights) | my ephemeris"]["mjup3"], 2),
                             eccentric_worst_mjup_without_sqrt_1_e2=R(rv["eccentric_worst"]["mjup"], 2))

cp = J("c10_companions.json")["grid"]
out["companion_survival"] = dict(source="c10_companions.py: random orbits kept if they pass the HGCA anomaly (3 sigma), RUWE, 37 yr of RVs and the Gaia DR4 imaging recovery curve",
                                 a_au=cp["single M dwarf (planet/BD-host scenario)|0.12"]["a_au"],
                                 surviving={k.split("|")[1]: [R(r["all"], 3) for r in v["rows"]] for k, v in cp.items() if k.startswith("single")})

h = [l.split("\t") for l in open(HERE / "raw" / "hgca.tsv") if l.strip() and not l.startswith("#")]
row = dict(zip([x.strip() for x in h[0]], [x.strip() for x in h[3]]))
out["hgca_row"] = dict(source="VizieR J/ApJS/254/42 (Brandt 2021), HIP 96780, out/skydex/raw/hgca.tsv",
                       **{k: float(row[k]) for k in ("plx", "pmRA", "pmDE", "e_pmRA", "e_pmDE", "pmRAhg", "pmDEhg", "e_pmRAhg", "e_pmDEhg", "chi2")})

t = J("c12_tri.json")["variants"]
out["triceratops_rerun"] = dict(source="c12_tri.py: TRICERATOPS 1.1.0 with the critique's own folded light curve, 3 runs per case; C and D use hypothetical contrast curves",
                                cases={k: dict(mean=R(v["FPP_mean"], 3), lo=R(min(v["FPP"]), 3), hi=R(max(v["FPP"]), 3)) for k, v in t.items()})

s14 = J("c16_sector14.json")
out["sector14"] = dict(source="c16_sector14.py: TESScut FFI cutout of sector 14", btjd_range=[R(x, 2) for x in s14["t_range"]],
                       target_ccd_column=R(s14["target_ccd_column"], 1), first_science_column=s14["first_science_column"],
                       cutout_median_range_e_s=[R(s14["median_image_min"], 1), R(s14["median_image_max"], 1)])
s119 = J("c15_s119.json")
out["sector119"] = dict(source="tess.mit.edu/observations/sector-119 (read 2026-12-16): 3-29 July 2027; c15_s119.py", dates_utc=["2027-07-03", "2027-07-29"],
                        btjd_range=[R(x, 4) for x in s119["sector_btjd"]], single_transit_err_ppm=R(s119["single_transit_error_ppm_200s"], 0),
                        deg_from_camera3_boresight=R(s119["deg_from_cam3_boresight"], 1))

x = open(HERE / "raw" / "dvr.xml", encoding="utf-8", errors="replace").read()
grab = lambda pat: [float(v) for v in re.search(pat, x, re.S).groups()]
out["spoc_dv"] = dict(source="SPOC DV report tess2019199201929-s0014-s0026-0000000235941358-00353_dvr.xml",
                      centroid_offset_arcsec=grab(r'msTicCentroidOffsets>.*?meanSkyOffset value="([-\d.Ee]+)" uncertainty="([-\d.Ee]+)"'),
                      ghost_core_halo=grab(r'coreApertureCorrelationStatistic value="([-\d.Ee]+)".*?haloApertureCorrelationStatistic value="([-\d.Ee]+)"'),
                      weak_secondary_mes_phase_d_depth=grab(r'weakSecondary maxMes="([-\d.Ee]+)" maxMesPhaseInDays="([-\d.Ee]+)".*?depthPpm value="([-\d.Ee]+)" uncertainty="([-\d.Ee]+)"'))
out["stellar_literature"] = dict(latham2002=dict(source="VizieR J/AJ/124/1144/table1 (queried 2026-12-16)", teff=5250, m_h=-1.0, logg=4.5),
                                 carney1994=dict(source="Carney et al. 1994, AJ 107, 2240, as read by the critique (not re-checked here)", teff=5314, m_h=-0.86, mass=0.66))
json.dump(out, open(EX / "independent_review.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("wrote", EX / "independent_review.json", (EX / "independent_review.json").stat().st_size, "bytes")
