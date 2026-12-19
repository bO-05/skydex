#!/usr/bin/env python3
"""Recount SB1 batch-121 funnel from attached ledgers (ranks 601-20400)."""
import csv, collections, os
EXPECTED_ROWS=19800
EXPECTED_HEADLINE=121
EXPECTED={'null': 11792, 'headline_PASS': 121, 'SAP_only_FLAG': 3965, 'known_EB_gaia': 13, 'C_weak': 760, 'FLAG': 725, 'known_EB_recovery': 1904, 'no_LC': 334, 'C_spot_suspect': 146, 'FLAG_prior_zenodo': 39, 'headline_PASS_pending_novelty': 1}
here=os.path.dirname(os.path.abspath(__file__))
rows=[]
for name in ('ledger_3000.csv', 'ledger_3601_6600.csv', 'ledger_6601_7200.csv', 'ledger_7201_8400.csv', 'ledger_8401_11400.csv', 'ledger_11401_14400.csv', 'ledger_14401_17400.csv', 'ledger_17401_20400.csv'):
    rows+=list(csv.DictReader(open(os.path.join(here,name))))
head=list(csv.DictReader(open(os.path.join(here,'headline121.csv'))))
rows.sort(key=lambda r:int(r['rank']))
assert len(rows)==EXPECTED_ROWS, len(rows)
assert len({r['tic'] for r in rows})==EXPECTED_ROWS
assert [int(r['rank']) for r in rows]==list(range(601,20401))
counts=dict(collections.Counter(r['disposition'] for r in rows))
assert counts==EXPECTED, counts
assert len(head)==EXPECTED_HEADLINE
assert {r['tic'] for r in head}=={r['tic'] for r in rows if r['disposition']=='headline_PASS'}
assert all(r['psf_verdict']=='PASS' and r['grade']=='S' for r in head)
print(f"rows={len(rows)} headline={len(head)} funnel={counts}")
print("OK")
