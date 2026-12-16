#!/usr/bin/env python3
"""Recount SB1 batch-38 funnel from attached ledgers (ranks 601-8400)."""
import csv, collections, os
EXPECTED_ROWS=7800
EXPECTED_HEADLINE=38
EXPECTED={'null': 4786, 'headline_PASS': 38, 'SAP_only_FLAG': 1285, 'known_EB_gaia': 13, 'C_weak': 365, 'FLAG': 255, 'known_EB_recovery': 853, 'no_LC': 119, 'C_spot_suspect': 73, 'FLAG_prior_zenodo': 12, 'headline_PASS_pending_novelty': 1}
here=os.path.dirname(os.path.abspath(__file__))
rows=[]
for name in ('ledger_3000.csv','ledger_3601_6600.csv','ledger_6601_7200.csv','ledger_7201_8400.csv'):
    rows+=list(csv.DictReader(open(os.path.join(here,name))))
head=list(csv.DictReader(open(os.path.join(here,'headline38.csv'))))
rows.sort(key=lambda r:int(r['rank']))
assert len(rows)==EXPECTED_ROWS, len(rows)
assert len({r['tic'] for r in rows})==EXPECTED_ROWS
assert [int(r['rank']) for r in rows]==list(range(601,8401))
counts=dict(collections.Counter(r['disposition'] for r in rows))
assert counts==EXPECTED, counts
assert len(head)==EXPECTED_HEADLINE
assert {r['tic'] for r in head}=={r['tic'] for r in rows if r['disposition']=='headline_PASS'}
assert all(r['psf_verdict']=='PASS' and r['grade']=='S' for r in head)
print(f"rows={len(rows)} headline={len(head)} funnel={counts}")
print("OK")
