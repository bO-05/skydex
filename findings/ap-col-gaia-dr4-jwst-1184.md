---
id: ap-col-gaia-dr4-jwst-1184
name: AP Col b (GJ 10866)
short_description: "AI-assisted (unreviewed): Gaia DR4 + JWST PID 1184 constrain a ~0.26 M_Jup, 3.1 AU young planet on AP Col"
subtitle: "AI-assisted archival candidate (not yet peer-reviewed) · Gaia DR4 astrometry, RVS audit, and JWST PID 1184 coronagraphy"
claim: >-
  AI-assisted joint analysis (not yet peer-reviewed) of 90 Gaia DR4 transits, 41 glitch-cleaned RVS epochs,
  and public JWST PID 1184 F444W coronagraphy constrains a young ~0.26 M_Jup planet at ~3.1 AU orbiting the
  8.67 pc pre-main-sequence star AP Col, tucked inside the 0.63″ coronagraphic mask.
claim_type: archival characterization & follow-up candidate
status: candidate
kind: exoplanet-candidate
uat:
  - "Astrometric exoplanet detection"
  - "Extrasolar gaseous giant planets"
  - "Pre-main sequence stars"
  - "Coronagraphic imaging"
moving: false
known_host: true
discoverer: "Joel Kronander (@JoelKronander)"
discovered_date: "2026-12-16"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
    - dss2
    - legacy
    - unwise
  scale_label: '20" (~173 AU at 8.67 pc)'
  figure: findings/assets/ap-col-gaia-dr4-jwst-1184/figure.webp
  figure_caption: >-
    Gaia DR4, RVS, and JWST PID 1184 analysis of AP Col: (A) FoV-split Gaia astrometry vs. pre-MS starspot
    ceilings, (B) single +81 km/s RVS glitch vs. 41 flat epochs, (C) JWST F444W residual map with 0.63″ mask,
    and (D) joint mass-separation posterior.
coords:
  ra_deg: 91.217438
  dec_deg: -34.558270
  epoch_mjd: 57936.375
identifiers:
  - AP Col
  - GJ 10866
  - Gaia DR4 2886233695250041216
  - 2MASS J06045215-3433360
summary_rows:
  - label: review status
    value: "AI-assisted candidate (unreviewed)"
    dim: "Joint Gaia DR4 + public JWST PID 1184 analysis"
  - label: host star
    value: "M4.5Ve (~40–50 Myr PMS), d = 8.67 pc"
    dim: "Nearest pre-main-sequence star to Earth; G = 11.14, Ks = 6.87"
  - label: Gaia DR4 & RVS
    value: "Δln Z = +12.1 vs null (+2.1 vs accel); 41 clean RVS flat"
    dim: "a_tan = 0.067 mas/yr² (PA 343°); 2.2–2.7× above pre-MS spot limit"
  - label: joint posterior
    value: "0.26 (+0.26/−0.11) M_Jup at 3.1 AU (P ~ 10.5 yr)"
    dim: "97.4% < 1 M_Jup, 100% < 13 M_Jup; JWST 5σ = 0.19 M_Jup @ 1.0″; ρ(2027) ~ 0.34″"
known_check:
  date: "2026-12-16"
  sources:
    - "NASA Exoplanet Archive (0 confirmed planets)"
    - "Gaia DR4 NearestStarsDynamics / NssAccelerationAstro (11.4–11.9σ accel; not in Gaia-ASOI)"
    - "JWST GTO PID 1184 (Bogat et al. 2025; no wide companion)"
    - "VLT/NACO (Quanz et al. 2012), SOAR speckle (Vrijmoet et al. 2022)"
  notes: >-
    No confirmed planets in NEA and absent from Gaia DR4's exoplanet table. Audits the 90 Gaia transits
    and 45 RVS epochs, rules out inflated pre-MS starspots and RVS glitches, and combines Gaia DR4 with
    public JWST PID 1184 F444W contrast limits.
reproduce:
  command: python3 findings/code/ap-col-gaia-dr4-jwst-1184/verify_offline.py
  files:
    - path: findings/code/ap-col-gaia-dr4-jwst-1184/verify_offline.py
      label: Zero-network verification script (acceleration, FoV split, jackknife, pre-MS spot veto, RVS clip)
    - path: findings/code/ap-col-gaia-dr4-jwst-1184/gaia_dr4_epochs.csv
      label: 90 clean Gaia DR4 along-scan transits with FoV and gate tags
    - path: findings/code/ap-col-gaia-dr4-jwst-1184/gaia_dr4_rvs_epochs.csv
      label: 45 Gaia DR4 single-epoch RVS velocities
    - path: findings/code/ap-col-gaia-dr4-jwst-1184/jwst_pid1184_contrast.json
      label: Calibrated JWST PID 1184 F444W 5σ contrast and 40/50 Myr mass limits
  data_inputs: >-
    ESA Gaia DR4 EPOCH_ASTROMETRY & RVS single-epoch velocities (2886233695250041216);
    public JWST GTO PID 1184 NIRCam calints via MAST (PI J. Schlieder); VLT/NACO; SOAR; Keck/HIRES; TESS.
