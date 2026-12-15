---
id: subaru-decam-43-h476281
name: "H476281 and three other Subaru tracklets"
short_description: "Four Subaru tracks point to a possible 4∶3 resonance with Neptune"
subtitle: "A candidate link across two seasons with tentative earlier detections in Chile"
claim: "Four sets of Subaru observations fit one orbit near Neptune’s 4:3 resonance. Older DECam images provide a separate test of the proposed link."
claim_type: link of existing observations
status: candidate
kind: trans-neptunian-object-candidate
moving: true
discoverer: "Jackie Luo (@jackiehluo)"
discovered_date: "2026-12-14"
viewer: solar-orbit
coords:
  ra_deg: 34.614
  dec_deg: -4.2254444444
  epoch_mjd: 56922.46137
identifiers: ["H476281", "H496504", "H473897", "H494812"]
images:
  crosshair: false
  cutouts:
    - src: findings/assets/subaru-decam-43-h476281/motion.webp
      label: "Blanco DECam, November 3, 2013. Filtered r images after subtracting the static sky. The marks follow the Subaru prediction shifted by the same amount in each exposure."
    - src: findings/assets/subaru-decam-43-h476281/resonance.webp
      label: "Simulated 4:3 resonant angle. Shading covers 64 perturbations of the four-night orbit."
summary_rows:
  - label: "Subaru"
    value: "18 positions on four nights"
    dim: "409.97 days, 0.204″ RMS, all measurements kept"
  - label: "Earlier motion"
    value: "16.08″ in 3 h 59 min"
    dim: "Predicted displacement vector differs by 0.34″"
  - label: "Resonance test"
    value: "Candidate 4∶3 libration"
    dim: "64 variations stayed bounded for 10 million simulated years"
viewer_data:
  export_pill: "H476281 · candidate link · Subaru-only fit"
  el: {a: 36.52074264, e: 0.19273923, i: 19.43496844, node: 152.42591745, peri: 260.89612320, M0: 345.25499197, n: 0.00446575274, epoch: 2456920.5}
  obs_jd: [2456922.96137, 2456923.04196, 2456923.0623, 2456923.0923, 2456923.09771, 2456923.12294, 2456979.80489, 2456979.99284, 2456979.99519, 2456980.0175, 2457309.93951, 2457309.94713, 2457309.95472, 2457332.87386, 2457332.88463, 2457332.89531, 2457332.92505, 2457332.9322]
reproduce:
  command: python3 findings/code/subaru-decam-43-h476281/replay.py
  data_inputs: "MPC ITF snapshot of December 14, 2026. NOIRLab DECam program 2013B-0453 and a Legacy Surveys DR10 cutout. See receipts.json for URLs and hashes."
  files:
    - path: findings/code/subaru-decam-43-h476281/README.md
      label: Methods, limitations and reproduction
    - path: findings/code/subaru-decam-43-h476281/F.mpc
      label: 18 original Subaru records in MPC80 format
    - path: findings/code/subaru-decam-43-h476281/precovery.csv
      label: Two tentative DECam centroids in degrees at exposure midpoint
    - path: findings/code/subaru-decam-43-h476281/replay.py
      label: Orbit fitting, pixel checks and simulation entry point
    - path: findings/code/subaru-decam-43-h476281/forecast.csv
      label: Geocentric search positions with and without the 2013 pair
    - path: findings/code/subaru-decam-43-h476281/angles.csv
      label: Long-term resonance checks
credit:
  observed_by: "Subaru Hyper Suprime-Cam (T09) and CTIO Blanco DECam (W84, program 2013B-0453)"
  measured_by: "Original Subaru observers and COIAS contributors as represented in the MPC ITF. DECam candidate centroids measured here from NOIRLab images."
  found_by: "Proposed association, archive test and dynamical interpretation by Jackie Luo with OpenAI Codex"
data:
  survey: "MPC Isolated Tracklet File, NOIRLab Astro Data Archive and DESI Legacy Imaging Surveys"
  release: "Public calibrated DECam images and DR10 coadds"
  usage_rules: "Preserve survey and contributor credit. See linked acknowledgments in the methods."
