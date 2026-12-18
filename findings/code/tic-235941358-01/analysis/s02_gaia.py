"""Skydex entry, step 2: Gaia DR3/DR4 and archival radial velocities of TIC 235941358 = HIP 96780 (audit action 8).

- Gaia DR4 gaia_source row (RUWE, ipd flags, RV summary), NSS / acceleration / exoplanet / variability tables,
  astrophysical parameters (DR3, DR4 ap_xp, ap_rvs), and all Gaia DR4 sources within 60".
- Gaia DR4 epoch RVs (DataLink EPOCH_PARAMETERS_RVS_SINGLE, 40 transits 2014-2019) and the CfA RVs of Latham et al. 2002
  (VizieR J/AJ/124/1144/table2, 12 epochs 1982-1991).
- Limits: K at the transit period (circular, phase fixed by the transit) -> minimum mass of the transiting body;
  long-period companions: noiseless RV signal of random circular orbits on a (mass, separation) grid, detectable if
  the chi-square excess over a constant (two zero-points, CfA-Gaia offset prior 0 +- 0.3 km/s) exceeds 25.
- Hipparcos-Gaia accelerations: Brandt 2021 (J/ApJS/254/42) chi2 and Kervella et al. 2022 (J/A+A/623/A72) PMa S/N.
usage: python skydex/tic235941358/s02_gaia.py   -> out/skydex/gaia.json, gaia_epoch_rv.csv, cfa_rv.csv
"""
import csv, io, json, math, urllib.parse, urllib.request, zipfile
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
RAW = HERE / "raw"; RAW.mkdir(exist_ok=True)
SID = 2294770622181866496
UA = {"User-Agent": "catalog-check-script/0.1"}
fit = json.load(open(HERE / "fit_rho.json"))
P, T0 = fit["P_d"][1], fit["T0_btjd"][1]
MSTAR = 0.79


def tap(adql, timeout=180):
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql})
    return list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read().decode())))


def vizier(source, **kw):
    q = {"-source": source, "-out.all": "", **kw}
    txt = urllib.request.urlopen(urllib.request.Request("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?" + urllib.parse.urlencode(q), headers=UA), timeout=120).read().decode()
    lines = [l for l in txt.splitlines() if l and not l.startswith("#")]
    hdr = lines[0].split("\t")
    return [dict(zip(hdr, [x.strip() for x in l.split("\t")])) for l in lines[3:]]


out = {}
g4 = tap(f"SELECT * FROM gaiadr4.gaia_source WHERE source_id = {SID}")[0]
keep4 = ["ra", "dec", "ref_epoch", "parallax", "parallax_error", "pmra", "pmdec", "ruwe", "astrometric_excess_noise", "astrometric_gof_al",
         "ipd_frac_multi_peak", "ipd_gof_harmonic_amplitude", "ipd_frac_odd_win", "phot_g_mean_mag", "bp_rp", "radial_velocity", "radial_velocity_error",
         "rv_nb_transits", "rv_renormalised_gof", "rv_expected_sig_to_noise", "rv_assumed_sb2", "fraction_double_lined", "vbroad", "phot_variable_flag",
         "teff", "logg", "mh", "ap_origin"]
out["dr4_source"] = {k: g4.get(k) for k in keep4}
tables = {}
for t in ("nss_two_body_orbit", "nss_acceleration_astro", "nss_multiplicity", "nss_resolved_pair", "rvs_two_body_orbit", "rv_combined_orbital_solutions",
          "gaia_exoplanet_candidates", "vari_planetary_transit", "vari_eclipsing_binary", "vari_rad_vel_statistics", "astrometric_satellite_detections"):
    try: tables[t] = len(tap(f"SELECT source_id FROM gaiadr4.{t} WHERE source_id = {SID}"))
    except Exception as ex: tables[t] = f"ERROR {ex}"[:120]
out["dr4_tables_rows"] = tables
ap = {}
for t, cols in (("gaiadr3.astrophysical_parameters", "teff_gspphot, logg_gspphot, mh_gspphot, radius_gspphot, teff_gspspec, logg_gspspec, mh_gspspec, alphafe_gspspec, radius_flame, mass_flame, lum_flame, age_flame"),
                ("gaiadr4.ap_xp", "teff_gspphot, logg_gspphot, mh_gspphot, radius_gspphot, mass_gspphot, radius_flame, mass_flame, lum_flame, age_flame"),
                ("gaiadr4.ap_rvs", "teff_gspspec, teff_gspspec_calib, logg_gspspec, mh_gspspec, radius_flame_spec, mass_flame_spec, teff_gspspec_ann, mh_gspspec_ann")):
    try: ap[t] = tap(f"SELECT {cols} FROM {t} WHERE source_id = {SID}")[0]
    except Exception as ex: ap[t] = f"ERROR {ex}"[:120]
