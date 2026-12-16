---
id: astral-1
name: Astral 1 (A1) — An asteroid candidate in the inner main belt
short_description: We linked 41 observations spanning nearly 22 years to one asteroid.
claim: We propose that one asteroid accounts for ten isolated tracks reported to the Minor Planet Center and six
  earlier detections in Canada–France–Hawaii Telescope images.
claim_type: link
kind: Main-belt asteroid candidate
moving: true
discoverer: Aaron Ng (@aaronn)
discovered_date: '2026-12-11'
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/astral-1/764630.png
    label: CFHT MegaPrime i · 4 October 2004 · 06:52:42 UTC · 764630
    crosshair:
    - 0.6866539355205039
    - 0.39074210813525057
  - src: findings/assets/astral-1/764646.png
    label: CFHT MegaPrime i · 4 October 2004 · 08:08:41 UTC · 764646
    crosshair:
    - 0.5039314262581082
    - 0.5012816808493759
  - src: findings/assets/astral-1/764662.png
    label: CFHT MegaPrime i · 4 October 2004 · 09:25:41 UTC · 764662
    crosshair:
    - 0.3133460644832674
    - 0.6092578918647494
  cutout_label: CFHT Legacy Survey · 4 October 2004
  fov_arcsec: 52
  scale_label: 52″ across · North up, east left
coords:
  ra_deg: 317.17043818962236
  dec_deg: -16.598757699985786
  epoch_mjd: 53282.28659943305
identifiers:
- P10a9n3
- P10H8E3
- ZH90CE2
- P10S3O9
- P21uPJ5
- P21v1So
- P226QJ8
- P227JD3
- C1M0HMP
- LA10939
summary_rows:
- label: MPC observations
  value: 35 positions on ten nights
- label: CFHT recovery
  value: Six positions on two nights
- label: Span
  value: 4 October 2004 – 11 July 2026
- label: Combined RMS
  value: 0.221″
- label: Orbital period
  value: 3.68 years
viewer_data:
  el:
    a: 2.383381428620209
    e: 0.09056611058866673
    i: 6.462254641636108
    node: 153.69077264983235
    peri: 84.85408308217445
    M0: 47.146907600927356
    epoch: 2461200.5
    n: 0.2678636284348201
  obs_jd:
  - 2453282.786599433
  - 2453282.8393651256
  - 2453282.892841314
  - 2453291.728274856
  - 2453291.7787182485
  - 2453291.8465257604
  - 2456714.85851
  - 2456714.87042
  - 2456714.88234
  - 2458195.97664
  - 2458195.98846
  - 2458196.00036
  - 2458196.01227
  - 2458229.80316
  - 2458229.80831
  - 2458229.81347
  - 2458229.81864
  - 2458752.89364
  - 2458752.90649
  - 2458752.93223
  - 2459750.856122
  - 2459750.870613
  - 2459750.883477
  - 2459750.896289
  - 2459758.837372
  - 2459758.847584
  - 2459758.857795
  - 2460728.82966
  - 2460728.853082
  - 2460728.864837
  - 2460737.788353
  - 2460737.799792
  - 2460737.811253
  - 2460737.822774
  - 2461212.898232
  - 2461212.903816
  - 2461212.909402
  - 2461212.914986
  - 2461232.84591
  - 2461232.88842
  - 2461232.92935
reproduce:
  command: python3 findings/code/astral-1/verify.py
  files:
  - path: findings/code/astral-1/itf.mpc
    label: Original 80-column MPC records for the ten tracks.
  - path: findings/code/astral-1/positions.csv
    label: All 41 positions, including both estimates for each CFHT exposure.
  - path: findings/code/astral-1/orbit.json
    label: Orbital elements and formal uncertainties for the 35- and 41-position fits at MJD 61200.0 TDB.
  - path: findings/code/astral-1/forecast.csv
    label: Prediction errors for all 14 withheld observations under three fits.
  - path: findings/code/astral-1/stations.txt
    label: MPC observatory constants for the six sites.
  - path: findings/code/astral-1/vesta.csv
    label: Vesta family comparisons for 48 variations of the earlier orbit analysis.
  - path: findings/code/astral-1/verify.py
    label: Check the observations and tables using the Python standard library.
  - path: findings/code/astral-1/refit.py
    label: Refit both orbits and repeat the four-night test using the JPL ephemerides.
  - path: findings/code/astral-1/README.md
    label: Methods, data sources, software versions and reproduction instructions.
  data_inputs: MPC Isolated Tracklet File (December 2026), CFHT program 04BL06 (764630, 764646, 764662, 765410,
    765426, 765445) and JPL DE440 and SB441 ephemerides.
credit:
  observed_by: Pan-STARRS 1 and 2 (F51, F52), Mount Lemmon (G96), Kitt Peak–Bok (V00), Lowell Discovery Telescope
    (G37) and CFHT Legacy Survey (T14, 04BL06)
  measured_by: The reporting surveys measured the 35 MPC positions. Aaron Ng measured the six CFHT positions against
    Gaia DR3.
  found_by: Aaron Ng · linkage of the ten tracks and recovery in the CFHT archive
data:
  survey: MPC Isolated Tracklet File, CFHT Legacy Survey and Zwicky Transient Facility
  release: 2004 MegaPrime i-band images and 2014–2026 ground-based astrometry
  usage_rules: Retain the survey, instrument and archive credits in the accompanying README. The original tracklet
    identifiers belong to their reporting surveys.
