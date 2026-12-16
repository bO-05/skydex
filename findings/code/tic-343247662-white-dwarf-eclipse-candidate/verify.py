#!/usr/bin/env python3
"""Recompute the headline numbers of the TIC 343247662 Skydex entry from the bundled tables.

Python standard library only. Run from the repository root or from this folder:
    python3 -I -B findings/code/tic-343247662-white-dwarf-eclipse-candidate/verify.py

Inputs (beside this script):
  search_log_extracts_2026-12-13.json   recorded search and exploratory fold, used for the approximate drift
  tess_eclipse_times.csv           five TESS SPOC per-sector mid-eclipse times (BTJD = BJD_TDB - 2457000)
  eclipse_predictions_2026-12-14_to_2027-06-30.csv   formal prediction errors
  atlas_forced_photometry_fold.csv ATLAS forced photometry near the white dwarf, 2022-2026, after quality cuts,
                                   with BJD_TDB (geocentric) and phase on the TESS ephemeris
  tess_sector_depths.csv           per-sector SPOC crowding keywords and PDCSAP/SAP depths at the final ephemeris
                                   (fixed-shape fits; errors approximate, see tess_sector_depths.py)
  gaia_dr3_neighbours_10arcsec.csv VizieR I/355 cone distances and Gaia DR3 positions
  measurements.json                Gaia DR3 astrometry, VHS DR5 photometry, white-dwarf-alone model magnitudes,
                                   radial-velocity test assumptions, and the values recorded in our analysis files
Labels in [brackets] give the value quoted in the entry.
"""
import ast
import csv
import json
import math
import os
import random
from statistics import mean, median

HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, "measurements.json")))
with open(os.path.join(HERE, "search_log_extracts_2026-12-13.json")) as source:
    logs = json.load(source)
P_PUB, T0_PUB = 0.1320661355, 2460975.319594


def line(label, value, recorded=None):
    print("  %-58s %s%s" % (label, value, "" if recorded is None else "   [entry: %s]" % recorded))


# ---------------------------------------------------------------- 1. TESS linear ephemeris
print("1. TESS linear ephemeris (weighted least squares, T0 nearest the weighted-mean cycle)")
rows = list(csv.DictReader(open(os.path.join(HERE, "tess_eclipse_times.csv"))))
n = [int(r["cycle_label"]) for r in rows]
t = [float(r["tc_btjd"]) for r in rows]   # fit in BTJD (= BJD_TDB - 2457000) to keep full precision
s = [float(r["sigma_min"]) / 1440.0 for r in rows]
w = [1 / x ** 2 for x in s]
W = sum(w)
nbar = sum(wi * ni for wi, ni in zip(w, n)) / W
tbar = sum(wi * ti for wi, ti in zip(w, t)) / W
Snn = sum(wi * (ni - nbar) ** 2 for wi, ni in zip(w, n))
P = sum(wi * (ni - nbar) * (ti - tbar) for wi, ni, ti in zip(w, n, t)) / Snn
res = [ti - (tbar + P * (ni - nbar)) for ni, ti in zip(n, t)]
chi2 = sum(wi * r ** 2 for wi, r in zip(w, res))
chi2r = chi2 / (len(t) - 2)
scale = math.sqrt(max(chi2r, 1.0))
sP = scale / math.sqrt(Snn)
n0 = round(nbar)                      # the published T0 is the eclipse nearest the weighted-mean cycle
T0 = tbar + P * (n0 - nbar) + 2457000.0
sT0 = scale * math.sqrt(1 / W + (n0 - nbar) ** 2 / Snn)
line("P (d)", "%.10f +- %.1e" % (P, sP), "0.1320661355 +- 4.5e-9")
line("P (h)", "%.6f" % (P * 24), "3.169587")
line("T0 (BJD_TDB)", "%.6f +- %.7f d (%.2f s)" % (T0, sT0, sT0 * 86400), "2460975.319594 +- 0.0000107 d (0.92 s)")
line("reduced chi2 (5 times, 2 parameters)", "%.2f" % chi2r, "1.42")
line("O-C per sector (s)", ", ".join("S%s %+.1f" % (r["sector"], x * 86400) for r, x in zip(rows, res)), "<= 4 s")
line("max |O-C| (s)", "%.1f" % max(abs(x) * 86400 for x in res))
line("cycles between first and last sector time", "%d" % (n[-1] - n[0]))
line("T0 matches published to (s)", "%.2f" % ((T0 - T0_PUB) * 86400))

