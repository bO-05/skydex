#!/usr/bin/env python3
"""Recount the ecliptic headline from the attached ledger.

Full re-derivation from the public bucket uses extract.py / detect.py /
group_classify.py in this folder (range-read L4 columns, program 1083).
This script verifies every headline count from ledger_103.csv:
103 rows, class counts, audit grades, headline 6
(6 pixel-localised catalogue-unknown EB-like dips only), and
52 disclosed-unclaimed unknown variable gate passers
(12 audit-credible A/B plus 40 others).
"""
import csv, collections, pathlib
p = pathlib.Path(__file__).with_name("ledger_103.csv")
rows = list(csv.DictReader(open(p)))
head = [r for r in rows if r["headline_6"] == "yes"]
disclosed = [r for r in rows if r["disclosed_unclaimed"] == "yes"]
print("ledger rows", len(rows))
print("classes", dict(sorted(collections.Counter(r["class"] for r in rows).items())))
print("audit grades", dict(sorted(collections.Counter(r["audit_grade"] for r in rows).items())))
print("headline", len(head), dict(sorted(collections.Counter(r["class"] for r in head).items())))
print("disclosed_unclaimed", len(disclosed),
      dict(sorted(collections.Counter(r["audit_grade"] for r in disclosed).items())))
print("headline centroid_shift_pix max",
      max(float(r["centroid_shift_pix"]) for r in head))
assert len(rows) == 103 and len(head) == 6
assert all(r["class"] == "EB-like" and r["known"] == "False"
           and r["extended_flag"] == "non-extended"
           and r["pixel_confirmed"] == "yes" for r in head)
assert len(disclosed) == 52
assert all(r["class"] == "variable-candidate" and r["known"] == "False"
           for r in disclosed)
assert collections.Counter(r["audit_grade"] for r in disclosed) == {
    "A": 5, "B": 7, "C": 18, "D-suspect": 22}
print("OK: headline recounts to 6; 52 disclosed unclaimed")
