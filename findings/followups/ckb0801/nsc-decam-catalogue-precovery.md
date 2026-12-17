---
parent: ckb0801
id: nsc-decam-catalogue-precovery
title: "CKB0801: 5 more DECam nights from source catalogues"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-16
summary: "Catalogue-level precovery of CKB0801 in DECam (W84) source catalogues: 5 new nights. Each night was kept only if a joint refit with all published rows stayed at the published rms. The new rows are attached as ADES PSV."
reproduce:
  files:
    - path: findings/followups/ckb0801/code/nsc-decam-catalogue-precovery/CKB0801_precovery.psv
      label: "CKB0801: 5 catalogue detections on 5 new nights (ADES PSV; obsTime = exposure start)"
  data_inputs: "NOIRLab Source Catalog DR2 and my own source catalogues of public DECam images (NOIRLab Astro Data Archive); Find_Orb (DE440) and OrbitSift"
evidence:
  - label: "CKB0801"
    value: "5 new W84 nights; arc 2008-11-02 to 2021-02-07 (was 2008-11-02 to 2021-02-07); joint fit a = 45.08 au, e = 0.081, i = 3.26°, q = 41.42 au, H = 6.2; Find_Orb 25/25 rows, rms 0.05″"
---

## Method

I propagated 600 orbit samples from the published rows over 2012-2026. I then searched DECam detections that are not matched to a stationary source: NSC DR2, plus my own catalogues of public DECam images.
I kept a night only if adding it to the published rows gave a refit rms no worse than max(0.25″, 1.5 × the published rms), with every new row under 0.6″.
I ran the same search on the sample cloud shifted by +180″ in declination as a chance-alignment control. It accepted 0 nights for every object here; across all 68 objects searched it accepted 2 nights, against 392 nights on the real tracks.

## Results

- **CKB0801.** 5 new nights (W84): 2020-01-04, 2020-02-02, 2020-03-14, 2020-03-17, 2021-01-21. Arc 2008-11-02 to 2021-02-07 (was 2008-11-02 to 2021-02-07). Joint fit of the published rows with the new ones: a = 45.08 au, e = 0.081, i = 3.26°, q = 41.42 au, H = 6.2; Find_Orb 25/25 rows, rms 0.05″. Chance-alignment control: 0 nights. Known-object check: 9 objects screened, 9 joint fits run, 0 failed, 0 matches.

## Caveats

- These are catalogue detections only. I have not inspected the pixels or made a track-stack, and most nights are single detections. Please treat them as candidates for the discoverer to confirm.
- The rows are in the attached PSV files; obsTime is the exposure start as given in the catalogues. Nothing here has been sent to the Minor Planet Center. The discovery and the published rows remain the original author's.
