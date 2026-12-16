"""NEOWISE-R field-source control for VLASS J140953+2932, rebuilt with exact AllWISE source IDs (standard library only).

Corrects the first 2026-12-15 control, which grouped exposures by allwise_cntr after it
had been read as a 64-bit float. 19-digit IDs then collide, so the 149 distinct field sources that pass the cuts (154 in the
table) were merged into 19 "stars".

Usage (supply the unbundled IRSA field table and optionally the target path):
    python3 -I -B neowise_field_control_v2.py neowise_field_exposures.csv [neowise_target_exposures.csv] [--float-ids] [--keep-censored] [--csv=out.csv]
--float-ids      reproduces the original (buggy) grouping, as a check that the method is otherwise the same.
--keep-censored  keeps magnitudes that have no error (the first rebuild did this for both samples); by default a
                 magnitude without an error is dropped in that band, for the field sources and the target alike.

Input: the field table is one IRSA query of neowiser_p1bs_psd in a nominal 3' cone around the AllWISE blend J140953.78+293235.1
(212.4741, +29.5431) with W1 13-16.5 per exposure; it includes the target's own exposures, and the > 10" exclusion of the
target is applied here. The target table is the 5" cone of the same blend (all rows).
Field SHA-256: 0de0522a9bb98f15e4834f3d5f3dfcddd375d7f28497cb13b2d96cb99de31651
Eight rows lie beyond 180 arcsec from this rounded centre (maximum 180.078 arcsec).
None contributes to the 33 controls. Use the archived rows without another outer cut.
Cuts: qual_frame > 0, qi_fact >= 0.9, saa_sep > 5, moon_masked == '00', cc_flags == '0000',
nb == 1, na == 0, w1mpro present. Field sources: non-blank allwise_cntr, exposures > 10" from the target, >= 80 good
exposures per source. Windows (MJD, half-open): pre [0, 58027) (before VLASS1.1); bright [58285, 59400) (2018-06-16 up to
2021-07-05 UTC); late [59549, inf). The June 2018 visit spans MJD 58284-58291, so the bright window also is run from 58284,
and from 58100 (adds the January 2018 visit). Offsets are -2.5 log10(mean flux in window / mean flux pre); errors from the
standard errors of the window means (visits are correlated, so these are nominal). Ranks are descriptive."""
import csv, math, sys, statistics as st
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
FIELD = args[0] if len(args) > 0 else "neowise_field_exposures.csv"
TARGET = args[1] if len(args) > 1 else Path(__file__).with_name("neowise_target_exposures.csv")
if not args and not Path(FIELD).exists():
    print("SKIP: neowise_field_exposures.csv is not bundled. See Reproduce for the IRSA query or use verify.py for the field summary.")
    sys.exit(0)
FLOAT_IDS = "--float-ids" in sys.argv
KEEP_CENS = "--keep-censored" in sys.argv
TRA, TDEC = 212.4741, 29.5431          # AllWISE blend J140953.78+293235.1 (the target cone centre)
PRE, LATE = (0, 58027), (59549, 1e9)
BRIGHT = {"bright [58285,59400)": (58285, 59400), "variant [58284,59400)": (58284, 59400), "variant [58100,59400) incl. Jan 2018": (58100, 59400)}
MAIN = "bright [58285,59400)"

def good(r):
    try:
        return (int(r["qual_frame"]) > 0 and float(r["qi_fact"]) >= 0.9 and float(r["saa_sep"]) > 5
                and r["moon_masked"].strip() == "00" and r["cc_flags"].strip() == "0000"
                and int(r["nb"]) == 1 and int(r["na"]) == 0 and r["w1mpro"].strip() != "")
    except ValueError:
        return False

def usable(r, band):
    return r[band + "mpro"].strip() != "" and (KEEP_CENS or r[band + "sigmpro"].strip() != "")

def win_mean(rows, band, w):
    f = [10 ** (-0.4 * float(r[band + "mpro"])) for r in rows if w[0] <= float(r["mjd"]) < w[1] and usable(r, band)]
    if len(f) < 2:
        return None, None, len(f)
    return st.mean(f), st.stdev(f) / math.sqrt(len(f)), len(f)

def offset(rows, band, w):
    m0, e0, n0 = win_mean(rows, band, PRE); m1, e1, n1 = win_mean(rows, band, w)
    if m0 is None or m1 is None:
        return None, None
    return -2.5 * math.log10(m1 / m0), 1.0857 * math.hypot(e1 / m1, e0 / m0)

def sep(ra, de):
    return math.hypot((ra - TRA) * math.cos(math.radians(TDEC)), de - TDEC) * 3600

field = [r for r in csv.DictReader(open(FIELD)) if r["allwise_cntr"].strip() and good(r) and sep(float(r["ra"]), float(r["dec"])) > 10]
groups = {}
for r in field:
    k = float(r["allwise_cntr"]) if FLOAT_IDS else r["allwise_cntr"].strip()
    groups.setdefault(k, []).append(r)
stars = []
for k, g in groups.items():
    if len(g) < 80:
        continue
    ra = st.mean(float(r["ra"]) for r in g); de = st.mean(float(r["dec"]) for r in g)
    s = {"id": k, "n": len(g), "sep": sep(ra, de), "rows": g,
         "w1": -2.5 * math.log10(st.mean(10 ** (-0.4 * float(r["w1mpro"])) for r in g if usable(r, "w1")))}
    for b in ("w1", "w2"):
        s["d_" + b], s["e_" + b] = offset(g, b, BRIGHT[MAIN])
        s["dl_" + b], _ = offset(g, b, LATE)
    stars.append(s)
