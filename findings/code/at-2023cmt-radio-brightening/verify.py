#!/usr/bin/env python3
"""Selected arithmetic and bin checks for the AT 2023cmt entry, from the supplied summaries.

Scope: the script takes the bundled radio fits, noise values, positions, ZTF alert magnitudes, NEOWISE
visit means, SDSS line fluxes and ATLAS bin means/formal errors and ASKAP pixel values as given. It recomputes the significances,
limits, ratios, separations, intervals and conditional arithmetic stated in the entry, re-derives each
ATLAS bin's adopted error and score from the bin table, and checks that each plot series in the entry (VLASS,
ASKAP, ATLAS o, in that order) equals the derived points in order. It does not refit images, re-bin raw exposures, replay searches or compare prose.
Standard library only. Run from the repository root:
    python3 -I -B findings/code/at-2023cmt-radio-brightening/verify.py
Inputs: measurements.json, atlas_bins_30d.csv, askap_measurements.csv (this folder) and the entry markdown
(plot series, compared in order).
Exit status 0 when every check passes.
"""
import csv, datetime as dt, json, math, pathlib, re, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent
ENTRY = HERE.parent.parent / "at-2023cmt-radio-brightening.md"
M = json.loads((HERE / "measurements.json").read_text())
FAIL = []


def check(label, value, expected, tol):
    ok = abs(value - expected) <= tol
    print(("ok  " if ok else "FAIL"), f"{label}: {value:.6g} (stated {expected})")
    if not ok:
        FAIL.append(label)


def same(label, value, expected):
    ok = value == expected
    print(("ok  " if ok else "FAIL"), f"{label}: {value} (stated {expected})")
    if not ok:
        FAIL.append(label)


def sep(a, b):
    r1, d1, r2, d2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


MJD0 = dt.datetime(1858, 11, 17)
mjd_date = lambda m: (MJD0 + dt.timedelta(days=m)).date().isoformat()


def decimal_year(mjd):
    t = MJD0 + dt.timedelta(days=mjd)
    y0, y1 = dt.datetime(t.year, 1, 1), dt.datetime(t.year + 1, 1, 1)
    return t.year + (t - y0).total_seconds() / (y1 - y0).total_seconds()


def lum_distance_mpc(z, h0, om, n=2000):
    f = lambda x: 1 / math.sqrt(om * (1 + x) ** 3 + 1 - om)
    h = z / n
    s = f(0) + f(z) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    return (1 + z) * 299792.458 / h0 * s * h / 3


V = M["vlass"]
E = V["epochs"]
P = M["positions"]
O = M["optical_ir"]

print("== VLASS epoch times")
for e in E:
    t = dt.datetime.fromisoformat(e["date_obs_utc"])
    check(f"epoch {e['epoch']} MJD from DATE-OBS", (t - MJD0).total_seconds() / 86400, e["mjd"], 1e-6)

print("== VLASS fixed-centre beam fits (local noise only)")
for e, s in zip(E, [0.23, 0.16, -0.21, 18.99]):
    check(f"epoch {e['epoch']} beam fit S/N", e["beam_fit"] / e["beam_fit_noise"], s, 0.01)
e3, e4 = E[2], E[3]
w = [1 / e["beam_fit_noise"] ** 2 for e in E[:3]]
mean = sum(wi * e["beam_fit"] for wi, e in zip(w, E[:3])) / sum(w)
check("epochs 1.1-3.1 constant level (mJy/beam)", mean, 0.010, 0.0005)
check("epochs 1.1-3.1 constant level error", 1 / math.sqrt(sum(w)), 0.078, 0.0005)
q = math.hypot(e4["beam_fit_noise"], e3["beam_fit_noise"])
check("epoch 4.1 minus 3.1 (mJy/beam)", e4["beam_fit"] - e3["beam_fit"], 3.10, 0.005)
check("epoch 4.1 minus 3.1 error", q, 0.22, 0.005)
check("epoch 4.1 minus 3.1 (sigma)", (e4["beam_fit"] - e3["beam_fit"]) / q, 14.3, 0.05)
check("epoch 3.1 5-sigma limit", 5 * e3["beam_fit_noise"], 0.72, 0.005)
lim = max(5 * e["beam_fit_noise"] for e in E[:3])
check("largest earlier 5-sigma limit", lim, 0.75, 0.005)
check("epoch 4.1 / largest earlier 5-sigma limit", e4["beam_fit"] / lim, 4.1, 0.05)
s = M["assumptions"]["stress_scale"]
lowest_e4 = min(e4["beam_fit"], e4["bilinear"], e4["nearest"])
check("stress ratio with the largest earlier beam-fit 5-sigma limit instead", lowest_e4 * 0.8 / (5 * max(e["beam_fit_noise"] for e in E[:3]) * 1.2), 2.14, 0.005)
check("stress: lowest 4.1 estimate -20% over largest earlier 5x map rms +20%", lowest_e4 * (1 - s) / (5 * max(e["map_rms"] for e in E[:3]) * (1 + s)), 2.42, 0.005)

