---
id: decam-cfht-f6-ak5379
name: "F6 = AK5379"
short_description: "A Kuiper belt body in public DECam stacks of 2019 and 2021, linked to an unlinked CFHT tracklet of 2005"
subtitle: "Candidate · stacked DECam images of 2019 and 2021, CFHT images of 2005 and 2016 · 47.04 au, 41 au away"
claim: "A slow body found by adding up public DECam images of July 2019 along possible motions, followed to 2019 August 28 and 29 and to 2021 September 12, is the tracklet AK5379 that a CFHT survey reported in 2005 and that is still in the Minor Planet Center's Isolated Tracklet File: one orbit (a 47.04 au, e 0.183, i 2.2°) fits all nights, and three CFHT images of 2016 picked by that orbit show it; candidate: not linked or designated by the Minor Planet Center."
claim_type: discovery in archival images, and link of an unlinked tracklet
status: candidate
kind: trans-neptunian-object-candidate
moving: true
discoverer: "Sergiy Usatyuk (@Rasbora1337)"
discovered_date: "2026-12-16"
viewer: sky-cutout
identifiers:
  - "AK5379 (tracklet of station 568, 2005-06-29, in the MPC's Isolated Tracklet File)"
  - "F6 (working name; trkSub f6oc19 in the attached ADES file)"
coords:
  ra_deg: 307.844230
  dec_deg: -19.742925
  epoch_mjd: 58724.108866
images:
  cutouts:
  - src: findings/assets/decam-cfht-f6-ak5379/2005-06-29_cfht_r_sum3.webp
    label: "2005-06-29 · CFHT r · 3 images added along the motion (stars triple) · S/N 4.4–5.8 in each"
    crosshair: [0.5, 0.5]
  - src: findings/assets/decam-cfht-f6-ak5379/2016-07-05_cfht_gri_sum3.webp
    label: "2016-07-05 · CFHT gri · 3 × 40 s added at the places the orbit gave · S/N 8.6"
    crosshair: [0.5, 0.5]
  - src: findings/assets/decam-cfht-f6-ak5379/2022-2023_decam_same_place_as_2016.webp
    label: "2022 and 2023 · DECam VR, r · the same spot of sky as in 2016: nothing there"
    crosshair: [0.5, 0.5]
  - src: findings/assets/decam-cfht-f6-ak5379/2019-07-08_decam_vr_66_along_motion.webp
    label: "2019-07-08 · DECam VR · 66 images of 120 s added along the motion · S/N 16.6"
    crosshair: [0.5, 0.5]
  - src: findings/assets/decam-cfht-f6-ak5379/2019-08-28_decam_vr_single_120s.webp
    label: "2019-08-28 · DECam VR · one image of 120 s · flat grey: off the chip"
    crosshair: [0.5, 0.5]
  - src: findings/assets/decam-cfht-f6-ak5379/2019-08-28_decam_vr_42_along_motion.webp
    label: "2019-08-28 · DECam VR · 42 images added along the motion · S/N 56"
    crosshair: [0.5, 0.5]
  - src: findings/assets/decam-cfht-f6-ak5379/2021-09-12_decam_vr_45_along_motion.webp
    label: "2021-09-12 · DECam VR · 45 images of 120 s added along the motion · S/N 10.3"
    crosshair: [0.5, 0.5]
  fov_arcsec: 20
  scale_label: "20″ · north up, east left"
summary_rows:
  - label: orbit
    value: "a 47.040 ± 0.003 au"
    dim: "e 0.183 · i 2.21° · q 38.43 au · formal errors · chi² 18.5 for 26 numbers less 6"
  - label: nights
    value: "8, from 2005 to 2021"
    dim: "2005, 2016, five in 2019, one in 2021"
  - label: brightness
    value: "VR about 24.2 in August 2019"
    dim: "r 23.4 ± 0.1 in 2005: 0.6 brighter than expected, unexplained"
  - label: first
    value: "CFHT, 2005"
    dim: "tracklet AK5379, reported to the MPC by the survey that took the images; unlinked in the file of 2026-12-16"
  - label: MPC
    value: "positions submitted 2026-12-17"
    dim: "the 53 attached DECam positions (UTC date); not processed yet; the link to AK5379 not proposed yet"
