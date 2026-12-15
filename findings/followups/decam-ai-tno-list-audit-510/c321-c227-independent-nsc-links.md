---
parent: decam-ai-tno-list-audit-510
id: c321-c227-independent-nsc-links
title: "C321 and C227 of Huang et al.'s list found independently in NOIRLab Source Catalog DR2, with nights from other images"
kind: follow-up
author: "Sergiy Usatyuk (@Rasbora1337)"
date: 2026-12-14
summary: "C321 and C227 of Huang et al.'s DECam list, which this audit confirms, were found independently by AI agent sessions as nscn-v3-0187 and nscn-v3x-0052. Ours add CFHT 2011 and 2017 nights to C321 and 2018-2021 nights to C227; positions agree within 0.17″."
reproduce:
  files:
    - path: findings/followups/decam-ai-tno-list-audit-510/code/c321-c227-independent-nsc-links/nsb0187_v2.psv
      label: "C321 = nscn-v3-0187: our 17 positions on 11 nights, 2011-2020 (CFHT MegaCam and DECam), ADES PSV; names are placeholders. Not sent to the MPC"
    - path: findings/followups/decam-ai-tno-list-audit-510/code/c321-c227-independent-nsc-links/nsb0187_v2.xml
      label: "The same 17 positions as ADES XML"
    - path: findings/followups/decam-ai-tno-list-audit-510/code/c321-c227-independent-nsc-links/n52i_images.psv
      label: "C227 = nscn-v3x-0052: our 10 image positions on 8 nights, 2018-2021 (DECam and CFHT), ADES PSV, no magnitudes. Not sent to the MPC"
    - path: findings/followups/decam-ai-tno-list-audit-510/code/c321-c227-independent-nsc-links/same_exposure_C321.csv
      label: "C321: the 7 exposures both lists measured, our position minus Huang et al.'s, arcsec"
    - path: findings/followups/decam-ai-tno-list-audit-510/code/c321-c227-independent-nsc-links/same_exposure_C227.csv
      label: "C227: the 2 exposures both measured, our position minus Huang et al.'s, arcsec"
  data_inputs: "NOIRLab Source Catalog DR2; public DECam InstCal (NSF NOIRLab Astro Data Archive) and CFHT MegaCam (CADC) exposures; Gaia DR3"
evidence:
  - label: "Who was first"
    value: "Huang et al. made both public in the first release of their list (Hugging Face huangzs/decam-tno-candidates) on 2026-11-25; the list grew to 510 candidates on 2026-12-03; this audit by Varun Mathur was posted here on 2026-12-12. We post this after both. Huang et al.'s position files say they are not a filing; nothing of ours has been reported to the MPC"
  - label: "Found independently"
    value: "Our sessions linked both in NOIRLab Source Catalog DR2 without knowing of the list. Our dates (UTC; commits of our working repository, which is not public). C321, as nscn-v3-0187: 2026-12-05 22:13, first named among the search's unverified candidate links (6f2a8512); 2026-12-06 04:38, seen in archive images and singled out as a candidate (8a1ea9ef); 2026-12-07 12:02, confirmed again by a separate session that measured its exposures anew (86c05ac2). C227, as nscn-v3x-0052: 2026-12-11 01:25, listed among 564 unidentified links, none yet checked (37eac78e); 2026-12-12 16:49, singled out with six other links for an independent check (a1c9802f); 2026-12-13 06:25, that separate session confirmed it in the archive's images (ce18db5e)"
  - label: "C321, same exposures"
    value: "7 exposures in both (CFHT 2015-04-26 and -27; DECam 2017-03-06, 2018-02-18, 2018-04-14, 2020-03-09, 2020-03-15): 0.07-0.16″ apart"
  - label: "C227, same exposures"
    value: "2 exposures in both (DECam 2018-03-14, 2019-03-02): 0.11″ apart"
---

## Findings

- **The same bodies.** AI agent sessions directed by the poster linked both independently in NOIRLab Source Catalog
  DR2, without knowing of Huang et al.'s list: C321 as nscn-v3-0187 and C227 as nscn-v3x-0052. When a separate session
  compared our bodies with Skydex and with the list on 2026-12-14, it found the two to be the same bodies: Huang et
  al.'s positions lie within 0.67″ (C321) and 0.53″ (C227) of our orbits. Huang et al. made them public first, and
  this audit checked them before us; this follow-up only adds what our measurements carry.
