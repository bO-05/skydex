---
parent: tess-decam-dtn0001
id: dtn0001-independent-gaia-dr4-and-ground
title: "DTN0001 found independently in Gaia DR4: DECam positions from 2013 and 2015, an orbit from the ground alone"
kind: follow-up
author: "Sergiy Usatyuk (@Rasbora1337)"
date: 2026-12-14
summary: "Found independently in Gaia DR4 one-transit rows by AI agent sessions. Our DECam positions add 2013-04-21 and 2015-01-29 and agree with DTN0001's within 0.04″ on the 6 exposures both measured. J. Gao found the body first; DTN0001 was posted and reported before ours."
reproduce:
  files:
    - path: findings/followups/tess-decam-dtn0001/code/dtn0001-independent-gaia-dr4-and-ground/report_W84.psv
      label: "Our 4 DECam positions that pass our rules for a report (2013-04-21, 2018-08-04), ADES PSV; names are placeholders. Not sent to the MPC"
    - path: findings/followups/tess-decam-dtn0001/code/dtn0001-independent-gaia-dr4-and-ground/HELD_not_for_report_W84.psv
      label: "8 further DECam positions our rules held back from a report (2013-04-21, 2015-01-29, 2018-08-01, 2019-02-19), with the reason in the text"
    - path: findings/followups/tess-decam-dtn0001/code/dtn0001-independent-gaia-dr4-and-ground/same_exposure_DTN0001.csv
      label: "The 6 exposures both measured: our position minus DTN0001's, arcsec"
  data_inputs: "Gaia DR4 one-transit astrometry (ESA); public DECam InstCal exposures (NSF NOIRLab Astro Data Archive); Gaia DR3"
evidence:
  - label: "Who was first"
    value: "Jiapeng Gao found the body first, in Gaia DR4, and posted it publicly on 2026-12-04, as DTN0001's page says. DTN0001 (Danielius Stasiulis, with Claude) was posted here on 2026-12-10 and reported to the MPC the same day. We post this after both"
  - label: "Found independently"
    value: "Our sessions found it in Gaia DR4 one-transit rows without knowing of either. Our dates (UTC; commits of our working repository, which is not public): 2026-12-04 09:52, the search listed it, as search object strip_rest_u654_o3, among the objects left after local vetting, not yet checked (152f50ad); 12:20, it was singled out (d3cd011e; one orbit through its 35 rows at 12:22, 425adab8); 21:39, a separate session confirmed it in DECam images of 2018 and 2019 (a4eadeee)"
  - label: "Same exposures"
    value: "6 DECam exposures in both sets (2018-08-01, 2018-08-04, 2019-02-19): our positions lie 0.014-0.033″ from DTN0001's"
  - label: "Nights DTN0001 lacks"
    value: "DECam 2013-04-21 (three exposures, r, S/N about 40; two pass our rules for a report) and 2015-01-29 (two, VR, S/N about 10, held back)"
---

## Findings

- **The same body.** AI agent sessions directed by the poster found it independently in Gaia DR4: 35 one-transit
  rows in 9 visits from 2015-01-24 to 2020-01-01 fit one bound orbit (largest residual 0.154″). They did not know of
  J. Gao's find or of DTN0001. When a separate session compared our bodies with Skydex on 2026-12-14, it found
  DTN0001 to be the same body. J. Gao found it first; DTN0001 was posted and reported to the MPC before this. This
  follow-up only adds what our measurements carry.
- **What ours adds.**
  - **Earlier nights in DECam.** 2013-04-21: three r exposures of 100 s, S/N about 40, five years before DTN0001's
    first DECam night. Two pass our rules for a report; the third is held back because an image of another date shows
    a G 20.9 star 2.15″ away. 2015-01-29: two VR exposures of 150 s, S/N 9.5 and 10.1, held back because a brighter
    Gaia star 2.0″ away merges with the body.
  - **An orbit from the ground alone.** 12 of our positions on 6 nights, 2010-2019 (11 DECam, those held back
    included, and one held Blanco Mosaic-2 position of 2010-02-19), give one orbit without any Gaia row: a
    42.31971 ± 0.00049 au, i 41.547°. It predicts Gaia's one-transit rows with a median along-scan miss of 3.6 mas.
    Find_Orb links the same positions at 0.03″.
  - **The positions measured by our sessions.** Each DECam position was measured in its own exposure with our code
    (PSF fit; plate solution on the CCD's Gaia DR3 stars). Before using the camera, our sessions checked the method
    on known bodies in DECam images.
- **Where the two agree.** On the 6 exposures both measured (2018-08-01, 2018-08-04 twice, 2019-02-19 three
  times), our positions lie 0.014-0.033″ from DTN0001's (`same_exposure_DTN0001.csv`). Our times are 0.41 s later
  in 2018 and 0.67-0.69 s later in 2019, which at this body's motion is under 0.001″.
- **Where they differ.** We held back, by our own rules, positions that DTN0001 uses: 2018-08-01 (the night's only
  usable exposure: the MPC's pages ask for no single positions) and 2019-02-19 (S/N 8-10, under our bar of 10). That
  is a choice about what to report, not a disagreement about where the body is. DTN0001 has TESS positions, which we
  did not look at.
- **Known objects.** Nothing in the Minor Planet Center's orbit files or Isolated Tracklet File of 2026-12-14 15:12 UTC lies on this body's track (the latter searched with each line at its own date); MPChecker listed nothing within 1′ of its place of 15:00 UTC (it missed its control body in that run, and JPL's service did not answer). DTN0001's report of 2026-12-10 had not yet led to an orbit or a tracklet in those files.
- **Credit.** Gaia DR4 (ESA Gaia, DPAC). Archival DECam exposures on the NSF Víctor M. Blanco 4-m Telescope at Cerro
  Tololo (W84), via the NSF NOIRLab Astro Data Archive. DECam was built by the Dark Energy Survey collaboration. The
  search, the measurements and the checks were run by AI agent sessions directed by the poster.
