---
id: 2004-tz387-recovery
name: "2004 TZ387 after its Jupiter flyby"
short_description: "A candidate recovery more than an arcminute from the predicted position"
claim: "Eleven archived positions from 2016 and a faint DECam source in 2017 support a candidate recovery of the known Centaur 2004 TZ387 after its 2015 encounter with Jupiter."
claim_type: recovery
status: candidate
kind: centaur
moving: true
discoverer: "Jackie Luo (@jackiehluo)"
discovered_date: "2026-12-14"
viewer: solar-orbit
coords:
  ra_deg: 205.2520848143465
  dec_deg: -4.01943106121006
  epoch_mjd: 57844.30906768387
identifiers: ["2004 TZ387", "K04Tc7Z", "JPL 54259120", "W1Lml4", "/04Tc7Z"]
images:
  fov_arcsec: 9.694
  cutouts:
    - src: findings/assets/2004-tz387-recovery/april.webp
      label: "April 1, 2017. DECam r band after removing the static sky. The crosshair marks the prediction from observations through 2016."
      crosshair: [0.5, 0.5]
    - src: findings/assets/2004-tz387-recovery/reference.webp
      label: "The same field in a filtered median reference made from 52 other exposures. North up, east left."
      crosshair: [0.5, 0.5]
    - src: findings/assets/2004-tz387-recovery/other-nights.webp
      label: "Combined signal along the predicted path in March, May and July 2017. The April exposure is excluded."
      crosshair: [0.5, 0.5]
summary_rows:
  - label: "Archival positions"
    value: "11 on two nights in 2016"
    dim: "Pan-STARRS 1 and Cerro Paranal"
  - label: "DECam, April 2017"
    value: "0.115″ from the fitted prediction"
    dim: "Fixed-position signal-to-noise ratio of 6.17"
  - label: "Prediction shift"
    value: "62.85″"
    dim: "Relative to JPL Horizons solution 4 at Cerro Tololo"
viewer_data:
  export_pill: "2004 TZ387 · candidate recovery · April 2017 orbit"
  el: {a: 7.1490824276, e: 0.2563131734, i: 5.07687397, node: 117.32845125, peri: 17.62575426, M0: 42.66714107, n: 0.05156186498, epoch: 2457844.8098684438}
  obs_jd: [2457423.997544177, 2457424.009343177, 2457424.021183177, 2457569.485842168, 2457569.489786168, 2457569.493733168, 2457569.497689168, 2457569.503083168, 2457569.507041168, 2457569.510999168, 2457569.514958168, 2457844.8098684438]
credit:
  observed_by: "Original Spacewatch discovery at Kitt Peak (691) in 2004 and subsequent observers credited in the MPC records. Pan-STARRS 1 (F51), Cerro Paranal (309) and CTIO Blanco DECam (W84, program 2014B-0404)."
  measured_by: "Original MPC contributors for the 2004–2016 measurements. DECam photometry and candidate centroid measured here using DESI Legacy Imaging Surveys products."
  found_by: "Candidate post-encounter association, dynamical analysis and archive checks by Jackie Luo with OpenAI Codex. Priority for the 2016 association is unresolved."
data:
  survey: "MPC observations and Isolated Tracklet File, JPL SBDB and Horizons, NOIRLab, DESI Legacy Imaging Surveys"
  release: "DECam DR10 and DR9 cutouts, JPL orbit 4, DE421 and JUP365"
  usage_rules: "Public archival measurements and derived panels. Survey acknowledgments and MPC attribution in the accompanying methods."
known_check:
  date: "2026-12-14"
  sources: ["Minor Planet Center observations, ITF and MPCORB", "JPL SBDB and Horizons", "Skydex and IMCCE SkyBoT", "OpenAlex and Zenodo"]
  result: "Known Centaur. The assigned MPC arc and JPL solution end on December 12, 2012. No matching Skydex entry found. The 2016 association may have been attempted previously."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/2004-tz387-recovery/replay.py"
  data_inputs: "MPC 80-column observations, JPL vectors and DECam score maps are included. Use --images to retrieve the public exposures listed in inputs.json."
  files:
    - path: findings/code/2004-tz387-recovery/README.md
      label: "Methods, dependencies, data credits and limitations"
    - path: findings/code/2004-tz387-recovery/pre2015.mpc
      label: "51 assigned observations through 2012"
    - path: findings/code/2004-tz387-recovery/tracksF51.txt
      label: "February 2016 Pan-STARRS 1 astrometry"
    - path: findings/code/2004-tz387-recovery/tracks309.txt
      label: "June 2016 Cerro Paranal astrometry"
    - path: findings/code/2004-tz387-recovery/replay.py
      label: "Refit the orbit and rerun the image checks"
    - path: findings/code/2004-tz387-recovery/fields.csv
      label: "DECam exposure times and both position predictions"
    - path: findings/code/2004-tz387-recovery/april.csv
      label: "April 2017 photometry and centroid offsets"
    - path: findings/code/2004-tz387-recovery/model-comparison.csv
      label: "Gravity models and withheld-night tests"
    - path: findings/code/2004-tz387-recovery/reverse.csv
      label: "Predictions with both 2016 groups withheld"
    - path: findings/code/2004-tz387-recovery/scores.csv
      label: "Measurements for the predicted and shifted paths"