viewer_data:
  export_pill: "Candidate · DECam stacks 2019, 2021 + CFHT 2005, 2016"
reproduce:
  command: null
  files:
    - path: findings/code/decam-cfht-f6-ak5379/places_by_night.csv
      label: "One place for each of the 8 nights, with error and signal"
    - path: findings/code/decam-cfht-f6-ak5379/f6_2019_2021.psv
      label: "ADES (PSV): 45 positions in single DECam images, 8 in stacks marked K; names in the header are placeholders"
    - path: findings/code/decam-cfht-f6-ak5379/f6_2019_2021.xml
      label: "The same positions as ADES XML"
    - path: findings/code/decam-cfht-f6-ak5379/exposures.csv
      label: "The archive's names of the DECam exposures behind every position"
    - path: findings/code/decam-cfht-f6-ak5379/orbit.json
      label: "The orbit: elements, state vector, errors"
    - path: findings/code/decam-cfht-f6-ak5379/acknowledgements.md
      label: "Acknowledgement texts of NOIRLab, DECam, CFHT and Gaia"
  repo: null
  data_inputs: "NOIRLab Astro Data Archive: DECam InstCal images of programme 2019A-0337. Canadian Astronomy Data Centre: CFHT MegaCam exposures 800729, 800743, 800757 (2005) and 1943459, 1943460, 1943461 (2016)"
credit:
  observed_by: "2005: CFHT's queue observing team, for the CFHT Legacy Survey (Very Wide). 2016: CFHT's queue observing team, for run 16AD81 (PI R. Wainscoat). 2019 and 2021: Blanco 4-m telescope with DECam, programme 2019A-0337 (PI D. Trilling, the DEEP survey); observers J. Pena (July 2019), C. Trujillo (August 2019), S. Sheppard (September 2021)"
  measured_by: "2005: the survey that reported AK5379; measured again here. All other nights: AI agent sessions directed by the poster"
  found_by: "AK5379: the survey of 2005. The stacks, the link and the images of 2016: AI agent sessions directed by the poster"
data:
  survey: "DECam (programme 2019A-0337) and CFHT MegaCam public archive images"
  release: "DECam Community Pipeline InstCal; CFHT Elixir-processed images"
  usage_rules: "Public archive data; acknowledgements required (acknowledgements.md)"
known_check:
  date: "2026-12-16"
  sources:
    - "MPCORB of 2026-12-14: 8,523 distant orbits, each compared with the body on dates when it was really observed: the nearest is 2019 QA136, 1,647″ away and on another orbit. Ten catalogued distant bodies put in its place as a control were all found"
    - "The same file at the place of AK5379 on 2005-06-29: 1,599,610 orbits; the only slow ones within 30′ are three bodies known for 2 to 4 months of 2025, which stood degrees from this one in 2025"
    - "MPC Isolated Tracklet File of 2026-12-16 (8,936,226 lines): AK5379 is there, unlinked; no other slow tracklet fits the orbit"
    - "Skydex, local copy of the repository of 2026-12-16 19:31 UTC (commit c431f3a7, 1,261 findings files): nothing near the body at the dates given"
    - "494 bodies from DECam archive images (Huang et al., positions as released, copy of 2026-12-16): C538 passes 42″ away on 2019-08-28 but stood 183″ away in July: another body"
  result: "Not found in these lists. The team that took the images of 2019 and 2021 may hold the body unpublished. No online service was asked, so as not to give the place away."
reported_to: "Minor Planet Center: the 53 attached DECam positions of 2019 and 2021 were submitted by the poster on 2026-12-17 UTC (submission 2026-12-17T03:56:11.202_0000CQBb), a few minutes after this entry was first posted. Not processed or designated. The link to AK5379 is named there and has not been proposed formally."
---

## Evidence

