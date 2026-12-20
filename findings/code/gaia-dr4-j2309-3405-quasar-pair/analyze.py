#!/usr/bin/env python3
"""Reproduce every number quoted in findings/gaia-dr4-j2309-3405-quasar-pair.md.

Inputs (same directory as this script):
  lightcurve.csv     Gaia DR4 gaiadr4.grav_lens_observation per-transit G photometry of components A and B
  measurements.json  catalogue values copied verbatim from ESA Gaia TAP, Legacy Surveys DR10, AllWISE,
                     2dFGRS/GAMA, and the stored control / benchmark / chance-alignment inputs

Requires Python 3.9+, numpy and scipy. Usage:
  python3 findings/code/gaia-dr4-j2309-3405-quasar-pair/analyze.py
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
M = json.loads((HERE / "measurements.json").read_text(encoding="utf-8"))
C_KMS = 299792.458


def sep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    """Great-circle separation (haversine), arcsec."""
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600.0


def header(t: str) -> None:
    print(f"\n== {t}")


# ----------------------------------------------------------------------------- 1. geometry & Gaia
A, B = M["components"]["A"], M["components"]["B"]
header("Geometry and Gaia DR4 catalogue values")
ga, gb = A["grav_lens_component"], B["grav_lens_component"]
sep = sep_arcsec(ga["ra_deg"], ga["dec_deg"], gb["ra_deg"], gb["dec_deg"])
sep_gs = sep_arcsec(A["gaia_source"]["ra_deg"], A["gaia_source"]["dec_deg"], B["gaia_source"]["ra_deg"], B["gaia_source"]["dec_deg"])
cen_ra, cen_dec = (ga["ra_deg"] + gb["ra_deg"]) / 2, (ga["dec_deg"] + gb["dec_deg"]) / 2
print(f"separation A-B (GravLens component positions) = {sep:.3f} arcsec   [gaia_source positions: {sep_gs:.3f} arcsec]")
print(f"pair centroid (ICRS) = {cen_ra:.6f}, {cen_dec:.6f} deg;  |b| = {abs(A['gaia_source']['b_deg']):.1f} deg")
print(f"Gaia G (gaia_source) A / B = {A['gaia_source']['phot_g_mean_mag']:.2f} / {B['gaia_source']['phot_g_mean_mag']:.2f}")
za, zb = A["qso_candidates"]["redshift_qsoc"], B["qso_candidates"]["redshift_qsoc"]
print(f"QSOC z A / B = {za:.3f} / {zb:.3f};  |dz| = {abs(zb - za):.4f};  "
      f"68% intervals A [{A['qso_candidates']['redshift_qsoc_lower']:.3f}, {A['qso_candidates']['redshift_qsoc_upper']:.3f}] "
      f"B [{B['qso_candidates']['redshift_qsoc_lower']:.3f}, {B['qso_candidates']['redshift_qsoc_upper']:.3f}]")
print(f"DSC P(quasar) A / B = {A['gaia_source']['classprob_dsc_combmod_quasar']:.7f} / {B['gaia_source']['classprob_dsc_combmod_quasar']:.7f}")
pm_sig = max(abs(c["gaia_source"][f"{k}_mas_yr"] / c["gaia_source"][f"{k}_error_mas_yr"])
             for c in (A, B) for k in ("pmra", "pmdec"))
plx_sig = max(abs(c["gaia_source"]["parallax_mas"] / c["gaia_source"]["parallax_error_mas"]) for c in (A, B))
print(f"max single-coordinate |pm|/sigma = {pm_sig:.2f};  max |parallax|/sigma = {plx_sig:.2f}")
gc = M["grav_lens_combination"]
print(f"DPAC grav_lens_combination: {gc['name']}, n_components={gc['n_components']}, flag={gc['flag']}, "
      f"chi2r={gc['chi2r']:.2f}, Wasserstein={gc['wasserstein_distance']:.4f};  table holds "
      f"{gc['table_size']['n_distinct_systems'] / 1e6:.2f} million distinct systems")

# ----------------------------------------------------------------------------- 2. WISE
header("WISE colours (AB -> Vega: + (3.339 - 2.699) offset difference = +0.640)")
W = M["wise"]
off = W["ab_minus_vega"]["W2"] - W["ab_minus_vega"]["W1"]
for k in ("A", "B"):
    fl = W["tractor_flux_nanomaggies_ab"][k]
    ab = -2.5 * math.log10(fl["flux_w1"] / fl["flux_w2"])
    print(f"Tractor {k}: W1-W2 = {ab:.3f} AB (catalogue w1_w2 {W['tractor_ls_dr10_south_w1_w2_ab'][k]:.3f}) = {ab + off:.3f} Vega")
fs = {b: sum(W["tractor_flux_nanomaggies_ab"][k][b] for k in "AB") for b in ("flux_w1", "flux_w2")}
ab_sum = -2.5 * math.log10(fs["flux_w1"] / fs["flux_w2"])
aw = W["allwise"]
print(f"summed Tractor A+B: {ab_sum:.3f} AB = {ab_sum + off:.3f} Vega;  AllWISE (blended) W1-W2 = "
      f"{aw['w1_vega'] - aw['w2_vega']:.3f} +/- {math.hypot(aw['w1_err'], aw['w2_err']):.3f} Vega;  Stern+12 cut >= {W['stern12_agn_cut_w1_w2_vega']} Vega")

# ----------------------------------------------------------------------------- 3. spectroscopy positions
header("Archival spectroscopy positions")
sp = M["spectroscopy"]["2dfgrs"]
p = sp["pointing_icrs_deg"]
print(f"2dFGRS {sp['target']} z={sp['z']:.2f} (quality {sp['quality']}, '{sp['observer_comment']}'); pointing offset from "
      f"centroid / A / B = {sep_arcsec(p['ra'], p['dec'], cen_ra, cen_dec):.2f} / "
      f"{sep_arcsec(p['ra'], p['dec'], ga['ra_deg'], ga['dec_deg']):.2f} / {sep_arcsec(p['ra'], p['dec'], gb['ra_deg'], gb['dec_deg']):.2f} arcsec "
      f"(fibre radius {sp['fibre_aperture_diameter_arcsec'] / 2:.2f} arcsec)")
gm = M["spectroscopy"]["gama"]
print(f"GAMA {gm['spectrum']}: z={gm['z']} NQ={gm['nq']} at {sep_arcsec(gm['ra'], gm['dec'], A['gaia_source']['ra_deg'], A['gaia_source']['dec_deg']):.2f} arcsec from A (not secure)")

# ----------------------------------------------------------------------------- 4. light curves
header("Gaia DR4 GravLens per-transit G light curves")
per: dict[str, dict[int, dict[str, float]]] = {"A": {}, "B": {}}
n_null = 0
with open(HERE / "lightcurve.csv", newline="", encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        if not r["g_mag"] or not r["g_flux"]:
            n_null += 1
            continue
        flux, ferr = float(r["g_flux"]), float(r["g_flux_error"])
        per[r["component"]][int(r["transit_id"])] = {"t": float(r["epoch"]), "mag": float(r["g_mag"]),
                                                     "merr": 1.0857 * ferr / flux, "flux": flux, "ferr": ferr}
print(f"rows with null G excluded: {n_null}")
for img in ("A", "B"):
    d = list(per[img].values())
    mags = np.array([v["mag"] for v in d])
    errs = np.array([v["merr"] for v in d])
    ts = np.array([v["t"] for v in d])
    wmean = np.average(mags, weights=1 / errs ** 2)
    chi2 = float(np.sum(((mags - wmean) / errs) ** 2))
    dof = len(mags) - 1
    sig_int = math.sqrt(max(np.var(mags, ddof=1) - np.mean(errs ** 2), 0.0))
    print(f"{img}: N={len(mags)}, span={ts.max() - ts.min():.0f} d, <G>={mags.mean():.3f}, RMS={mags.std(ddof=1):.3f}, "
          f"median err={np.median(errs):.3f}, chi2_red={chi2 / dof:.1f}, sigma_int={sig_int:.3f} mag")

bt = sorted((v["t"], k) for k, v in per["B"].items())
btimes = np.array([x[0] for x in bt])
common = []
for ka, va in per["A"].items():
    j = int(np.argmin(np.abs(btimes - va["t"])))
    if abs(btimes[j] - va["t"]) < 0.001:  # same focal-plane crossing
        common.append((ka, bt[j][1]))
common.sort(key=lambda x: per["A"][x[0]]["t"])
mA = np.array([per["A"][a]["mag"] for a, _ in common])
mB = np.array([per["B"][b]["mag"] for _, b in common])
tC = np.array([per["A"][a]["t"] for a, _ in common])
pr, sr = stats.pearsonr(mA, mB), stats.spearmanr(mA, mB)
yrs = np.floor((tC - tC.min()) / 365.25)
bins = sorted(set(yrs))
bA = np.array([mA[yrs == y].mean() for y in bins])
bB = np.array([mB[yrs == y].mean() for y in bins])
r_year = stats.pearsonr(bA, bB).statistic
print(f"paired transits = {len(common)};  Pearson r(A,B) = {pr.statistic:.3f} (p = {pr.pvalue:.1e});  "
      f"Spearman rho = {sr.statistic:.3f};  yearly-binned r = {r_year:.3f} ({len(bins)} bins)")


def frac(f: np.ndarray, e: np.ndarray) -> float:
    mu = float(np.mean(f))
    ex = float(np.var(f, ddof=1) - np.mean(e ** 2))
    return math.sqrt(ex) / mu if ex > 0 else 0.0


fA = np.array([per["A"][a]["flux"] for a, _ in common])
fB = np.array([per["B"][b]["flux"] for _, b in common])
eA = np.array([per["A"][a]["ferr"] for a, _ in common])
eB = np.array([per["B"][b]["ferr"] for _, b in common])
print(f"flux-exchange test, fractional intrinsic scatter: A = {frac(fA, eA):.3f}, B = {frac(fB, eB):.3f}, "
      f"A+B = {frac(fA + fB, np.hypot(eA, eB)):.3f}")


def dcf(t1, f1, e1, t2, f2, e2, lags, width):
    """Edelson & Krolik (1988) discrete correlation function, lag = t2 - t1."""
    a1, a2 = f1 - f1.mean(), f2 - f2.mean()
    s1 = max(f1.var() - np.mean(e1 ** 2), 1e-30)
    s2 = max(f2.var() - np.mean(e2 ** 2), 1e-30)
    u = np.outer(a1, a2) / math.sqrt(s1 * s2)
    dt = t2[None, :] - t1[:, None]
    out = []
    for lag in lags:
        m = np.abs(dt - lag) <= width / 2
        n = int(m.sum())
        if n >= 5:
            out.append((float(lag), float(u[m].mean()), float(u[m].std(ddof=1) / math.sqrt(n - 1)), n))
    return out


fa = np.array([[v["t"], v["flux"], v["ferr"]] for v in per["A"].values()])
fb = np.array([[v["t"], v["flux"], v["ferr"]] for v in per["B"].values()])
res = dcf(fa[:, 0], fa[:, 1], fa[:, 2], fb[:, 0], fb[:, 1], fb[:, 2], np.arange(-400, 401, 25.0), 50.0)
pk = max(res, key=lambda x: x[1])
z0 = min(res, key=lambda x: abs(x[0]))
print(f"DCF (t_B - t_A, 50-d bins, -400..+400 d): peak {pk[1]:.2f} +/- {pk[2]:.2f} at {pk[0]:+.0f} d; "
      f"at 0 d {z0[1]:.2f} +/- {z0[2]:.2f}")

header("Same analysis on four known lensed doubles (stored outputs)")
ctl = M["lightcurve_controls_known_lenses"]
for n, c in ctl.items():
    print(f"{n:16s} sep {c['separation_arcsec']:.2f}\"  N={c['n_paired_transits']:3d}  r={c['pearson_r_mag']:+.2f}  "
          f"yearly r={c['yearly_binned_r']:+.2f}  A/B/A+B={c['frac_sigma_int_A']:.3f}/{c['frac_sigma_int_B']:.3f}/"
          f"{c['frac_sigma_int_A_plus_B']:.3f}  DCF peak {c['dcf_peak']:.2f}")
rs = [c["pearson_r_mag"] for c in ctl.values()]
dp = [c["dcf_peak"] for c in ctl.values()]
print(f"control range: r = {min(rs):+.2f} .. {max(rs):+.2f};  DCF peak = {min(dp):.2f} .. {max(dp):.2f}")

# ----------------------------------------------------------------------------- 5. deflector
header("Deflector limit (LS DR10 South r-band Tractor residual)")
D = M["deflector_limit_ls_dr10_south"]
s = D["psfsize_r_arcsec"] / (2 * math.sqrt(2 * math.log(2)))
f_enc = 1 - math.exp(-D["aperture_radius_arcsec"] ** 2 / (2 * s ** 2))
m5 = 22.5 - 2.5 * math.log10(5 * D["sigma_ap_nmgy"] / f_enc)
print(f"PSF FWHM {D['psfsize_r_arcsec']:.2f}\", aperture r={D['aperture_radius_arcsec']}\", f_enc={f_enc:.3f}, "
      f"sigma_ap={D['sigma_ap_nmgy']:.4f} nMgy -> 5-sigma point-source limit r > {m5:.2f};  gap residual S/N = {D['gap_residual_snr']:+.2f}")
theta_e = math.radians(sep / 2 / 3600)
sis = {x: C_KMS * math.sqrt(theta_e / (4 * math.pi * x)) for x in (0.4, 0.6, 0.8)}
print("SIS velocity dispersion needed for theta_E = sep/2 (assumed D_ls/D_s): "
      + ", ".join(f"{x}: {v:.0f} km/s" for x, v in sis.items()))

# ----------------------------------------------------------------------------- 6. benchmark & chance
header("Selection benchmark and chance-alignment control")
bm = M["benchmark_ducourant18"]
print(f"known lenses recovered by the same cuts (|b|>=20 deg, resolved 0.45-4.5\"): "
      f"{bm['n_selected_resolved']}/{bm['n_highlat_resolved']} = {100 * bm['n_selected_resolved'] / bm['n_highlat_resolved']:.0f}%")
ca = M["chance_alignment"]
r1, r2 = ca["annulus_arcsec"]
ann_deg2 = math.pi * (r2 ** 2 - r1 ** 2) / 3600 ** 2
n_any = 0.5 * ca["density_per_deg2"] ** 2 * ca["sky_area_b20_deg2"] * ann_deg2
print(f"QSO density {ca['density_per_deg2']:.2f}/deg^2 over {ca['sky_area_b20_deg2']:.0f} deg^2 (|b|>20): expected unrelated pairs at "
      f"{r1}-{r2}\" = {n_any:.1f} (any dz); with |dz|<0.11: {n_any * ca['p_abs_dz_lt']['0.11']:.2f}")
print("\nDone.")
