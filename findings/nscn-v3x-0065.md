---
id: nscn-v3x-0065
name: "nscn-v3x-0065"
short_description: "A candidate uncatalogued body beyond Neptune: 13 checked positions in public DECam images of February 2019"
subtitle: "Candidate · uncatalogued trans-Neptunian body · 13 positions on 4 nights, checked twice"
claim: "A faint moving source in 13 public DECam exposures on 4 nights in February 2019, measured blind and measured again blind by a second session, moves as one body beyond Neptune, lies on the orbit fitted to 15 NOIRLab Source Catalog detections of 2017 to 2019, and on 2026-12-14 matched nothing in the Minor Planet Center's files: an uncatalogued candidate, its 13 positions submitted to the MPC by the poster on 2026-12-14. Gioele Cerati found the same body independently and, by his dated account, earlier (GCS0048)."
claim_type: uncatalogued candidate
status: candidate
kind: trans-neptunian-object-candidate
moving: true
discoverer: "Sergiy Usatyuk (@Rasbora1337)"
discovered_date: "2026-12-13"
viewer: solar-orbit
identifiers:
  - "nscn-v3x-0065 (working name; trkSub n3ac in the attached ADES file)"
  - "GCS0048 (Gioele Cerati's name for the same body)"
coords:
  ra_deg: 149.716459
  dec_deg: 7.229980
  epoch_mjd: 58539.243972
images:
  cutouts:
  - src: findings/assets/nscn-v3x-0065/2019-02-08_g.webp
    label: "DECam g · 2019-02-08 05:53 UTC · 300 s · S/N 9.4"
    crosshair: [0.5, 0.5]
  - src: findings/assets/nscn-v3x-0065/2019-02-09_g.webp
    label: "DECam g · 2019-02-09 06:10 UTC · 300 s · S/N 11.4"
    crosshair: [0.5, 0.5]
  - src: findings/assets/nscn-v3x-0065/2019-02-10_g.webp
    label: "DECam g · 2019-02-10 05:22 UTC · 300 s · S/N 8.6 · galaxy 2.5″ south"
    crosshair: [0.5, 0.5]
  - src: findings/assets/nscn-v3x-0065/2019-02-25_i.webp
    label: "DECam i · 2019-02-25 05:51 UTC · 300 s · S/N 10.9"
    crosshair: [0.5, 0.5]
  fov_arcsec: 15
  scale_label: "15″ · north up, east left"
summary_rows:
  - label: images
    value: "13 positions on 4 nights"
    dim: "DECam, 2019-02-08, 09, 10 and 25 · S/N 8.2–11.4 · one season in images"
  - label: checked
    value: "measured blind twice"
    dim: "a second session measured all 13 again before reading the file: every line confirmed"
  - label: orbit
    value: "a 44.93 au · e 0.102 · i 13.58°"
    dim: "heliocentric · fitted to 15 catalogue detections, 2017–2019 · the 13 image positions lie on it"
  - label: MPC
    value: "reported 2026-12-14"
    dim: "the 13 attached positions, sent by the poster; no designation when last checked, 2026-12-14"
  - label: next
    value: "opposition about 2027-02-27"
    dim: "RA 158.45°, Dec +6.03° · place known to 5.1″ × 0.4″ (1σ) on that orbit"
viewer_data:
  export_pill: "Candidate · uncatalogued body beyond Neptune · archival DECam"
  el:
    a: 44.93393
    e: 0.101957
    i: 13.58172
    node: 169.28072
    peri: 219.04227
    M0: 110.07428
    n: 0.0032722
    epoch: 2458523.788725
  obs_jd:
  - 2458522.741962
  - 2458522.745759
  - 2458522.749546
  - 2458523.757519
  - 2458523.761318
  - 2458523.76891
  - 2458523.784131
  - 2458523.787932
  - 2458524.724214
  - 2458524.728017
  - 2458539.743972
  - 2458539.747782
  - 2458539.751638
