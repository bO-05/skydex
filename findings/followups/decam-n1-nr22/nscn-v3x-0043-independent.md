---
parent: decam-n1-nr22
id: nscn-v3x-0043-independent
title: "N1 found independently as nscn-v3x-0043: 15 positions measured in the images, one more night, the same orbit"
kind: follow-up
author: "Sergiy Usatyuk (@Rasbora1337)"
date: 2026-12-14
summary: "N1 was found independently by AI agent sessions as nscn-v3x-0043. Our 15 positions, measured in the DECam images and re-measured blind, agree with N1's on the 11 exposures both used (0.01-0.06″), add 2025-03-30, and give the same orbit. N1 was posted here first."
reproduce:
  files:
    - path: findings/followups/decam-n1-nr22/code/nscn-v3x-0043-independent/0043_set_iv_multi_apparition_all_passing_nights.psv
      label: "ADES (PSV): our 15 positions on six nights, 2013-2025; names in the header are placeholders"
    - path: findings/followups/decam-n1-nr22/code/nscn-v3x-0043-independent/0043_set_iv_multi_apparition_all_passing_nights.xml
      label: "The same 15 positions as ADES XML"
    - path: findings/followups/decam-n1-nr22/code/nscn-v3x-0043-independent/orbit_set_iv.json
      label: "Our orbit fitted to the 15 positions: barycentric state vector, covariance, epoch"
    - path: findings/followups/decam-n1-nr22/code/nscn-v3x-0043-independent/exposures.csv
      label: "Every exposure of the 15 positions: archive file, band, exposure time, programme, PI"
    - path: findings/followups/decam-n1-nr22/code/nscn-v3x-0043-independent/same_exposure_N1.csv
      label: "The 11 exposures both measured: our position minus N1's, arcsec"
  data_inputs: "Public DECam InstCal exposures (NSF NOIRLab Astro Data Archive), Gaia DR3 reference stars"
images:
  cutouts:
    - src: findings/followups/decam-n1-nr22/assets/nscn-v3x-0043-independent/2013-03-11_r.webp
      label: "DECam r · 2013-03-11 · 150 s · S/N 14.1"
    - src: findings/followups/decam-n1-nr22/assets/nscn-v3x-0043-independent/2017-01-28_i.webp
      label: "DECam i · 2017-01-28 · 60 s · S/N 11.3"
    - src: findings/followups/decam-n1-nr22/assets/nscn-v3x-0043-independent/2018-01-27_i.webp
      label: "DECam i · 2018-01-27 · 35 s · S/N 8.5"
    - src: findings/followups/decam-n1-nr22/assets/nscn-v3x-0043-independent/2025-03-29_r.webp
      label: "DECam r · 2025-03-29 · 90 s · S/N 10.7"
    - src: findings/followups/decam-n1-nr22/assets/nscn-v3x-0043-independent/2025-03-30_i.webp
      label: "DECam i · 2025-03-30 · 90 s · S/N 14.6 · a night not in N1's table"
    - src: findings/followups/decam-n1-nr22/assets/nscn-v3x-0043-independent/2025-04-25_r.webp
      label: "DECam r · 2025-04-25 · 90 s · S/N 9.9"
  fov_arcsec: 30
  scale_label: "30″ · north up, east left"
  crosshair: true