print("== Field controls (median ratios)")
src = V["field_controls"]["sources"]
for k, want in zip(range(3), [0.97, 0.87, 0.88]):
    check(f"median epoch 4.1 / epoch {k + 1}.1", statistics.median(c["amp"][3] / c["amp"][k] for c in src), want, 0.005)
allr = [c["amp"][3] / c["amp"][k] for c in src for k in range(3)]
check("lowest individual ratio", min(allr), 0.76, 0.005)
check("highest individual ratio", max(allr), 1.43, 0.005)

print("== Positions (arcsec)")
check("search position to TNS (Gaia report)", sep(P["search_position"], P["tns_position"]), 0.085, 0.001)
check("free-Gaussian centre to TNS", sep(P["vlass_e4_free_gaussian_centre"], P["tns_position"]), 0.28, 0.005)
check("free-Gaussian centre to SDSS host position", sep(P["vlass_e4_free_gaussian_centre"], P["sdss_host_photometric_position"]), 0.24, 0.005)
check("Gaia DR3 1330299187166137600 to search position", sep(P["gaia_dr3_1330299187166137600"], P["search_position"]), 0.09, 0.005)
check("Gaia DR3 1330299187166137600 to TNS position", sep(P["gaia_dr3_1330299187166137600"], P["tns_position"]), 0.010, 0.001)
g3 = M["host"]["gaia_dr3_1330299187166137600"]
check("Gaia DR3 G", g3["phot_g_mean_mag"], 19.3, 0.05)
check("Gaia DR3 parallax (mas)", g3["parallax_mas"][0], -0.8, 0.05)
check("Gaia DR3 parallax error (mas)", g3["parallax_mas"][1], 0.3, 0.05)
rows = O["ztf_alerce_detections"]["rows"]
mra = sum(r[5] for r in rows) / len(rows)
mde = sum(r[6] for r in rows) / len(rows)
check("mean ZTF alert position to search position", sep((mra, mde), P["search_position"]), 0.118, 0.001)

print("== Timing (days, observer frame)")
d0 = O["tns"]["discovery_mjd"]
check("Gaia discovery MJD from UTC", (dt.datetime.fromisoformat(O["tns"]["discovery_utc"]) - MJD0).total_seconds() / 86400, d0, 1e-6)
check("epoch 3.1 after Gaia discovery", e3["mjd"] - d0, 4.42, 0.005)
check("epoch 4.1 after epoch 3.1", e4["mjd"] - e3["mjd"], 918.52, 0.005)
check("epoch 4.1 after Gaia discovery", e4["mjd"] - d0, 922.94, 0.005)

print("== ZTF alerts (ALeRCE)")
same("detections", len(rows), 26)
same("g detections", sum(r[1] == 1 for r in rows), 15)
same("r detections", sum(r[1] == 2 for r in rows), 11)
same("all positive differences", all(r[2] == 1 for r in rows), True)
same("UTC dates", len({mjd_date(r[0]) for r in rows}), 18)
same("first date", mjd_date(min(r[0] for r in rows)), "2023-03-17")
same("last date", mjd_date(max(r[0] for r in rows)), "2023-05-26")

print("== NEOWISE visit means")
vis = {r[0]: r for r in O["neowise_visits"]["rows"]}
a, b = vis["2023-02-10"], vis["2023-07-22"]
for band, i, j, dv, de, sg in [("W1", 2, 3, 0.21, 0.02, 9.1), ("W2", 5, 6, 0.51, 0.06, 8.0)]:
    d = a[i] - b[i]
    e = math.hypot(a[j], b[j])
    check(f"{band} brightening Feb to Jul 2023 (mag)", d, dv, 0.005)
    check(f"{band} brightening error", e, de, 0.005)
    check(f"{band} brightening (sigma)", d / e, sg, 0.05)
check("W1 Feb 2024 visit mean", vis["2024-02-12"][2], 14.33, 0.005)
same("NEOWISE visits", len(vis), 22)
same("NEOWISE retained exposures", sum(r[1] for r in vis.values()), 471)

