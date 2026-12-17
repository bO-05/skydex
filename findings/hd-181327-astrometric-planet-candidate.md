---
id: hd-181327-astrometric-planet-candidate
name: "HD 181327 astrometric planet candidate"
short_description: "AI-assisted (unreviewed): Gaia DR4 + Hipparcos hints at a ~2 M_Jup, ~5 yr planet inside HD 181327's disk"
claim: >-
  AI-assisted archival analysis (not yet peer-reviewed) of Gaia DR4 epoch astrometry and a frame-corrected
  1991 Hipparcos position favors a ~2 M_Jup companion on a ~5 yr, 3.2 AU orbit around the young debris-disk
  star HD 181327 over single-star motion, though no independent data confirm it yet.
claim_type: new candidate
status: candidate
kind: exoplanet-candidate
uat:
  - "Astrometric exoplanet detection"
  - "Extrasolar gaseous giant planets"
  - "Debris disks"
  - "Space astrometry"
moving: false

discoverer: "Joel K (@JoelKronander)"
github:
  - JoelKronander
discovered_date: "2026-12-09"

viewer: figure

images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/hd-181327-astrometric-planet-candidate/frame-calibration.webp"
  figure_caption: >-
    Left: 1991.25 Hipparcos-minus-Gaia DR4 offsets for 203 nearby bright stars (grey), their median (plus),
    and HD 181327 (star). Right: inferred orbital period from Gaia DR4 alone and with uncorrected or
    frame-corrected Hipparcos astrometry.

coords:
  ra_deg: 290.7458034
  dec_deg: -54.5384482
  epoch_mjd: 57936.375

identifiers:
  - "HD 181327"
  - "HIP 95270"
  - "Gaia DR4 6643589352010758400"
  - "TIC 360689837"

summary_rows:
  - label: review status
    value: "AI-assisted candidate (unreviewed)"
    dim: "Tentative; no independent confirmation or expert review"
  - label: candidate orbit
    value: "~2.0 M_Jup, P ~ 4.8–5.5 yr (3.2 AU)"
    dim: "Assuming M_* = 1.36 M_sun; tilted ~24 deg from the 84 AU debris ring"
  - label: astrometric evidence
    value: "Δln Z = +16.7 vs single star (+18.0 vs curvature w/ Hipparcos)"
    dim: "Modest (+4.0, or +1.0 on Gaia's subset) vs curvature on Gaia alone"
  - label: main caveats
    value: "3.0σ DR3–DR4 Dec PM tension; HARPS neutral"
    dim: "Bright-star acceleration false-positive rate uncalibrated; Gaia DR5 will settle"

viewer_data: {}

reproduce:
  command: null
  files:
    - path: findings/code/hd-181327-astrometric-planet-candidate/evidence_table.csv
      label: Model evidence comparison across data selections and priors
    - path: findings/code/hd-181327-astrometric-planet-candidate/two_code_comparison.csv
      label: Comparison of fits across two independent fitting codes
    - path: findings/code/hd-181327-astrometric-planet-candidate/injection_test.csv
      label: 7,200 simulated injection-recovery tests at Gaia scan times
    - path: findings/code/hd-181327-astrometric-planet-candidate/controls_3000.csv
      label: Control fits on 3,000 quiet stars and 199 accelerating stars
    - path: findings/code/hd-181327-astrometric-planet-candidate/controls_all323.csv
      label: Initial 323 bright-star control run
    - path: findings/code/hd-181327-astrometric-planet-candidate/local_frame_offsets.csv
      label: Hipparcos-minus-DR4 frame offsets for 203 nearby bright stars
    - path: findings/code/hd-181327-astrometric-planet-candidate/frame_corrected_orbit.csv
      label: Frame-corrected Hipparcos orbit fits
    - path: findings/code/hd-181327-astrometric-planet-candidate/rv_evidence_ratio.csv
      label: Archival HARPS radial-velocity consistency test
  repo: null
  data_inputs: >-
    Gaia DR4 epoch astrometry and nss_acceleration_astro (6643589352010758400) plus nearby control stars;
    Hipparcos 2007 reduction (HIP 95270); HGCA EDR3 and Kervella et al. (2022); ESO HARPS archive/DACE;
    published NACO, PIONIER, and ALMA limits.

