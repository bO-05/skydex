#!/usr/bin/env python3
"""Recount Kostov headline 4 + 7 disclosed from attached ledgers."""
import csv, os, sys
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "ledger_11.csv"))))
assert len(rows) == 11, len(rows)
head = [r for r in rows if r["disposition"] == "headline-4"]
open_ = [r for r in rows if r["disposition"] == "disclosed-alias-open"]
assert len(head) == 4 and len(open_) == 7, (len(head), len(open_))
for r in head:
    assert r["psf_verdict"] == "PASS" and float(r["psf_vs_target_px"]) < 0.5
    assert r["catalogue_verdict"] == "PASS-clean"
    assert r["alias_verdict"] == "RULED OUT"
    assert float(r["sec_prim_ratio"]) > 0.1 and float(r["sec_prim_sigma"]) >= 5
for r in rows:
    assert r["psf_verdict"] == "PASS" and r["catalogue_verdict"] == "PASS-clean"
print("headline-4:", ",".join(r["tic"] for r in head))
print("disclosed-alias-open:", ",".join(r["tic"] for r in open_))
print("OK 4 + 7 = 11")