print("== ATLAS forced photometry, 30-day bins")
lines = (HERE / "atlas_bins_30d.csv").read_text().splitlines()
stats = {}
for ln in lines:
    if ln.startswith("# filter"):
        t = ln.split()
        stats[t[2]] = dict(n=int(t[4]), med=float(t[6]), mad=float(t[8]), unbinned=int(t[10]))
    elif ln.startswith("# rows_total"):
        t = ln.split()
        rows_total, kept_total = int(t[2]), int(t[4])
bins = list(csv.DictReader([ln for ln in lines if not ln.startswith("#")]))
for bn in bins:
    st = stats[bn["filter"]]
    err = max(float(bn["formal_err_uJy"]), st["mad"] / math.sqrt(int(bn["n"])))
    z = (float(bn["mean_uJy"]) - st["med"]) / err
    if abs(err - float(bn["err_uJy"])) > 0.002 or abs(z - float(bn["z"])) > 0.002:
        FAIL.append("atlas bin " + bn["filter"] + bn["bin_start_mjd"])
pos = [bn for bn in bins if float(bn["z"]) >= 5]
neg = [bn for bn in bins if float(bn["z"]) <= -5]
same("positive >= 5 sigma bins (c, o)", (sum(b["filter"] == "c" for b in pos), sum(b["filter"] == "o" for b in pos)), (4, 5))
same("positive bins: first and last exposure", (mjd_date(min(float(b["first_mjd"]) for b in pos)), mjd_date(max(float(b["last_mjd"]) for b in pos))), ("2023-02-23", "2023-07-24"))
cb = [b for b in pos if b["filter"] == "c" and b["bin_start_mjd"] == "59970"][0]
same("c event bin exposures", (int(cb["n"]), mjd_date(float(cb["first_mjd"])), mjd_date(float(cb["last_mjd"]))), (3, "2023-02-23", "2023-02-23"))
check("c 2023-02-23 flux (uJy)", float(cb["mean_uJy"]), 204, 0.5)
check("c 2023-02-23 error (uJy)", float(cb["err_uJy"]), 10, 0.5)
check("c 2023-02-23 z", float(cb["z"]), 19.7, 0.05)
ob = sorted([b for b in pos if b["filter"] == "o"], key=lambda b: int(b["bin_start_mjd"]))
same("o first event bin nights", (mjd_date(float(ob[0]["first_mjd"])), mjd_date(float(ob[0]["last_mjd"]))), ("2023-03-06", "2023-03-26"))
for bn, f, z in zip(ob, [194, 115, 59, 46, 28], [56.5, 28.5, 13.5, 10.2, 6.0]):
    check(f"o bin from {mjd_date(float(bn['bin_start_mjd']))} flux (uJy)", float(bn["mean_uJy"]), f, 0.5)
    check(f"o bin from {mjd_date(float(bn['bin_start_mjd']))} z", float(bn["z"]), z, 0.05)
check("o first event bin error (uJy)", float(ob[0]["err_uJy"]), 3, 0.5)
same("negative <= -5 sigma bins (c, o)", (sum(b["filter"] == "c" for b in neg), sum(b["filter"] == "o" for b in neg)), (1, 5))
same("negative bins span", (mjd_date(min(float(b["first_mjd"]) for b in neg)), mjd_date(max(float(b["last_mjd"]) for b in neg))), ("2016-06-22", "2017-04-17"))
check("most negative bin flux (uJy)", min(float(b["mean_uJy"]) for b in neg), -61, 0.5)
check("least negative o bin flux (uJy)", max(float(b["mean_uJy"]) for b in neg if b["filter"] == "o"), -25, 0.5)
check("most negative z", min(float(b["z"]) for b in neg), -10.0, 0.05)
check("least negative z", max(float(b["z"]) for b in neg), -5.1, 0.05)
cneg = [b for b in neg if b["filter"] == "c"][0]
check("negative c bin flux (uJy)", float(cneg["mean_uJy"]), -23.6, 0.05)
check("negative c bin z", float(cneg["z"]), -5.57, 0.005)
check("ATLAS rows", rows_total, 6008, 0)
check("rows entering filter statistics", kept_total, 5749, 0)
check("exposures in bins with >= 3 points", kept_total - stats["c"]["unbinned"] - stats["o"]["unbinned"], 5736, 0)
check("o plot bins (start MJD 59700-60990)", sum(1 for b in bins if b["filter"] == "o" and 59700 <= int(b["bin_start_mjd"]) <= 60990), 39, 0)

