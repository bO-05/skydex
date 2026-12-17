---
parent: decam-archive-tnos-mpc-2026-11-15
id: nsc-decam-catalogue-precovery
title: "PBFE14, PBFE33, PBFE34, PBFE49, PBFP15: 32 more DECam nights from source catalogues"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-16
summary: "Catalogue-level precovery of PBFE14, PBFE33, PBFE34, PBFE49, PBFP15 in DECam (W84) source catalogues: 32 new nights. Each night was kept only if a joint refit with all published rows stayed at the published rms. The new rows are attached as ADES PSV."
reproduce:
  files:
    - path: findings/followups/decam-archive-tnos-mpc-2026-11-15/code/nsc-decam-catalogue-precovery/PBFE14_precovery.psv
      label: "PBFE14: 15 catalogue detections on 8 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/decam-archive-tnos-mpc-2026-11-15/code/nsc-decam-catalogue-precovery/PBFE33_precovery.psv
      label: "PBFE33: 12 catalogue detections on 6 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/decam-archive-tnos-mpc-2026-11-15/code/nsc-decam-catalogue-precovery/PBFE34_precovery.psv
      label: "PBFE34: 10 catalogue detections on 5 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/decam-archive-tnos-mpc-2026-11-15/code/nsc-decam-catalogue-precovery/PBFE49_precovery.psv
      label: "PBFE49: 8 catalogue detections on 5 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/decam-archive-tnos-mpc-2026-11-15/code/nsc-decam-catalogue-precovery/PBFP15_precovery.psv
      label: "PBFP15: 12 catalogue detections on 8 new nights (ADES PSV; obsTime = exposure start)"
  data_inputs: "NOIRLab Source Catalog DR2 and my own source catalogues of public DECam images (NOIRLab Astro Data Archive); Find_Orb (DE440) and OrbitSift"
evidence:
  - label: "PBFE14"
    value: "8 new W84 nights; arc 2013-03-11 to 2022-08-12 (was 2014-04-30 to 2019-08-20); joint fit a = 45.94 au, e = 0.034, i = 4.81°, q = 44.39 au, H = 6.2; Find_Orb 24/24 rows, rms 0.11″"
  - label: "PBFE33"
    value: "6 new W84 nights; arc 2013-04-01 to 2025-05-20 (was 2013-04-01 to 2019-02-28); joint fit a = 42.45 au, e = 0.067, i = 25.67°, q = 39.62 au, H = 6.8; Find_Orb 31/31 rows, rms 0.08″"
  - label: "PBFE34"
    value: "5 new W84 nights; arc 2013-04-03 to 2025-05-20 (was 2013-04-03 to 2018-02-09); joint fit a = 150.14 au, e = 0.788, i = 13.06°, q = 31.89 au, H = 7.9; Find_Orb 20/20 rows, rms 0.12″"
  - label: "PBFE49"
    value: "5 new W84 nights; arc 2014-08-03 to 2025-01-01 (was 2014-08-03 to 2018-09-17); joint fit a = 51.05 au, e = 0.239, i = 7.71°, q = 38.86 au, H = 5.8; Find_Orb 23/23 rows, rms 0.06″"
  - label: "PBFP15"
    value: "8 new W84 nights; arc 2013-04-16 to 2023-06-15 (was 2013-04-16 to 2019-02-27); joint fit a = 53.31 au, e = 0.262, i = 7.27°, q = 39.33 au, H = 7.2; Find_Orb 31/31 rows, rms 0.07″"
---

## Method

I propagated 600 orbit samples from the published rows over 2012-2026. I then searched DECam detections that are not matched to a stationary source: NSC DR2, plus my own catalogues of public DECam images.
I kept a night only if adding it to the published rows gave a refit rms no worse than max(0.25″, 1.5 × the published rms), with every new row under 0.6″.
I ran the same search on the sample cloud shifted by +180″ in declination as a chance-alignment control. It accepted 0 nights for every object here; across all 68 objects searched it accepted 2 nights, against 392 nights on the real tracks.

## Results

- **PBFE14.** 8 new nights (W84): 2013-03-11, 2014-05-05, 2020-02-12, 2021-03-27, 2021-05-29, 2021-06-09, 2022-05-10, 2022-08-12. Arc 2013-03-11 to 2022-08-12 (was 2014-04-30 to 2019-08-20). Joint fit of the published rows with the new ones: a = 45.94 au, e = 0.034, i = 4.81°, q = 44.39 au, H = 6.2; Find_Orb 24/24 rows, rms 0.11″. Chance-alignment control: 0 nights. Known-object check: 33 objects screened, 33 joint fits run, 0 failed, 0 matches.
- **PBFE33.** 6 new nights (W84): 2015-04-18, 2021-05-01, 2023-06-15, 2024-03-31, 2024-04-03, 2025-05-20. Arc 2013-04-01 to 2025-05-20 (was 2013-04-01 to 2019-02-28). Joint fit of the published rows with the new ones: a = 42.45 au, e = 0.067, i = 25.67°, q = 39.62 au, H = 6.8; Find_Orb 31/31 rows, rms 0.08″. Chance-alignment control: 0 nights. Known-object check: 31 objects screened, 31 joint fits run, 0 failed, 0 matches.
- **PBFE34.** 5 new nights (W84): 2021-03-17, 2023-04-14, 2023-06-15, 2024-01-11, 2025-05-20. Arc 2013-04-03 to 2025-05-20 (was 2013-04-03 to 2018-02-09). Joint fit of the published rows with the new ones: a = 150.14 au, e = 0.788, i = 13.06°, q = 31.89 au, H = 7.9; Find_Orb 20/20 rows, rms 0.12″. Chance-alignment control: 0 nights. Known-object check: 30 objects screened, 30 joint fits run, 0 failed, 0 matches.
- **PBFE49.** 5 new nights (W84): 2014-08-03, 2021-08-17, 2021-08-28, 2024-01-01, 2025-01-01. Arc 2014-08-03 to 2025-01-01 (was 2014-08-03 to 2018-09-17). Joint fit of the published rows with the new ones: a = 51.05 au, e = 0.239, i = 7.71°, q = 38.86 au, H = 5.8; Find_Orb 23/23 rows, rms 0.06″. Chance-alignment control: 0 nights. Known-object check: 30 objects screened, 30 joint fits run, 0 failed, 0 matches.
- **PBFP15.** 8 new nights (W84): 2013-04-19, 2014-04-23, 2014-04-24, 2014-04-25, 2015-04-25, 2021-05-02, 2023-04-20, 2023-06-15. Arc 2013-04-16 to 2023-06-15 (was 2013-04-16 to 2019-02-27). Joint fit of the published rows with the new ones: a = 53.31 au, e = 0.262, i = 7.27°, q = 39.33 au, H = 7.2; Find_Orb 31/31 rows, rms 0.07″. Chance-alignment control: 0 nights. Known-object check: 33 objects screened, 33 joint fits run, 0 failed, 0 matches.

## Caveats

- These are catalogue detections only. I have not inspected the pixels or made a track-stack, and most nights are single detections. Please treat them as candidates for the discoverer to confirm.
- The rows are in the attached PSV files; obsTime is the exposure start as given in the catalogues. Nothing here has been sent to the Minor Planet Center. The discovery and the published rows remain the original author's.
