---
parent: gaia-dr4-ztf-pn-binary-central-stars
id: decam-check-of-southern-gaia-only-periods
title: 'DECam check of the Gaia-only periods: three known binaries recovered, no new star passes'
kind: follow-up
author: '@joce, with Claude (Anthropic)'
date: '2026-12-16'
summary: 'The frozen second-survey test (Amendment 2) run on NOIRLab DECam single-epoch data: 55 of 145 Gaia-only stars had enough points; 3 pass, all known binaries; none of 40 unlisted stars passes.'
reproduce:
  command: python3 findings/followups/gaia-dr4-ztf-pn-binary-central-stars/code/decam-check-of-southern-gaia-only-periods/28_tierA2_nsc.py results/targets_tierB_annot.csv data/gaia_epoch data/nsc_tierB results/tierA2_nsc.csv
  files:
  - {path: findings/followups/gaia-dr4-ztf-pn-binary-central-stars/code/decam-check-of-southern-gaia-only-periods/decam_test.csv, label: 'Every Gaia-only star: DECam points, chi-square, control median, p-value'}
  - {path: findings/followups/gaia-dr4-ztf-pn-binary-central-stars/code/decam-check-of-southern-gaia-only-periods/28_tierA2_nsc.py, label: DECam download and the frozen test}
  data_inputs: NOIRLab Source Catalog DR2 (nsc_dr2.object, nsc_dr2.meas) via the Data Lab TAP service; Gaia DR4 EPOCH_PHOTOMETRY.
coords: {ra_deg: 275.224316, dec_deg: -20.803432}
evidence:
- {label: Stars, value: '145 with a strong Gaia-only period; 55 tested, 63 with too few DECam points, 27 with no DECam source'}
- {label: Passes (p <= 0.002), value: '3: Hf 2-2, Lo 16, Sab 41 (all known binaries at the right period)'}
- {label: Benchmark, value: 3 of 10 known binaries with the right Gaia period pass}
- {label: Unlisted stars, value: 0 of 40 pass; best is K 1-4 at p = 0.013}
- {label: PTB 19, value: the Pan-STARRS1 near miss has only 4 DECam detections and could not be tested}
---

## Findings

The parent entry said the planned DECam check "could not be run" because NOIRLab's archive was down. It is back, so I ran it, with the rule frozen in Amendment 2 before any second-survey data were pulled: per-filter means plus one sinusoid at the Gaia frequency, compared with 2,000 control frequencies; pass at p ≤ 0.002.

- 145 central stars have a strong Gaia-only period. 55 have 20 or more usable DECam measurements (2-arcsec aperture, in filters with 5 or more points).
- 3 pass: Hf 2-2, Lo 16, Sab 41. All are known binaries, recovered at their published periods.
- Benchmark: 3 of 10 known binaries pass. DECam visits are few and clustered, so the test is weak for low amplitudes.
- **None of the 40 unlisted stars passes.** The closest is K 1-4 (p = 0.013). Nothing new is claimed.

Together with the Pan-STARRS1 and TESS tests, every Gaia-only period in the parent search has now faced a second survey where one exists. The seven candidates of the parent entry stand unchanged.