negwin = [b for b in neg if b["filter"] == "o"]
lo, hi = min(int(b["bin_start_mjd"]) for b in negwin), max(int(b["bin_start_mjd"]) for b in negwin)
same("o bins below the median between the first and last <= -5 sigma o bins", sum(1 for b in bins if b["filter"] == "o" and lo <= int(b["bin_start_mjd"]) <= hi and float(b["z"]) < 0), 8)
same("<= -5 sigma o bins span 2016-06 to 2017-04 (first bin start, last bin end)", (str(dt.date(1858, 11, 17) + dt.timedelta(days=lo))[:7], str(dt.date(1858, 11, 17) + dt.timedelta(days=hi + 29))[:7]), ("2016-06", "2017-04"))
check("most negative o z (2 decimals)", min(float(b["z"]) for b in neg if b["filter"] == "o"), -9.97, 0.005)
check("least negative o z (2 decimals)", max(float(b["z"]) for b in neg if b["filter"] == "o"), -5.10, 0.005)

print("== Host spectrum (SDSS line fluxes; context only)")
same("SDSS spectrum MJD 52764 is 2003-05-05 UTC", str(dt.date(1858, 11, 17) + dt.timedelta(days=M["host"]["sdss_plate_mjd_fiber"][1])), "2003-05-05")
L = M["host"]["line_fluxes_1e-17"]
lg = lambda a, b: (math.log10(a[0] / b[0]), math.log10(math.e) * math.hypot(a[1] / a[0], b[1] / b[0]))
x = lg(L["nii_6584"], L["h_alpha"])
y = lg(L["oiii_5007"], L["h_beta"])
check("log [N II]/H-alpha", x[0], 0.325, 0.0005)
check("log [N II]/H-alpha error", x[1], 0.133, 0.0005)
check("log [O III]/H-beta", y[0], 0.252, 0.0005)
check("log [O III]/H-beta error", y[1], 0.171, 0.0005)
check("H-alpha/H-beta", L["h_alpha"][0] / L["h_beta"][0], 0.96, 0.005)
check("H-alpha/H-beta error", L["h_alpha"][0] / L["h_beta"][0] * math.hypot(L["h_alpha"][1] / L["h_alpha"][0], L["h_beta"][1] / L["h_beta"][0]), 0.38, 0.005)
check("H-beta S/N", L["h_beta"][0] / L["h_beta"][1], 3.3, 0.05)
check("|EW(H-alpha)| (A)", abs(M["host"]["h_alpha_eqw_A"][0]), 0.42, 0.005)

NV = {r[0]: r for r in M["optical_ir"]["neowise_visits"]["rows"]}
check("NEOWISE W1 2024-02-12 visit mean", NV["2024-02-12"][2], 14.330, 0.0005)
check("NEOWISE W1 2024-07-23 visit mean", NV["2024-07-23"][2], 14.325, 0.0005)
check("NEOWISE W1 2023-02-10 visit mean", NV["2023-02-10"][2], 14.342, 0.0005)
same("last NEOWISE visit precedes the first post-event ASKAP detection", max(NV) < "2024-11-02", True)
check("largest earlier native-map rms (5-sigma = 5 x this)", max(e["map_rms"] for e in E[:3]), 0.133, 0.0005)

print("== ASKAP forced pixel values (askap_measurements.csv; nearest pixel, annular rms, local noise only)")
AK = list(csv.DictReader([ln for ln in (HERE / "askap_measurements.csv").read_text().splitlines() if not ln.startswith("#")]))
sbrow = {r["sb"]: r for r in AK if r["sb"] and r["product_filename"].startswith("image.i.RACS") and r["nearest_mJy_beam"]}
val = lambda k: (float(sbrow[k]["nearest_mJy_beam"]), float(sbrow[k]["annulus_rms_mJy_beam"]))
def wmean(keys):
    ws = [1 / val(k)[1] ** 2 for k in keys]
    return sum(w * val(k)[0] for w, k in zip(ws, keys)) / sum(ws), 1 / math.sqrt(sum(ws))