stars.sort(key=lambda s: s["w1"])
tg = [r for r in csv.DictReader(open(TARGET)) if good(r)]

print(f"grouping: {'64-bit float IDs (original, buggy)' if FLOAT_IDS else 'exact string IDs'}; "
      f"magnitudes without an error: {'kept (as in the first rebuild)' if KEEP_CENS else 'dropped in that band, field and target alike'}")
print(f"field exposures after cuts with an AllWISE id, > 10\" from the target: {len(field)}; distinct groups: {len(groups)}; groups with >= 80 good exposures: {len(stars)}")
print(f"target exposures after cuts: {len(tg)}; {sum(1 for s in stars if s['w1'] > 14.831)} of {len(stars)} field sources are fainter in W1 than the blend's pre-2017-10 baseline (14.831)")
for b in ("w1", "w2"):
    allw = [r for s in stars for r in s["rows"] if (PRE[0] <= float(r["mjd"]) < PRE[1] or BRIGHT[MAIN][0] <= float(r["mjd"]) < BRIGHT[MAIN][1]) and r[b + "mpro"].strip()]
    nc = sum(1 for r in allw if not r[b + "sigmpro"].strip())
    tc = [f"{float(r['mjd']):.2f}" for r in tg if r[b + "mpro"].strip() and not r[b + "sigmpro"].strip()]
    print(f"{b.upper()}: field magnitudes in the pre+bright windows without an error: {nc} of {len(allw)} "
          f"(sources affected: {sum(1 for s in stars if any(not r[b + 'sigmpro'].strip() and r[b + 'mpro'].strip() for r in s['rows'] if float(r['mjd']) < PRE[1] or BRIGHT[MAIN][0] <= float(r['mjd']) < BRIGHT[MAIN][1]))}); "
          f"target rows without an error (all dates): {len(tc)} {tc}")
print("Target exposures used (pre, main, June variant, January variant) by band:")
for b in ("w1", "w2"):
    print(b.upper(), [win_mean(tg, b, w)[2] for w in (PRE, *BRIGHT.values())])
for name, w in BRIGHT.items():
    for b in ("w1", "w2"):
        ds = [d for d in (offset(s["rows"], b, w)[0] for s in stars) if d is not None]
        td, te = offset(tg, b, w)
        med = st.median(ds); nb = sum(1 for d in ds if d <= td)
        line = (f"{name} {b.upper()}: field n={len(ds)} median {med:+.4f}, stdev {st.stdev(ds):.3f}; TARGET {td:+.4f} +- {te:.4f} "
                f"({abs(td) / te:.2f} sigma, nominal); target minus field median {td - med:+.4f}; field sources with offset <= target: {nb} of {len(ds)}")
        if name == MAIN:
            dls = [s["dl_" + b] for s in stars if s["dl_" + b] is not None]; tl, el = offset(tg, b, LATE)
            line += f"; late - pre: field median {st.median(dls):+.3f}, target {tl:+.3f} +- {el:.3f} mag"
        print(line)
print("   id                      n   sep\"    W1     d_w1   e_w1   dl_w1   d_w2   e_w2   dl_w2   (main bright window)")
fmt = lambda x: "   nan" if x is None else f"{x:+.3f}"
for s in stars:
    print(f"   {str(s['id']):22s} {s['n']:5d} {s['sep']:6.1f} {s['w1']:6.3f} {fmt(s['d_w1'])} {s['e_w1'] or float('nan'):.3f} {fmt(s['dl_w1'])} "
          f"{fmt(s['d_w2'])} {(s['e_w2'] or float('nan')):.3f} {fmt(s['dl_w2'])}")

CSV = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--csv=")]
if CSV:
    with open(CSV[0], "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["source", "n_good_exposures", "mean_sep_arcsec", "w1_mean_vega", "d_w1_bright_minus_pre", "e_d_w1", "d_w1_late_minus_pre",
                     "d_w2_bright_minus_pre", "e_d_w2", "d_w2_late_minus_pre"])
        r4 = lambda x: "" if x is None else f"{x:.4f}"
        td1, te1 = offset(tg, "w1", BRIGHT[MAIN]); tl1, _ = offset(tg, "w1", LATE)
        td2, te2 = offset(tg, "w2", BRIGHT[MAIN]); tl2, _ = offset(tg, "w2", LATE)
        wr.writerow(["TARGET_wise_blend", len(tg), "0.0", "", r4(td1), r4(te1), r4(tl1), r4(td2), r4(te2), r4(tl2)])
        for s_ in stars:
            wr.writerow([f"AllWISE_cntr_{s_['id']}", s_["n"], f"{s_['sep']:.1f}", f"{s_['w1']:.3f}", r4(s_["d_w1"]), r4(s_["e_w1"]), r4(s_["dl_w1"]),
                         r4(s_["d_w2"]), r4(s_["e_w2"]), r4(s_["dl_w2"])])
    print("wrote", Path(CSV[0]).name, "(main bright window; magnitudes without an error", "kept)" if KEEP_CENS else "dropped)")