old_period = float(logs["exploratory_fold_TIC_343247662"]["P_d"])
line("approximate drift from S103 (min, common box offset unknown)",
     ", ".join("S%s %.2f" % (r["sector"], (n[-1] - cycle) * (old_period - P) * 1440)
               for r, cycle in zip(rows[:-1], n[:-1])))
with open(os.path.join(HERE, "eclipse_predictions_2026-12-14_to_2027-06-30.csv")) as predictions:
    line("maximum tabulated formal timing error (s)",
         "%.2f" % (max(float(r["sigma_min"]) for r in csv.DictReader(predictions)) * 60))

# ---------------------------------------------------------------- 1b. TESS per-sector depths and crowding
print("1b. TESS per-sector PDCSAP fits at the final ephemeris (one light curve per sector: 20 s in S101/S103;")
print("    fixed trapezoid shape, so errors and the tests below are approximate)")
with open(os.path.join(HERE, "tess_sector_depths.csv")) as table:
    all_fits = list(csv.DictReader(table))
D = [r for r in all_fits if r["sector"] in ("65", "66", "93") or r["cadence_s"] == "20"]


def wmean(key):
    v = [float(r[key + "_depth"]) for r in D]
    e = [float(r[key + "_err"] if key != "pdcsap_template" else r["pdcsap_template_depth_err"]) for r in D]
    w = [1 / x ** 2 for x in e]
    m = sum(a * b for a, b in zip(w, v)) / sum(w)
    return m, 1 / math.sqrt(sum(w)), sum(a * (b - m) ** 2 for a, b in zip(w, v))


line("CROWDSAP by sector", ", ".join("S%s %.3f" % (r["sector"], float(r["crowdsap"])) for r in D), "0.030-0.040")
line("PDCSAP template depth by sector", ", ".join("S%s %.2f+-%.2f" % (r["sector"], float(r["pdcsap_template_depth"]),
     float(r["pdcsap_template_depth_err"])) for r in D), "0.88, 0.77, 0.72, 0.65, 0.75")
m_, e_, c_ = wmean("pdcsap_template")
line("weighted mean depth; chi2 (4 dof)", "%.3f +- %.3f; %.1f" % (m_, e_, c_), "0.720 +- 0.014; chi2 22.0")
line("SAP depth range (fraction of aperture flux)", "%.4f-%.4f" % (min(float(r["sap_template_depth"]) for r in D),
     max(float(r["sap_template_depth"]) for r in D)), "2.4-3.0%")
s103 = next(r for r in all_fits if r["sector"] == "103" and r["cadence_s"] == "120")
line("S103 SAP depth at 120 s (%)", "%.2f" % (100 * float(s103["sap_template_depth"])), "3.17")
line("max |SAP depth / (CROWDSAP x PDCSAP depth) - 1|", "%.3f" % max(abs(float(r["sap_template_depth"]) /
     float(r["crowdsap_x_pdcsap_depth"]) - 1) for r in D))
o, ev, sc = wmean("pdcsap_odd"), wmean("pdcsap_even"), wmean("pdcsap_secondary")
line("odd / even depth; difference (sigma)", "%.3f +- %.3f / %.3f +- %.3f; %.1f" % (o[0], o[1], ev[0], ev[1],
     (o[0] - ev[0]) / math.hypot(o[1], ev[1])), "0.733 / 0.708, 0.9 sigma")
r65 = next(r for r in D if r["sector"] == "65")
line("S65 flag (odd > 1): odd / even depth; difference (sigma)", "%.3f +- %.3f / %.3f +- %.3f; %.2f" % (
     float(r65["pdcsap_odd_depth"]), float(r65["pdcsap_odd_err"]), float(r65["pdcsap_even_depth"]),
     float(r65["pdcsap_even_err"]), (float(r65["pdcsap_odd_depth"]) - float(r65["pdcsap_even_depth"])) /
     math.hypot(float(r65["pdcsap_odd_err"]), float(r65["pdcsap_even_err"]))), "1.007 / 0.758, 2.46 sigma")