reproduce:
  command: null
  files:
    - path: findings/code/nscn-v3x-0065/0065_set_i_apparition_2019.psv
      label: "ADES (PSV): the 13 positions, 2019-02-08 to 2019-02-25, station W84; names in the header are placeholders"
    - path: findings/code/nscn-v3x-0065/check_positions.csv
      label: "The second, blind measurement of each of the 13 lines beside the file's, with the difference and the verdict"
    - path: findings/code/nscn-v3x-0065/orbit_nscn-v3x-0065.json
      label: "Orbit fitted to the 15 catalogue detections: barycentric state vector, 6x6 covariance, epoch (TDB), elements with 1σ"
    - path: findings/code/nscn-v3x-0065/nsc_dr2_detections.csv
      label: "The 15 NOIRLab Source Catalog DR2 detections that orbit is fitted to (the catalogue's positions, not ours)"
    - path: findings/code/nscn-v3x-0065/orbit_13_positions_one_season.json
      label: "Fit of the 13 image positions alone, with the range of orbits one season allows"
    - path: findings/code/nscn-v3x-0065/exposures.csv
      label: "The exposures: the 13 image positions and the 15 catalogue detections, with band, programme, PI and observers"
    - path: findings/code/nscn-v3x-0065/acknowledgements.md
      label: "Acknowledgement texts of NOIRLab, DECam/DES, CTIO, Data Lab, NSC, Gaia, Legacy Surveys"
  repo: null
  data_inputs: "DECam InstCal CCDs of February 2019 with their data-quality masks, as served by the Legacy Surveys DR10 image service; NOIRLab Source Catalog DR2 detections 2017–2019 (the orbit); Gaia DR3 as reference stars; Legacy Surveys DR10 and Pan-STARRS1 DR2 catalogues for fixed sources"
credit:
  observed_by: "Archival DECam exposures on the Blanco 4-m telescope at Cerro Tololo (W84). Image positions: programme 2019A-0305 (PI Drlica-Wagner; observers in the headers: Keith Bechtol, Mitch McNanna, Sid Mau, Douglas Tucker, Clara Martinez-Vasquez). Catalogue detections of the orbit also from 2014B-0404 (PI Schlegel) and 2017A-0060 (PI Crnojevic)"
  measured_by: "AI agent sessions directed by the poster: one linked the catalogue detections, a second fitted the orbit and found the body in images, a third measured the 13 positions blind, a fourth measured them again blind"
  found_by: "Sergiy Usatyuk (@Rasbora1337), with AI agent sessions under the poster's direction. Found earlier, by his dated account, and independently by Gioele Cerati as GCS0048"
data:
  survey: "DECam single exposures (InstCal CCDs) of programme 2019A-0305, February 2019; detections from NOIRLab Source Catalog DR2, 2017–2019"
  release: "Public archive data as served in December 2026"
  usage_rules: "Public archival data; credit to the observing programmes and their PIs, NSF NOIRLab, CTIO, the DES collaboration that built DECam and the Legacy Surveys (acknowledgements below)"
known_check:
  date: "2026-12-14"
  sources:
    - "MPC files of 2026-12-14 15:12 UTC, read whole: MPCORB.DAT and DAILY.DAT (1,599,614 orbits) followed to the 13 observation times and to 2026-12-14: no orbit within 2′ of the body at any of them. The Isolated Tracklet File (8,895,975 observations read), 2000–2027, along the body's track: none within max(30″, 5σ), the nearest 271″ away. All 932 principal designations of 2025 to March 2026 in the MPC's identification file (as served, last changed 2026-06-03) have orbits in those files, so all were in that screen; a later designation without a published orbit could not be searched. The same search on the MPC files of 2026-12-14 04:05 UTC found the same."
    - "JPL sb_ident and MPChecker, read-only, at the body's place on 2019-02-09 and 2019-02-25 (1σ 0.03–0.04″) and on 2026-12-14 at 15:00 UTC (1σ 5.2″ × 1.0″), asked again on 2026-12-14 at about 15:15 UTC: nothing within 2′. The nearest are main-belt asteroids: (294793) 2008 CX70 at 186″ (2019-02-09), 2025 NN405 at 151″ (2019-02-25, JPL's orbit) and (410225) 2007 SN15 at 132″ (2026-12-14, a 2.38 au), the only object within 2.5′. Asked first at about 06:25 UTC the same day: the same at the 2019 places."
    - "Skydex findings, read whole at commit 6811e07d (2026-12-14 15:04 UTC), and the public lists cited by Skydex entries, matched by a separate session (Skydex commit 14e750e3, 2026-12-14 02:21 UTC): the body is in none of them."
    - "Gioele Cerati's follow-up to this entry, posted 2026-12-15: the body is GCS0048 of his own search, which had not been public. He gives no positions; he finds four of his five on exposures of our file, 0.04–0.07″ from ours, and the fifth on 2019-02-16. None of the 464 bodies in his public Skydex catalogue, read 2026-12-16, is this one."
  result: "No catalogued or reported object found at the body's places. Not searchable: a 2025–2026 designation that has no published orbit yet, and lists that publish no positions."
