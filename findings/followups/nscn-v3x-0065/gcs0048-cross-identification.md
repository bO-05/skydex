---
parent: nscn-v3x-0065
id: gcs0048-cross-identification
title: "nscn-v3x-0065 (n3ac): same object as GCS0048 in our archive search; independent detections from 2026-11-14"
kind: follow-up
author: "Gioele Cerati (@gioelecerati)"
date: 2026-12-15
summary: "n3ac is the object I hold as GCS0048, found independently in a DECam archive search. 4 of my 5 positions are on exposures in n3ac's file (0.04-0.07″ apart); one more night, 2019-02-16. My record was timestamped in Bitcoin block 978869 (2026-12-05)."
reproduce:
  files:
    - path: findings/followups/nscn-v3x-0065/code/gcs0048-cross-identification/manifest_20261205_105926.sha256.ots
      label: "OpenTimestamps proof of the manifest (sha256 d2762931…039c26f) that lists GCS0048's file; verify with `ots verify` or `ots info`"
  data_inputs: "Public DECam exposures (NSF NOIRLab Astro Data Archive), Gaia DR3; Find_Orb (DE440) and OrbitSift for the joint fit"
evidence:
  - label: "Same detections"
    value: "4 of my 5 positions are on exposures in n3ac's file (2019-02-08 and 2019-02-09): 0.04-0.07″ apart, times 0.7 s apart"
  - label: "Joint fit"
    value: "n3ac's 13 rows with my 5 (14 distinct exposures): Find_Orb 14/14, rms 0.08″; largest residual of my rows 0.15″"
  - label: "My timeline"
    value: "Listed as a possible link in my DECam search on 2026-11-14; confirmed in the images on 2026-11-26; catalogued as GCS0048 on 2026-12-05. Not reported to the MPC"
  - label: "Timestamp"
    value: "GCS0048's file (sha256 17e0e89afbd629743915a9a07291aa4c1ff397550b1f765d5e2bc278539d05c3) is listed in a manifest stamped with OpenTimestamps, attested in Bitcoin block 978869 (2026-12-05)"
---

## Findings

- **Same object.** Four of my five DECam positions of GCS0048 are measured on exposures that are also in n3ac's
  file, 0.04-0.07″ from n3ac's positions. My search found it without knowing of nscn-v3x-0065. Sergiy Usatyuk's
  entry is the careful, independent work it describes, and the MPC report is his.
- **Independent detections.** My nights are 2019-02-08 (1), 2019-02-09 (3) and 2019-02-16 (1). The night of
  2019-02-16 is not in n3ac's file; the entry lists a single position on that date among those left out.
- **Check.** Fitting n3ac's 13 rows with my 5 (14 distinct exposures) gives one orbit, Find_Orb 14/14 at
  rms 0.08″, with non-zero residuals on every row.
- **Timestamp.** GCS0048's file has sha256 `17e0e89afbd629743915a9a07291aa4c1ff397550b1f765d5e2bc278539d05c3`. It is
  listed in a manifest (sha256 `d27629312d7d1935852caa59881d64587ce526ed15021076bbfde6348039c26f`) whose
  OpenTimestamps proof is attached; it is attested in Bitcoin block 978869 (2026-12-05). The manifest and
  my five positions are available for verification on request.
- Nothing of GCS0048 has been sent to the Minor Planet Center. I publish no positions or orbit here.
