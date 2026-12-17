#!/usr/bin/env python3
"""Selected arithmetic and bin checks for the SN 2024rjq entry, from the supplied summaries.

Scope: the script takes the bundled radio fits, noise values, positions, ZTF alert magnitudes and ATLAS
bin means/formal errors as given. It recomputes the significances, margins, ratios, separations,
intervals, chance-coincidence and luminosity arithmetic stated in the entry, re-derives each ATLAS bin's
adopted error and score from the bin table, and checks that the entry's plot points are exactly the
derived points in order. It does not refit images, re-bin raw exposures, replay searches or compare prose.
Standard library only. Run from the repository root:
    python3 -I -B findings/code/sn-2024rjq-late-radio-detection/verify.py
Inputs: measurements.json, atlas_bins_30d.csv (this folder) and the entry markdown (plot points).
Exit status 0 when every check passes.
"""
import csv, datetime as dt, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ENTRY = HERE.parent.parent / "sn-2024rjq-late-radio-detection.md"
M = json.loads((HERE / "measurements.json").read_text())
FAIL = []


def check(label, value, expected, tol):
    ok = abs(value - expected) <= tol
    print(("ok  " if ok else "FAIL"), f"{label}: {value:.6g} (stated {expected})")
    if not ok:
        FAIL.append(label)


def sep(a, b):
    """Angular separation in arcsec between (ra, dec) pairs in degrees."""
    r1, d1, r2, d2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


def decimal_year(mjd):
    t = dt.datetime(1858, 11, 17) + dt.timedelta(days=mjd)
    y0, y1 = dt.datetime(t.year, 1, 1), dt.datetime(t.year + 1, 1, 1)
    return t.year + (t - y0).total_seconds() / (y1 - y0).total_seconds()


def lum_distance_mpc(z, h0, om, n=2000):
    """Flat LCDM luminosity distance, Simpson integration."""
    f = lambda x: 1 / math.sqrt(om * (1 + x) ** 3 + 1 - om)
    h = z / n
    s = f(0) + f(z) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    return (1 + z) * 299792.458 / h0 * s * h / 3


V = M["vlass"]
E = V["epochs"]
P = M["positions"]

print("== VLASS fixed-position beam fits (local noise only)")
for e, s in zip(E, [-0.51, -0.18, -1.79, 19.67]):
    check(f"epoch {e['epoch']} beam fit S/N", e["beam_fit"] / e["beam_fit_noise"], s, 0.01)
e3, e4 = E[2], E[3]
lim3 = 3 * e3["beam_fit_noise"]
check("epoch 3.1 3-sigma limit (mJy/beam)", lim3, 0.414, 0.001)
q = math.hypot(e4["beam_fit_noise"], e3["beam_fit_noise"])
check("margin of epoch 4.1 above the 3.1 3-sigma threshold (combined local-noise units)", (e4["beam_fit"] - lim3) / q, 12.8, 0.05)
check("epoch 4.1 minus 3.1 (mJy/beam)", e4["beam_fit"] - e3["beam_fit"], 3.35, 0.005)
check("epoch 4.1 minus 3.1 error (mJy/beam)", q, 0.21, 0.005)
check("epoch 4.1 minus 3.1 (sigma)", (e4["beam_fit"] - e3["beam_fit"]) / q, 16.0, 0.05)
s = M["assumptions"]["stress_scale"]
lo, hi = e4["beam_fit"] * (1 - s), lim3 * (1 + s)
check("stress margin: 4.1 flux and error x0.85, 3.1 threshold and error x1.15 (combined local-noise units)", (lo - hi) / math.hypot(e4["beam_fit_noise"] * (1 - s), e3["beam_fit_noise"] * (1 + s)), 10.4, 0.05)
check("epoch 4.1 / epoch 3.1 3-sigma limit", e4["beam_fit"] / lim3, 7.49, 0.01)
check("epoch 4.1 bilinear / map rms", e4["bilinear"] / e4["map_rms"], 18.9, 0.05)

