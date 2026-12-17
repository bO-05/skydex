---
parent: nscn-v3-0182-0191-0196
id: nsc-decam-catalogue-precovery
title: "nsb0182, nsb0191, nsb0196: 9 more DECam nights from source catalogues"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-16
summary: "Catalogue-level precovery of nsb0182, nsb0191, nsb0196 in DECam (W84) source catalogues: 9 new nights. Each night was kept only if a joint refit with all published rows stayed at the published rms. The new rows are attached as ADES PSV."
reproduce:
  files:
    - path: findings/followups/nscn-v3-0182-0191-0196/code/nsc-decam-catalogue-precovery/nsb0182_precovery.psv
      label: "nsb0182: 2 catalogue detections on 2 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/nscn-v3-0182-0191-0196/code/nsc-decam-catalogue-precovery/nsb0191_precovery.psv
      label: "nsb0191: 2 catalogue detections on 2 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/nscn-v3-0182-0191-0196/code/nsc-decam-catalogue-precovery/nsb0196_precovery.psv
      label: "nsb0196: 5 catalogue detections on 5 new nights (ADES PSV; obsTime = exposure start)"
  data_inputs: "NOIRLab Source Catalog DR2 and my own source catalogues of public DECam images (NOIRLab Astro Data Archive); Find_Orb (DE440) and OrbitSift"
evidence:
  - label: "nsb0182"
    value: "2 new W84 nights; arc 2014-08-11 to 2024-12-09 (was 2016-08-12 to 2024-12-09); joint fit a = 46.76 au, e = 0.170, i = 26.24°, q = 38.82 au, H = 5.7; Find_Orb 11/11 rows, rms 0.06″"
  - label: "nsb0191"
    value: "2 new W84 nights; arc 2015-03-29 to 2021-02-21 (was 2018-02-19 to 2021-02-21); joint fit a = 45.13 au, e = 0.220, i = 27.36°, q = 35.18 au, H = 6.8; Find_Orb 8/8 rows, rms 0.05″"
  - label: "nsb0196"
    value: "5 new W84 nights; arc 2014-08-15 to 2025-10-29 (was 2017-09-21 to 2025-10-29); joint fit a = 41.83 au, e = 0.031, i = 28.59°, q = 40.53 au, H = 6.5; Find_Orb 12/12 rows, rms 0.07″"
---

## Method

I propagated 600 orbit samples from the published rows over 2012-2026. I then searched DECam detections that are not matched to a stationary source: NSC DR2, plus my own catalogues of public DECam images.
I kept a night only if adding it to the published rows gave a refit rms no worse than max(0.25″, 1.5 × the published rms), with every new row under 0.6″.
I ran the same search on the sample cloud shifted by +180″ in declination as a chance-alignment control. It accepted 0 nights for every object here; across all 68 objects searched it accepted 2 nights, against 392 nights on the real tracks.

## Results

- **nsb0182.** 2 new nights (W84): 2014-08-11, 2018-07-25. Arc 2014-08-11 to 2024-12-09 (was 2016-08-12 to 2024-12-09). Joint fit of the published rows with the new ones: a = 46.76 au, e = 0.170, i = 26.24°, q = 38.82 au, H = 5.7; Find_Orb 11/11 rows, rms 0.06″. Chance-alignment control: 0 nights. Known-object check: 14 objects screened, 14 joint fits run, 0 failed, 0 matches.
- **nsb0191.** 2 new nights (W84): 2015-03-29, 2017-03-16. Arc 2015-03-29 to 2021-02-21 (was 2018-02-19 to 2021-02-21). Joint fit of the published rows with the new ones: a = 45.13 au, e = 0.220, i = 27.36°, q = 35.18 au, H = 6.8; Find_Orb 8/8 rows, rms 0.05″. Chance-alignment control: 0 nights. Known-object check: 12 objects screened, 12 joint fits run, 0 failed, 0 matches.
- **nsb0196.** 5 new nights (W84): 2014-08-15, 2017-07-22, 2018-09-10, 2018-11-02, 2025-10-27. Arc 2014-08-15 to 2025-10-29 (was 2017-09-21 to 2025-10-29). Joint fit of the published rows with the new ones: a = 41.83 au, e = 0.031, i = 28.59°, q = 40.53 au, H = 6.5; Find_Orb 12/12 rows, rms 0.07″. Chance-alignment control: 0 nights. Known-object check: 12 objects screened, 12 joint fits run, 0 failed, 0 matches.

## Caveats

- These are catalogue detections only. I have not inspected the pixels or made a track-stack, and most nights are single detections. Please treat them as candidates for the discoverer to confirm.
- The rows are in the attached PSV files; obsTime is the exposure start as given in the catalogues. Nothing here has been sent to the Minor Planet Center. The discovery and the published rows remain the original author's.
