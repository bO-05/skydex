---
parent: aqr40a
id: gcs0136-cross-identification
title: "AQR40A: same object as GCS0136 in our archive search; independent detections from 2026-12-04"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-15
summary: "AQR40A is the object I hold as GCS0136. My Rubin alert search linked the same four X05 alerts (2026-06-27 to 07-14) independently; they agree with AQR40A's X05 rows within 0.002″. My record was timestamped in Bitcoin block 979005 (2026-12-06)."
reproduce:
  files:
    - path: findings/followups/aqr40a/code/gcs0136-cross-identification/manifest_20261206_120108.sha256.ots
      label: "OpenTimestamps proof of the manifest (sha256 35cfb912…6ce9306) that lists the file holding GCS0136; verify with `ots verify` or `ots info`"
  data_inputs: "Public Vera C. Rubin alerts (X05); Find_Orb (DE440) and OrbitSift for the joint fit"
evidence:
  - label: "Same detections"
    value: "4 of 4: my four X05 positions of GCS0136 (2026-06-27, 07-07, 07-09, 07-14) match AQR40A's four X05 rows to 0.001-0.002″ and 0.03 s"
  - label: "Joint fit"
    value: "AQR40A's 13 rows with my 4 (the same 4 detections counted once): Find_Orb 13/13, rms 0.10″; my 4 rows sit at 0.09″ median from it"
  - label: "My timeline"
    value: "Linked in a search of public Rubin alerts run on 2026-12-03/04; entered in my catalogue of single-opposition objects as GCS0136 on 2026-12-04. Not reported to the MPC"
  - label: "Timestamp"
    value: "The catalogue file holding GCS0136 (sha256 abe821d8dbfca57b053fba62cf983d9c8fb412c4c434e02539465e8238d340) is listed in a manifest stamped with OpenTimestamps, attested in Bitcoin block 979005 (2026-12-06)"
---

## Findings

- **Same object.** AQR40A's four Rubin (X05) rows are the four alerts I linked as GCS0136: same exposures, positions
  within 0.002″. My search found it without knowing of AQR40A. AQR40A adds the DECam precoveries back to 2014, which
  my record does not have; that work is Nassim Louissi's alone.
- **Independent detections.** My nights are 2026-06-27, 2026-07-07, 2026-07-09 and 2026-07-14, one alert each
  (4 detections). The link was made in my run of 2026-12-03/04 and the object was catalogued on 2026-12-04.
- **Check.** Fitting AQR40A's 13 rows together with my 4 (same detections counted once) gives one orbit,
  Find_Orb 13/13 at rms 0.10″, with non-zero residuals on every row; my rows lie at 0.09″ median.
- **Timestamp.** The catalogue file holding GCS0136 has sha256
  `abe821d8dbfca57b053fba62cf983d9c8fb412c4c434e02539465e8238d340`. It is listed in a manifest
  (sha256 `35cfb912aa2ccac012d14380038007f498e3c38bef68636b5045a17577ce9306`) whose OpenTimestamps proof is attached;
  it is attested in Bitcoin block 979005 (2026-12-06). The manifest and the catalogue file are available
  for verification on request.
- Nothing of GCS0136 has been sent to the Minor Planet Center. I publish no positions here beyond AQR40A's own.
