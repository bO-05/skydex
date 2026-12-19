#!/usr/bin/env python3
"""Selected arithmetic checks for VLASS J175727.70-302751.6 (Python standard library only).

Run from the repository root:
    python3 -I -B findings/code/vlass-j175727-3027-rising-radio-source/verify.py

What it does:
  * checks the SHA-256 digests in manifest.json for the bundled tables;
  * recomputes, from the stored per-epoch measurements, the VLASS S/N and upper
    limit, the VLASS field zero points, the same-tile RACS 1367.5 MHz change and
    its significance, the 887.5 MHz series statistics (weighted linear slope,
    chi2/dof, Spearman rho, largest adjacent jump, epoch means), the model-free
    spectral indices alpha(887-3000) and their change with the stated error
    terms, the beam-matched indices, the VLBI-calibrator astrometric scatter,
    the corrected radio position, the offset to the Gaia star and its
    significance, the Stokes V limit, the compactness comparison and a few
    unit conversions in models.json;
  * parses the entry's plot block and requires exactly the points rebuilt here.

What it does not do: it does not read images, refit the global SED models
(stored in models.json as reported values), recompute ATLAS, X-ray or
scintillation results, or check the prose.
Exit status 0 means every check passed.
"""
import csv
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "..", "..", "vlass-j175727-3027-rising-radio-source.md")
FAIL = []
EPOCHS = ("VLASS1.1", "VLASS2.1", "VLASS3.1", "VLASS4.1")


def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAIL.append(msg)


def near(x, want, tol):
    return abs(x - want) <= tol


def path(name):
    return os.path.join(HERE, name)