known_check:
  date: "2026-12-14"
  sources: ["MPC ITF, MPCORB, CometEls and UnnObs", "JPL SBDB orbital elements", "Skydex and the 457-entry GCT catalog"]
  result: "No credible identification found. Coverage and priority limitations are described below."
reported_to: "not yet"
---

## Evidence

The four labels H476281, H496504, H473897 and H494812 refer to short sequences that were already measured and reported. I propose that they trace one body. The observations were made on September 22 and November 18, 2014 and October 14 and November 6, 2015. The original labels and all 18 positions are preserved. The orbital viewer uses only those positions.

Two orbit solvers agreed to 0.001 arcsecond in the overall RMS residual. The object was about 29.83 AU from the Sun in September 2014. The estimated perihelion was 29.48 AU. The first two nights constrain the orbit most strongly. With one entire night omitted in turn, prediction errors for the missing nights were 11.89, 9.10, 0.60 and 0.86 arcseconds RMS. These are retrospective tests.

## Measured

I used the Subaru fit to predict the path across DECam detector S12 on November 3, 2013. These public images predate the first Subaru position by about 323 days. The first and last r-band frames show weak peaks within the predicted search region. Their positions are offset from the nominal path by about 2.7 arcseconds in nearly the same direction. The source is absent at each location in the other frame. Its measured displacement was 16.08 arcseconds in 3.98 hours, compared with a prediction of 16.13 arcseconds. The vector error was 0.34 arcseconds.

I fixed the middle exposure’s expected position using the offset of the two endpoints before inspecting it. In exposure 250186 the filtered signal at that exact point was 4.42 times the robust background scatter. A local centroid fit lay 0.17 arcseconds from the prediction. All three locations were bright only at their expected times. The shared template and shared search design limit independence. This middle measurement remains outside both orbit fits.

I treat the 2013 positions as tentative. The endpoint peaks are each only about four times the empirical background scatter after template subtraction. Searching the local images in reverse gave no comparable pair. A weighted fit that includes the two endpoints spans 733.36 days and gives 0.220 arcseconds unweighted RMS. It leaves the interpretation of the Subaru measurements essentially unchanged.

## Inferred

The proposed body would orbit the Sun about three times while Neptune orbits four times. A characteristic angle, 4λ − 3λₙ − ϖ, stayed between 122° and 236° in a ten-million-year integration of the Subaru fit. Here λ is mean longitude and ϖ is longitude of perihelion. When that angle oscillates around 180°, conjunctions with Neptune tend to occur away from the small body's perihelion. This could help explain how a body whose distance from the Sun overlaps Neptune’s can persist. [Other members of this resonance are known](https://arxiv.org/abs/1205.7065).

The angle stayed bounded in 64 perturbed Subaru solutions and 32 variations of the extended solution. Dropping the first Subaru night led to circulation in one long integration. These tests support a provisional classification. They do not establish permanent stability or the probability of capture.

## Open questions

I judge the four-night link to be more than 99% likely to represent one real body. This is a scientific judgment about the link alone. That judgment combines the fit, the comparison against all ways to split the nights between objects and the earlier image evidence. The model weights are conditional on the assumed population and astrometric errors. They do not calibrate survey-wide discovery odds.

I found no credible identification in the catalogs checked. The nearest nominal distant objects in numerical MPCORB and JPL screens were over 980 arcseconds away. The closest orbital plane in Gioele Cerati’s Skydex catalog differs by 0.41° and has a semimajor axis of 40.59 AU. The local Skydex proximity check flagged [HSC-SXDS-26917](https://skydex.org/subaru-hsc-sxds-p26917-tno). Propagating our Subaru-only orbit to that object’s stated epoch, MJD 57305.454158, puts them 2,815 arcseconds apart as viewed from Subaru. Their fitted semimajor axes also differ by more than 10 AU. The live JPL field requests timed out. I could read only the abstract of [a 2021 thesis on 43 HSC candidates](https://ir.lib.ncu.edu.tw/handle/987654321/84897). An earlier association, an uncertain catalog orbit or an unpublished submission could still surface. I claim no discovery priority.

A new observation in another season would test the association and resonance. The two ephemerides give different search centers. Their listed uncertainties describe the assumed error model and may underestimate systematic shifts.