---

## Evidence

Spacewatch discovered 2004 TZ387 in 2004. The last positions assigned to it in the [Minor Planet Center](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/get-obs/) records precede a close approach to Jupiter in April 2015. The question is where to look for it afterward.

Fitting only the early observations with Jupiter represented by a single mass misses two groups of measurements in the MPC Isolated Tracklet File by about 32″ and 42″. Resolving the four Galilean moons and including Jupiter’s nonspherical gravity brings the mean offsets down to 1.01″ and 0.88″. Adding either 2016 night puts the other within 0.43″.

I then held the orbit fixed and tested it on DECam images. On April 1, 2017, a source appears within 0.115″ of the predicted position. A reference built from 52 other exposures shows no comparable central peak. A nearby source complicates the measurement. Varying the treatment of that neighbor and the fitting aperture gave offsets of 0.10–0.30″ and signal-to-noise ratios of 4.39–6.55.

Removing April leaves five weaker exposures across four nights. Their combined score at the prediction exceeded all 1,120 nearby shifted paths under both clipping and rank scoring. The March pair and the May–July group each beat all controls under clipping. One control matched or exceeded March under rank scoring. These comparisons were designed after inspecting the fields. The paths share pixels, so the count cannot be converted into a discovery probability.

## Measured

The February 5 Pan-STARRS group W1Lml4 has three positions. The June 29–30 Cerro Paranal group /04Tc7Z has eight. Both are supplied in their original format. DECam exposure 636035, CCD N31, has midpoint 2017 April 1 at 07:25:03.447886 UTC. Its fitted centroid is near RA 205.252085°, Dec −4.019431°. The fixed-position flux is 579 ± 94 in image units, approximately r = 23.32 ± 0.18 mag from statistical error alone. The fit used a tilted sky background. No pixels within five pixels of the prediction were flagged. The centroid sensitivity above matters more than the printed decimals.

## Inferred

Our prediction at Cerro Tololo differs from [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) solution 4 by 62.85″ at the April midpoint. The comparison concerns these two predictions. It does not establish which terms were used in JPL’s integration. If the association holds, the observed span extends by more than four years. The viewer shows the instantaneous April 2017 ellipse. The fitted trajectory through Jupiter’s encounter requires the numerical integration.

## Confidence

I judge the linkage promising. Removing both 2016 nights and fitting the early positions plus April predicts their means within 0.35″ and 0.38″ assuming 0.30″ error per April coordinate. That is an internal check because the April search used both nights.

A nominal screen of 1,599,614 MPCORB entries put the nearest other April prediction 134″ away. Short arcs, unknown objects and close encounters limit that screen. OpenAlex and Zenodo returned no hits for the designation, packed ID or tested coordinate pair. The Skydex checker returned 2004 TZ387 at 63.2″ and the next SkyBoT prediction, (882211) 2015 WU26, at 135.1″. It found no Gaia DR3 source within 15″. JPL’s identification service and NED timed out, arXiv requests timed out or were rate limited, and ExoFOP provided no usable moving-object check. I have no independent orbit reduction or blind pipeline calibration for this case.

## Left out

One November 17, 2012 outlier received negligible weight in the preferred fit. The all-record comparison is included. No 2017 image entered the forward orbit fit. The second April pointing missed the detector. The 2019 and 2023 checks were inconclusive. I claim no extension beyond 2017.

## Open questions

The June identifier resembles the packed designation K04Tc7Z. Was that association already considered or rejected? An independent remeasurement of the April pixels and a later sequence showing motion would be decisive. On September 21, 2027 at 00:00 UTC the fitted geocentric search center is roughly RA 2.882°, Dec −4.646°, about half a degree from the archived prediction. Recompute the topocentric position before observing.

## Reproduce

Run the command above after installing the included requirements. The default run refits the trajectory, checks predicted positions and recomputes the controls from the supplied measurements. The optional image run repeats the pixel measurements. Source URLs, hashes, force models and catalog-screen instructions are in the accompanying directory.

## Corrections

Initial candidate report. No independent confirmation or formal attribution of the additional observations yet.