reported_to: "Minor Planet Center, 2026-12-14 15:33:19 UTC, submission 2026-12-14T15:33:19.531_0000CPN0 (accepted for processing; trkSub n3ac, station W84): the 13 attached positions, submitted by the poster before this entry was posted. No other position of this body has been sent to the MPC or to anyone else."
---

## Evidence

A faint moving source in public DECam exposures at Cerro Tololo (MPC code W84), 13 positions on four nights of
February 2019: 2019-02-08 (3), 2019-02-09 (5), 2019-02-10 (2) and 2019-02-25 (3). Over those 17 days it moves about 3″
per hour, as a body beyond Neptune does near opposition.

How it came to light, and who checked what (each an AI agent session; dates UTC):

1. **The link** (2026-12-11). A search of the NOIRLab Source Catalog DR2 linked 15 detections on 8 nights into one
   track: 2017-04-25, 2018-03-19 and six nights from 2019-02-08 to 2019-02-26.
2. **The orbit and a first look in images** (2026-12-12 and 13). A separate session fitted one orbit to the 15
   detections: heliocentric a 44.93 au, e 0.102, i 13.58°. It then found the body in 7 exposures that the catalogue
   link did not use.
3. **The 13 positions** (2026-12-13 to 14). A third session searched every public archive it could reach, measured the
   body blind under rules fixed beforehand, and prepared the 13 positions as an ADES file (attached).
4. **A second blind measurement** (2026-12-14). A fourth session measured all 13 exposures again before it opened the
   file, then compared line by line: every line confirmed. `check_positions.csv` holds both measurements side by side. It then measured all 13 again with two other measuring codes: every line confirmed by a second method (`second_method.csv`).

The four pictures, one per night, are 15″ across, north up, east left, with the body at the centre. Each is cut from
the exposure of that night with the highest S/N. On 2019-02-10 the brighter source 2.5″ south of the body is a
background galaxy (Legacy Surveys DR10, g 23.2).

## Measured

- **Positions.** Each exposure is measured on its own: an elliptical Moffat PSF fitted to the stars of the CCD, a
  plate solution on 22–85 Gaia DR3 stars, and the body fitted with that PSF. Uncertainties are 0.05–0.12″ per
  coordinate as measured. The ADES file states 1.85 times that (0.098–0.23″), a deliberately cautious scale.
- **Times.** Shutter opening (header OPENSHUT) plus half the 300 s exposure plus 0.525 s, as written in the file's
  header.
