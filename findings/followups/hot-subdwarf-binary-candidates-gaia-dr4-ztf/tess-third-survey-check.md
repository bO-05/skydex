---
parent: hot-subdwarf-binary-candidates-gaia-dr4-ztf
id: tess-third-survey-check
title: 'TESS as a third survey: 44 of 66 testable candidates confirmed in period and phase'
kind: follow-up
author: '@joce, with Claude (Anthropic)'
date: '2026-12-15'
summary: The frozen TESS test (Gaia frequency significant in two or more sectors, flux maximum where the Gaia ephemeris predicts) confirms 44 of the 66 claimed stars with periods under 4 d and TESS data.
reproduce:
  command: python3 findings/code/gaia-dr4-ztf-pn-binary-central-stars/scripts/25_tierA3_tess.py results/claimed_for_tess.csv data/gaia_epoch data/tess_claimed results/claimed_tess.csv 4 adaptive
  files:
  - {path: findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/tess-third-survey-check/claimed_70_tess_test.csv, label: 'Per-star, per-sector TESS p-values, amplitudes and phase offsets'}
  data_inputs: TESS full-frame cutouts (MAST TESScut); Gaia DR4 EPOCH_PHOTOMETRY.
coords: {ra_deg: 344.334167, dec_deg: 49.659261}
evidence:
- {label: Tested, value: 66 of the 70 claimed stars (3 have periods of 4 d or more; 1 have no usable TESS data)}
- {label: Confirmed, value: '44 stars: three independent surveys now agree on period and phase'}
- {label: By brightness, value: 'G < 16: 27 of 33; G >= 16: 17 of 33'}
- {label: Not confirmed, value: '22 stars; TESS is shallow and its pixels are 21 arcsec wide, so a miss is not a refutation'}
---

## Findings

The parent entry rests on two surveys, Gaia DR4 and ZTF. TESS was not used there. I applied the frozen TESS test of the planetary-nebula search (Amendments 3 and 4, unchanged) to the claimed stars: the Gaia frequency must stand out against 1,000 nearby control frequencies (p ≤ 0.005) in at least two TESS sectors, and the TESS flux maximum must fall where the Gaia ephemeris predicts.

- 66 of the 70 stars could be tested; **44 pass**. For those, three independent surveys agree on period and phase.
- Brighter stars do better, as expected for TESS: 27 of 33 with G < 16 pass, against 17 of 33 fainter ones.
- The 22 that fail are not refuted: most are faint, low-amplitude or in crowded TESS pixels. The table gives the per-sector numbers for every star.