same("products measured (26 listed, 1 blank)", (len(AK), sum(1 for r in AK if not r["nearest_mJy_beam"])), (26, 1))
check("SB75392 2025-08-06 value", val("SB75392")[0], 2.23, 0.005)
check("SB75392 rms", val("SB75392")[1], 0.40, 0.005)
check("SB75392 S/N", val("SB75392")[0] / val("SB75392")[1], 5.6, 0.05)
check("SB67415 2024-11-02 value", val("SB67415")[0], 1.13, 0.005)
check("SB67415 rms", val("SB67415")[1], 0.24, 0.005)
check("SB67415 S/N", val("SB67415")[0] / val("SB67415")[1], 4.8, 0.05)
check("SB67416 rms", val("SB67416")[1], 0.43, 0.005)
check("SB67416 S/N", val("SB67416")[0] / val("SB67416")[1], 1.18, 0.005)
check("SB67415 S/N (2 decimals)", val("SB67415")[0] / val("SB67415")[1], 4.80, 0.005)
check("SB75392 S/N (2 decimals)", val("SB75392")[0] / val("SB75392")[1], 5.61, 0.005)
pre = wmean(["SB20482", "SB20536"])
check("pre-event 2020-12 weighted", pre[0], -0.10, 0.005)
check("pre-event error", pre[1], 0.20, 0.005)
t2 = wmean(["SB67415", "SB67416"])
check("2024-11-02 two-tile weighted", t2[0], 0.99, 0.005)
check("2024-11-02 two-tile error", t2[1], 0.21, 0.005)
post = wmean(["SB67415", "SB67416", "SB75392"])
dpost = (post[0] - pre[0], math.hypot(post[1], pre[1]))
check("post minus pre (both post epochs)", dpost[0], 1.35, 0.005)
check("post minus pre error", dpost[1], 0.27, 0.005)
check("post minus pre (sigma)", dpost[0] / dpost[1], 4.9, 0.05)
d75 = (val("SB75392")[0] - pre[0], math.hypot(val("SB75392")[1], pre[1]))
check("2025-08-06 minus pre", d75[0], 2.33, 0.005)
check("2025-08-06 minus pre error", d75[1], 0.45, 0.005)
check("2025-08-06 minus pre (sigma)", d75[0] / d75[1], 5.2, 0.05)
m943 = wmean(["SB55809", "SB55810", "SB60861", "SB60924"])
check("943.5 MHz 2023-12 to 2024-04 weighted", m943[0], 0.17, 0.005)
check("943.5 MHz error", m943[1], 0.12, 0.005)
offs = sorted(float(sbrow[k]["local_max_offset_arcsec"]) for k in ("SB67415", "SB75392"))
check("local-maximum offset, smallest of the two stronger tiles SB67415/SB75392 (arcsec)", offs[0], 2.7, 0.05)
check("local-maximum offset, largest of the two stronger tiles SB67415/SB75392 (arcsec)", offs[1], 3.6, 0.05)
check("SB75392 beam major (arcsec)", float(sbrow["SB75392"]["beam_maj_arcsec"]), 21.5, 0.05)
check("SB75392 beam minor (arcsec)", float(sbrow["SB75392"]["beam_min_arcsec"]), 8.0, 0.05)
check("days from SB75392 to VLASS 4.1", e4["mjd"] - float(sbrow["SB75392"]["obs_mjd"]), 26.4, 0.05)
same("latest ASKAP observation precedes VLASS 4.1", max(float(r["obs_mjd"]) for r in AK) < e4["mjd"], True)
d11 = (t2[0] - pre[0], math.hypot(t2[1], pre[1]))
check("2024-11-02 (two tiles) minus pre (sigma)", d11[0] / d11[1], 3.74, 0.005)
check("943.5 MHz weighted (3 decimals)", m943[0], 0.172, 0.0005)
check("943.5 MHz error (3 decimals)", m943[1], 0.122, 0.0005)
check("943.5 MHz significance", m943[0] / m943[1], 1.41, 0.005)
mid1 = [r for r in AK if r["product_filename"].startswith("RACS-MID1")]
wm1 = sum(float(r["nearest_mJy_beam"]) / float(r["annulus_rms_mJy_beam"]) ** 2 for r in mid1) / sum(1 / float(r["annulus_rms_mJy_beam"]) ** 2 for r in mid1)
check("2020-12 RACS-MID1 mosaic duplicates weighted (not used)", wm1, 0.240, 0.0005)
check("2020-12 RACS-MID1 error", 1 / math.sqrt(sum(1 / float(r["annulus_rms_mJy_beam"]) ** 2 for r in mid1)), 0.199, 0.0005)
for k, v in (("SB67415", 3.57), ("SB67416", 5.01), ("SB75392", 2.74)):
    check(f"{k} brightest pixel within 8 arcsec, offset", float(sbrow[k]["local_max_offset_arcsec"]), v, 0.005)