line("depth at phase 0.5", "%.3f +- %.3f" % (sc[0], sc[1]), "0.006 +- 0.014")

# These checks compare the historical columns with saved outputs, without rerunning the survey.
print("1c. Search log arithmetic (recorded controls, no estimate of the target false-alarm probability)")
gate = logs["gate_fm"]
holdout = gate["n_holdout"]
for key in ("holdout_inv_fp_joint", "holdout_shuffle_fp_joint"):
    line("T=8 " + key, "%d/%d" % (round(gate["T=8.00"][key] * holdout), holdout))
for interval, (fraction, count) in gate["earth_recall_by_Tmag_T8_joint"].items():
    line("T=8 Earth-size injections, Tmag " + interval, "%d/%d" % (round(fraction * count), count))
search = {r["sector"]: r for r in logs["search_rows_TIC_343247662"]}
line("flare-masked samples by sector (120 s)", ", ".join(
    "S%s %s" % (sector, search[sector]["n_flare_masked"]) for sector in sorted(search, key=int)), "all zero")
fold = ast.literal_eval(logs["exploratory_fold_TIC_343247662"]["per_sector_depths"])
for row in all_fits:
    sector = row["sector"]
    expected = ("", "")
    if row["cadence_s"] == "120":
        record = search[sector]
        expected = ("%.5f" % float(record["depth"]), "%.5f" % fold[int(sector)])
        snr, inv = float(record["snr"]), float(record["snr_inv"])
        line("S%s search SNR / inverted, box width (min), pass" % sector,
             "%.1f / %.1f, %.1f, %s" % (snr, inv, float(record["dur"]) * 1440, snr > max(8, 2 * inv)))
    if (row["search_bls_box_depth_120s"], row["exploratory_fold_box_depth"]) != expected:
        raise ValueError("Historical column mismatch in " + row["spoc_file"])

# ---------------------------------------------------------------- 2. ATLAS fold on the TESS ephemeris
print("2. ATLAS forced photometry at the fixed TESS period, epoch and window")
A = list(csv.DictReader(open(os.path.join(HERE, "atlas_forced_photometry_fold.csv"))))
dph = max(abs((((float(a["bjd_tdb"]) - T0_PUB) / P_PUB + 0.5) % 1 - 0.5) - float(a["phase"])) for a in A)
line("points after cuts", len(A), "1,958")
line("phase recomputed from BJD_TDB, max difference (s)", "%.3f" % (dph * P_PUB * 86400))
atlas = M["atlas_recorded"]
half = atlas["shaded_half_width_min"] / (1440 * P_PUB)
core = atlas["core_half_width_min"] / (1440 * P_PUB)
baseline = atlas["baseline_min"] / (1440 * P_PUB)
for band in ("c", "o"):
    b = [a for a in A if a["band"] == band]
    ph = [float(a["phase"]) for a in b]
    f = [float(a["flux_ujy"]) for a in b]
    wt = [1 / float(a["flux_err_ujy"]) ** 2 for a in b]
    out = [i for i, p in enumerate(ph) if abs(p) > baseline]
    inn = [i for i, p in enumerate(ph) if abs(p) < core]
    centre = median(f[i] for i in out)
    scatter = 1.4826 * median(abs(f[i] - centre) for i in out)
    formal = median(float(b[i]["flux_err_ujy"]) for i in out)
    fo = sum(wt[i] * f[i] for i in out) / sum(wt[i] for i in out)
    # Drop each core observation once, retaining the fitted baseline.
    total = sum(wt[i] * f[i] for i in inn)
    weight = sum(wt[i] for i in inn)
    depth = 1 - total / weight / fo
    leave_out = [1 - (total - wt[i] * f[i]) / (weight - wt[i]) / fo for i in inn]
    centre_jk = mean(leave_out)
    jackknife = math.sqrt((len(inn) - 1) * mean((x - centre_jk) ** 2 for x in leave_out))
    rng = random.Random(0)            # stdlib re-run: its null set differs from our numpy run, so z differs slightly
    nulls = []
    for _ in range(500):
        off = rng.uniform(4 * half, 1 - 4 * half)
        ii = [i for i, p in enumerate(ph) if abs(((p + off + 0.5) % 1) - 0.5) < core]
        if ii:
            nulls.append(1 - sum(wt[i] * f[i] for i in ii) / sum(wt[i] for i in ii) / fo)
    mu = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / len(nulls))
    rec = M["atlas_recorded"][band]
    line("ATLAS %s: core samples (|dt| < %.2f min); within +-%.2f min" % (band, atlas["core_half_width_min"], atlas["shaded_half_width_min"]),
         "%d; %d" % (len(inn), sum(abs(p) < half for p in ph)),
         "%s; %s" % (rec["n_core"], rec["n_within_1p65min"]))
    line("ATLAS %s: outside ±%g min, 1.4826 MAD / median error (uJy)" % (band, atlas["baseline_min"]),
         "%.1f / %.1f" % (scatter, formal))
    line("ATLAS %s: depth +- approximate fixed-baseline jackknife" % band,
         "%.3f +- %.3f" % (depth, jackknife), "%.3f +- %.3f" % (rec["depth"], rec["jackknife_error"]))
    line("ATLAS %s: stdlib re-run, z; nulls >= observed / non-empty" % band,
         "%.1f; %d/%d" % ((depth - mu) / sd, sum(x >= depth for x in nulls), len(nulls)))
    line("ATLAS %s: recorded NumPy run (not recomputed here)" % band,
         "z = %s; %d/%d" % (rec["z_numpy_seed0"], rec["null_exceedances"], rec["null_trials_nonempty"]))