def load_csv(name):
    with open(path(name), encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def mjd_of(iso):
    # ISO date-time (UTC) -> MJD
    d, _, t = iso.partition("T")
    y, m, dd = (int(v) for v in d.split("-"))
    hh, mm, ss = (float(v) for v in (t or "0:0:0").split(":"))
    a = (14 - m) // 12
    yy, mo = y + 4800 - a, m + 12 * a - 3
    jdn = dd + (153 * mo + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045
    return jdn - 2400001 + (hh - 12) / 24 + mm / 1440 + ss / 86400 + 0.5


def ivw(vals):
    w = [1 / s ** 2 for _, s in vals]
    return sum(wi * v for wi, (v, _) in zip(w, vals)) / sum(w), sum(w) ** -0.5


def median(v):
    s = sorted(v)
    n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


print("1. Digests")
man = json.load(open(path("manifest.json"), encoding="utf-8"))
for name, want in man["sha256"].items():
    with open(path(name), "rb") as fh:
        got = hashlib.sha256(fh.read()).hexdigest()
    check(got == want, "sha256 %s" % name)

M = json.load(open(path("measurements.json"), encoding="utf-8"))
MOD = json.load(open(path("models.json"), encoding="utf-8"))
T = M["vlass_target"]
A = load_csv("askap_stokes_i.csv")
P = load_csv("askap_polarisation.csv")

print("2. VLASS 3 GHz (fixed-position beam fits)")
e1 = T["VLASS1.1"]
check(near(3 * e1["rms"], 0.42, 0.005), "2018 3-sigma limit %.3f -> < 0.42 mJy/beam" % (3 * e1["rms"]))
check(near(e1["fixed"], -0.06, 0.005), "2018 value %.3f" % e1["fixed"])
want = {"VLASS2.1": 0.89, "VLASS3.1": 4.65, "VLASS4.1": 8.52}
for e, w in want.items():
    check(near(T[e]["fixed"], w, 0.005), "%s value %.3f ~ %.2f (S/N %.1f)" % (e, T[e]["fixed"], w, T[e]["fixed"] / T[e]["rms"]))
check(near(T["VLASS2.1"]["fixed"] / T["VLASS2.1"]["rms"], 6.1, 0.05), "2020 detection 6.1 sigma")
check(T["VLASS4.1"]["fixed"] / (3 * e1["rms"]) > 20, "2026 value / 2018 3-sigma limit = %.1f > 20" % (T["VLASS4.1"]["fixed"] / (3 * e1["rms"])))
zp = []
for k, e in enumerate(EPOCHS):
    rel = []
    for f in M["vlass_field_sources"]:
        pk = [f["peak_mJy"][x] for x in EPOCHS]
        rel.append(pk[k] / (sum(pk) / 4))
    zp.append(median(rel))
check(all(near(a, b, 0.0015) for a, b in zip(zp, (1.009, 1.008, 0.988, 0.999))),
      "field zero points %s" % ", ".join("%.3f" % z for z in zp))

print("3. ASKAP RACS 1367.5 MHz, same tile RACS_1800-32")
row = {r["product"]: r for r in A}
a0 = row["image.i.RACS_1800-32.SB20443.cont.taylor.0.restored.conv.fits"]
a1 = row["image.i.RACS_1800-32.SB67305.cont.taylor.0.restored.conv.fits"]
f0, s0, f1, s1 = (float(a0["peak_mJy_beam"]), float(a0["rms_mJy_beam"]), float(a1["peak_mJy_beam"]), float(a1["rms_mJy_beam"]))
d, sd = f1 - f0, math.hypot(s0, s1)
check(near(f0, -0.02, 0.005) and near(s0, 0.21, 0.005) and near(f1, 3.50, 0.005) and near(s1, 0.21, 0.005),
      "SB20443 %.3f +- %.3f -> SB67305 %.3f +- %.3f" % (f0, s0, f1, s1))
check(near(d, 3.52, 0.005) and near(sd, 0.30, 0.005) and near(d / sd, 11.8, 0.05), "change %+.3f +- %.3f (%.1f sigma)" % (d, sd, d / sd))

print("4. 887.5 MHz VAST and Baade's Window series")
S = sorted((float(r["mjd"]), float(r["peak_mJy_beam"]), float(r["rms_mJy_beam"])) for r in A if r["series_887"] == "1")
check(len(S) == 54, "N = %d products (rms < 0.4 mJy/beam, 2022-11 to 2026-02)" % len(S))
t0 = S[0][0]
x = [s[0] - t0 for s in S]
y = [s[1] for s in S]
e = [s[2] for s in S]
w = [1 / v for v in e]            # numpy.polyfit convention: weights 1/sigma on residuals
W = [v * v for v in w]
sw, sx, sy = sum(W), sum(a * b for a, b in zip(W, x)), sum(a * b for a, b in zip(W, y))
sxx, sxy = sum(a * b * b for a, b in zip(W, x)), sum(a * b * c for a, b, c in zip(W, x, y))
slope = (sw * sxy - sx * sy) / (sw * sxx - sx * sx)
icpt = (sy - slope * sx) / sw
chi_lin = sum(((yy - (icpt + slope * xx)) / ee) ** 2 for xx, yy, ee in zip(x, y, e)) / (len(S) - 2)
mu = sy / sw
chi_c = sum(((yy - mu) / ee) ** 2 for yy, ee in zip(y, e)) / (len(S) - 1)
check(near(slope * 365.25, 0.71, 0.005), "linear slope %.3f mJy/beam per yr" % (slope * 365.25))
check(near(chi_lin, 1.09, 0.005) and near(chi_c, 10.10, 0.01), "chi2/dof linear %.2f, constant %.2f" % (chi_lin, chi_c))
rank = lambda v: [sorted(v).index(a) for a in v]
rx, ry = rank(x), rank(y)
mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
rho = sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
check(near(rho, 0.869, 0.0005), "Spearman rho %.3f" % rho)
dz = max(abs(y[i + 1] - y[i]) / math.hypot(e[i + 1], e[i]) for i in range(len(y) - 1))
check(near(dz, 2.15, 0.005), "largest adjacent change %.2f sigma (none > 3)" % dz)
bins = [(59800, 60000, 0.70, 0.08), (60000, 60200, 0.80, 0.06), (60200, 60400, 0.85, 0.12),
        (60400, 60560, 1.79, 0.03), (60560, 60700, 1.97, 0.18), (61050, 61100, 2.58, 0.10)]
for lo, hi, wv, ws in bins:
    m, s = ivw([(b, c) for a, b, c in S if lo <= a < hi])
    check(near(m, wv, 0.005) and near(s, ws, 0.005), "epoch mean MJD %d-%d: %.2f +- %.2f" % (lo, hi, m, s))

print("5. Spectral index alpha(887.5-3000 MHz)")
R887 = [(float(r["mjd"]), float(r["peak_mJy_beam"]), float(r["rms_remeasured_mJy_beam"]))
        for r in A if r["rms_remeasured_mJy_beam"] and float(r["rms_remeasured_mJy_beam"]) < 0.4]
L = math.log(3000 / 887.5)
TV = {"VLASS3.1": 60110.31, "VLASS4.1": 61074.64}
check(all(near(mjd_of(T[k]["date"]), v, 0.01) for k, v in TV.items()), "VLASS epoch MJDs 60110.31, 61074.64")


def alpha(est, win3, riss=False):
    out = []
    for k, win in (("VLASS3.1", win3), ("VLASS4.1", 30)):
        sel = [(f, s) for t, f, s in R887 if abs(t - TV[k]) <= win]
        a, sa = ivw(sel)
        v = T[k][est]
        terms = [sa / a, 0.06, 0.14 / v, 0.05] + ([0.06, 0.12] if riss else [])
        out.append((math.log(v / a) / L, math.sqrt(sum(q * q for q in terms)) / L, a, len(sel)))
    return out


(a3, s3, f3, n3), (a4, s4, f4, n4) = alpha("fixed", 30)
da, sda = a4 - a3, math.hypot(s3, s4)
check(n3 == 6 and near(f3, 0.79, 0.005) and n4 == 5, "887 MHz means: 2023-06 %.2f (%d products), 2026-02 %.2f (%d)" % (f3, n3, f4, n4))
check(near(a3, 1.45, 0.005) and near(a4, 0.98, 0.005), "alpha 2023-06 %+.2f, 2026-02 %+.2f" % (a3, a4))
check(near(da, -0.48, 0.005) and near(sda, 0.13, 0.006), "change %+.3f +- %.3f (%.1f sigma, noise + calibration)" % (da, sda, -da / sda))
(_, r3, _, _), (_, r4, _, _) = alpha("fixed", 30, riss=True)
sr = math.hypot(r3, r4)
check(near(sr, 0.21, 0.01), "with scintillation terms +- %.3f (%.1f sigma)" % (sr, -da / sr))
var = {("free_integ", 30): -0.53, ("near", 30): -0.38, ("fixed", 10): -0.66}
for (est, win), want in var.items():
    (b3, _, _, _), (b4, _, _, _) = alpha(est, win)
    check(near(b4 - b3, want, 0.005), "variant %s, +-%d d window: change %+.2f" % (est, win, b4 - b3))
bm = MOD["global_fits_review"]["beam_matched"]["vlass_smoothed_13arcsec_mJy"]
g3, g4 = math.log(bm["2023-06-15"] / f3) / L, math.log(bm["2026-02-03"] / f4) / L
check(near(g3, 1.58, 0.005) and near(g4, 1.09, 0.005) and near(g4 - g3, -0.48, 0.006),
      "beam-matched alpha %+.2f -> %+.2f (change %+.2f)" % (g3, g4, g4 - g3))

print("6. Astrometry and compactness")
cal = [r for r in M["vlbi_calibrators"] if r["image"] == "calibrator tile" and r["rfc"] != "J1800-3204"]
dE = [r["dE_arcsec"] for r in cal]
dN = [r["dN_arcsec"] for r in cal]
rmsE = math.sqrt(sum(v * v for v in dE) / len(dE))
rmsN = math.sqrt(sum(v * v for v in dN) / len(dN))
check(len(cal) == 20 and len({r["rfc"] for r in cal}) == 5, "20 measurements of 5 calibrators")
check(near(rmsE, 0.21, 0.005) and near(rmsN, 0.21, 0.005), "per-axis rms %.3f (E), %.3f (N) arcsec" % (rmsE, rmsN))
check(near(max(abs(v) for v in dE + dN), 0.47, 0.005), "largest |offset| %.2f arcsec" % max(abs(v) for v in dE + dN))
j = {r["epoch"]: r for r in cal if r["rfc"] == "J1758-3029"}
corr = {k: (T[k]["dE"] - j[k]["dE_arcsec"], T[k]["dN"] - j[k]["dN_arcsec"]) for k in ("VLASS3.1", "VLASS4.1")}
check(near(corr["VLASS3.1"][0], -0.17, 0.005) and near(corr["VLASS3.1"][1], 0.03, 0.005)
      and near(corr["VLASS4.1"][0], -0.16, 0.005) and near(corr["VLASS4.1"][1], 0.09, 0.005),
      "corrected offsets 2023 (%+.2f, %+.2f), 2026 (%+.2f, %+.2f)" % (corr["VLASS3.1"] + corr["VLASS4.1"]))
rE = (corr["VLASS3.1"][0] + corr["VLASS4.1"][0]) / 2
rN = (corr["VLASS3.1"][1] + corr["VLASS4.1"][1]) / 2
ra0, de0 = M["target"]["ra_deg"], M["target"]["dec_deg"]
cosd = math.cos(math.radians(de0))
ra_c, de_c = ra0 + rE / 3600 / cosd, de0 + rN / 3600
check(near(ra_c, 269.365372, 2e-6) and near(de_c, -30.464311, 2e-6), "corrected position %.6f %.6f" % (ra_c, de_c))
g = M["gaia_star"]
dt = 2024.8 - g["ref_epoch"]
sE = (float(g["ra"]) - ra0) * cosd * 3600 + float(g["pmra"]) * dt / 1e3
sN = (float(g["dec"]) - de0) * 3600 + float(g["pmdec"]) * dt / 1e3
oE, oN = rE - sE, rN - sN
sep = math.hypot(oE, oN)
check(near(sep, 1.42, 0.005) and near(oE, 1.41, 0.005) and near(oN, 0.24, 0.005), "radio - star (epoch 2024.8): %+.2f E, %+.2f N, %.2f arcsec" % (oE, oN, sep))
sig = sep / math.hypot(max(rmsE, rmsN), 0.03)
check(sig >= 5 and near(sig, 6.7, 0.05), "offset / measured systematic = %.1f sigma (>= 5)" % sig)
check(near(sep / math.hypot(0.30, 0.03), 4.7, 0.05), "pessimistic 0.30 arcsec systematic: %.1f sigma" % (sep / math.hypot(0.30, 0.03)))


def fw(s):
    return [float(v) for v in s.split("x")]


tf3, tf4 = fw(T["VLASS3.1"]["free_fwhm"]), fw(T["VLASS4.1"]["free_fwhm"])
jf = {r["epoch"]: r["fwhm_arcsec"] for r in cal if r["rfc"] == "J1758-3029"}
check(all(abs(a - b) <= 0.21 for a, b in zip(tf3, jf["VLASS3.1"])) and all(abs(a - b) <= 0.21 for a, b in zip(tf4, jf["VLASS4.1"])),
      "FWHM target vs J1758-3029: 2023 %s vs %s; 2026 %s vs %s arcsec" % (tf3, jf["VLASS3.1"], tf4, jf["VLASS4.1"]))
tsh = (T["VLASS4.1"]["dE"] - T["VLASS3.1"]["dE"], T["VLASS4.1"]["dN"] - T["VLASS3.1"]["dN"])
check(near(tsh[0], 0.35, 0.005) and near(tsh[1], 0.32, 0.005), "target 2023->2026 shift before correction (%+.2f, %+.2f) arcsec" % tsh)

print("7. Polarisation (Baade's Window SB64304, 2024-08-01)")
vrow = [r for r in P if "SB64304" in r["product"]]
V = {r["stokes"]: (float(r["peak_mJy_beam"]), float(r["rms_mJy_beam"])) for r in vrow}
I = [float(r["peak_mJy_beam"]) for r in A if "BaadesWindow.SB64304" in r["product"]][0]
lim = (abs(V["V"][0]) + 3 * V["V"][1]) / I
check(near(I, 1.97, 0.005) and near(lim, 0.16, 0.005), "I %.2f, V %.2f +- %.2f -> |V|/I < %.0f%% (3 sigma)" % (I, V["V"][0], V["V"][1], 100 * lim))
P = math.hypot(V["Q"][0], V["U"][0]); sP = (V["Q"][1] + V["U"][1]) / 2; pl = P + 3 * sP
check(near(P, 0.14, 0.005) and near(P / sP, 2.2, 0.05) and near(pl, 0.34, 0.005) and pl / I <= 0.175,
      "linear: Q %.2f +- %.2f, U %.2f +- %.2f -> P %.2f +- %.2f (%.1f sigma), P < %.2f mJy/beam (%.0f%% of I, 3 sigma)" % (V["Q"] + V["U"] + (P, sP, P / sP, pl, 100 * pl / I)))

print("8. Model arithmetic (stored fits, not refitted)")
gm = MOD["global_fits_review"]["models"]
check(near(gm["ssa_p3"]["bic"] - gm["thermal_sphere"]["bic"], 41.3, 0.05), "review: thermal vs p = 3 SSA, dBIC %.1f" % (gm["ssa_p3"]["bic"] - gm["thermal_sphere"]["bic"]))
check(near(gm["thermal_sphere"]["bic"] - gm["ssa_p_free"]["bic"], 0.7, 0.05), "review: thermal vs p-free SSA, dBIC %+.1f (p-free lower)" % (gm["thermal_sphere"]["bic"] - gm["ssa_p_free"]["bic"]))
em = MOD["global_fits_earlier"]["models"]
check(near(em["ssa_p3"]["bic"] - em["thermal_sphere"]["bic"], 36.1, 0.05) and near(em["ssa_p_free"]["bic"] - em["thermal_sphere"]["bic"], 12.6, 0.05),
      "earlier fits: dBIC 36.1 (p = 3), 12.6 (p free)")
tsec = 2238 * 86400
ps = MOD["physics_synchrotron"]["100_Mpc"]
v = ps["R_cm"] / tsec / 1e5
check(near(v, 13400, 100) and near(v / 299792.458, 0.045, 0.001), "100 Mpc: R/t = %.0f km/s = %.3f c" % (v, v / 299792.458))
pt = MOD["physics_thermal"]["8_kpc"]
kpc = 3.0857e21
R = [th / 206264.8 * 8 * kpc for th in pt["angular_radius_arcsec"]]
check(near(R[0], 1.5e16, 0.1e16) and near(R[1], 4.8e16, 0.1e16), "8 kpc: 0.13-0.40 arcsec = %.2e-%.2e cm" % tuple(R))
# stored radii over the elapsed time (2238 d from the SSA onset, 2273 d from the thermal-fit onset); reported 770-2,400 km/s, checked to 5%
vlo = [pt["R_cm"][0] / (d * 86400) / 1e5 for d in (2238, 2273)]
vhi = [pt["R_cm"][1] / (d * 86400) / 1e5 for d in (2238, 2273)]
check(all(near(v, 770, 0.05 * 770) for v in vlo) and all(near(v, 2400, 0.05 * 2400) for v in vhi),
      "8 kpc: R/t = %.0f-%.0f (low), %.0f-%.0f (high) km/s, reported 770-2,400" % (min(vlo), max(vlo), min(vhi), max(vhi)))

print("9. Plot block")
want_series = [
    ("VLASS 3 GHz", [[round(mjd_of(T[k]["date"]), 3), round(T[k]["fixed"], 3), round(T[k]["rms"], 3)] for k in EPOCHS]),
]
def pts(sel):
    out = []
    for r in sorted(A, key=lambda r: float(r["mjd"]) if r["mjd"] else 0):
        if sel(r):
            out.append([round(float(r["mjd"]), 3), round(float(r["peak_mJy_beam"]), 3), round(float(r["rms_mJy_beam"]), 3)])
    return out
want_series.append(("RACS 1367.5 MHz, tile RACS_1800-32", pts(lambda r: r["product"] in (a0["product"], a1["product"]))))
want_series.append(("RACS 1655.5 MHz, tile RACS_1800-32", pts(lambda r: "RACS_1800-32.SB36711" in r["product"])))
want_series.append(("RACS 943.5 MHz, tile RACS_1800-32", pts(lambda r: "RACS_1800-32.SB56228" in r["product"])))
want_series.append(("RACS 887.5 MHz", pts(lambda r: r["product"] in ("image.i.SB10469.cont.RACS_1752-31A.linmos.taylor.0.restored.fcor.fits",
                                                                       "image.i.RACS_1752-31.SB39147.cont.taylor.0.restored.conv.fits",
                                                                       "image.i.RACS_1752-31.SB40872.cont.taylor.0.restored.conv.fits"))))
want_series.append(("VAST and Baade's Window 887.5 MHz", pts(lambda r: r["series_887"] == "1")))
got, cur = [], None
in_series = False
with open(ENTRY, encoding="utf-8") as fh:
    for line in fh:
        s = line.strip()
        if s == "series:":
            in_series = True
            continue
        if not in_series:
            continue
        if s.startswith("- label:"):
            cur = (s.split(":", 1)[1].strip().strip('"'), [])
            got.append(cur)
        elif s.startswith("- [") and cur is not None:
            cur[1].append([float(v) for v in s[3:-1].split(",")])
        elif s and not s.startswith(("color:", "style:", "points:", "- [")) and not line.startswith("      "):
            break
check([g[0] for g in got] == [w[0] for w in want_series], "series labels and order")
for (gl, gp), (wl, wp) in zip(got, want_series):
    ok = len(gp) == len(wp) and all(all(abs(a - b) < 6e-4 for a, b in zip(p, q)) for p, q in zip(gp, wp))
    check(ok, "%s: %d points" % (wl, len(wp)))

print()
if FAIL:
    print("FAILED: %d check(s)" % len(FAIL))
    sys.exit(1)
print("PASS: all checks")
