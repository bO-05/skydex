#!/usr/bin/env python3
"""Verifier for VLASS J213155.48-104842.8 (Python standard library only).

Offline (default), from the repository root:
    python3 -I -B findings/code/vlass-j213155-1048-radio-brightening/verify.py

checks the input digests and recomputes selected radio arithmetic quoted in the
entry (per-epoch S/N, differences and their significances, illustrative
gain-term variants, catalogue-noise ratios, field-control medians, catalogue and
counterpart separations) from the stored per-epoch measurements in
measurements.json and archive.json. It parses the entry's plot block and
requires the same series, in the same order, with exactly these points (the
entry file is required). Stored fit results, field-control peaks, MD5 flags and
ancillary statistics are read, not recomputed; the prose and tables are not
checked.

Optional image check:
    python3 -I -B findings/code/vlass-j213155-1048-radio-brightening/verify.py --images DIR

re-measures every FITS file in DIR whose SHA-256 matches one of the 28 listed
archive cutouts (see archive.json "retrieval"). Only this optional reader
approximates FK5 J2000 as ICRS (about 0.02 arcsec; the stored measurements used
a full frame transformation), so it checks values to 0.01 mJy/beam (or 2% of
the local noise). It fails if no file matches and reports INCOMPLETE (exit 2)
unless all 28 digests are found and pass.
Exit status 0 means every check passed.
"""
import array
import hashlib
import json
import math
import os
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "..", "..", "vlass-j213155-1048-radio-brightening.md")
FAIL = []


def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAIL.append(msg)