- **The second measurement.** It first ran the same measuring code as the third session on the same CCDs: a
  reproduction, agreeing within 0.002″ on every line (the file's rounding). It then measured all 13 again by a
  second method, under a rule fixed beforehand (|z| ≤ 3 in both coordinates and an offset ≤ 0.25″): the code
  of step 2 (a circular Gaussian PSF on its own Gaia plate) for 12 lines, and a windowed centroid on its own
  plate for the line of 2019-02-08 05:59 UTC, 62 px from the CCD's edge, where the code of step 2 refuses a
  plate with stars in only two quadrants. Every line is confirmed: second method minus file is at most
  0.07″ in either coordinate on any line (`second_method.csv`). All of these read the same CCDs, so they test
  the measuring, not the pixels. What the code
  is worth at this brightness comes from that session's own test: 7 catalogued minor planets in CCDs of the same nights against
  JPL's positions, and sources measured repeatedly at the body's own brightness. These gave an error scale of
  1.03, so the measured uncertainties are honest and the file's are cautious.
  - The session of step 2 used different code and differently processed files. Of the 13 lines it accepted 10
    under its own rules, and on those 10 it agrees within 0.1″ (0.45σ).
- **Not a fixed source.** Every one of the 13 places is blank in 2 to 12 exposures of other dates (forced S/N under
  3). No Gaia DR3 or Legacy Surveys DR10 source within two seeing widths is brighter than the body plus 1.5 mag.
- **One body.** The 13 positions fit one orbit with χ² 28.8 for 20 degrees of freedom. Fitted without any one night,
  the others predict that night within 2.7 in d² (13.8 would mean "off").
- **Orbit.** The 13 positions alone are one 17-day season, and that does not fix an orbit. At Δχ² ≤ 9 the distance
  from Earth is 42–54 au, but e anywhere from 0.01 to 0.999 fits.
  - The orbit fitted to the 15 catalogue detections of 2017–2019 (epoch 2019-02-09 TDB) passes through the 13 image
    positions as it stands: χ² 32.7 for 26 numbers, not refitted, 3.9 above the 13 positions' own best fit. Its
    elements:

| elements | a (au) | e | i (°) | q (au) |
|---|---|---|---|---|
| barycentric | 45.006 | 0.1039 | 13.586 | 40.33 |
| heliocentric osculating (1σ) | 44.934 ± 0.008 | 0.1020 ± 0.0007 | 13.5817 ± 0.0006 | 40.35 ± 0.03 |

  The viewer draws the heliocentric osculating orbit.
- **The file.** The Minor Planet Center's own validator (IAU ADES tools, run offline) accepts the attached file:
  "submit is OK".

## Inferred

- **Beyond Neptune.** On the orbit of the catalogue detections, a hot classical Kuiper-belt orbit, about 47 au from
  the Sun in 2019. The image positions alone say only that it is 42–54 au from Earth.
- **Uncatalogued is not new.** Whether it is a new object is for the Minor Planet Center to say.

## Confidence

- **One season in images.** The images show the body only in February 2019. The 2017 and 2018 nights of the orbit rest
  on one catalogue detection each, which no image has confirmed. If either were not this body, the orbit would be much
  less certain. The 13 positions agree with that orbit, but they cannot test it alone.
- **Faint.** S/N 8.2–11.4. One exposure (2019-02-09 06:52 UTC) shows a core narrower than the stars' (width ratio
  0.72). With its brightest pixel left out, the ratio is 0.75 and the position moves 0.02″. That line is kept.
- **Same programme, same nights.** The image positions and the 2019 catalogue detections come from exposures of the
  same programme, often minutes apart. They are independent exposures, not an independent telescope.
- **Not new, only uncatalogued.** Nothing at the Minor Planet Center matched on 2026-12-14. That says the body is not
  catalogued with a published orbit. Someone else had seen it: Gioele Cerati (next point).
- **Found independently by another searcher.** Gioele Cerati holds the body as GCS0048 from his own search of DECam images.
  He reports four of his five positions on exposures of our file (2019-02-08 and 02-09), 0.04–0.07″ from ours, and one
  orbit through his and ours. His positions are not public, so we have not repeated that comparison. His measuring is
  separate from ours; on those four exposures the pixels are the same.

## Left out

- Magnitudes: none is in the file, and none is claimed here.
- Three more exposures of the same nights in which the body shows at S/N 6.5–6.9 (2019-02-08 05:42, 2019-02-09 05:48
  and 06:32 UTC), under the S/N 7 the file requires. Two others: one with the body blended with a galaxy
  (2019-02-10 05:06), one with the body on masked pixels (2019-02-10 05:44).
- Found by the third session and not in this entry:
  - single positions on 2017-04-25, 2018-03-19, 2019-02-16 and 2019-02-26. The one of 2019-02-16 is the night Gioele Cerati
    also has. Measured again on 2026-12-16: S/N 9.4, 0.16″ from the orbit of the 13 positions alone (1σ of the position
    0.05″ per coordinate, of the orbit 0.24″ in RA and 0.15″ in Dec), with nothing at the place on other dates. It stays out of the file
    because it is a single position on its night;
  - a night of 2014-05-26 where the body sits on a faint catalogued source.

## Open questions

- Is the body in public images of other seasons? The third session could not reach 79 DECam exposures served only
  by NOIRLab's archive, among them some of 2016-01 and 2017-04-25.
- Does it already carry a 2025–2026 designation without a published orbit? The MPC's identification file as served on
  2026-12-14 was last changed on 2026-06-03 and lists designations to March 2026 only; none of those lacks an orbit.
