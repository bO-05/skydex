---
parent: decam-ai-tno-list-audit-510
id: nsc-decam-catalogue-precovery
title: "n52i, nsb0187: 11 more DECam nights from source catalogues"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-16
summary: "Catalogue-level precovery of n52i, nsb0187 in DECam (W84) source catalogues: 11 new nights. Each night was kept only if a joint refit with all published rows stayed at the published rms. The new rows are attached as ADES PSV."
reproduce:
  files:
    - path: findings/followups/decam-ai-tno-list-audit-510/code/nsc-decam-catalogue-precovery/n52i_precovery.psv
      label: "n52i: 9 catalogue detections on 8 new nights (ADES PSV; obsTime = exposure start)"
    - path: findings/followups/decam-ai-tno-list-audit-510/code/nsc-decam-catalogue-precovery/nsb0187_precovery.psv
      label: "nsb0187: 6 catalogue detections on 3 new nights (ADES PSV; obsTime = exposure start)"
  data_inputs: "NOIRLab Source Catalog DR2 and my own source catalogues of public DECam images (NOIRLab Astro Data Archive); Find_Orb (DE440) and OrbitSift"
evidence:
  - label: "n52i"
    value: "8 new W84 nights; arc 2014-12-28 to 2021-04-14 (was 2018-03-14 to 2021-04-02); joint fit a = 47.63 au, e = 0.110, i = 20.76°, q = 42.40 au, H = 6.5; Find_Orb 19/19 rows, rms 0.11″"
  - label: "nsb0187"
    value: "3 new W84 nights; arc 2011-06-02 to 2023-08-18 (was 2011-06-02 to 2020-03-15); joint fit a = 50.22 au, e = 0.284, i = 19.27°, q = 35.95 au, H = 6.6; Find_Orb 23/23 rows, rms 0.12″"
---

## Method

I propagated 600 orbit samples from the published rows over 2012-2026. I then searched DECam detections that are not matched to a stationary source: NSC DR2, plus my own catalogues of public DECam images.
I kept a night only if adding it to the published rows gave a refit rms no worse than max(0.25″, 1.5 × the published rms), with every new row under 0.6″.
I ran the same search on the sample cloud shifted by +180″ in declination as a chance-alignment control. It accepted 0 nights for every object here; across all 68 objects searched it accepted 2 nights, against 392 nights on the real tracks.

## Results

- **n52i.** 8 new nights (W84): 2014-12-28, 2014-12-30, 2016-01-08, 2018-11-05, 2019-03-03, 2019-03-05, 2019-03-07, 2021-04-14. Arc 2014-12-28 to 2021-04-14 (was 2018-03-14 to 2021-04-02). Joint fit of the published rows with the new ones: a = 47.63 au, e = 0.110, i = 20.76°, q = 42.40 au, H = 6.5; Find_Orb 19/19 rows, rms 0.11″. Chance-alignment control: 0 nights. Known-object check: 24 objects screened, 24 joint fits run, 0 failed, 0 matches.
- **nsb0187.** 3 new nights (W84): 2015-03-29, 2017-03-01, 2023-08-18. Arc 2011-06-02 to 2023-08-18 (was 2011-06-02 to 2020-03-15). Joint fit of the published rows with the new ones: a = 50.22 au, e = 0.284, i = 19.27°, q = 35.95 au, H = 6.6; Find_Orb 23/23 rows, rms 0.12″. Chance-alignment control: 0 nights. Known-object check: 30 objects screened, 30 joint fits run, 0 failed, 0 matches.

## Caveats

- These are catalogue detections only. I have not inspected the pixels or made a track-stack, and most nights are single detections. Please treat them as candidates for the discoverer to confirm.
- The rows are in the attached PSV files; obsTime is the exposure start as given in the catalogues. Nothing here has been sent to the Minor Planet Center. The discovery and the published rows remain the original author's.