def near(x, want, tol=0.005):
    return abs(x - want) < tol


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
    if not (0 <= x0 < len(rows[0]) - 1 and 0 <= y0 < len(rows) - 1):
        return None, None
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
            tol = max(0.01, 0.02 * rec["rms"])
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
        print(f"       {k} {e['date_obs_utc'][:19]} {e['frame']:4s} bilinear {e['bilinear']:+.3f} +/- {e['rms']:.3f}"
              f"  S/N {e['bilinear'] / e['rms']:+.2f}  nearest {e['nearest']:+.3f} (S/N {e['nearest'] / e['rms']:+.2f})"
              f"  brightest within 4\" {e['peak_within_4arcsec'][0]:.3f} at {e['peak_within_4arcsec'][1]:.2f}\"")
    check(all(e["annulus_complete"] for e in V.values()), "every VLASS cutout contains the full 20-90\" annulus")
    pairs = [(a, b) for b in ("E3", "E4") for a in ("E1", "E2")]
    zs, z10, z15, zn = {}, {}, {}, {}
    for a, b in pairs:
        A, B = V[a], V[b]
        zs[a + b] = diff(A["bilinear"], A["rms"], B["bilinear"], B["rms"])
        z10[a + b] = diff(A["bilinear"], A["rms"], B["bilinear"], B["rms"], 0.10)
        z15[a + b] = diff(A["bilinear"], A["rms"], B["bilinear"], B["rms"], 0.15)
        zn[a + b] = diff(A["nearest"], A["rms"], B["nearest"], B["rms"])
        print(f"       {b} - {a} = {B['bilinear'] - A['bilinear']:+.3f} +/- {math.hypot(A['rms'], B['rms']):.3f}"
              f" = {zs[a + b]:.2f} sigma (map noise only); 10% terms {z10[a + b]:.2f}; 15% terms {z15[a + b]:.2f}; nearest pixel {zn[a + b]:.2f}")
    check(near(min(zs.values()), 5.08) and near(max(zs.values()), 7.47), "four early-late contrasts 5.08-7.47 sigma (bilinear)")
    check(near(min(z10.values()), 4.25) and near(max(z10.values()), 5.48), "with illustrative 10% terms 4.25-5.48 sigma")
    check(near(min(z15.values()), 3.54) and near(max(z15.values()), 4.47), "with illustrative 15% terms 3.54-4.47 sigma")
    check(near(min(zn.values()), 5.54) and near(max(zn.values()), 7.99), "nearest-pixel contrasts 5.54-7.99 sigma")
    d32 = V["E3"]["bilinear"] - V["E2"]["bilinear"]
    check(near(d32, 1.100, 0.0005) and near(math.hypot(V["E3"]["rms"], V["E2"]["rms"]), 0.217, 0.0005), "E3 - E2 = +1.100 +/- 0.217")
    d41 = V["E4"]["bilinear"] - V["E1"]["bilinear"]
    check(near(d41, 1.533, 0.0005) and near(math.hypot(V["E4"]["rms"], V["E1"]["rms"]), 0.205, 0.0005), "E4 - E1 = +1.533 +/- 0.205")
    z43 = diff(V["E3"]["bilinear"], V["E3"]["rms"], V["E4"]["bilinear"], V["E4"]["rms"])
    print(f"       E4 - E3 = {V['E4']['bilinear'] - V['E3']['bilinear']:+.3f} = {z43:.2f} sigma over {V['E4']['mjd'] - V['E3']['mjd']:.0f} days")
    check(near(z43, 2.53), "E4 - E3 = 2.53 sigma (not significant)")
    print("       Review fixed-position beam fits (amplitude +/- shifted-filter scatter, which keeps pixel correlations; read, differences recomputed):")
    F = {r["epoch"]: r for r in arch["vlass_fits_review"]["rows"]}
    fz = {}
    for a, b in pairs:
        fz[a + b] = diff(F[a]["fixed_beam_amplitude"], F[a]["empirical_rms"], F[b]["fixed_beam_amplitude"], F[b]["empirical_rms"])
        print(f"       {b} - {a}: {F[b]['fixed_beam_amplitude'] - F[a]['fixed_beam_amplitude']:+.3f} = {fz[a + b]:.2f} sigma")
    check(near(min(fz.values()), 5.49, 0.01) and near(max(fz.values()), 6.78, 0.01), "fit-based contrasts 5.49-6.78 sigma")
    f43 = diff(F["E3"]["fixed_beam_amplitude"], F["E3"]["empirical_rms"], F["E4"]["fixed_beam_amplitude"], F["E4"]["empirical_rms"])
    print(f"       E4 - E3 (fits): {f43:.2f} sigma")
    check(near(f43, 1.61), "fit-based E4 - E3 1.61 sigma (inconclusive)")
    amp = {a + b: V[b]["bilinear"] - V[a]["bilinear"] for a, b in pairs}
    check(min(zs, key=zs.get) == "E2E3" and min(amp, key=amp.get) == "E1E3",
          "least significant contrast is E3 - E2; smallest amplitude is E3 - E1 (+0.995)")

    print("\n3. VLASS field controls (free-centre beam-fit peaks; ratios E4/E1 and E4/E2)")
    rows = arch["vlass_field_controls"]["rows"]
    r41 = [r["free_centre_peak"][3] / r["free_centre_peak"][0] for r in rows]
    r42 = [r["free_centre_peak"][3] / r["free_centre_peak"][1] for r in rows]
    c41 = [q for q, r in zip(r41, rows) if r["compact"]]
    c42 = [q for q, r in zip(r42, rows) if r["compact"]]
    for r, a, b in zip(rows, r41, r42):
        print(f"       {r['ra']:.5f} {r['dec']:+.5f} {r['sep_arcsec']:6.0f}\"  E4/E1 {a:.3f}  E4/E2 {b:.3f}  compact {r['compact']}")
    print(f"       all six: median E4/E1 {median(r41):.3f}, E4/E2 {median(r42):.3f}; four compact: {median(c41):.3f}, {median(c42):.3f}")
    check(near(median(r41), 1.04, 0.005) and near(median(r42), 1.09, 0.005), "all-six medians 1.04 / 1.09")
    check(near(median(c41), 1.14, 0.005) and near(median(c42), 1.06, 0.005), "compact-four medians 1.14 / 1.06")
    check(near(max(r41), 1.60, 0.005), "largest control rise E4/E1 1.60")

    A = {c["cube"]: c for c in meas["askap"]}
    racs = [c for c in meas["askap"] if c["role"] not in ("followup", "guest_edge")]
    later = [c for c in meas["askap"] if c["role"] in ("followup", "guest_edge")]
    check(len(racs) == 20 and len(later) == 4, "20 RACS cutouts (radius 90\") and 4 later extractions (radius 100\")")
    for title, group in (("4. RACS CASDA cutouts (radius 90\", 20 products)", racs),
                         ("4b. Later CASDA extractions: EMU, FLASH and two guest fields (radius 100\", 4 products)", later)):
      print("\n" + title + ": listed values against the archive forced table")
      for c in group:
        t = c["archive_table"]
        same = (c["nearest"] == t["nearest"] and c["rms"] == t["rms"])
        check(same and c["md5_matches_casda_checksum"],
              f"cube {c['cube']:>6s} {c['role']:11s} {(c['date_obs_utc'] or 'undated')[:10]} {c['freq_MHz']:6.1f} MHz "
              + ("blank at the position" if c["nearest"] is None else
                 f"nearest {c['nearest']:+.3f} bilinear {c['bilinear']:+.3f} +/- {c['rms']:.3f} (bilinear S/N {c['bilinear'] / c['rms']:+.2f})"))
    check(all(c["cutout_pixels"] == ([102, 102] if c["role"] == "followup" else [82, 82]) for c in later),
          "later cutouts: EMU/FLASH 102 x 102 pixels, guest fields 82 x 82 (6,724) pixels")
    prim = [c for c in meas["askap"] if c["role"] == "primary"]
    check(len(prim) == 6 and all(c["annulus_complete"] for c in prim), "six primary cutouts, each with the full 20-60\" annulus")

    print("\n5. ASKAP primary epochs (best-centred field per epoch)")
    P = {c["cube"]: dict(c, mjd=mjd(c["date_obs_utc"])) for c in prim}
    rep = []
    for c in sorted(P.values(), key=lambda q: q["mjd"]):
        print(f"       {c['date_obs_utc'][:10]} {c['label']:9s} {c['freq_MHz']:6.1f} MHz SB{c['sbid']} cube {c['cube']:>6s}"
              f"  bilinear {c['bilinear']:+.3f}  nearest {c['nearest']:+.3f}  rms {c['rms']:.3f}"
              f"  S/N {c['bilinear'] / c['rms']:+.2f}  brightest within 8\" at {c['peak_within_8arcsec'][1]:.2f}\""
              f"  field centre {c['field_centre_sep_deg']:.2f} deg")
    offs = [c["peak_within_8arcsec"][1] for c in P.values()]
    check(max(offs) < 3.0, f"brightest pixel within 8\" lies {min(offs):.2f}-{max(offs):.2f}\" from the position in all six")
    for c in meas["askap"]:
        if c["role"] in ("reprocessed", "overlap") and c["bilinear"] is not None:
            r = A[c["compare_to"]]
            z = (c["bilinear"] - r["bilinear"]) / math.hypot(c["rms"], r["rms"])
            print(f"       cube {c['cube']:>6s} ({c['label']}) {c['bilinear']:+.3f} +/- {c['rms']:.3f} vs cube {r['cube']}: {z:+.2f} sigma")
            check(abs(z) < 1.0, f"cube {c['cube']} agrees with cube {r['cube']} within 1 sigma")
            if c["role"] == "reprocessed":
                rep.append(abs(z))
            else:
                check(near(abs(z), 0.21), f"edge cube {c['cube']} differs by about 0.21 sigma")
    check(near(max(rep), 0.24), f"reprocessed copies: max |difference| / quadrature noise {max(rep):.2f} (correlated noise)")
    med = arch["racs_catalogue"]["median_noise_within_10arcmin"]
    for cube, key, want in (("353974", "high", 4.32), ("19549", "low1", 1.87)):
        q = P[cube]["bilinear"] / med[key]
        print(f"       {P[cube]['label']} {P[cube]['date_obs_utc'][:10]}: {P[cube]['bilinear'] / P[cube]['rms']:.2f} x local rms,"
              f" {q:.2f} x median catalogue noise within 10' ({med[key]})")
        check(near(q, want), f"{key} value / catalogue-noise proxy = {want}")

    print("\n6. Same-band 1367.5 MHz change, 2020-12-28 -> 2024-12-14")
    m1, m2 = P["77861"], P["554320"]
    eb = math.hypot(m1["rms"], m2["rms"])
    zb = diff(m1["bilinear"], m1["rms"], m2["bilinear"], m2["rms"])
    zn6 = diff(m1["nearest"], m1["rms"], m2["nearest"], m2["rms"])
    print(f"       HEADLINE bilinear: {m1['bilinear']:+.3f} -> {m2['bilinear']:+.3f}, change {m2['bilinear'] - m1['bilinear']:+.3f} +/- {eb:.3f}"
          f" = {zb:.2f} sigma (map noise only) over {(m2['mjd'] - m1['mjd']) / 365.25:.2f} yr")
    check(near(m2["bilinear"] - m1["bilinear"], 1.830, 0.0005) and near(eb, 0.264, 0.0005) and near(zb, 6.93),
          "bilinear change +1.830 +/- 0.264 = 6.93 sigma")
    print(f"       nearest pixel: change {m2['nearest'] - m1['nearest']:+.3f} = {zn6:.2f} sigma")
    check(near(zn6, 6.72), "nearest-pixel change 6.72 sigma")
    g = [diff(m1["bilinear"], m1["rms"], m2["bilinear"], m2["rms"], x) for x in (0.10, 0.15)]
    gn = [diff(m1["nearest"], m1["rms"], m2["nearest"], m2["rms"], x) for x in (0.10, 0.15)]
    print(f"       illustrative independent error per epoch (bilinear): 10% {g[0]:.2f} (nearest {gn[0]:.2f}); 15% {g[1]:.2f} (nearest {gn[1]:.2f})")
    check(near(g[0], 5.20) and near(g[1], 4.19) and near(gn[0], 5.08) and near(gn[1], 4.10), "bilinear 10% / 15% variants 5.20 / 4.19 (nearest-pixel 5.08 / 4.10)")
    B = {b["cube"]: b for b in arch["browser_check"]["values"]}
    zbr = diff(B["77861"]["value"], B["77861"]["rms"], B["554320"]["value"], B["554320"]["rms"])
    print(f"       earlier in-browser measurement of the same images: {B['554320']['value'] - B['77861']['value']:+.3f}"
          f" +/- {math.hypot(B['77861']['rms'], B['554320']['rms']):.3f} = {zbr:.2f} sigma (same data)")
    check(near(zbr, 7.06), "browser same-data value 7.06 sigma")
    for cube, b in sorted(B.items()):
        check(abs(b["value"] - P[cube]["bilinear"]) < 0.006,
              f"cube {cube}: browser {b['value']:+.3f} vs bilinear {P[cube]['bilinear']:+.3f} (same pixels, within 0.006)")

    print("\n6a. Later CASDA census (followup_census.csv)")
    import csv
    with open(os.path.join(HERE, "followup_census.csv"), encoding="utf-8", newline="") as fh:
        cen = list(csv.DictReader(fh))
    st = {}
    for r in cen:
        st[r["status"]] = st.get(r["status"], 0) + 1
    tried = [r for r in cen if r["status"] != "rejected-not-tried"]
    print(f"       {len(tried)} attempted: " + ", ".join(f"{k} {v}" for k, v in sorted(st.items())))
    check(len(tried) == 81 and st == {"valid": 4, "blank": 72, "no-access": 4, "unreadable": 1, "rejected-not-tried": 2},
          "81 attempted = 4 valid + 72 blank + 4 no access + 1 unreadable; 2 REJECTED not tried")
    def count(coll, status):
        return sum(1 for r in cen if r["collection"] == coll and r["status"] == status)
    ni = sum(1 for r in tried if r["stokes"] == "I")
    nqu = sum(1 for r in tried if r["stokes"] in ("Q", "U"))
    check(ni == 60 and ni + st["rejected-not-tried"] == 62 and nqu == 20 and len(tried) - ni - nqu == 1,
          "81 attempted at 100\" = 60 of 62 standard Stokes I + 20 pilot Q/U + 1 P248 cube")
    check(all(r["n_finite"] == "0" for r in cen if r["status"] == "blank"), "every blank row has n_finite = 0")
    check(count("VAST", "blank") == 24 and count("VAST pilot", "blank") == 44 and count("engineering VAST", "blank") == 2,
          "all 24 readable VAST, 44 pilot and 2 engineering cutouts are blank at the position")
    check(count("VAST", "no-access") == 3 and count("VAST", "rejected-not-tried") == 2
          and sum(1 for r in cen if r["collection"] in ("VAST", "VAST pilot", "engineering VAST") and r["status"] == "valid") == 0,
          "3 VAST products inaccessible (SB55907, SB56000, SB64774), 2 untried (SB59412, SB59474); no useful VAST limit")
    vs = {r["sb"]: r for r in cen if r["status"] == "valid"}
    check(sorted(vs) == ["SB57552", "SB57621", "SB74303", "SB80558"], "valid: EMU SB74303, FLASH SB80558, guests SB57552, SB57621")
    byc = {f"SB{c['sbid']}": c for c in meas["askap"] if c["role"] in ("followup", "guest_edge")}
    check(all(abs(float(vs[s]["nearest_mJy_per_beam"]) - byc[s]["nearest"]) < 6e-4 and abs(float(vs[s]["annulus_rms_mJy_per_beam"]) - byc[s]["rms"]) < 6e-4
              and vs[s]["cutout_sha256"] == byc[s]["cutout_sha256"] for s in vs),
          "census values and cutout digests match measurements.json for the four valid products")

    print("\n6b. Later ASKAP images: EMU 943.5 MHz and FLASH 855.5 MHz (radius-100 arcsec run)")
    L = {c["cube"]: dict(c, mjd=mjd(c["date_obs_utc"])) for c in meas["askap"] if c["role"] == "followup"}
    check(sorted(L) == ["489156", "579066"], "two follow-up detections listed (EMU 489156, FLASH 579066)")
    for c in sorted(L.values(), key=lambda q: q["mjd"]):
        print(f"       {c['date_obs_utc'][:10]} {c['label']:5s} {c['freq_MHz']} MHz SB{c['sbid']} bilinear {c['bilinear']:.3f}"
              f" nearest {c['nearest']:.3f} +/- {c['rms']:.3f} (S/N {c['bilinear'] / c['rms']:.1f}; {c['n_annulus']} annulus pixels);"
              f" brightest within 8\" at {c['peak_within_8arcsec'][1]:.2f}\"")
    em, fl = L["489156"], L["579066"]
    check(near(em["bilinear"] / em["rms"], 60.80, 0.01) and near(fl["bilinear"] / fl["rms"], 33.29, 0.01), "S/N 60.8 (EMU) and 33.3 (FLASH)")
    check(near(em["peak_within_8arcsec"][1], 0.80, 0.005) and near(fl["peak_within_8arcsec"][1], 1.58, 0.005), "peak offsets 0.80\" and 1.58\"")
    check(em["n_annulus"] == 2512 and fl["n_annulus"] == 2521, "annulus pixel counts 2,512 / 2,521")
    lo = P["264934"]
    zb = diff(lo["bilinear"], lo["rms"], em["bilinear"], em["rms"])
    zn = diff(lo["nearest"], lo["rms"], em["nearest"], em["rms"])
    print(f"       943.5 MHz RACS-low3 2024-01-08 -> EMU 2025-06-06: {em['bilinear'] - lo['bilinear']:+.3f} +/- {math.hypot(lo['rms'], em['rms']):.3f}"
          f" = {zb:.2f} sigma (bilinear); nearest {em['nearest'] - lo['nearest']:+.3f} = {zn:.2f} sigma")
    check(near(zb, 0.10) and near(zn, -0.04), "EMU agrees with RACS-low3 at 943.5 MHz: 0.10 sigma bilinear, -0.04 nearest")
    zf = diff(lo["bilinear"], lo["rms"], fl["bilinear"], fl["rms"])
    print(f"       RACS-low3 943.5 -> FLASH 855.5 MHz: {fl['bilinear'] - lo['bilinear']:+.3f} = {zf:.2f} sigma (cross-band)")
    check(near(zf, 1.18), "low3 -> FLASH 1.18 sigma (cross-band)")
    print(f"       span RACS-low3 -> FLASH {(fl['mjd'] - lo['mjd']) / 365.25:.2f} yr")

    print("\n7. Other ASKAP comparisons (bilinear, combined map noise; corroboration only)")
    for x, y, want in (("19549", "425347", 1.36), ("425347", "264934", 2.68), ("19549", "264934", 3.77), ("77861", "353974", 2.26)):
        a, b = P[x], P[y]
        z = diff(a["bilinear"], a["rms"], b["bilinear"], b["rms"])
        print(f"       {a['label']} {a['freq_MHz']} -> {b['label']} {b['freq_MHz']} MHz: {b['bilinear'] - a['bilinear']:+.3f}"
              f" +/- {math.hypot(a['rms'], b['rms']):.3f} = {z:.2f} sigma")
        check(near(z, want), f"{x} -> {y} = {want:.2f} sigma")
    fm = arch["racs_field_matches"]["rows"]
    ml = [r["peak_late"] / r["peak_early"] for r in fm if r["pair"] == "mid_to_low3"]
    ll = [r["peak_late"] / r["peak_early"] for r in fm if r["pair"] == "low2_to_low3"]
    print(f"       field controls: mid -> low3 median {median(ml):.3f} (n={len(ml)}, scaled MAD {mad_sigma(ml):.3f});"
          f" low2 -> low3 median {median(ll):.3f} (n={len(ll)}, scaled MAD {mad_sigma(ll):.3f})")
    check(len(ml) == 6 and near(median(ml), 1.281, 0.0005) and len(ll) == 7 and near(median(ll), 0.896, 0.0005),
          "field medians 1.281 (6) and 0.896 (7)")
    k, s = median(ml), mad_sigma(ml)
    lo3 = P["264934"]
    pred = k * m1["bilinear"]
    ep = math.sqrt(lo3["rms"] ** 2 + (k * m1["rms"]) ** 2 + (s * m1["bilinear"]) ** 2)
    zp = (lo3["bilinear"] - pred) / ep
    print(f"       2020 mid scaled by the field ratio predicts {pred:.3f}; low3 {lo3['bilinear']:.3f}; excess {lo3['bilinear'] - pred:+.3f}"
          f" +/- {ep:.3f} = {zp:.2f} sigma (map noise plus field-ratio scatter; conditional on a field-like spectrum)")
    check(near(zp, 4.44), "scaled-control excess 4.44 sigma")

    print("\n8. Public RACS catalogue components")
    cat = {r["survey"]: r for r in arch["racs_catalogue"]["target_rows"]}
    for sv, want in (("low2", 1.34), ("low3", 2.23)):
        r = cat[sv]
        s = sep_arcsec(RA, DEC, r["ra"], r["dec"])
        print(f"       {sv} {r['id']} peak {r['peak']:.3f} +/- {r['e_peak']:.3f} (peak/noise {r['peak'] / r['noise']:.2f}), {s:.2f}\" from the position")
        check(near(s, want), f"{sv} separation {want:.2f}\"")
    zc = diff(cat["low2"]["peak"], cat["low2"]["e_peak"], cat["low3"]["peak"], cat["low3"]["e_peak"])
    print(f"       catalogue low2 -> low3 peak change {cat['low3']['peak'] - cat['low2']['peak']:+.3f} = {zc:.2f} sigma")
    check(near(zc, 2.88), "catalogue low2 -> low3 2.88 sigma")

    print("\n9. Optical counterparts and radio fit positions")
    gal = [x for x in arch["counterparts"]["legacy_dr10"] if x["type"] == "SER"][0]
    star = arch["counterparts"]["gaia_dr3"]
    sg = sep_arcsec(RA, DEC, gal["ra"], gal["dec"])
    print(f"       Legacy DR10 {gal['ls_id']} (SER, r {gal['mag_r']}, z_phot {gal['z_phot_median']} +/- {gal['z_phot_std']}): {sg:.2f}\" from the position")
    check(near(sg, 0.27, 0.01), "galaxy 0.27\" from the position")
    ss = sep_arcsec(gal["ra"], gal["dec"], star["ra"], star["dec"])
    print(f"       Gaia DR3 {star['source_id']} (parallax {star['parallax']} +/- {star['parallax_error']} mas) {ss:.2f}\" from the galaxy at J2016.0")
    check(near(ss, 3.37, 0.01), "star 3.37\" from the galaxy")
    for e, want_g, want_s in (("E3", 0.435, 3.77), ("E4", 0.130, 3.65)):
        f = F[e]["free_centre_fit_radec"]
        yr = 2000.0 + (V[e]["mjd"] - 51544.5) / 365.25
        dt = yr - 2016.0
        sra = star["ra"] + star["pmra"] * dt / 3.6e6 / math.cos(math.radians(star["dec"]))
        sde = star["dec"] + star["pmdec"] * dt / 3.6e6
        dg, ds = sep_arcsec(f[0], f[1], gal["ra"], gal["dec"]), sep_arcsec(f[0], f[1], sra, sde)
        print(f"       {e} free-centre fit (review): {dg:.3f}\" from the galaxy, {ds:.2f}\" from the star projected to {yr:.2f}")
        check(near(dg, want_g, 0.002) and near(ds, want_s, 0.01), f"{e} fit offsets {want_g}\" (galaxy) / {want_s}\" (star projected to the epoch; fits not proper-motion corrected)")

    print("\n10. Plot block of the entry: series labels, order, counts and points (MJD, bilinear value, rms)")
    pts = {"VLASS 3 GHz": [[V[k]["mjd"], V[k]["bilinear"], V[k]["rms"]] for k in ("E1", "E2", "E3", "E4")]}
    groups = {"RACS 1367.5 MHz (mid, mid2)": ("77861", "554320"), "RACS-high 1655.5 MHz": ("353974",),
              "RACS 887.5 MHz (low1, low2)": ("19549", "425347"), "ASKAP 943.5 MHz (RACS-low3, EMU)": ("264934", "489156"),
              "ASKAP FLASH 855.5 MHz": ("579066",)}
    PL = dict(P, **L)
    for lab, cubes in groups.items():
        pts[lab] = [[PL[c]["mjd"], PL[c]["bilinear"], PL[c]["rms"]] for c in cubes]
    check(os.path.exists(ENTRY), "entry file found for the plot check")
    entry = open(ENTRY, encoding="utf-8").read() if os.path.exists(ENTRY) else ""
    parsed, cur, inside = [], None, False
    for line in entry.splitlines():
        t = line.strip()
        if t == "series:":
            inside = True
            continue
        if inside and line and not line.startswith(" "):
            break
        if inside and t.startswith("- label:"):
            cur = [t.split(":", 1)[1].strip().strip('"'), []]
            parsed.append(cur)
        elif inside and cur is not None and t.startswith("- ["):
            cur[1].append(t[2:])
    want = [[lab, [f"[{p[0]:.3f}, {p[1]:.3f}, {p[2]:.3f}]" for p in pl]] for lab, pl in pts.items()]
    for lab, pl in want:
        for s in pl:
            print(f"       {lab:28s} {s}")
    check([w[0] for w in parsed] == [w[0] for w in want], "plot series labels and order match")
    check([len(w[1]) for w in parsed] == [len(w[1]) for w in want], "plot point counts per series match (4, 2, 1, 2, 2, 1)")
    check(parsed == want, "every plotted point matches, in order, within its series")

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
