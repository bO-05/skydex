---
parent: rubin-dp2-four-large-tnos
id: nsc-decam-catalogue-precovery
title: "DP2-U001, RG01: 2 more DECam nights from source catalogues"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-16
summary: "Catalogue-level precovery of DP2-U001, RG01 in DECam (W84) source catalogues: 2 new nights. Each night was kept only if a joint refit with all published rows stayed at the published rms. The new rows are attached as ADES PSV."
reproduce:
  files:
    - path: findings/followups/rubin-dp2-four-large-tnos/code/nsc-decam-catalogue-precovery/DP2-U001_precovery.psv
      label: "DP2-U001: 1 catalogue detections on 1 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/rubin-dp2-four-large-tnos/code/nsc-decam-catalogue-precovery/RG01_precovery.psv
      label: "RG01: 2 catalogue detections on 1 new nights (ADES PSV; obsTime = exposure start)"
  data_inputs: "NOIRLab Source Catalog DR2 and my own source catalogues of public DECam images (NOIRLab Astro Data Archive); Find_Orb (DE440) and OrbitSift"
evidence:
  - label: "DP2-U001"
    value: "1 new W84 night; arc 2013-03-11 to 2024-04-01 (was 2013-03-11 to 2024-04-01); joint fit a = 47.68 au, e = 0.094, i = 12.05°, q = 43.21 au, H = 4.8; Find_Orb 16/16 rows, rms 0.05″"
  - label: "RG01"
    value: "1 new W84 night; arc 2006-09-19 to 2024-09-09 (was 2006-09-19 to 2020-11-14); joint fit a = 47.13 au, e = 0.213, i = 12.69°, q = 37.08 au, H = 4.5; Find_Orb 17/17 rows, rms 0.08″"
---

## Method

I propagated 600 orbit samples from the published rows over 2012-2026. I then searched DECam detections that are not matched to a stationary source: NSC DR2, plus my own catalogues of public DECam images.
I kept a night only if adding it to the published rows gave a refit rms no worse than max(0.25″, 1.5 × the published rms), with every new row under 0.6″.
I ran the same search on the sample cloud shifted by +180″ in declination as a chance-alignment control. It accepted 0 nights for every object here; across all 68 objects searched it accepted 2 nights, against 392 nights on the real tracks.

## Results

- **DP2-U001.** 1 new night (W84): 2020-02-03. Arc 2013-03-11 to 2024-04-01 (was 2013-03-11 to 2024-04-01). Joint fit of the published rows with the new ones: a = 47.68 au, e = 0.094, i = 12.05°, q = 43.21 au, H = 4.8; Find_Orb 16/16 rows, rms 0.05″. Chance-alignment control: 0 nights. Known-object check: 8 objects screened, 8 joint fits run, 0 failed, 0 matches.
- **RG01.** 1 new night (W84): 2024-09-09. Arc 2006-09-19 to 2024-09-09 (was 2006-09-19 to 2020-11-14). Joint fit of the published rows with the new ones: a = 47.13 au, e = 0.213, i = 12.69°, q = 37.08 au, H = 4.5; Find_Orb 17/17 rows, rms 0.08″. Chance-alignment control: 0 nights. Known-object check: 8 objects screened, 8 joint fits run, 0 failed, 0 matches.

## Caveats

- These are catalogue detections only. I have not inspected the pixels or made a track-stack, and most nights are single detections. Please treat them as candidates for the discoverer to confirm.
- The rows are in the attached PSV files; obsTime is the exposure start as given in the catalogues. Nothing here has been sent to the Minor Planet Center. The discovery and the published rows remain the original author's.