The body was found by adding up public DECam images of two nights of July 2019 along all motions that a distant body can have. It was then followed:

| Night | Images | Signal to noise |
| --- | --- | --- |
| 2005-06-29 | CFHT, r, three single images: the tracklet AK5379 | 5.2, 4.4, 5.8 |
| 2016-07-05 | CFHT, gri, three of 40 s, added | 8.6 |
| 2019-07-06, 07-07, 07-08 | DECam, VR, added along the motion | 9, 11, 17 |
| 2019-08-28 | DECam, VR, 42 single images of 120 s | 6 to 11 in each, 56 together |
| 2019-08-29 | DECam, VR, three single images; 11 added | 9 to 11 in each, 14 together |
| 2021-09-12 | DECam, VR, 45 of 120 s, added along the motion | 10 |

**One orbit fits all eight nights** (chi² 18.5 for 26 numbers less 6).

**The test that could have failed.** The orbit from 2005, 2019 and 2021 was used to pick three CFHT images of July 2016. The limits were written down before the images were fetched. A source stands 0.19″ from the computed place, and nothing is
there in DECam images of 2022 and 2023 that reach deeper.

The pictures are 20″ across, north up, east left. In the first, the three images are shifted along the body's motion, so every star appears three times and the body once.

## Measured

- **Places** against Gaia DR3, with stars carried back to the date by their proper motions: `places_by_night.csv`. Errors 0.03″ to 0.17″.
- **In 2005** AK5379 is the only evenly moving point on the whole chip that shows in all three images. With the images in wrong order there is none.
- **Two codes.** The nights of July 2019 and the orbit were checked by separate AI sessions with different programs; the two orbits put the body within 0.1″ of each other from 2005 to 2021.
- **Chance.** A slow tracklet of the Isolated Tracklet File fits the orbit of 2019 and 2021 by accident 0.003 times. It fits 2019 alone 1.5 times, so the night of 2021 is needed for the link.

## Inferred

- **Orbit:** semi-major axis 47.040 ± 0.003 au, eccentricity 0.183, inclination 2.21°, nearest to the Sun 38.43 au: the main Kuiper belt. The body was 41.1 au from the Sun in August 2019. The errors are formal.
- **Not in the catalogues searched** does not mean new. That is for the Minor Planet Center to say.

## Confidence

- **Sure:** something moves there in the images of August 2019: 42 single images of one night show it.
- **Nearly sure:** 2005, 2016, 2019 and 2021 are the same body. The place agrees to a fraction of an arcsecond in 2016, and without the 2005 tracklet the orbit puts the body within 3″ of it.
- **The night of 2021 is not proof alone.** Our search finds 64 % of artificial bodies of this brightness, and about 0.04 strangers are expected there.
- **Not explained:** in 2005 the body is 0.6 magnitudes brighter than in 2019 after allowing for distance, about five times the measuring error.

## Left out

- 2019 August 27: the body was just off the chip.
- 35 images of 2005 and 2021 to 2024 in which it is too faint to be seen singly. Their sum agrees with the orbit, but the limits set for them beforehand were narrowly missed.

## Open questions

- Does the DEEP team have this body already? **The survey's own team may hold it unpublished.**
- Why was it brighter in 2005?

## Reproduce

The exposures are named in `exposures.csv` and under `data_inputs`; all are public. The measuring code is not published with this entry.

AI disclosure: the search, the measurements, the orbit and the checks were made by AI agent sessions directed by the poster.

## Credit and acknowledgements

The images of 2019 and 2021 were taken for the DEEP survey (programme 2019A-0337, PI D. Trilling) by J. Pena, C. Trujillo and S. Sheppard. The tracklet of 2005 comes from the Very Wide part of the CFHT Legacy Survey, and the images of 2016 from a CFHT programme led by
R. Wainscoat; CFHT's queue observing team took both. The providers' texts are in `acknowledgements.md`.

## Corrections

- 2026-12-17: the positions were submitted to the Minor Planet Center after the first posting; the MPC row and `reported_to` say so.