print("== Field controls: epoch 4.1 / median of epochs 1.1-3.1")
ratios = sorted(c["amp"][3] / sorted(c["amp"][:3])[1] for c in V["field_controls"]["sources"])
check("lowest ratio", ratios[0], 0.874, 0.001)
check("highest ratio", ratios[-1], 1.125, 0.001)
check("median ratio", (ratios[2] + ratios[3]) / 2, 0.965, 0.001)

print("== Positions (arcsec)")
check("search position to TNS", sep(P["search_position"], P["tns_position"]), 0.27, 0.005)
check("beam-fit centre to TNS", sep(P["vlass_e4_beam_fit_centre"], P["tns_position"]), 0.057, 0.001)
check("beam-fit centre to ALeRCE object meanra/meandec (= last alert)", sep(P["vlass_e4_beam_fit_centre"], P["alerce_object_meanra_meandec"]), 0.078, 0.001)
check("beam-fit centre to DR9 galaxy model centre", sep(P["vlass_e4_beam_fit_centre"], P["legacy_dr9_2097p737_3263_galaxy_model_centre"]), 5.21, 0.005)
check("beam-fit centre to DR9 component 3252", sep(P["vlass_e4_beam_fit_centre"], P["legacy_dr9_2097p737_3252_diffuse_component"]), 0.60, 0.005)

print("== Timing (days from the ZTF discovery, observer frame)")
d0 = M["optical"]["tns"]["discovery_mjd"]
check("epoch 3.1", e3["mjd"] - d0, -518.69, 0.005)
check("epoch 4.1", e4["mjd"] - d0, 449.41, 0.005)

print("== ZTF difference photometry (ALeRCE)")
rows = M["optical"]["ztf_alerce_detections"]["rows"]
g = [r for r in rows if r[1] == 1]
r_ = [r for r in rows if r[1] == 2]
check("number of detections", len(rows), 5, 0)
check("g rise 08-05 to 08-10 (sigma)", (g[0][3] - g[1][3]) / math.hypot(g[0][4], g[1][4]), 6.36, 0.005)
check("r rise 08-05 to 08-11 (sigma)", (r_[0][3] - r_[1][3]) / math.hypot(r_[0][4], r_[1][4]), 5.58, 0.005)
check("g brightening (mag)", g[0][3] - g[1][3], 0.72, 0.005)
check("r brightening (mag)", r_[0][3] - r_[1][3], 0.80, 0.005)
check("last g alert (mag)", g[-1][3], 18.53, 0.005)
check("last g alert error (mag)", g[-1][4], 0.14, 0.005)
am = (sum(r[5] for r in rows) / len(rows), sum(r[6] for r in rows) / len(rows))
check("five-alert arithmetic mean RA", am[0], P["ztf_alert_arithmetic_mean"][0], 5e-8)
check("five-alert arithmetic mean Dec", am[1], P["ztf_alert_arithmetic_mean"][1], 5e-8)
check("beam-fit centre to five-alert mean (arcsec)", sep(P["vlass_e4_beam_fit_centre"], am), 0.018, 0.001)
check("ALeRCE meanra/meandec equals last alert (arcsec)", sep(P["alerce_object_meanra_meandec"], rows[-1][5:7]), 0.0, 1e-6)

print("== ATLAS forced photometry, 30-day bins")
lines = (HERE / "atlas_bins_30d.csv").read_text().splitlines()
stats = {}
for ln in lines:
    if ln.startswith("# filter"):
        t = ln.split()
        stats[t[2]] = dict(n=int(t[4]), med=float(t[6]), mad=float(t[8]), unbinned=int(t[10]), first=float(t[12]))
    elif ln.startswith("# rows_total"):
        t = ln.split()
        rows_total, kept_total = int(t[2]), int(t[4])