out["astrophysical_parameters"] = ap
g3 = tap(f"SELECT ruwe, rv_nb_transits, rv_chisq_pvalue, rv_renormalised_gof, rv_amplitude_robust, non_single_star FROM gaiadr3.gaia_source WHERE source_id = {SID}")[0]
out["dr3_source"] = g3
nb = tap("SELECT source_id, ra, dec, phot_g_mean_mag, parallax, pmra, pmdec, ruwe FROM gaiadr4.gaia_source WHERE "
         f"1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {g4['ra']}, {g4['dec']}, {60 / 3600}))")
for r in nb:
    r["sep_arcsec"] = math.hypot((float(r["ra"]) - float(g4["ra"])) * math.cos(math.radians(float(g4["dec"]))), float(r["dec"]) - float(g4["dec"])) * 3600
out["dr4_within_60as"] = sorted([{k: r[k] for k in ("source_id", "sep_arcsec", "phot_g_mean_mag", "parallax", "ruwe")} for r in nb], key=lambda r: r["sep_arcsec"])

# ---- epoch RVs
fn = RAW / "epochrv.zip"
if not fn.exists():
    data = urllib.parse.urlencode({"ID": f"Gaia DR4 {SID}", "RELEASE": "Gaia DR4", "RETRIEVAL_TYPE": "EPOCH_PARAMETERS_RVS_SINGLE",
                                   "DATA_STRUCTURE": "DATAMODEL_STANDARD", "FORMAT": "csv", "USE_ZIP_ALWAYS": "true", "VALID_DATA": "false"}).encode()
    fn.write_bytes(urllib.request.urlopen(urllib.request.Request("https://gea.esac.esa.int/data-server/data", data=data, headers=UA), timeout=400).read())
z = zipfile.ZipFile(fn)
rows = list(csv.DictReader(io.StringIO(z.read([n for n in z.namelist() if n.endswith(".csv")][0]).decode())))
ok = [r for r in rows if r["rv_validity_flag"].lower() == "true" and r["radial_velocity"]]
tg = np.array([float(r["obs_time_rv"]) + 2455197.5 for r in ok])          # TCB days since 2010-01-01 -> BJD(TCB)
vg = np.array([float(r["radial_velocity"]) for r in ok]); eg = np.array([float(r["radial_velocity_error"]) for r in ok])
with open(HERE / "gaia_epoch_rv.csv", "w") as fh:
    fh.write("bjd_tcb,rv_kms,rv_err_kms\n")
    for a, b, c in zip(tg, vg, eg): fh.write(f"{a:.5f},{b:.4f},{c:.4f}\n")
cfa = vizier("J/AJ/124/1144/table2", Name="G261-10*", **{"-out.max": "100"})
tc = np.array([float(r["HJD"]) for r in cfa]); vc = np.array([float(r["HRV"]) for r in cfa]); ec = np.array([float(r["e_HRV"]) for r in cfa])
with open(HERE / "cfa_rv.csv", "w") as fh:
    fh.write("hjd,rv_kms,rv_err_kms\n")
    for a, b, c in zip(tc, vc, ec): fh.write(f"{a:.5f},{b:.3f},{c:.3f}\n")


def wmean(v, e):
    w = 1 / e ** 2; m = (w * v).sum() / w.sum(); return float(m), float(1 / math.sqrt(w.sum())), float((w * (v - m) ** 2).sum())


mg, smg, chig = wmean(vg, eg); mc, smc, chic = wmean(vc, ec)
ph = ((tg - 2457000 - T0) / P) % 1
A = np.c_[np.ones_like(vg), -np.sin(2 * np.pi * ph)]
w = 1 / eg ** 2
cov = np.linalg.inv(A.T @ (A * w[:, None])); beta = cov @ (A.T @ (w * vg))
chi_orb = float((w * (vg - A @ beta) ** 2).sum()); scale = max(1.0, math.sqrt(chi_orb / (len(vg) - 2)))
K, sK = float(beta[1]), float(math.sqrt(cov[1, 1]) * scale)
kfac = 28.4329 * (P / 365.25) ** (-1 / 3) * MSTAR ** (-2 / 3) / 1000          # km/s per Jupiter mass (sin i = 1, Mp << M*)
out["rv"] = dict(gaia_n=len(vg), gaia_n_all=len(rows), gaia_span_d=float(tg.max() - tg.min()), gaia_mean=mg, gaia_mean_err=smg, gaia_chi2_const=chig,
                 gaia_dof=len(vg) - 1, gaia_rms=float(np.std(vg)), gaia_median_err=float(np.median(eg)),
                 cfa_n=len(vc), cfa_span_d=float(tc.max() - tc.min()), cfa_mean=mc, cfa_mean_err=smc, cfa_chi2_const=chic, cfa_dof=len(vc) - 1,
                 cfa_minus_gaia=mc - mg, cfa_minus_gaia_err=math.hypot(smc, smg), baseline_yr=float((tg.mean() - tc.mean()) / 365.25),
                 K_at_P=K, K_err=sK, K_3sigma=abs(K) + 3 * sK, kms_per_mjup=kfac, Mp_max_mjup_3sigma=(abs(K) + 3 * sK) / kfac,
                 K_for_13mjup=13 * kfac, K_for_80mjup=80 * kfac, phase_coverage=float(np.ptp(np.sort(ph))), mstar_assumed=MSTAR)