line("core half-width (min), recorded", M["atlas_recorded"]["core_half_width_min"])
# timing: depth versus trial offset of the eclipse window, both bands normalised by out-of-eclipse medians
med = {}
for band in ("c", "o"):
    v = sorted(float(a["flux_ujy"]) for a in A if a["band"] == band and abs(float(a["phase"])) > 3 * half)
    med[band] = v[len(v) // 2] if len(v) % 2 else 0.5 * (v[len(v) // 2 - 1] + v[len(v) // 2])
rel = [(float(a["phase"]), float(a["flux_ujy"]) / med[a["band"]]) for a in A]
offs = [-4 * half + 8 * half * k / 160 for k in range(161)]
dep = []
for o in offs:
    v = [r for p, r in rel if abs(p - o) < core]
    dep.append(1 - sum(v) / len(v) if v else float("nan"))
k = max(range(len(dep)), key=lambda j: dep[j] if dep[j] == dep[j] else -9)
sel = [j for j in range(len(dep)) if dep[j] > 0.5 * dep[k]]
cen = sum(offs[j] * dep[j] for j in sel) / sum(dep[j] for j in sel)
line("ATLAS c+o: dip peak / half-max centroid (min from prediction)",
     "%+.2f / %+.2f" % (offs[k] * P_PUB * 1440, cen * P_PUB * 1440), "-0.25 / -0.13")

seasons = {}
for a in A:                           # per-season, per-band normalisation by the out-of-eclipse median
    seasons.setdefault(2022 + int((float(a["mjd_utc"]) - 59580) // 365.25), []).append(a)
txt = []
for y, rows_y in sorted(seasons.items()):
    fo = {bd: median([float(a["flux_ujy"]) for a in rows_y if a["band"] == bd and abs(float(a["phase"])) > 3 * half])
          for bd in ("c", "o")}
    v = [float(a["flux_ujy"]) / fo[a["band"]] for a in rows_y if abs(float(a["phase"])) < core]
    txt.append("%d: %.2f (n=%d)" % (y, sum(v) / len(v), len(v)))
line("ATLAS in-eclipse mean relative flux by season", ", ".join(txt), "0.60-0.73")

# ---------------------------------------------------------------- 3. Wide companion (Gaia DR3)
print("3. Wide companion (Gaia DR3, epoch 2016.0)")
g = M["gaia_dr3"]
wd, cp = g["wd"], g["wide_companion"]


def from_wd(ra, dec):
    a, b = map(math.radians, (dec, wd["dec"]))
    h = math.sin((a - b) / 2) ** 2 + math.cos(a) * math.cos(b) * math.sin(math.radians(ra - wd["ra"]) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


with open(os.path.join(HERE, "gaia_dr3_neighbours_10arcsec.csv")) as table:
    neighbours = {row["Source"]: row for row in csv.DictReader(table)}
for key in ("neighbour_1p1arcsec", "neighbour_7p3arcsec"):
    row = neighbours[g[key]["source_id"]]
    wd_sep = from_wd(float(row["RA_ICRS [deg]"]), float(row["DE_ICRS [deg]"]))
    line("I/355 %s from cone centre / WD (arcsec)" % row["Source"],
         "%s / %.3f" % (row["_r [arcsec]"], wd_sep))
triage = logs["triage_row_TIC_343247662"]
line("triage to 2016.0 / 16 yr of WD motion (arcsec)", "%.3f / %.3f" %
     (from_wd(float(triage["ra"]), float(triage["dec"])), 16 * math.hypot(wd["pmra"], wd["pmdec"]) / 1000))
sep = from_wd(cp["ra"], cp["dec"])
dmu = math.hypot(wd["pmra"] - cp["pmra"], wd["pmdec"] - cp["pmdec"])
line("separation (arcsec)", "%.1f" % sep, "25.3")
line("projected separation (au) at the WD parallax", "%.0f" % (sep / (wd["parallax"] / 1000)), "about 3,070")
line("inverse parallax distance (pc), parallax error only", "%.1f +- %.1f" %
     (1000 / wd["parallax"], 1000 * wd["parallax_error"] / wd["parallax"] ** 2), "121.4 +- 0.7")
line("parallax difference (sigma)", "%.1f" % ((cp["parallax"] - wd["parallax"]) / math.hypot(wd["parallax_error"], cp["parallax_error"])))
line("proper-motion difference (mas/yr)", "%.2f" % dmu, "0.25")
line("tangential-velocity difference (km/s)", "%.2f" % (4.74047 * dmu / wd["parallax"]), "0.14")
line("WD absolute G (no extinction)", "%.2f" % (wd["G"] + 5 * math.log10(wd["parallax"] / 100)), "11.20")

# ---------------------------------------------------------------- 4. VHS DR5 near-infrared limit on the companion
print("4. VISTA VHS DR5: extra light (linearized photometric errors only, 3-sigma Ks limits)")
v = M["vhs_dr5"]
for name, mod in v["wd_alone_models"].items():
    j_ratio = 10 ** (-0.4 * (v["J"] - mod["J_pred"]))
    j_err = j_ratio * 0.4 * math.log(10) * v["J_err"]
    line("%s: J excess (fraction of WD flux)" % name, "%+.3f +- %.3f" % (j_ratio - 1, j_err))
    ratio = 10 ** (-0.4 * (v["Ks"] - mod["Ks_pred"]))
    err = ratio * 0.4 * math.log(10) * v["Ks_err"]
    lim = (ratio - 1) + 3 * err
    ks_c = mod["Ks_pred"] - 2.5 * math.log10(lim)
    line("%s: Ks excess (fraction of WD flux)" % name, "%+.2f +- %.2f" % (ratio - 1, err), {"GF": "-0.05 +- 0.11", "V2": "+0.03 +- 0.12"}[name[:2]])
    line("%s: 3-sigma companion limit M_Ks >=" % name, "%.2f" % (ks_c - v["distance_modulus"]), {"GF": "12.99", "V2": "12.70"}[name[:2]])
kwd = v["ks_wd_used_for_anchors"]               # 17.0, as in our VHS script
for name, mk in v["anchors_MK"].items():
    kc = mk + v["distance_modulus"]
    tot = -2.5 * math.log10(10 ** (-0.4 * kc) + 10 ** (-0.4 * kwd))
    line("WD + %s: system Ks; brighter than observed by" % name, "%.2f; %.1f mag" % (tot, v["Ks"] - tot),
         {"Pr": "14.15; 2.9", "TR": "15.05; 2.0"}[name[:2]])

# ---------------------------------------------------------------- 5. One-night radial-velocity test
print("5. Radial-velocity mass trials (circular orbits; G = 6.674e-11, Msun = 1.989e30, as in our script)")
G, MSUN = 6.674e-11, 1.989e30


def K(P_d, m_other, m_tot, i_deg):
    return (2 * math.pi * G / (P_d * 86400)) ** (1 / 3) * m_other * MSUN * math.sin(math.radians(i_deg)) / \
        (m_tot * MSUN) ** (2 / 3) / 1e3


a = M["rv_test_assumptions"]["scenario_a"]
for m2, kp in zip(a["m2"], a["K_wd_kms_published"]):
    line("(a) WD %.2f + companion %.2f Msun, P = 3.17 h, i = 84: K_WD" % (a["M_wd"], m2),
         "%.1f km/s (i = 90: %.1f)" % (K(P_PUB, m2, a["M_wd"] + m2, 84), K(P_PUB, m2, a["M_wd"] + m2, 90)), kp)
b = M["rv_test_assumptions"]["scenario_b"]
line("(b) hypothetical scale: 0.55 + 0.55 Msun, 6.34 h, i = 88: K each",
     "%.1f km/s (i = 90: %.1f)" % (K(2 * P_PUB, 0.55, 1.10, 88), K(2 * P_PUB, 0.55, 1.10, 90)), b["K_each_kms_published"][0])

# ---------------------------------------------------------------- 6. Densities and eclipse geometry
print("6. Conditional density at P and eclipse durations (circular orbits; R in Rsun, cgs constants)")
Pd = P_PUB
line("Roche-lobe-filling mean density, 110 / P_h^2 (g/cm^3)", "%.2f" % (110 / (Pd * 24) ** 2), "about 11")
Gc = 6.674e-8
line("fluid tidal-disruption limit, coefficient 2.44: 3 pi 2.44^3 / (G P^2)",
     "%.2f" % (3 * math.pi * 2.44 ** 3 / (Gc * (Pd * 86400) ** 2)), "15.8 (agrees with our earlier 16)")
RSUN, MS = 6.957e10, 1.989e33


def a_rsun(P_days, mtot):
    return (Gc * mtot * MS * (P_days * 86400) ** 2 / (4 * math.pi ** 2)) ** (1 / 3) / RSUN


def t14_min(P_days, a, rsum, i_deg):
    """Total duration for a circular orbit: (P/pi) asin(sqrt(rsum^2 - (a cos i)^2) / (a sin i))."""
    b = a * math.cos(math.radians(i_deg))
    if b >= rsum:
        return 0.0
    return P_days * 1440 / math.pi * math.asin(math.sqrt(rsum ** 2 - b ** 2) / (a * math.sin(math.radians(i_deg))))


def covered(r1, r2, d):
    """Fraction of a uniform disk of radius r1 hidden by an opaque disk of radius r2 at centre distance d."""
    if d >= r1 + r2:
        return 0.0
    if d <= abs(r2 - r1):
        return min(1.0, (r2 / r1) ** 2)
    a1 = r1 ** 2 * math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    a2 = r2 ** 2 * math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    a3 = 0.5 * math.sqrt((-d + r1 + r2) * (d + r1 - r2) * (d - r1 + r2) * (d + r1 + r2))
    return (a1 + a2 - a3) / (math.pi * r1 ** 2)


aQ = a_rsun(2 * Pd, 1.10)
line("(b) 0.55 + 0.55 Msun at 2P: separation a (Rsun); relative speed (km/s)",
     "%.3f; %.1f" % (aQ, 2 * math.pi * aQ * RSUN / (2 * Pd * 86400) / 1e5), "1.788; 342.6")
line("(b) central eclipse T14 for R = 0.014 + 0.014 Rsun (min)", "%.2f" % t14_min(2 * Pd, aQ, 0.028, 90), "1.90 vs fitted 3.30")
line("(b) T14 at i = 88 deg (0 = no eclipse); minimum i for any eclipse",
     "%.2f; %.2f deg" % (t14_min(2 * Pd, aQ, 0.028, 88), math.degrees(math.acos(0.028 / aQ))), "0; 89.10 deg")
example = M["scenario_a_illustration"]
aP = a_rsun(Pd, example["M_wd"] + example["m2"])
r1, r2, inclination = example["R_wd_Rsun"], example["R2_Rsun"], example["i_deg"]
line("(a) illustration: 0.57 + 0.05 Msun, R 0.01285 + 0.10 Rsun, i = 84: T14 (min)",
     "%.2f" % t14_min(Pd, aP, r1 + r2, inclination), example["T14_min"])
line("(a) same: peak fraction of a uniform WD hidden by a dark disk",
     "%.2f" % covered(r1, r2, aP * math.cos(math.radians(inclination))), example["peak_loss_dark_disk_uniform_wd"])
