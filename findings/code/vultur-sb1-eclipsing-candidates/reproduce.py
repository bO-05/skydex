#!/usr/bin/env python3
"""Recount SB1 headline-12 (ranks 601-1800) from attached ledgers."""
import csv, collections, os
HERE=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(HERE,'ledger_1200.csv'))))
assert len(rows)==1200 and len({r['tic'] for r in rows})==1200
disp=collections.Counter(r['disposition'] for r in rows)
expected={'headline_PASS':12,'FLAG':32,'SAP_only_FLAG':161,'known_EB_recovery':128,'known_EB_gaia':13,'C_weak':65,'C_spot_suspect':16,'null':743,'no_LC':28,'FLAG_prior_zenodo':1,'headline_PASS_pending_novelty':1}
assert dict(disp)==expected,dict(disp)
head=sorted(int(r['tic']) for r in rows if r['disposition']=='headline_PASS')
assert head==[54228807,73094369,119170373,186398867,208591627,258878153,275612322,323571406,398464458,398980580,440606996,458982644],head
for r in rows:
 if r['disposition']=='headline_PASS':
  assert r['grade']=='S' and r['psf_verdict']=='PASS' and r['novelty_clean'] in ('True','true','1')
print('OK 1200 =',dict(sorted(disp.items()))); print('headline 12:',head)
