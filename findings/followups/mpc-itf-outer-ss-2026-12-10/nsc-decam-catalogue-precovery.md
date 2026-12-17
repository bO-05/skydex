---
parent: mpc-itf-outer-ss-2026-12-10
id: nsc-decam-catalogue-precovery
title: "MCCEN01, MCCEN02: 23 more DECam nights from source catalogues"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-16
summary: "Catalogue-level precovery of MCCEN01, MCCEN02 in DECam (W84) source catalogues: 23 new nights. Each night was kept only if a joint refit with all published rows stayed at the published rms. The new rows are attached as ADES PSV."
reproduce:
  files:
    - path: findings/followups/mpc-itf-outer-ss-2026-12-10/code/nsc-decam-catalogue-precovery/MCCEN01_precovery.psv
      label: "MCCEN01: 16 catalogue detections on 10 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/mpc-itf-outer-ss-2026-12-10/code/nsc-decam-catalogue-precovery/MCCEN02_precovery.psv
      label: "MCCEN02: 21 catalogue detections on 13 new nights (ADES PSV; obsTime = exposure start)"
  data_inputs: "NOIRLab Source Catalog DR2 and my own source catalogues of public DECam images (NOIRLab Astro Data Archive); Find_Orb (DE440) and OrbitSift"
evidence:
  - label: "MCCEN01"
    value: "10 new W84 nights; arc 2016-01-11 to 2025-05-01 (was 2019-03-02 to 2025-05-01); joint fit a = 19.86 au, e = 0.222, i = 22.05°, q = 15.45 au, H = 10.1; Find_Orb 31/31 rows, rms 0.11″"
  - label: "MCCEN02"
    value: "13 new W84 nights; arc 2018-03-19 to 2025-05-20 (was 2020-02-27 to 2025-04-03); joint fit a = 23.89 au, e = 0.603, i = 13.79°, q = 9.49 au, H = 10.7; Find_Orb 31/31 rows, rms 0.13″"
---

## Method

I propagated 600 orbit samples from the published rows over 2012-2026. I then searched DECam detections that are not matched to a stationary source: NSC DR2, plus my own catalogues of public DECam images.
I kept a night only if adding it to the published rows gave a refit rms no worse than max(0.25″, 1.5 × the published rms), with every new row under 0.6″.
I ran the same search on the sample cloud shifted by +180″ in declination as a chance-alignment control. It accepted 0 nights for every object here; across all 68 objects searched it accepted 2 nights, against 392 nights on the real tracks.

## Results

- **MCCEN01.** 10 new nights (W84): 2016-01-11, 2016-03-02, 2017-03-06, 2017-03-31, 2018-05-13, 2018-05-14, 2018-05-18, 2020-03-01, 2021-03-05, 2025-02-03. Arc 2016-01-11 to 2025-05-01 (was 2019-03-02 to 2025-05-01). Joint fit of the published rows with the new ones: a = 19.86 au, e = 0.222, i = 22.05°, q = 15.45 au, H = 10.1; Find_Orb 31/31 rows, rms 0.11″. Chance-alignment control: 0 nights. Known-object check: 1 objects screened, 1 joint fits run, 0 failed, 0 matches.
- **MCCEN02.** 13 new nights (W84): 2018-03-19, 2020-02-20, 2020-02-22, 2020-02-24, 2020-03-04, 2020-03-08, 2021-03-18, 2021-04-22, 2023-04-14, 2024-01-14, 2024-01-15, 2024-04-28, 2025-05-20. Arc 2018-03-19 to 2025-05-20 (was 2020-02-27 to 2025-04-03). Joint fit of the published rows with the new ones: a = 23.89 au, e = 0.603, i = 13.79°, q = 9.49 au, H = 10.7; Find_Orb 31/31 rows, rms 0.13″. Chance-alignment control: 0 nights. Known-object check: 30 objects screened, 30 joint fits run, 0 failed, 0 matches.

## Caveats

- These are catalogue detections only. I have not inspected the pixels or made a track-stack, and most nights are single detections. Please treat them as candidates for the discoverer to confirm.
- The rows are in the attached PSV files; obsTime is the exposure start as given in the catalogues. Nothing here has been sent to the Minor Planet Center. The discovery and the published rows remain the original author's.
