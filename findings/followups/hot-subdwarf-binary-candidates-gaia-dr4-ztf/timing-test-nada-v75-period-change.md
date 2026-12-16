---
parent: hot-subdwarf-binary-candidates-gaia-dr4-ztf
id: timing-test-nada-v75-period-change
title: 'Timing test of 322 systems: the HW Vir-type binary NADA-V75 shows a 5-minute eclipse-timing arch'
kind: follow-up
author: '@joce, with Claude (Anthropic)'
date: '2026-12-15'
summary: 'A frozen period-change test on 322 systems with Gaia and ZTF data flags 4. TESS, not used in the test, confirms one: NADA-V75, with timing curvature -0.64 ± 0.10 min/yr² in TESS alone.'
reproduce:
  command: python3 findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/timing-test-nada-v75-period-change/e04_models.py etv/results/timing etv/results/oc_models.csv -
  files:
  - {path: findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/timing-test-nada-v75-period-change/timing_results_322_systems.csv, label: Period-change test for every analysed system}
  - {path: findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/timing-test-nada-v75-period-change/per_survey_curvature_4_detections.csv, label: Curvature fitted to each survey alone for the four flagged systems}
  - {path: findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/timing-test-nada-v75-period-change/nada_v75_timing_epochs.csv, label: 'NADA-V75 timing epochs (Gaia, ZTF, TESS)'}
  - {path: findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/timing-test-nada-v75-period-change/PREREGISTRATION_ETV.md, label: Frozen rules}
  - {path: findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/timing-test-nada-v75-period-change/e03_timing.py, label: Per-epoch template timing}
  - {path: findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/timing-test-nada-v75-period-change/e04_models.py, label: Detection rule and shuffle test}
  data_inputs: Gaia DR4 EPOCH_PHOTOMETRY; ZTF light curves (SNAD); TESS full-frame cutouts (MAST TESScut).
plot:
  mode: timeseries
  x_label: Year
  y_label: NADA-V75 timing residual, O-C (minutes)
  y_ref: 0
  series:
  - label: Gaia DR4 G (own mean removed)
    color: '#1d4ed8'
    style: points
    points:
    - [2015.558, -12.51, 0.84]
    - [2017.062, -5.29, 0.95]
    - [2018.022, 0.23, 3.05]
    - [2019.376, 4.17, 0.42]
  - label: ZTF g (own mean removed)
    color: '#15803d'
    style: points
    points:
    - [2018.562, -2.8, 3.47]
    - [2019.605, 1.54, 3.16]
    - [2020.597, 1.84, 3.05]
    - [2021.541, -0.6, 2.11]
    - [2022.582, 1.76, 4.11]
    - [2023.597, 0.56, 4.74]
    - [2024.604, -1.23, 4.42]
    - [2025.536, -1.57, 5.58]
  - label: ZTF r (own mean removed)
    color: '#b45309'
    style: points
    points:
    - [2018.711, -1.8, 2.11]
    - [2020.039, 0.66, 1.58]
    - [2021.546, 2.69, 3.58]
    - [2022.567, 1.73, 4.0]
    - [2023.596, -0.39, 3.26]
    - [2024.596, -0.54, 3.58]
    - [2025.526, -1.88, 4.32]
  - label: TESS (own mean removed)
    color: '#b91c1c'
    style: points
    points:
    - [2019.576, -1.75, 1.37]
    - [2019.653, -0.92, 0.74]
    - [2021.598, 2.36, 0.42]
    - [2022.632, 1.29, 0.42]
    - [2022.71, 1.64, 0.32]
    - [2024.118, -1.64, 0.42]
    - [2024.194, -0.65, 0.32]
    - [2024.646, -3.32, 0.42]
coords: {ra_deg: 306.286957, dec_deg: 42.790751}
evidence:
- {label: Systems, value: 379 two-survey matches timed; 322 have 6 or more epochs over 5 years}
- {label: Frozen rule (Gaia + ZTF), value: 4 detections; about 0.3 expected by chance at p < 1e-3}
- {label: 'NADA-V75, Gaia + ZTF', value: 'curvature -0.475 ± 0.050 min/yr² (9.5 sigma), 19 epochs'}
- {label: 'NADA-V75, TESS alone', value: 'curvature -0.641 ± 0.096 min/yr² from 8 sectors, 2019.6 to 2024.6'}
- {label: Other three flagged, value: 'Gaia DR3 2003045070375592576 (7.5 sigma); Gaia DR4 4220019365072083072 (4.2 sigma); ASASSN-V J193243.67+050755.2 (6.3 sigma): not confirmed by any single survey; not claimed'}
---

## Findings

I ran the frozen timing test of [pm-1-23-orbital-period-decrease](https://skydex.org/pm-1-23-orbital-period-decrease) on the 379 hot subdwarf candidates with a two-survey period (catalogued or not), using Gaia DR4 and ZTF only. The rules were fixed before any timing was measured (`PREREGISTRATION_ETV.md`). 322 systems have enough epochs; the median timing error is 2.9 minutes per epoch.

**4 systems pass** the four conditions (F-test p < 1e-3, 4 sigma, shuffle test, same sign in the longest survey). About 0.3 are expected by chance.

**TESS as an independent check.** I then made per-sector TESS timings for the four. Only NADA-V75 has enough sectors to test alone, and it confirms the signal:

- NADA-V75 (Gaia DR4 2068952271239193344, P = 0.292507 d, an HW Vir-type eclipsing hot subdwarf with a red-dwarf companion per VSX). TESS residuals by sector, in minutes: 2019.6: -1.4, 2019.7: -0.6, 2021.6: +2.7, 2022.6: +1.7, 2022.7: +2.0, 2024.1: -1.3, 2024.2: -0.3, 2024.6: -2.9 (errors 0.3 to 1.4). They rise and fall by about 5 minutes: curvature -0.641 ± 0.096 min/yr² in TESS alone, against -0.475 ± 0.050 from Gaia and ZTF.
- Read as a steady period change this is dP/dt = -2.0e-09 ± 2.9e-10 days per day. For HW Vir-type binaries such arches are usually part of a cycle: either an unseen third body moving the pair by a few light-minutes over a decade or more (a brown dwarf would do), or magnetic activity of the red dwarf. Five to ten years of data cannot tell these apart. I found no published timing study of this star.
- The other three (Gaia DR3 2003045070375592576 (7.5 sigma); Gaia DR4 4220019365072083072 (4.2 sigma); ASASSN-V J193243.67+050755.2 (6.3 sigma)) are not confirmed: no single survey shows the curvature on its own, and one has surveys that disagree in sign. They are in the tables and are not claimed.

**The rest.** No period change in the other 318 systems; the median 1-sigma limit is 2.4e-10 days per day.
