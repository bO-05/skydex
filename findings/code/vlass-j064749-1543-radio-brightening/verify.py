#!/usr/bin/env python3
"""Verifier for VLASS J064749.29-154331.6 (Python standard library only).

Offline (default), from the repository root:
    python3 -I -B findings/code/vlass-j064749-1543-radio-brightening/verify.py

checks the input digests, recomputes the radio arithmetic quoted in the entry
(significances, differences, spectral-index bounds, catalogue separations,
registration residuals, flux-scale medians, intervals) from the stored per-epoch
measurements in measurements.json and archive.json, and checks that the entry
plots exactly these points (the entry file is required). Stored fit results,
blind-recovery counts, MD5 flags and ancillary statistics are read, not
recomputed; the prose is not checked.

Optional image check:
    python3 -I -B findings/code/vlass-j064749-1543-radio-brightening/verify.py --images DIR

re-measures every FITS file in DIR whose SHA-256 matches one of the 33 listed
archive cutouts (see archive.json "retrieval"). Only this optional reader
approximates FK5 J2000 as ICRS (about 0.02 arcsec; the stored measurements used
a full frame transformation), so it checks values to 0.01 mJy/beam (or 2% of
the local noise in noisy edge fields). It fails if no file matches and reports
INCOMPLETE (exit 2) unless all 33 digests are found and pass.
Exit status 0 means every check passed.
"""
import array
import hashlib
import json
import math
import os
import re
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "..", "..", "vlass-j064749-1543-radio-brightening.md")
FAIL = []


def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAIL.append(msg)


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mjd(iso):
    iso = iso.rstrip("Z")
    fmt = "%Y-%m-%dT%H:%M:%S.%f" if "." in iso else "%Y-%m-%dT%H:%M:%S"
    return (datetime.strptime(iso, fmt) - datetime(1858, 11, 17)).total_seconds() / 86400.0


def median(v):
    s = sorted(v)
    n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def mad_sigma(v):
    m = median(v)
    return 1.4826 * median([abs(x - m) for x in v])


def sep_arcsec(r1, d1, r2, d2):
    r1, d1, r2, d2 = map(math.radians, (r1, d1, r2, d2))
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2)
    return math.degrees(math.acos(max(-1.0, min(1.0, c)))) * 3600.0


def diff(a, ea, b, eb, gain=0.0):
    """(b - a) / sqrt(ea^2 + eb^2 + (g a)^2 + (g b)^2); g is an illustrative
    independent fractional flux-scale error per epoch, added in quadrature."""
    return (b - a) / math.sqrt(ea ** 2 + eb ** 2 + (gain * a) ** 2 + (gain * b) ** 2)


def zmin_alpha(s1, e1, nu1, s2, e2, nu2, gain=0.0, lo=-1.0, hi=2.0, n=3001):
    best = (1e99, None)
    for k in range(n):
        a = lo + (hi - lo) * k / (n - 1)
        R = (nu2 / nu1) ** a
        z = (s2 - R * s1) / math.sqrt(e2 ** 2 + (R * e1) ** 2 + (gain * s2) ** 2 + (gain * R * s1) ** 2)
        if z < best[0]:
            best = (z, a)
    return best