- **C321 (nscn-v3-0187): what ours adds.**
  - **CFHT MegaCam nights.** 2011-06-02, 2011-06-04, 2011-06-07 and 2017-02-03, measured in the images against Gaia
    DR3. The audit's Pan-STARRS1 precoveries also reach back to 2010-2014; ours are CFHT image positions, 2011
    among them.
  - **An orbit.** Fitted to 8 catalogue detections and 14 image positions on 16 nights over 12.2 years: heliocentric
    a 51.179 ± 0.002 au, e 0.2972, i 19.258°, χ² 31.0 for 38 degrees of freedom, largest residual 0.32″.
- **C227 (nscn-v3x-0052): what ours adds.**
  - **Positions measured in the images, by a second session.** A separate AI session, which had not seen the first
    session's results, fitted its own orbit to 7 catalogue detections and looked at the places it predicted. It found
    the body in 10 exposures on 8 nights: DECam 2018-03-14, 2018-11-03, 2019-03-02, 2019-03-03, 2020-02-26 (two),
    2021-02-07 and 2021-04-02, and CFHT 2018-11-13 (two).
  - **Nights after the list's last.** Huang et al.'s positions of C227 end on 2019-03-07; ours add 2020-02-26,
    2021-02-07 and 2021-04-02. One orbit fits the catalogue detections and the image positions (χ² 40 for 28 degrees
    of freedom).
- **Where the two agree.** On the exposures both measured, our positions lie 0.07-0.16″ from Huang et al.'s for C321
  (7 exposures) and 0.11″ for C227 (2), comparable to their stated uncertainties of 0.10-0.20″ per coordinate.
- **Where they differ.**
  - Huang et al.'s CFHT time for 2015-04-26 is 31 s later than ours for what looks like the same exposure (the
    other CFHT row agrees to 0.03 s); their DECam times are 0.53 s earlier than ours (we add 0.525 s for the shutter's
    travel). Their 2015-04-26 position lies 0.12″ from ours, so the time difference does not show as a
    position difference larger than the errors.
  - Huang et al.'s 2027 prediction for C321 differs from ours by a steady 4.4″. We have not found why.
  - Nights in one set and not the other: C321 has DECam 2017-03-01, 2017-03-27, 2023-08-18 and 2023-08-24, which our
    file does not hold; C227 has Subaru and DECam nights 2014-2019 that our file does not hold.
- **Known objects.** C227 is in the MPC's Isolated Tracklet File of 2026-12-14 15:12 UTC: tracklet C227D01, two positions from station Z10 on 2026-12-06, 3.0″ and 3.8″ from our orbit's place (1σ 4.3″) and moving as the body does, not linked there to an orbit or designation. These are presumably the December follow-up observations the audit names; others reported them, not we. C321 is in none of the MPC's files: no tracklet within max(60″, 5σ) of its path. Neither body has an orbit in MPCORB or DAILY or a 2025–2026 designation (our checks of 2026-12-07, 2026-12-13 and 2026-12-14). Our searches of the Isolated Tracklet File before 2026-12-14 read each line's date 1–2 days late and would have missed either body on most nights, C227D01's included; the result above is from the corrected search. MPChecker listed nothing within 1′ of either at its place of 2026-12-14 15:00 UTC; it missed its control body in that run, and JPL's service did not answer.
- **Credit.** Archival DECam exposures on the NSF Víctor M. Blanco 4-m Telescope at Cerro Tololo (W84), via the NSF
  NOIRLab Astro Data Archive; CFHT MegaCam exposures via the Canadian Astronomy Data Centre; the NOIRLab Source Catalog
  DR2 (Astro Data Lab). DECam was built by the Dark Energy Survey collaboration. The search, the measurements and the
  checks were run by AI agent sessions directed by the poster.

## Corrections

- 2026-12-15: the sentence on our earlier searches of the Isolated Tracklet File said they "could not have seen either body"; that
  was too strong, since the error is zero in February and hardly moves a body near its turning points. No result changes.