known_check:
  date: '2026-12-14'
  sources:
  - MPC Isolated Tracklet File
  - MPC published observations through 14 April 2026
  - MPCORB
  - JPL small-body orbit catalog
  result: No cataloged orbit accounted for all twelve nights. We screened 1,599,614 MPC orbits and 1,599,329 JPL
    orbits. The two catalogs share observations, and the comparison used nominal orbits.
reported_to: The MPC received the proposed linkage on 13 December 2026 and six CFHT positions on 14 December.
  The identification remains unconfirmed.
---

## Evidence

In the first of these three photographs, a faint point of light sits just to the left of a bright pair of stars. Over the next two and a half hours it moves down and to the left. We think the Canada–France–Hawaii Telescope (CFHT) photographed the same asteroid that five other observatories recorded on ten nights between 2014 and 2026.

Our search for the asteroid we call Astral 1 (A1) began with four Zwicky Transient Facility images from February 2025. Its motion led us to ten short tracks that the Minor Planet Center (MPC) listed separately. Once we found an orbit that fit all 35 positions, we could trace it back to the three CFHT photographs from 4 October 2004 and three more taken nine days later.

A1 would have circled the Sun more than twice between those photographs and the first MPC sighting in 2014. Over that span even a small error in its orbital period would have shifted the predicted position, yet we found a source within 0.4″ of the prediction in all six images.

To see how much those photographs improved our estimate of the orbit, we set aside all 14 positions from 2025 and 2026 and tried to predict them with and without the 2004 measurements.

**Adding the 2004 observations improved all 14 predictions.** Our smallest error without them was 1.043″, nearly four times our largest error with them (0.273″).

| Observations used to fit the orbit | Positions fitted | RMS error on the 14 withheld positions |
| --- | ---: | ---: |
| 2014–2022 alone | 21 | 3.221″ |
| With both nights in 2004 | 27 | 0.155″ |
| With both nights, omitting one blurred image | 26 | 0.162″ |

Each error is the angular distance between a prediction and the observed position. The table gives the root mean square (RMS) of those distances in arcseconds.

## Measured

The marks on the three images show where the ten-night orbit placed A1 on 4 October 2004. We measured 21.51″ of motion, almost exactly the 21.47″ we expected. For the second field on 13 October, the orbit predicted 45.67″ of motion and we measured 45.61″.

On each night, two groups of three detections matched the predicted motion to within 1″, but only one also placed all three detections within 1″ of their predicted positions. We measured the positions against Gaia DR3 and estimated the errors by placing artificial moving sources in each image. The 68th percentile of the recovery error ranged from 0.039″ to 0.301″ across the six images.

## Inferred

With the four withheld nights restored, one orbit fits all 41 positions with an RMS separation of 0.221″. We estimate that A1 takes 3.68 years to circle the Sun, about 18 days longer than Vesta. Their orbits also have a similar shape and tilt, which led us to wonder whether A1 could be a fragment of Vesta.

Impacts on Vesta scattered pieces of its surface into orbits around the Sun. To see whether A1 travels with those fragments, we compared the long-term properties of its orbit with those of known family members. All 48 variations of our calculation linked A1 to the Vesta family at the [published threshold of 35 m/s](https://doi.org/10.3847/1538-4365/ae4bd4).

The 48 variations share observations and all predate the CFHT recovery. When we tried the same method on 36 nearby asteroids, it agreed with the published classification for 33 of them. We would like to know whether A1 also shares Vesta’s surface minerals, but the signal in the available SPHEREx data was too weak to tell.

## Confidence

We think all twelve nights trace one asteroid. The main limitation of the prediction test is that we already knew which fields to search from the orbit fitted to all ten MPC tracks. To see whether the six detections still stood out, we located peaks in each image before comparing possible tracks with the shorter 2014–2022 orbit. That orbit missed by about 5″ in 2004, but the same three detections on each night still came closest to its predictions.

We found no cataloged asteroid that accounted for all twelve nights. The closest alternative in both the MPC and JPL orbit catalogs, (671045) 2014 ED233, came within about 41″ on one night but missed by at least 3,372″ on the other nine. Both catalogs draw on many of the same observations, and a poorly constrained orbit can deviate from its predicted path.

Astral 1 is our working name. The MPC has received both the proposed identification and the six CFHT positions. The identification remains unconfirmed.

## Left out

We left the Zwicky Transient Facility positions out of these orbit fits so we could test the linkage without the measurements that led us to it. We kept the blurred CFHT exposure 765426 in the final fit. The last row of the table shows how little the prediction error changed when we omitted it.

## Open questions

We would particularly welcome an independent reduction of the six CFHT images or a sighting from before October 2004. The longer arc also gives us a way to revisit the Vesta comparison using the 41-position orbit.

## Reproduce

Run `python3 findings/code/astral-1/verify.py` from the repository root to check the original MPC records and the comparison tables. The accompanying `README.md` explains how to fit both orbits and repeat the prediction test from the measured positions.

We used AI assistance to develop the search software, measure positions, fit the orbit and prepare this report.

[Full paper · An Unidentified Asteroid in the Main Belt](https://aaronn.substack.com/p/an-unidentified-asteroid-in-the-main) · [CFHT Legacy Survey](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/cfhtls.html) · [MPC Isolated Tracklet File](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz)

## Corrections

None at first posting.