credit:
  observed_by: "ESA Gaia (DR4); NASA/ESA/CSA JWST NIRCam (PID 1184, PI J. Schlieder); VLT/NACO; SOAR; Keck/HIRES; TESS"
  measured_by: "ESA DPAC (Gaia DR4); Bogat et al. (2025); AI-assisted archival analysis by Joel Kronander (unreviewed)"
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Ninety Gaia DR4 astrometric transits of the 8.67 pc, ~40–50 Myr pre-main-sequence star AP Col reveal a perspective-corrected acceleration of 0.067 ± 0.011 mas/yr² (PA 343°) with orbital curvature preferred over both linear motion (Δln Z = +12.1) and constant acceleration (+2.1), exceeding even a 100%-dark pre-MS hemisphere spot shift by 2.2–2.7×. Combining Gaia DR4 with 41 glitch-cleaned flat RVS velocities and public JWST PID 1184 F444W coronagraphy (5σ = 0.19 M_Jup at 1.0″) rules out wide companions and constrains a ~0.26 M_Jup planet at ~3.1 AU hidden inside the 0.63″ coronagraphic mask.

## Plain language

Just 28 light-years away, AP Col is the closest newborn pre-main-sequence star to Earth, only 40–50 million years old. Five years of Gaia measurements show the star curving steadily across the sky while James Webb Space Telescope images rule out any heavy wide-orbit companion, pointing to a young Saturn-mass planet roughly three times farther from its star than Earth is from the Sun—currently tucked right behind Webb's coronagraph mask.

## Introduction

AP Col (GJ 10866) is the nearest pre-main-sequence star to Earth and displays a Gaia DR4 proper-motion acceleration, offering a rare nearby target for directly imaging a young giant planet.

## Methods

We fitted 90 perspective-corrected Gaia DR4 along-scan transits (2014.8–2020.0) using nested sampling, testing FoV and gate splits, a 90-transit jackknife, scan harmonics, and 4,000 rapid-rotation (`P_rot = 1.01 d`) Monte Carlo starspot trials at inflated pre-MS radii (0.36–0.45 R_sun). We audited all 45 Gaia DR4 RVS single-epoch velocities for outliers and reduced public JWST GTO PID 1184 NIRCam coronagraphy (F444W and F356W, Nov 2022) via dual-roll reference-star differential imaging calibrated against Bogat et al. (2025). We then combined Gaia astrometry, clean RVS velocities, JWST contrast curves, and archival VLT/NACO and SOAR limits to derive the joint companion posterior.

## Results

Gaia DR4 strongly favors orbital curvature over linear motion (**Δln Z = +12.1**) and modestly over constant acceleration (**+2.1**), with **a_tan = 0.067 ± 0.011 mas/yr²** (**2.74 m/s/yr**, **PA 343°**), FoV1/FoV2 agreement within 0.65σ, and 0/4,000 spot trials matching the 0.224 mas sag. Removing one low-SNR (+81.2 km/s) RVS outlier leaves 41 flat epochs (−0.04 ± 0.15 km/s/yr), while JWST F444W reaches **0.19 M_Jup at 1.0″** (40 Myr) with zero companions outside the 0.63″ mask. The joint posterior constrains a **0.26 (+0.26/−0.11) M_Jup** companion (**97.4% < 1 M_Jup**, **100% < 13 M_Jup**; ~0.19 M_Jup for a 0.16 M_sun BHAC15 host) at **3.06 (+1.36/−0.79) AU** (P ~ 10.5 yr), sitting at **0.31″** behind the Nov 2022 mask.

## Discussion & Conclusion

Because the 5.2-year Gaia baseline spans roughly half an orbital cycle, the exact period and eccentricity remain moderately uncertain until longer-baseline astrometry arrives. With a predicted 2027 separation of **~0.34″** (0.18″–0.49″) and bright young thermal flux, AP Col b is directly testable with JWST NIRISS aperture masking interferometry, NIRCam `MASK210R`, and Gaia DR5.