r = out["rv"]
print(f"Gaia DR4: {r['gaia_n']} valid of {r['gaia_n_all']} RVs over {r['gaia_span_d']:.0f} d, mean {mg:.3f} +- {smg:.3f}, chi2 {chig:.1f}/{len(vg) - 1}, rms {r['gaia_rms']:.2f} (median err {r['gaia_median_err']:.2f})")
print(f"CfA 1982-91: {len(vc)} RVs over {r['cfa_span_d']:.0f} d, mean {mc:.3f} +- {smc:.3f}, chi2 {chic:.1f}/{len(vc) - 1}; CfA - Gaia = {mc - mg:+.2f} +- {r['cfa_minus_gaia_err']:.2f} km/s over {r['baseline_yr']:.1f} yr")
print(f"K at P = {K:+.3f} +- {sK:.3f} km/s -> 3 sigma {r['K_3sigma']:.2f} km/s = {r['Mp_max_mjup_3sigma']:.1f} M_Jup (13 M_Jup gives {13 * kfac:.2f}, 80 M_Jup {80 * kfac:.1f} km/s)")

# ---- long-period companion grid (circular, random orientation and phase); detectable if dchi2 > 25
rng = np.random.default_rng(7)
t_all = np.r_[tc, tg]; e_all = np.r_[ec, eg]; is_g = np.r_[np.zeros(tc.size, bool), np.ones(tg.size, bool)]
masses = [0.08, 0.15, 0.3, 0.5]; seps = [0.5, 1, 2, 5, 10, 20, 50, 100]
grid = {}
for m in masses:
    for a in seps:
        Pyr = math.sqrt(a ** 3 / (MSTAR + m)); Kc = 29.78 * m / math.sqrt((MSTAR + m) * a)     # km/s, circular
        det = 0
        for _ in range(400):
            inc = math.acos(rng.uniform(0, 1)); phi = rng.uniform(0, 2 * math.pi)
            v = Kc * math.sin(inc) * np.sin(2 * np.pi * t_all / (Pyr * 365.25) + phi)
            # best constant model with separate CfA/Gaia zero points tied by a 0.3 km/s prior on their offset
            X = np.c_[(~is_g).astype(float), is_g.astype(float)]
            Wt = 1 / e_all ** 2
            Mx = X.T @ (X * Wt[:, None]) + np.array([[1, -1], [-1, 1]]) / 0.3 ** 2
            c = np.linalg.solve(Mx, X.T @ (Wt * v))
            d2 = float((Wt * (v - X @ c) ** 2).sum() + (c[0] - c[1]) ** 2 / 0.3 ** 2)
            det += d2 > 25
        grid[f"{m}Msun@{a}au"] = det / 400
out["companion_grid"] = dict(rule="fraction of random circular orbits with RV chi2 excess > 25 (CfA 1982-91 + Gaia DR4 2014-19, zero-point offset prior 0.3 km/s)",
                             masses_msun=masses, seps_au=seps, frac_detected=grid)
for m in masses:
    print(f"  {m:4.2f} Msun: " + "  ".join(f"{a}au {grid[f'{m}Msun@{a}au']:.2f}" for a in seps))
try:
    h = vizier("J/ApJS/254/42", HIP="96780")[0]
    k = vizier("J/A+A/623/A72", HIP="96780")[0]
    out["hgca_brandt2021"] = {x: h.get(x) for x in ("chi2", "pmRA", "pmDE", "pmRAhg", "pmDEhg", "pmRAhip", "pmDEhip")}
    out["pma_kervella"] = {x: k.get(x) for x in ("PMaH", "BinH", "PMaG2", "BinG2", "M2n", "RUWE", "M1", "R1")}
    print("HGCA chi2", h.get("chi2"), "; Kervella PMa S/N (Hip, DR2)", k.get("PMaH"), k.get("PMaG2"), "sensitivity M2 at 1 au", k.get("M2n"), "M_Jup")
except Exception as ex:
    out["hgca_error"] = str(ex)[:200]
json.dump(out, open(HERE / "gaia.json", "w"), indent=1)
print("tables:", tables)
print("Gaia DR4 within 60\":", [(round(r["sep_arcsec"], 1), r["phot_g_mean_mag"]) for r in out["dr4_within_60as"]])