bins = list(csv.DictReader([ln for ln in lines if not ln.startswith("#")]))
for b in bins:
    st = stats[b["filter"]]
    err = max(float(b["formal_err_uJy"]), st["mad"] / math.sqrt(int(b["n"])))
    z = (float(b["mean_uJy"]) - st["med"]) / err
    if abs(err - float(b["err_uJy"])) > 0.002 or abs(z - float(b["z"])) > 0.002:
        FAIL.append("atlas bin " + b["filter"] + b["bin_start_mjd"])
big = [b for b in bins if abs(float(b["z"])) >= 5]
check("c bins", sum(b["filter"] == "c" for b in bins), 64, 0)
check("o bins", sum(b["filter"] == "o" for b in bins), 103, 0)
check("bins with |z| >= 5", len(big), 3, 0)
want = {("c", "60510"): (151.3, 7.4, 20.6), ("o", "60510"): (50.3, 3.0, 17.8), ("o", "60540"): (70.8, 6.8, 10.8)}
for b in big:
    k = (b["filter"], b["bin_start_mjd"])
    f, e, z = want[k]
    check(f"ATLAS {k[0]} bin from MJD {k[1]} flux (uJy)", float(b["mean_uJy"]), f, 0.05)
    check(f"ATLAS {k[0]} bin from MJD {k[1]} error (uJy)", float(b["err_uJy"]), e, 0.05)
    check(f"ATLAS {k[0]} bin from MJD {k[1]} z", float(b["z"]), z, 0.05)
mjd_date = lambda m: (dt.date(1858, 11, 17) + dt.timedelta(days=int(m))).isoformat()
for k, d in [("60510", "2024-07-19"), ("60540", "2024-08-18")]:
    ok = mjd_date(float(k)) == d
    print(("ok  " if ok else "FAIL"), f"bin start MJD {k} = {mjd_date(float(k))} (stated {d})")
    if not ok:
        FAIL.append("bin date " + k)
check("ATLAS rows", rows_total, 3889, 0)
check("ATLAS rows passing cuts (c + o)", kept_total, 3665, 0)
check("kept = c + o n_good", stats["c"]["n"] + stats["o"]["n"], 3665, 0)
check("c exposures outside bins with >= 3 points", stats["c"]["unbinned"], 4, 0)
check("o exposures outside bins with >= 3 points", stats["o"]["unbinned"], 6, 0)
check("retained bins", len(bins), 167, 0)
same_first = mjd_date(min(stats["c"]["first"], stats["o"]["first"]))
print(("ok  " if same_first == "2015-12-30" else "FAIL"), "first retained exposure", same_first, "(stated 2015-12-30)")
if same_first != "2015-12-30":
    FAIL.append("first exposure")
gaps = [tuple(map(float, ln.split()[2:4])) for ln in lines if ln.startswith("# gap_over_30d")]
g4 = [gp for gp in gaps if gp[0] < e4["mjd"] < gp[1]]
ok = len(g4) == 1 and (mjd_date(g4[0][0]), mjd_date(g4[0][1])) == ("2025-09-08", "2025-12-10")
print(("ok  " if ok else "FAIL"), "kept-exposure gap around epoch 4.1:", [(mjd_date(a), mjd_date(b)) for a, b in g4], "(stated 2025-09-08 to 2025-12-10)")
if not ok:
    FAIL.append("gap around E4")
oth = [float(b["z"]) for b in bins if b["filter"] == "o" and abs(float(b["z"])) < 5]
mu = sum(oth) / len(oth)
check("other o bins: count", len(oth), 101, 0)
check("other o bins: sample SD of z", math.sqrt(sum((x - mu) ** 2 for x in oth) / (len(oth) - 1)), 1.31, 0.005)
check("other o bins: minimum z", min(oth), -4.49, 0.005)
cbin = [b for b in big if b["filter"] == "c"][0]
check("c event bin span (minutes)", (float(cbin["last_mjd"]) - float(cbin["first_mjd"])) * 1440, 67, 0.5)
check("c event bin exposures", int(cbin["n"]), 8, 0)
check("ATLAS c event bin: days after discovery", float(cbin["first_mjd"]) - d0, 4.05, 0.01)
ok = mjd_date(float(cbin["first_mjd"])) == "2024-08-09" and cbin["first_mjd"][:5] == cbin["last_mjd"][:5]
print(("ok  " if ok else "FAIL"), "ATLAS c event-bin exposures all on", mjd_date(float(cbin["first_mjd"])))
if not ok:
    FAIL.append("c bin date")