same("products: RACS, SMART", (sum(r["collection"] == "RACS" for r in AK), sum(r["collection"].startswith("SMART") for r in AK)), (20, 6))
gaia_disc = 59996 + (23 * 3600 + 18 * 60 + 14) / 86400  # 2023-02-21 23:18:14 UTC
check("days from Gaia discovery to SB67415", float(sbrow["SB67415"]["obs_mjd"]) - gaia_disc, 619.3, 0.05)
ASK_PTS = [f"[{decimal_year(float(sbrow[k]['obs_mjd'])):.3f}, {val(k)[0]:.3f}, {val(k)[1]:.3f}]" for k in ("SB20482", "SB20536", "SB67415", "SB67416", "SB75392")]

print("== Chance alignment, scintillation, conditional luminosity")
C = V["chance_alignment"]
dens = C["other_e4_maxima_above_1mJy"] / C["square_side_arcsec"] ** 2
check("source density (deg^-2)", dens * 3600 ** 2, 80.4, 0.05)
check("P_cc within 1 arcsec (1e-5)", -math.expm1(-math.pi * dens) * 1e5, 1.95, 0.005)
check("P_cc within 1.55 arcsec (1e-5)", -math.expm1(-math.pi * 1.55 ** 2 * dens) * 1e5, 4.68, 0.005)
nu = M["assumptions"]["kolmogorov_transition_GHz"]
check("modulation index, 10 GHz transition", (3 / nu[1]) ** (17 / 30), 0.51, 0.005)
check("modulation index, 6 GHz transition", (3 / nu[0]) ** (17 / 30), 0.68, 0.005)
cos = M["assumptions"]["cosmology"]
z = M["host"]["z"]
dl = lum_distance_mpc(z, cos["H0"], cos["Om"])
check("luminosity distance (Mpc)", dl, 131.6, 0.05)
check("emitted frequency (GHz)", 3.0 * (1 + z), 3.09, 0.005)
lnu = 4 * math.pi * (dl * 3.0856775814913673e24) ** 2 * e4["beam_fit"] * 1e-26 / (1 + z)
check("L_nu (1e28 erg/s/Hz)", lnu / 1e28, 6.18, 0.005)
check("L_nu local-noise error (1e28 erg/s/Hz)", lnu / 1e28 * e4["beam_fit_noise"] / e4["beam_fit"], 0.33, 0.005)
zl, ze = M["host"]["z"], M["host"]["z_err"]
check("D_L at z - z_err (Mpc)", lum_distance_mpc(zl - ze, cos["H0"], cos["Om"]), 131.55, 0.005)
check("D_L at z + z_err (Mpc)", lum_distance_mpc(zl + ze, cos["H0"], cos["Om"]), 131.72, 0.005)
check("Poisson counting uncertainty of 7 peaks", math.sqrt(7) / 7, 0.38, 0.005)
check("D_L at literal z = 0.030 (Mpc)", lum_distance_mpc(0.030, cos["H0"], cos["Om"]), 131.44, 0.005)

print("== Plot series in the entry (ordered)")
text = ENTRY.read_text()
fm = text.split("\n---\n", 1)[0]
want = [
    ("VLASS", [f"[{decimal_year(e['mjd']):.3f}, {e['beam_fit']:.3f}, {e['beam_fit_noise']:.3f}]" for e in E]),
    ("ASKAP", ASK_PTS),
    ("ATLAS o", [f"[{decimal_year(float(b['bin_start_mjd']) + 15):.3f}, {float(b['mean_uJy']) / 100:.3f}, {float(b['err_uJy']) / 100:.3f}]"
                 for b in sorted(bins, key=lambda b: int(b["bin_start_mjd"])) if b["filter"] == "o" and 59700 <= int(b["bin_start_mjd"]) <= 60990]),
]
blocks = re.split(r"^\s+- label: ", fm.split("    series:", 1)[1], flags=re.M)[1:]
got = [(blk.split("\n", 1)[0], ["[" + m + "]" for m in re.findall(r"^\s+- \[(.*?)\]\s*$", blk, re.M)]) for blk in blocks]
same("number of plot series", len(got), len(want))
for (name, pts), (label, gpts) in zip(want, got):
    same(f"series '{name}' label starts with {name}", label.strip('"').startswith(name), True)
    same(f"series '{name}' points equal, in order ({len(pts)})", gpts, pts)

print()
print("RESULT:", "FAIL " + ", ".join(FAIL) if FAIL else "PASS")
sys.exit(1 if FAIL else 0)
