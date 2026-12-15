#!/usr/bin/env python3
"""Recount SB1 batch-21 funnel from attached ledger_3000.csv."""
import csv, collections, os, sys
EXPECTED_ROWS=3000
EXPECTED_HEADLINE=21
EXPECTED={'null':1837,'SAP_only_FLAG':449,'known_EB_recovery':333,'C_weak':171,'FLAG':88,'no_LC':54,'C_spot_suspect':32,'headline_PASS':21,'known_EB_gaia':13,'FLAG_prior_zenodo':1,'headline_PASS_pending_novelty':1}
here=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(here,'ledger_3000.csv'))))
head=list(csv.DictReader(open(os.path.join(here,'headline21.csv'))))
assert len(rows)==EXPECTED_ROWS, len(rows)
assert len({r['tic'] for r in rows})==EXPECTED_ROWS
assert [int(r['rank']) for r in rows]==list(range(601,3601))
counts=dict(collections.Counter(r['disposition'] for r in rows))
assert counts==EXPECTED, counts
assert len(head)==EXPECTED_HEADLINE
assert {r['tic'] for r in head}=={r['tic'] for r in rows if r['disposition']=='headline_PASS'}
assert all(r['psf_verdict']=='PASS' and r['grade']=='S' for r in head)
print(f"rows={len(rows)} headline={len(head)} funnel={counts}")
print("OK")