print("== Chance alignment and scintillation (assumption-driven)")
C = V["chance_alignment"]
pcc = lambda r, n: -math.expm1(-math.pi * r * r * n / C["area_arcsec2"])
check("P_cc within 0.5 arcsec (2 peaks > 2.5)", pcc(0.5, C["other_e4_maxima_above_2p5"]) * 1e6, 1.49, 0.005)
check("P_cc within 1 arcsec (2 peaks > 2.5)", pcc(1.0, C["other_e4_maxima_above_2p5"]) * 1e6, 5.97, 0.005)
check("P_cc within 1 arcsec (5 peaks > 1.9)", pcc(1.0, C["other_e4_maxima_above_1p9"]) * 1e5, 1.49, 0.005)
nu = M["assumptions"]["kolmogorov_transition_GHz"]
check("refractive modulation index, 10 GHz transition", (3 / nu[1]) ** (17 / 30), 0.51, 0.005)
check("refractive modulation index, 6 GHz transition", (3 / nu[0]) ** (17 / 30), 0.68, 0.005)

print("== Conditional luminosity (z = 0.04 SNID estimate, flat LCDM, unresolved source)")
cos = M["assumptions"]["cosmology"]
z = M["assumptions"]["z_snid_estimate"]
dl = lum_distance_mpc(z, cos["H0"], cos["Om"])
check("luminosity distance (Mpc)", dl, 176.5, 0.05)
lnu = 4 * math.pi * (dl * 3.0856775814913673e24) ** 2 * e4["beam_fit"] * 1e-26 / (1 + z)
check("L_nu at 3.12 GHz emitted (1e29 erg/s/Hz)", lnu / 1e29, 1.1, 0.05)
z2 = M["assumptions"]["z_photometric_upper"]
dl2 = lum_distance_mpc(z2, cos["H0"], cos["Om"])
check("luminosity distance at z = 0.067 (Mpc)", dl2, 301.5, 0.05)
check("L_nu at z = 0.067 (1e29 erg/s/Hz)", 4 * math.pi * (dl2 * 3.0856775814913673e24) ** 2 * e4["beam_fit"] * 1e-26 / (1 + z2) / 1e29, 3.2, 0.05)
check("emitted frequency at z = 0.067 (GHz)", 3 * (1 + z2), 3.20, 0.005)

print("== Plot points in the entry")
text = ENTRY.read_text()
for e in E:
    pt = f"[{decimal_year(e['mjd']):.3f}, {e['beam_fit']:.3f}, {e['beam_fit_noise']:.3f}]"
    ok = pt in text
    print(("ok  " if ok else "FAIL"), "entry plots", pt)
    if not ok:
        FAIL.append("plot " + pt)
for b in [b for b in bins if b["filter"] == "o" and 59940 <= int(b["bin_start_mjd"]) <= 60990]:
    pt = f"[{decimal_year(float(b['bin_start_mjd']) + 15):.3f}, {float(b['mean_uJy']) / 100:.3f}, {float(b['err_uJy']) / 100:.3f}]"
    ok = pt in text
    print(("ok  " if ok else "FAIL"), "entry plots", pt)
    if not ok:
        FAIL.append("plot " + pt)

fm = text.split("\n---\n", 1)[0]
npts = len(re.findall(r"^\s+- \[-?[0-9]", fm, re.M))
check("number of plot points in the entry (no extras)", npts, len(E) + 30, 0)

print()
print("RESULT:", "FAIL " + ", ".join(FAIL) if FAIL else "PASS")
sys.exit(1 if FAIL else 0)