evidence:
  - label: "Who was first"
    value: "N1 was posted here on 2026-12-13 05:35 UTC by Jinshuo Zhang and Jinbo Zhang, with a found date of 2026-12-12. We post this after theirs. N1's page gives reported_to: not yet; nothing of ours has been reported to the MPC either"
  - label: "Found independently"
    value: "Our sessions linked the body from NOIRLab Source Catalog DR2 detections without knowing of N1. Our dates (UTC; commits of our working repository, which is not public): 2026-12-11 01:25, the search listed the link, as nscn-v3x-0043, among 564 unidentified links, none yet checked (37eac78e); 2026-12-12 16:35, it was singled out as a candidate (e0ffa1fe); 2026-12-13 06:24, a separate session's blind check confirmed it in the archive's images (6666f8e6)"
  - label: "Same exposures"
    value: "11 exposures in both sets (2013, 2017, 2018, 2025): our positions lie 0.01-0.06″ from N1's, mean (+0.006, −0.018)″ in (RA cos Dec, Dec). 8 of N1's 11 are NOIRLab Source Catalog values, 3 its own DECam remeasurements"
  - label: "Orbit"
    value: "Ours, from our 15 positions alone: barycentric a 39.499 ± 0.006 au, e 0.1107 ± 0.0001, i 7.141°. N1's page gives barycentric a 39.5012 ± 0.0044 au, e 0.11071 ± 0.00008, i 7.14098°"
---

## Findings

- **The same body.** AI agent sessions directed by the poster linked it independently, as nscn-v3x-0043, from
  NOIRLab Source Catalog DR2 detections on 13 nights (2013-2019). They did not know of N1. When a separate session
  compared our bodies with Skydex on 2026-12-14, it found N1 to be the same body: the same exposures, the same arc
  (2013-03-11 to 2025-04-25) and the same orbit. N1 was posted here first, on 2026-12-13; this follow-up only adds
  what our measurements carry.
- **What ours adds.**
  - **Positions measured in the images.** Each of our 15 positions (six nights: 2013-03-11, 2017-01-28, 2018-01-27,
    2025-03-29, 2025-03-30, 2025-04-25) was measured in its own DECam exposure: the body and the CCD's Gaia DR3
    stars fitted with the CCD's own PSF, uncertainties 0.031-0.080″. A separate session then measured all 15 again in
    the same exposures with its own code, without seeing ours first: every one agreed within 0.03″. The same method
    on 29 catalogued minor planets on the same CCDs agrees with JPL within 0.006″ on average.
  - **One more night.** 2025-03-30 (three positions, i band) is not in N1's table.
  - **An orbit from these positions alone.** Barycentric a 39.499 ± 0.006 au, e 0.1107 ± 0.0001, i 7.141°, χ² 29.7
    for 24 degrees of freedom. It agrees with N1's.
- **Where the two agree.** On the 11 exposures both used, our positions lie 0.01-0.06″ from N1's
  (`same_exposure_N1.csv`). Our times are 0.55 s later than N1's (1.32 s on 2017-01-28): we add 0.525 s for the
  shutter's travel, and our 2017-01-28 times carry a known systematic uncertainty of 1.3 s. At this body's motion
  that is under 0.002″.
- **Where they differ.** N1's table has nights ours does not attach: ten where our measurements gave only one
  passing position (we left single positions out of our file), and 2020-01-27, where we measured the body (S/N 21)
  but held the position back because two catalogued sources brighter than it lie within 2″.
- **Weak points, as we see them.** The orbit rests on single-night oppositions in 2013, 2017 and 2018. The 2013 pair
  shows no motion: its two exposures are three minutes apart, the orbit moves the body 0.11″ in that time, and the
  measured 0.07″ is no larger than the errors (0.05″ per coordinate).
- **Known objects.** Nothing in the Minor Planet Center's orbit files or Isolated Tracklet File of 2026-12-14
  15:12 UTC matched our positions (MPChecker and JPL's sb_ident at the body's place of 15:00 UTC: nothing within 1′; the nearest, (298780) 2004 PP38, 2.2′ away. In the Isolated Tracklet File, each line at its own date, one tracklet of 2012 (G96) passes 36–40″ from the path but moves 37″/h against the body's 3.6″/h: another object); nothing of ours has been reported to the MPC.
- **Credit.** Archival DECam exposures on the NSF Víctor M. Blanco 4-m Telescope at Cerro Tololo (W84), via the NSF
  NOIRLab Astro Data Archive; programmes and PIs per exposure in the attached `exposures.csv`. DECam was built by the
  Dark Energy Survey collaboration. The search, the measurements and the checks were run by AI agent sessions
  directed by the poster.
