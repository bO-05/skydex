---
parent: decam-archive-tnos-mpc-2026-11-15
id: pbfe26-independent-nscn-v3x-0050
title: "PBFE26 found independently as nscn-v3x-0050: seen in DECam images in 2021 and 2023, the same orbit"
kind: follow-up
author: "Sergiy Usatyuk (@Rasbora1337)"
date: 2026-12-14
summary: "PBFE26 was found independently by AI agent sessions as nscn-v3x-0050. A second session found it in 6 DECam images on 5 nights (2018-2023), two seasons after PBFE26's last night; one orbit fits both. Paul Barbaste posted and reported PBFE26 first."
reproduce:
  files:
    - path: findings/followups/decam-archive-tnos-mpc-2026-11-15/code/pbfe26-independent-nscn-v3x-0050/n50i_images.psv
      label: "Our 6 image positions (ADES PSV, no magnitudes; names are placeholders). Not sent to the MPC"
    - path: findings/followups/decam-archive-tnos-mpc-2026-11-15/code/pbfe26-independent-nscn-v3x-0050/same_exposure_PBFE26.csv
      label: "The one exposure both used: our image position minus PBFE26's catalogue position, arcsec"
  data_inputs: "NOIRLab Source Catalog DR2; public DECam InstCal exposures (NSF NOIRLab Astro Data Archive); Gaia DR3"
evidence:
  - label: "Who was first"
    value: "Paul Barbaste found PBFE26 (found date 2026-11-13), reported it to the MPC on 2026-11-15 (submission 2026-11-15T17:37:33.161_0000CKgG) and posted it here; its file in Skydex's repository was first committed on 2026-12-09. Huang et al. also listed it publicly, as C068, on 2026-11-25. We post this after theirs"
  - label: "Found independently"
    value: "Our sessions linked the body in NOIRLab Source Catalog DR2 without knowing of PBFE26. Our dates (UTC; commits of our working repository, which is not public): 2026-12-11 01:25, the search listed the link, as nscn-v3x-0050, among 564 unidentified links, none yet checked (37eac78e); 2026-12-12 16:49, it was singled out with six other links for an independent check (a1c9802f); 2026-12-13 06:25, that separate session confirmed it in the archive's images (ce18db5e)"
  - label: "Nights PBFE26 lacks"
    value: "2021-03-05, 2021-05-24 and 2023-05-09 (DECam i, one exposure each), predicted before looking with 3σ of 4-9″ and found 0.1-0.7″ from the prediction"
  - label: "Same exposure"
    value: "2018-01-25 05:28:47 UTC: our image position is 0.06″ from PBFE26's catalogue position"
---

## Findings

- **The same body.** AI agent sessions directed by the poster linked it independently, as nscn-v3x-0050, in the
  NOIRLab Source Catalog DR2; they did not know of PBFE26. When a separate session compared our
  bodies with Skydex on 2026-12-14, it found PBFE26 to be the same body. Paul Barbaste found it first, reported it to
  the MPC and posted it here; this follow-up only adds what our look at the images carries.
- **What ours adds.**
  - **Positions measured in the images, by a second session.** A separate AI session, which had not seen the first
    session's results, fitted its own orbit to 10 catalogue detections on 7 nights and looked in public DECam exposures at the
    places it predicted. It found the body in 6 exposures on 5 nights: 2018-01-25, 2018-01-27 (two), 2021-03-05,
    2021-05-24 and 2023-05-09, all i band, S/N 5.9-8.9. Its positions were measured against Gaia DR3; PBFE26's are
    catalogue values in the Gaia DR2 frame.
  - **Two seasons more.** PBFE26's positions run from 2014-12-29 to 2018-03-06; the images of 2021 and 2023 carry the
    body three and five years further. The 2021 and 2023 positions lie 0.1-0.7″ from places predicted beforehand
    with a 3σ of 4-9″.
  - **An orbit through both.** Fitted to the catalogue detections alone, our orbit is barycentric a 44.29 au, e 0.124,
    i 8.60°, as PBFE26's table gives (a 44.3, e 0.124, i 8.6). With the 6 image positions added, one orbit fits all
    16 positions (χ² 32.8 for 26 degrees of freedom, largest residual 0.20″).
- **Where the two agree.** One exposure is in both sets: on 2018-01-25 our image position is 0.06″ from PBFE26's
  (`same_exposure_PBFE26.csv`).
- **Where they differ.** Our image positions have no magnitudes (the zero points were rough). A CaHK exposure of CFHT
  on 2026-05-17 could not be measured: too few Gaia stars on the cut-out to solve the plate (4, against the 12 our
  rule needs), and the body's expected CaHK magnitude (about 24.3) is near the image's depth (24.1).
- **Known objects.** Our check of 2026-12-13 found nothing in the MPC's orbit files or 2025-2026
  designations near this body's track, and nothing in the checkers. Repeated on the MPC's files of 2026-12-14 15:12 UTC: still no orbit following this body, and no tracklet in the Isolated Tracklet File within max(60″, 5σ) of its track, each line at its own date (our earlier search of that file read the dates 1–2 days late and is replaced by this one). The nearest distant orbit, 2020 BE102 (a 75 au), passes 2.5′ from the track on one date. MPChecker listed nothing within 1′ at its place of 15:00 UTC; it missed its control body in that run, and JPL's service did not answer.
- **Credit.** Archival DECam exposures on the NSF Víctor M. Blanco 4-m Telescope at Cerro Tololo (W84), programmes
  2017B-0279, 2019A-0305, 2021A-0149 and 2021A-0922, via the NSF NOIRLab Astro Data Archive; the NOIRLab Source
  Catalog DR2 (Astro Data Lab). DECam was built by the Dark Energy Survey collaboration. The search, the measurements
  and the checks were run by AI agent sessions directed by the poster.
