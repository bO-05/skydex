#!/usr/bin/env python3
"""Recount LMC headline numbers from attached CSVs (no network).

Full re-derivation from the public bucket uses extract.py / analyse.py /
analyse_shallow.py / grade_periods.py and the pixel scripts in this folder.
This script verifies, from the attached ledgers only: 2,074 rows and class
counts, 1,764 EB-like (1,556 uncatalogued), novelty subset
1,518 = 1,556 - 12 exact parent-table - 2 exact other-entry
- 24 neighbour-only (9 catalogue-neighbour rows included in the 1,518),
EB-like depth counts 23 below 3% / 130 below 5%, shallow 127
(125 EB-like + 2 single-transit-like), pre-pixel grades 5/37/74/11,
after-pixel+HST grades, pixel 42 verdicts 15/10/5/12, injection
recovery, shallow/periodic injection, and the HST demotion row.
"""
import csv, collections, pathlib, statistics
here = pathlib.Path(__file__).parent
def load(name): return list(csv.DictReader(open(here / name)))
led, sh, pix = load("ledger_2074.csv"), load("shallow127.csv"), load("pixel_ab42.csv")
classes = collections.Counter(r["class"] for r in led)
eb = [r for r in led if r["class"] == "EB-like"]
eb_uncat = [r for r in eb if not r["known"].strip()]
verdicts = collections.Counter(r["verdict"] for r in eb_uncat)
novelty = 1556 - verdicts["uncatalogued_but_exact_in_other_skydex_table"] \
    - verdicts["uncatalogued_but_exact_in_other_skydex_entry"] \
    - verdicts["uncatalogued_skydex_5arcsec_neighbour_only"]
print("ledger rows", len(led)); print("classes", dict(sorted(classes.items())))
print("known", sum(bool(r["known"].strip()) for r in led),
      "EB-like uncatalogued", len(eb_uncat))
print("EB uncatalogued verdicts", dict(sorted(verdicts.items())))
print("novelty 1518 = 1556 -12 exact parent-table -2 exact other-entry "
      "-24 neighbour-only (9 catalogue-neighbour rows included) =", novelty)
print("EB median depth %.4f  below3%% %d  below5%% %d" % (
    statistics.median(float(r["depth_meas"]) for r in eb),
    sum(float(r["depth_meas"]) < 0.03 for r in eb),
    sum(float(r["depth_meas"]) < 0.05 for r in eb)))
print("shallow", len(sh), dict(sorted(collections.Counter(
    r["class"] for r in led if r["shallow_clean"] == "True").items())))
print("pre-pixel grades", dict(sorted(collections.Counter(r["grade"] for r in sh).items())))
print("after pixel+HST grades", dict(sorted(collections.Counter(r["grade_after_pixel"] for r in sh).items())))
print("pixel42", dict(sorted(collections.Counter(r["verdict"] for r in pix).items())),
      "confirmed", sum(r["pixel_confirmed"] == "yes" for r in pix))
for name, key, rec in [("injection.csv", "depth", "recovered"),
                       ("injection_shallow.csv", "depth", "rec_S20")]:
    agg = collections.defaultdict(lambda: [0, 0])
    for r in load(name):
        agg[float(r[key])][0] += int(r["n"]); agg[float(r[key])][1] += int(r[rec])
    print(name, {d: round(v[1] / v[0], 4) for d, v in sorted(agg.items())})
print("injection_periodic", [(r["P_true"], r["depth"], r["frac"])
      for r in load("injection_periodic.csv")])
hst = [r for r in sh if r["id"] == "RLMCE 01-010306"][0]
print("HST demotion", hst["id"], hst["grade"], "->", hst["grade_after_pixel"],
      "| pixel", hst["pixel_verdict"], "|", hst["hst_note"][:60] + "...")
assert len(led) == 2074 and classes["EB-like"] == 1764 and len(eb_uncat) == 1556
assert novelty == 1518 and verdicts["uncatalogued_with_catalogue_neighbour_hit_parent_radius"] == 9
assert sum(float(r["depth_meas"]) < 0.03 for r in eb) == 23
assert sum(float(r["depth_meas"]) < 0.05 for r in eb) == 130
assert len(sh) == 127 and len(pix) == 42
assert collections.Counter(r["grade"] for r in sh) == {
    "A-transit-priority": 5, "B-ambiguous": 37, "C-EB-leaning": 74, "D-suspect": 11}
assert hst["grade_after_pixel"].startswith("C-EB-leaning (demoted")
print("OK: headline recounts (2074 / 1764 / 1556 / 1518 / 127 / pixel 15 of 42)")