- **What would settle it:** positions on further nights. At the next opposition, about 2027-02-27, the catalogue orbit
  puts it at RA 158.45°, Dec +6.03°, known to 5.1″ × 0.4″ (1σ). New nights there would test that orbit independently
  of the archive. Reported to the MPC, they would let the Center decide whether the body is known or new.

## Reproduce

Attached:
- the 13 positions (ADES PSV), byte for byte the file prepared for the Center;
- the second measurement of each line (`check_positions.csv`) and the second-method measurement of each line
  (`second_method.csv`);
- the 15 catalogue detections, the orbit fitted to them (state vector and covariance), and the one-season fit of the
  13 positions;
- `exposures.csv`, naming every exposure with its band, programme, PI and observers.

The CCDs are public: DECam InstCal CCDs of programme 2019A-0305, here as served by the Legacy Surveys DR10 image
service. The pictures are cut from those CCDs, centred on the body, resampled to north up and east left, with an
asinh stretch. The measuring code is not published with this entry.

AI disclosure: the link, the orbit fit, the image search, the measurements, the second measurement and the checks
were run by AI agent sessions directed by the poster. Each measuring session worked blind: it saw none of the earlier
positions until its own were committed.

## Credit and acknowledgements

**Dates of our finding** (UTC; commits of our working repository, which is not public).
- 2026-12-11 01:25 (37eac78e): the search listed the link among 564 unidentified links.
- 2026-12-12 16:49 (a1c9802f): it was singled out with six other links for an independent check.
- 2026-12-13 06:25 (ce18db5e): that session confirmed it in images.
- 2026-12-14 03:20 (bb49e92b): a third session's 13 positions.
- 2026-12-14 06:17 (b51d89f6): the second measurement of all 13.
- 2026-12-14 06:49 (4f182caa): all 13 measured again by a second method.

`discovered_date` is 2026-12-13, the day the body was first seen in images.

**Gioele Cerati's dates**, by his account: a possible link on 2026-11-14, confirmed in images on 2026-11-26, catalogued as
GCS0048 on 2026-12-05, made public on 2026-12-15. All but the last are before ours. He attached a timestamp proof; we
checked that it ties a list of files to Bitcoin blocks of 2026-12-05 (the first at 10:28 UTC). The list itself is not
public, so that GCS0048 is in it rests on his word, which we have no reason to doubt. This entry was the first public
post of the body, and its 13 positions are the only report of it to the Minor Planet Center that either of us made.

The positions come from archival exposures of the Dark Energy Camera (DECam) on the NSF Víctor M. Blanco 4-meter
Telescope at Cerro Tololo Inter-American Observatory (W84). They are NOIRLab programme 2019A-0305 (PI
Drlica-Wagner); the exposures' headers name the observers Keith Bechtol, Mitch McNanna, Sid Mau, Douglas Tucker and
Clara Martinez-Vasquez. The orbit's catalogue detections are from programmes 2014B-0404 (PI Schlegel), 2017A-0060
(PI Crnojevic) and 2019A-0305. The PI of 2017A-0060 is on no header held here; it is taken from NOIRLab's list
of the programmes approved for 2017A. `exposures.csv` gives each exposure with its programme and PI.

This research is based on data obtained from the Astro Data Archive at NSF NOIRLab, and used data from DECam, which
was constructed by the Dark Energy Survey (DES) collaboration. Raw DECam data were processed with the DECam Community
Pipeline (Valdes et al. 2014); the CCDs measured here were obtained through the Legacy Surveys DR10 image service.
The body was first linked in the NOIRLab Source Catalog DR2 (Nidever et al. 2021), served by the Astro Data Lab.
Reference stars: Gaia DR3 (ESA, Gaia DPAC). Fixed-source checks: Gaia DR3, Legacy Surveys DR10 and Pan-STARRS1 DR2.
Known-object check: the Minor Planet Center's files and MPChecker, and JPL's small-body identification service. The
providers' own acknowledgement texts, verbatim, are in the attached `acknowledgements.md`.

## Corrections

- 2026-12-14: first posting.
- 2026-12-16: Gioele Cerati's independent and, by his dated account, earlier finding of the same body (GCS0048) added, with credit
  and dates; the night of 2019-02-16 measured again; the summary row "MPC" said "not reported", which was wrong: the 13
  positions were submitted on 2026-12-14, as `reported_to` says. Attached files unchanged.
