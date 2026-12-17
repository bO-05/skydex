---
parent: subaru-decam-43-h476281
id: nsc-decam-catalogue-precovery
title: "H476281: 1 more DECam night from source catalogues"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-16
summary: "Catalogue-level precovery of H476281 in DECam (W84) source catalogues: 1 new night. Each night was kept only if a joint refit with all published rows stayed at the published rms. The new rows are attached as ADES PSV."
reproduce:
  files:
    - path: findings/followups/subaru-decam-43-h476281/code/nsc-decam-catalogue-precovery/H476281_precovery.psv
      label: "H476281: 1 catalogue detections on 1 new nights (ADES PSV; obsTime = exposure start)"
  data_inputs: "NOIRLab Source Catalog DR2 and my own source catalogues of public DECam images (NOIRLab Astro Data Archive); Find_Orb (DE440) and OrbitSift"
evidence:
  - label: "H476281"
    value: "1 new W84 night; arc 2014-09-24 to 2022-10-31 (was 2014-09-24 to 2022-10-31); joint fit a = 36.76 au, e = 0.198, i = 19.41°, q = 29.48 au, H = 9.1; Find_Orb 18/18 rows, rms 0.12″"
---

## Method

I propagated 600 orbit samples from the published rows over 2012-2026. I then searched DECam detections that are not matched to a stationary source: NSC DR2, plus my own catalogues of public DECam images.
I kept a night only if adding it to the published rows gave a refit rms no worse than max(0.25″, 1.5 × the published rms), with every new row under 0.6″.
I ran the same search on the sample cloud shifted by +180″ in declination as a chance-alignment control. It accepted 0 nights for every object here; across all 68 objects searched it accepted 2 nights, against 392 nights on the real tracks.

## Results

- **H476281.** 1 new night (W84): 2015-10-16. Arc 2014-09-24 to 2022-10-31 (was 2014-09-24 to 2022-10-31). Joint fit of the published rows with the new ones: a = 36.76 au, e = 0.198, i = 19.41°, q = 29.48 au, H = 9.1; Find_Orb 18/18 rows, rms 0.12″. Chance-alignment control: 0 nights. Known-object check: 15 objects screened, 15 joint fits run, 0 failed, 0 matches.

## Caveats

- These are catalogue detections only. I have not inspected the pixels or made a track-stack, and most nights are single detections. Please treat them as candidates for the discoverer to confirm.
- The rows are in the attached PSV files; obsTime is the exposure start as given in the catalogues. Nothing here has been sent to the Minor Planet Center. The discovery and the published rows remain the original author's.
