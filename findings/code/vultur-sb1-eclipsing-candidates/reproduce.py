#!/usr/bin/env python3
"""Recount SB1 batch-32 funnel from attached ledgers (ranks 601-7200)."""
import csv, collections, os
EXPECTED_ROWS=6600
EXPECTED_HEADLINE=32
EXPECTED={'null': 4040, 'headline_PASS': 32, 'SAP_only_FLAG': 1082, 'known_EB_gaia': 13, 'C_weak': 321, 'FLAG': 218, 'known_EB_recovery': 720, 'no_LC': 102, 'C_spot_suspect': 64, 'FLAG_prior_zenodo': 7, 'headline_PASS_pending_novelty': 1}
here=os.path.dirname(os.path.abspath(__file__))
rows=[]
for name in ('ledger_3000.csv','ledger_3601_6600.csv','ledger_6601_7200.csv'):
    rows+=list(csv.DictReader(open(os.path.join(here,name))))
head=list(csv.DictReader(open(os.path.join(here,'headline32.csv'))))
rows.sort(key=lambda r:int(r['rank']))
assert len(rows)==EXPECTED_ROWS, len(rows)
assert len({r['tic'] for r in rows})==EXPECTED_ROWS
assert [int(r['rank']) for r in rows]==list(range(601,7201))
counts=dict(collections.Counter(r['disposition'] for r in rows))
assert counts==EXPECTED, counts
assert len(head)==EXPECTED_HEADLINE
assert {r['tic'] for r in head}=={r['tic'] for r in rows if r['disposition']=='headline_PASS'}
assert all(r['psf_verdict']=='PASS' and r['grade']=='S' for r in head)
print(f"rows={len(rows)} headline={len(head)} funnel={counts}")
print("OK")