credit:
  observed_by: "ESA Gaia (DR4) and Hipparcos; ESO HARPS, NACO, and PIONIER; ALMA"
  measured_by: "AI-assisted archival analysis directed by Joel Kronander (unreviewed); independent check with ExoPlanetLab 1.2.0 (D. Hobbs)"
  found_by: "Joel Kronander (@JoelKronander)"

data:
  survey: "Gaia DR4 epoch astrometry"
  release: "Gaia DR4 (Dec 2026); Hipparcos 2007; ESO HARPS archive"
  usage_rules: "Derived tables only; no raw survey data redistributed."

known_check:
  date: "2026-12-11"
  sources:
    - "Gaia DR4 (nss_acceleration_astro; not in nss_two_body_orbit or gaia_exoplanet_candidates)"
    - "ExoFOP-TESS (TIC 360689837), Skydex, arXiv"
    - "Lagrange et al. (arXiv:2611.26774); Fox & Wiegert (arXiv:2501.01387)"
  result: >-
    Gaia DR4 flags non-linear motion (significance 7.2) with no published two-body orbit. Lagrange et al.
    (arXiv:2611.26774) found no companion using DR3 + imaging (text quotes 1–2 M_Jup beyond ~3 AU, potentially
    in tension with this candidate). Fox & Wiegert (arXiv:2501.01387) proposed an unrelated outer disk-shaping
    planet near 70 AU.

reported_to: "not yet"
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Gaia DR4 epoch astrometry and a frame-corrected 1991 Hipparcos position of the young debris-disk star HD 181327 are fitted significantly better by a ~2 M_Jup companion on a ~5 yr, 3.2 AU orbit than by single-star motion or constant curvature. No independent radial velocities or imaging confirm the signal, and the Gaia DR3-to-DR4 declination proper-motion shift disagrees with the orbit at 3σ, leaving the candidate tentative.

## Plain language

Careful measurements of the young star HD 181327 over five years suggest it may wobble gently back and forth, as if tugged by a giant planet roughly twice Jupiter's mass orbiting far inside its famous icy dust ring. Because the wobble is subtle and no other telescope has confirmed it yet, future observations are needed to tell whether a real planet or a subtle measurement effect is responsible.

## Introduction

HD 181327 is a nearby young F-type star hosting a bright water-ice debris ring near 84–90 AU (Xie et al. 2025) whose inner planetary architecture at few-AU separations remains largely unprobed.

## Methods

We fitted 68 Gaia DR4 astrometric transits (599 along-scan CCD measurements) alongside the 1991 Hipparcos position shifted by a ~1 mas local frame offset calibrated from 203 nearby bright stars, cross-checking all fits with ExoPlanetLab 1.2.0. We compared closed Keplerian orbits against single-star and acceleration-plus-jerk models and benchmarked false-positive rates across 3,000 quiet Gaia stars, 199 accelerating stars, and 7,200 simulated data sets. We also audited archival HARPS radial velocities (2003–2017) and published NACO and PIONIER contrast limits to test for luminous stellar companions.

## Results

A Keplerian orbit is strongly preferred over single-star motion (**Δln Z = +16.7** on Gaia alone; **+15.8** with Hipparcos) and beats open-ended curvature modestly on Gaia alone (+4.0, or +1.0 on Gaia's 396-observation subset) and strongly once Hipparcos is added (+18.0). The joint fit favors a **~2.0 M_Jup** companion (1.6–2.3 M_Jup; 2.2 M_Jup in ExoPlanetLab) with a **4.8 yr** period (4.2–6.0 yr; 5.5 yr in ExoPlanetLab) at **3.2 AU** (0.066″), tilted ~24° from the outer debris ring. Archival HARPS velocities (~15 m/s scatter vs. a predicted ~19 m/s amplitude) are neutral, equal-mass stellar twins are disfavored by combined spectroscopic and imaging limits, and the DR3-to-DR4 proper-motion shift in declination deviates by 3.0σ from the orbital prediction.

## Discussion & Conclusion

Because the false-positive rate of bright-star Gaia DR4 acceleration solutions is not yet calibrated and published DR3-based limits (Lagrange et al. 2026) may be in tension with a 2 M_Jup planet near 3 AU, this remains an unconfirmed candidate rather than a detection. Gaia DR5's doubled time baseline will decisively test whether the ~5 yr orbit closes.
