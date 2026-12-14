#!/usr/bin/env python3
"""Recount SB1 headline-6 dispositions from attached ledgers. Exit 0 iff
600-row ledger recounts to the published funnel and headline is the 6 TICs."""
import csv, collections, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'ledger_600.csv'))))
assert len(rows) == 600, len(rows)
assert len({r['tic'] for r in rows}) == 600
disp = collections.Counter(r['disposition'] for r in rows)
expected = {'headline_PASS': 6, 'FLAG': 11, 'SAP_only_FLAG': 72,
            'known_EB_recovery': 63, 'known_EB_gaia': 6, 'C_weak': 31,
            'C_spot_suspect': 10, 'null': 388, 'no_LC': 13}
assert dict(disp) == expected, dict(disp)
head = sorted(int(r['tic']) for r in rows if r['disposition'] == 'headline_PASS')
assert head == [73094369, 208591627, 275612322, 398464458, 398980580, 440606996], head
for r in rows:
    if r['disposition'] == 'headline_PASS':
        assert r['grade'] == 'S' and r['psf_verdict'] == 'PASS'
        assert r['novelty_clean'] in ('True', 'true', '1')
print('OK 600 =', dict(sorted(disp.items())))
print('headline 6:', head)