# ---------------------------------------------------------------- optional image mode
def read_fits(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    hdr, pos = {}, 0
    while True:
        block = raw[pos:pos + 2880]
        pos += 2880
        done = False
        for i in range(0, 2880, 80):
            card = block[i:i + 80].decode("ascii", "replace")
            key = card[:8].strip()
            if key == "END":
                done = True
                break
            if card[8:10] == "= ":
                val = card[10:].split("/")[0].strip() if not card[10:].strip().startswith("'") else card[10:].split("'")[1]
                try:
                    val = int(val)
                except ValueError:
                    try:
                        val = float(val)
                    except ValueError:
                        val = val.strip()
                hdr[key] = val
        if done:
            break
    nx, ny = hdr["NAXIS1"], hdr["NAXIS2"]
    code = {-32: "f", -64: "d"}[hdr["BITPIX"]]
    arr = array.array(code)
    arr.frombytes(raw[pos:pos + nx * ny * arr.itemsize])
    if sys.byteorder == "little":
        arr.byteswap()
    scale, zero = hdr.get("BSCALE", 1.0), hdr.get("BZERO", 0.0)
    rows = [[(None if v != v else (v * scale + zero) * 1e3) for v in arr[j * nx:(j + 1) * nx]] for j in range(ny)]
    return hdr, rows


def sin_pixel(h, ra, dec):
    a0, d0 = math.radians(h["CRVAL1"]), math.radians(h["CRVAL2"])
    a, d = math.radians(ra), math.radians(dec)
    xi = math.degrees(math.cos(d) * math.sin(a - a0))
    eta = math.degrees(math.sin(d) * math.cos(d0) - math.cos(d) * math.sin(d0) * math.cos(a - a0))
    return h["CRPIX1"] - 1 + xi / h["CDELT1"], h["CRPIX2"] - 1 + eta / h["CDELT2"]


def remeasure(rows, h, ra, dec, rin, rout):
    x, y = sin_pixel(h, ra, dec)
    pix = abs(h["CDELT2"]) * 3600.0
    x0, y0 = int(math.floor(x)), int(math.floor(y))
    fx, fy = x - x0, y - y0
    v = [rows[y0][x0], rows[y0][x0 + 1], rows[y0 + 1][x0], rows[y0 + 1][x0 + 1]]
    bil = None if None in v else ((1 - fx) * (1 - fy) * v[0] + fx * (1 - fy) * v[1] + (1 - fx) * fy * v[2] + fx * fy * v[3])
    R = int(rout / pix) + 2
    ann = []
    for j in range(max(0, int(y) - R), min(len(rows), int(y) + R + 1)):
        for i in range(max(0, int(x) - R), min(len(rows[0]), int(x) + R + 1)):
            val = rows[j][i]
            if val is not None and rin < math.hypot(i - x, j - y) * pix < rout:
                ann.append(val)
    return bil, (mad_sigma(ann) if len(ann) > 50 else None)


def image_mode(directory, meas, ra, dec):
    print("\nOptional: re-measuring archive cutouts found in", directory)
    known = {}
    for e in meas["vlass"]:
        known[e["cutout_sha256"]] = ("VLASS " + e["epoch"], e, 20, 90)
    for c in meas["askap"]:
        known[c["cutout_sha256"]] = ("ASKAP cube " + c["cube"], c, 20, 60)
    n, seen = 0, set()
    for name in sorted(os.listdir(directory)):
        if not name.endswith(".fits"):
            continue
        path = os.path.join(directory, name)
        k = known.get(sha256_file(path))
        if k is None:
            print("       skip (digest not listed):", name)
            continue
        label, rec, rin, rout = k
        hdr, rows = read_fits(path)
        bil, rms = remeasure(rows, hdr, ra, dec, rin, rout)
        if rec["bilinear"] is None:
            check(bil is None, f"{label}: value at the position is blank, as listed")
        else:
            tol = max(0.01, 0.02 * rec["rms"])  # FK5-as-ICRS shift moves steep edge pixels slightly
            if bil is None or rms is None:
                check(False, f"{label}: blank on re-measurement but listed with a value")
                continue
            check(abs(bil - rec["bilinear"]) < tol and abs(rms - rec["rms"]) < tol,
                  f"{label}: bilinear {bil:+.3f} (listed {rec['bilinear']:+.3f}), rms {rms:.3f} (listed {rec['rms']:.3f})")
        n += 1
        seen.add(k[0])
    missing = sorted(v[0] for v in known.values() if v[0] not in seen)
    print(f"       {n} cutouts re-measured; {len(missing)} of {len(known)} listed digests not found")
    check(n > 0, "at least one listed cutout found in DIR")
    for name in missing:
        print("       missing:", name)
    return len(missing)


# ---------------------------------------------------------------- main
def main():
    meas, arch, man = load("measurements.json"), load("archive.json"), load("manifest.json")
    T = arch["target"]
    RA, DEC = T["ra_deg"], T["dec_deg"]

    print("1. Bundle integrity")
    for name, digest in sorted(man["sha256"].items()):
        check(sha256_file(os.path.join(HERE, name)) == digest, f"sha256 {name}")

    print("\n2. VLASS Quick Look 3 GHz (bilinear value, 1.4826 x MAD at 20-90 arcsec; mJy/beam)")
    V = {e["epoch"]: dict(e, mjd=mjd(e["date_obs_utc"])) for e in meas["vlass"]}
    for k, e in V.items():
        print(f"       {k} {e['date_obs_utc'][:19]} {e['frame']:4s} {e['bilinear']:+.3f} +/- {e['rms']:.3f}"
              f"  S/N {e['bilinear'] / e['rms']:+.2f}  3 x rms {3 * e['rms']:.3f}  nearest {e['nearest']:+.3f}"
              f"  brightest within 4\" {e['peak_within_4arcsec'][0]:.3f} at {e['peak_within_4arcsec'][1]:.2f}\"")
    check(abs(V["E3"]["bilinear"] / V["E3"]["rms"] - 13.60) < 0.005 and abs(V["E4"]["bilinear"] / V["E4"]["rms"] - 15.37) < 0.005,
          "E3 / E4 S/N 13.60 / 15.37")
    d = V["E3"]["bilinear"] - V["E2"]["bilinear"]
    e = math.hypot(V["E3"]["rms"], V["E2"]["rms"])
    print(f"       E3 - E2 = {d:+.3f} +/- {e:.3f} = {d / e:.2f} sigma (local map noise only)")
    check(abs(d - 1.979) < 0.0005 and abs(d / e - 8.33) < 0.005, "E3 - E2 = +1.979 +/- 0.238, 8.33 sigma")
    zs = [diff(V[a]["bilinear"], V[a]["rms"], V[b]["bilinear"], V[b]["rms"]) for b in ("E3", "E4") for a in ("E1", "E2")]
    zg = [diff(V[a]["bilinear"], V[a]["rms"], V[b]["bilinear"], V[b]["rms"], 0.15) for b in ("E3", "E4") for a in ("E1", "E2")]
    print(f"       four early-late contrasts {min(zs):.2f}-{max(zs):.2f} sigma; with an illustrative 15% independent error per epoch {min(zg):.2f}-{max(zg):.2f}")
    check(abs(min(zs) - 8.33) < 0.005 and abs(max(zs) - 10.27) < 0.005, "early-late range 8.33-10.27 sigma")
    check(abs(min(zg) - 5.17) < 0.005 and abs(max(zg) - 5.32) < 0.005, "with 15% terms 5.17-5.32 sigma")
    d43 = V["E4"]["bilinear"] - V["E3"]["bilinear"]
    e43 = math.hypot(V["E4"]["rms"], V["E3"]["rms"])
    print(f"       E4 - E3 = {d43:+.3f} +/- {e43:.3f} over {V['E4']['mjd'] - V['E3']['mjd']:.0f} days")
    check(abs(d43 - 0.074) < 0.0005 and abs(e43 - 0.200) < 0.0005, "E4 - E3 = +0.074 +/- 0.200")
    for k in ("E3", "E4"):
        f = V[k]
        print(f"       {k} fixed-beam (restoring beam, free centroid) fit: {f['fixed_beam_centroid_fit']['sep_arcsec']:.2f}\" from the position;"
              f" free-width Gaussian FWHM {f['free_width_fit_fwhm_arcsec'][0]:.2f} x {f['free_width_fit_fwhm_arcsec'][1]:.2f}\""
              f" (beam {f['beam_arcsec_deg'][0]:.2f} x {f['beam_arcsec_deg'][1]:.2f}\")")

    print("\n3. VLASS flux-scale controls (E2/E3 ratio of restoring-beam fits)")
    ctrl = arch["vlass_flux_scale_controls"]["rows"]
    rat = [r["E2"] / r["E3"] for r in ctrl]
    for r, q in zip(ctrl, rat):
        print(f"       {r['ra']:.5f} {r['dec']:+.5f} {r['sep_arcsec']:6.0f}\"  E2/E3 {q:.3f}  centroid shift {r['shift23_arcsec']:.2f}\"  ({r['selection']})")
    strong = [q for r, q in zip(ctrl, rat) if r["sep_arcsec"] > 800]
    check(abs(median(rat) - 1.040) < 0.0005, f"median E2/E3 = {median(rat):.3f}")
    check(abs(min(strong) - 0.927) < 0.0005 and abs(max(strong) - 1.105) < 0.0005, "three strong controls 0.927-1.105")

    print("\n4. ASKAP CASDA cutouts (radius 90\"): listed values against the archive forced table")
    A = {c["cube"]: c for c in meas["askap"]}
    for c in meas["askap"]:
        t = c["archive_table"]
        same = (c["nearest"] == t["nearest"] and c["rms"] == t["rms"])
        check(same and c["md5_matches_casda_checksum"],
              f"cube {c['cube']:>6s} {c['role']:11s} {(c['date_obs_utc'] or 'undated')[:10]} {c['freq_MHz']:6.1f} MHz "
              + ("blank at the position" if c["nearest"] is None else
                 f"nearest {c['nearest']:+.3f} bilinear {c['bilinear']:+.3f} +/- {c['rms']:.3f} (bilinear S/N {c['bilinear'] / c['rms']:+.2f})"))
    prim = [c for c in meas["askap"] if c["role"] == "primary"]
    check(all(c["annulus_complete"] for c in prim), "every primary cutout contains the full 20-60\" annulus")

    print("\n5. ASKAP primary epochs (best-centred field per epoch)")
    P = {c["cube"]: dict(c, mjd=mjd(c["date_obs_utc"])) for c in prim}
    for c in sorted(P.values(), key=lambda q: q["mjd"]):
        beams = c["n_annulus"] * c["pixel_arcsec"] ** 2 / (1.1331 * c["beam_arcsec_deg"][0] * c["beam_arcsec_deg"][1])
        print(f"       {c['date_obs_utc'][:10]} {c['label']:9s} {c['freq_MHz']:6.1f} MHz SB{c['sbid']} cube {c['cube']:>6s}"
              f"  bilinear {c['bilinear']:+.3f}  nearest {c['nearest']:+.3f}  rms {c['rms']:.3f}"
              f"  S/N {c['bilinear'] / c['rms']:+.2f} / {c['nearest'] / c['rms']:+.2f}  peak<8\" at {c['peak_within_8arcsec'][1]:.2f}\""
              f"  annulus {beams:.0f} beam areas")
    late = [P[k] for k in ("305281", "311475", "417215", "246354", "493256")]
    offs = [c["peak_within_8arcsec"][1] for c in late]
    print(f"       brightest pixel within 8\" in the five later primary fields: {min(offs):.2f}-{max(offs):.2f}\" from the position")
    check(max(offs) < 2.0, "five later primary fields peak within 2\"")

    print("\n6. Same-band 1367.5 MHz change, 2021-01-20 -> 2024-10-29")
    m1, m2 = P["92674"], P["493256"]
    zb = diff(m1["bilinear"], m1["rms"], m2["bilinear"], m2["rms"])
    zn = diff(m1["nearest"], m1["rms"], m2["nearest"], m2["rms"])
    eb = math.hypot(m1["rms"], m2["rms"])
    print(f"       HEADLINE bilinear: {m1['bilinear']:+.3f} -> {m2['bilinear']:+.3f}, change {m2['bilinear'] - m1['bilinear']:+.3f} +/- {eb:.3f} = {zb:.2f} sigma (map noise only)")
    check(abs(m2["bilinear"] - m1["bilinear"] - 1.604) < 0.0005 and abs(eb - 0.280) < 0.0005 and abs(zb - 5.73) < 0.005,
          "bilinear change +1.604 +/- 0.280 = 5.73 sigma")
    print(f"       nearest pixel: change {m2['nearest'] - m1['nearest']:+.3f} +/- {eb:.3f} = {zn:.2f} sigma (map noise only)")
    check(abs(zn - 5.90) < 0.005, "nearest-pixel change 5.90 sigma")
    g_b = diff(m1["bilinear"], m1["rms"], m2["bilinear"], m2["rms"], 0.15)
    g_n = diff(m1["nearest"], m1["rms"], m2["nearest"], m2["rms"], 0.15)
    print(f"       with an illustrative 15% independent error per epoch: bilinear {g_b:.2f}, nearest {g_n:.2f}")
    r30 = arch["measurements_30arcsec_run"]["values"]
    z30 = diff(r30["92674"]["nearest"], r30["92674"]["rms"], r30["493256"]["nearest"], r30["493256"]["rms"])
    z30b = diff(m1["bilinear"], r30["92674"]["rms"], m2["bilinear"], r30["493256"]["rms"])
    print(f"       earlier 30\" request (annulus clipped): nearest {z30:.2f}, bilinear {z30b:.2f} sigma")
    check(abs(z30 - 7.00) < 0.01 and abs(z30b - 6.80) < 0.01, "30\" run comparison 7.00 / 6.80 sigma")
    B = {b["cube"]: b for b in arch["browser_check"]["values"]}
    zbr = diff(B["92674"]["value"], B["92674"]["rms"], B["493256"]["value"], B["493256"]["rms"])
    zbr_g = diff(B["92674"]["value"], B["92674"]["rms"], B["493256"]["value"], B["493256"]["rms"], 0.15)
    print(f"       browser measurement of the same images (40-130\" annulus): {zbr:.2f} sigma; with 15% terms {zbr_g:.2f}")
    check(abs(zbr - 5.85) < 0.005 and abs(zbr_g - 4.51) < 0.005, "browser 5.85 sigma, 4.51 sigma with 15% terms")
    for cube, b in sorted(B.items()):
        check(abs(b["value"] - P[cube]["bilinear"]) < 0.006,
              f"cube {cube}: browser {b['value']:+.3f} vs bilinear {P[cube]['bilinear']:+.3f} (same pixels)")
    l1, l2 = P["27779"], P["417215"]
    z8b = diff(l1["bilinear"], l1["rms"], l2["bilinear"], l2["rms"])
    z8n = diff(l1["nearest"], l1["rms"], l2["nearest"], l2["rms"])
    print(f"       887.5 MHz 2020-05-03 -> 2022-04-11: bilinear {z8b:.2f}, nearest {z8n:.2f} sigma (map noise only; not used)")

    print("\n7. Cross-band (bilinear): 2021-01-20 RACS-mid vs 2022 RACS-high, minimum over -1 <= alpha <= +2")
    for cube in ("305281", "311475"):
        h = P[cube]
        z0, a0 = zmin_alpha(m1["bilinear"], m1["rms"], 1367.5, h["bilinear"], h["rms"], 1655.5)
        z1, _ = zmin_alpha(m1["bilinear"], m1["rms"], 1367.5, h["bilinear"], h["rms"], 1655.5, gain=0.10)
        zn0, _ = zmin_alpha(m1["nearest"], m1["rms"], 1367.5, h["nearest"], h["rms"], 1655.5)
        print(f"       {h['date_obs_utc'][:10]}: {z0:.2f} sigma at alpha {a0:+.2f}; illustrative 10% errors {z1:.2f}; nearest-pixel {zn0:.2f}")
        check(z0 > 5, f"{h['date_obs_utc'][:10]} exceeds 5 sigma for every alpha (bilinear, map noise)")

    print("\n8. Other ASKAP images against the primary of the same epoch (bilinear, combined map noise)")
    for c in meas["askap"]:
        ref = c["compare_to"]
        if ref and c["bilinear"] is not None and ref in A and A[ref]["bilinear"] is not None:
            r = A[ref]
            z = (c["bilinear"] - r["bilinear"]) / math.hypot(c["rms"], r["rms"])
            print(f"       cube {c['cube']:>6s} ({c['role']}, {c['label']}) {c['bilinear']:+.3f} +/- {c['rms']:.3f} vs cube {ref}: {z:+.2f} sigma")
    h1 = A["453255"]
    print(f"       HIGH1 cube 453255: nearest S/N {h1['nearest'] / h1['rms']:.2f}, brightest pixel within 8\" at {h1['peak_within_8arcsec'][1]:.2f}\"")
    check(abs(h1["nearest"] / h1["rms"] - 12.77) < 0.005, "HIGH1 nearest-pixel S/N 12.77")

    print("\n9. Public RACS catalogue components and registration")
    for r in arch["racs_catalogue"]["rows"]:
        s = sep_arcsec(RA, DEC, r["ra"], r["dec"])
        sc = sep_arcsec(RA, DEC, r["ra"], r["dec_corr"]) if r["dec_corr"] is not None else None
        print(f"       {r['survey']:5s} {r['gaussian_id']:20s} {r['peak']:.3f} +/- {r['e_peak']:.3f}  sep {s:.2f}\""
              + (f" ({sc:.2f}\" corrected Dec)" if sc is not None else "") + f"  peak/noise {r['peak'] / r['noise']:.2f}")
        check(s < 2.0 if r["survey"] in ("high", "low2") else s > 45.0, f"{r['survey']} separation {s:.2f}\"")
    for band in ("high", "low2"):
        g = arch["racs_registration"][band]
        res = math.hypot(g["target"][0] - g["field_median"][0], g["target"][1] - g["field_median"][1])
        print(f"       {band}: raw offset {math.hypot(*g['target']):.2f}\", after local median shift ({g['n_field']} sources) {res:.2f}\"")
    g = arch["racs_registration"]["low2"]
    check(abs(math.hypot(g["target"][0] - g["field_median"][0], g["target"][1] - g["field_median"][1]) - 1.52) < 0.005,
          "low2 residual 1.52\" after local registration")

    print("\n10. RACS field flux-scale matches (mid/later peak ratio)")
    rows = arch["racs_field_matches"]["rows"]
    for later, want_c, want_a in (("high", (7, 1.032), (24, 1.129)), ("low2", (9, 0.716), (26, 0.660))):
        base = [r for r in rows if r["later"] == later and r["sbid"] == "21659" and min(r["mid_snr"], r["other_snr"]) >= 6]
        qc = [r["mid_pk"] / r["other_pk"] for r in base if r["single_unflagged_both"]]
        qa = [r["mid_pk"] / r["other_pk"] for r in base]
        print(f"       mid/{later}: clean median {median(qc):.3f} ({len(qc)} pairs, {min(qc):.3f}-{max(qc):.3f});"
              f" including flagged or complex {median(qa):.3f} ({len(qa)} pairs)")
        check(len(qc) == want_c[0] and abs(median(qc) - want_c[1]) < 0.0005
              and len(qa) == want_a[0] and abs(median(qa) - want_a[1]) < 0.0005, f"mid/{later} medians")
    print("       " + arch["racs_field_matches"]["blind_recovery"])

    print("\n11. Intervals and historical limit")
    gap_a = P["305281"]["mjd"] - P["92674"]["mjd"]
    gap_v = V["E3"]["mjd"] - V["E2"]["mjd"]
    span = V["E4"]["mjd"] - P["305281"]["mjd"]
    print(f"       ASKAP 1367.5 MHz null -> first 1655.5 MHz detection {gap_a:.1f} d; VLASS gap {gap_v:.1f} d; detection span {span:.1f} d")
    check(round(gap_a) == 349 and round(gap_v) == 885 and round(span) == 1415, "intervals 349 / 885 / 1415 days")
    nv = arch["ancillary"]["radio_history"]["nvss"]
    print(f"       NVSS pixel + 3 rms = {nv['pixel'] + 3 * nv['rms']:.2f} mJy/beam (45\" beam)")

    print("\n12. Plotted points (MJD, bilinear value, rms) against the entry")
    pts = {"VLASS 3 GHz": [[V[k]["mjd"], V[k]["bilinear"], V[k]["rms"]] for k in ("E1", "E2", "E3", "E4")]}
    groups = {"RACS 1367.5 MHz (mid, mid2)": ("92674", "493256"), "RACS-high 1655.5 MHz": ("305281", "311475"),
              "RACS 887.5 MHz (low1, low2)": ("27779", "417215"), "RACS-low3 943.5 MHz": ("246354",)}
    for lab, cubes in groups.items():
        pts[lab] = [[P[c]["mjd"], P[c]["bilinear"], P[c]["rms"]] for c in cubes]
    check(os.path.exists(ENTRY), "entry file found for the plot check")
    entry = open(ENTRY, encoding="utf-8").read() if os.path.exists(ENTRY) else ""
    for lab, pl in pts.items():
        for p in pl:
            s = f"[{p[0]:.3f}, {p[1]:.3f}, {p[2]:.3f}]"
            print(f"       {lab:28s} {s}")
            check(s in entry, f"entry plots {s}")

    missing = 0
    if "--images" in sys.argv:
        missing = image_mode(sys.argv[sys.argv.index("--images") + 1], meas, RA, DEC)

    if FAIL:
        print(f"\nRESULT: FAIL ({len(FAIL)} checks)")
        return 1
    if missing:
        print(f"\nRESULT: INCOMPLETE ({missing} listed cutouts not supplied)")
        return 2
    print("\nRESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
