---
id: gj-1128-gaia-dr4-cold-jupiter
name: GJ 1128 (L 100-115 / LHS 271)
short_description: "AI-assisted (unreviewed): Gaia DR4 astrometry on 6.50 pc M4V GJ 1128 favors a ~1 M_Jup cold-giant candidate"
subtitle: "AI-assisted archival analysis (not yet peer-reviewed) · Gaia DR4 epoch astrometry, starspot veto, and cold-Jupiter follow-up candidate"
claim: >-
  AI-assisted analysis (not yet peer-reviewed) of 78 Gaia DR4 transits on the 6.50 pc M4.0V dwarf GJ 1128
  isolates a clean 0.082 mas/yr² sky acceleration (4.4× above the starspot ceiling); combined with flat
  Gaia RVS velocities and HST/NICMOS limits, it favors a ~1 M_Jup cold giant near ~7 AU.
claim_type: archival characterization & follow-up candidate
status: candidate
kind: exoplanet-candidate
uat:
  - "Astrometric exoplanet detection"
  - "Extrasolar gaseous giant planets"
  - "M dwarf stars"
  - "Space astrometry"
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
  scale_label: '20" (~130 AU at 6.50 pc)'
  figure: findings/assets/gj-1128-gaia-dr4-cold-jupiter/figure.webp
  figure_caption: >-
    Gaia DR4 astrometric acceleration and companion constraints for GJ 1128: (A–B) FoV-split sky acceleration
    vs. the maximum starspot ceiling, (C) mass-separation posterior with HST/NICMOS and 1-hr JWST limits,
    and (D) 27 flat Gaia RVS radial velocities.
coords:
  ra_deg: 145.692073
  dec_deg: -68.879515
  epoch_mjd: 57936.375
identifiers:
  - GJ 1128
  - L 100-115
  - LHS 271
  - Gaia DR4 5243594081269535872
  - 2MASS J09424635-6853060
summary_rows:
  - label: review status
    value: "AI-assisted follow-up candidate (unreviewed)"
    dim: "Constant sky acceleration only; no closed orbit or high-res RVs yet"
  - label: host star
    value: "M4.0V, d = 6.50 pc (M_* = 0.175 M_sun)"
    dim: "G = 11.16, Ks = 7.04, Dec = −68.9°; 0 archival ESO spectra"
  - label: sky acceleration
    value: "0.082 ± 0.012 mas/yr² at PA 26°"
    dim: "Δln Z = +12.5 vs linear motion; 4.4× above maximum starspot shift"
  - label: companion posterior
    value: "0.97 (+1.49/−0.65) M_Jup at 6.9 AU (~1.06″)"
    dim: "99.5% < 13 M_Jup (HST/NICMOS + 27 Gaia RVS constrained); K₁ ~ 23 m/s"
known_check:
  date: "2026-12-16"
  sources:
    - "NASA Exoplanet Archive (0 confirmed planets)"
    - "Gaia DR4 NearestStarsDynamics (10.9σ acceleration; no published orbit)"
    - "ESO Archive (0 HARPS/NIRPS/ESPRESSO/UVES/CRIRES+ spectra)"
    - "HST/NICMOS Programs 7894 & 9485 (Dieterich et al. 2012)"
  notes: >-
    No confirmed planets in NEA and zero archival ESO high-resolution spectra. Audits the 78 Gaia DR4 transits
    behind the catalog acceleration, rules out starspot cycles and crowding, and derives the HST+RVS-constrained
    mass-separation posterior.
reproduce:
  command: python3 findings/code/gj-1128-gaia-dr4-cold-jupiter/verify_offline.py
  files:
    - path: findings/code/gj-1128-gaia-dr4-cold-jupiter/verify_offline.py
      label: Zero-network verification script (acceleration, FoV split, jackknife, starspot veto, RVS bound)
    - path: findings/code/gj-1128-gaia-dr4-cold-jupiter/gaia_dr4_epochs.csv
      label: 78 clean Gaia DR4 along-scan astrometry transits (2014.86–2020.01)
    - path: findings/code/gj-1128-gaia-dr4-cold-jupiter/gaia_dr4_rvs_epochs.csv
      label: 27 valid Gaia DR4 RVS single-epoch radial velocities
  data_inputs: >-
    ESA Gaia DR4 EPOCH_ASTROMETRY & RVS single-epoch velocities (5243594081269535872);
    Gaia DR4 NearestStarsDynamics; 2MASS; AllWISE; HST/NICMOS (Dieterich et al. 2012).
credit:
  observed_by: "ESA Gaia (DR4); 2MASS; WISE; HST/NICMOS (Programs 7894 & 9485)"
  measured_by: "ESA DPAC (Gaia DR4); Dieterich et al. (2012); AI-assisted archival analysis by Joel Kronander (unreviewed)"
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Seventy-eight Gaia DR4 astrometric transits of the 6.50 pc M4.0V dwarf GJ 1128 reveal a perspective-corrected sky acceleration of 0.082 ± 0.012 mas/yr² (2.53 ± 0.36 m/s/yr at PA 26°; Δln Z = +12.5 over linear motion) that cannot be produced by starspots or instrumental systematics. Combined with 27 flat Gaia RVS radial velocities and archival HST/NICMOS contrast limits, the signal favors a cold giant planet (~1.0 M_Jup near ~6.9 AU; 99.5% below 13 M_Jup).

## Plain language

Just 21 light-years away, the quiet red dwarf star GJ 1128 is gradually curving off a straight path across five years of Gaia observations. Because archival Hubble images and Gaia's own velocity measurements rule out a hidden companion star, the leading explanation is a Jupiter-like planet orbiting several times farther out than Earth—yet no southern precision spectrograph has ever observed this star.

## Introduction

GJ 1128 is one of the closest M dwarfs to Earth and shows a Gaia DR4 proper-motion acceleration, but it has no confirmed planets and zero archival ESO high-resolution spectra.

## Methods

We fitted 78 perspective-corrected Gaia DR4 along-scan transits (2014.9–2020.0) using nested sampling to compare linear motion, constant acceleration, jerk, and Keplerian models. We ran field-of-view splits, a 78-transit jackknife, scan-angle harmonic tests, background-star trajectory checks, and a first-principles black-hemisphere starspot ceiling. We then combined the astrometry with 27 Gaia DR4 RVS velocities and published HST/NICMOS imaging limits (Dieterich et al. 2012) to constrain the companion's mass and separation.

## Results

Constant 2D acceleration is strongly preferred over linear motion (**Δln Z = +12.5**) with **a_tan = 0.082 ± 0.012 mas/yr²** at **PA = 26° ± 8°**, consistent across both Gaia fields of view and 4.4× larger than even a 100%-dark hemisphere starspot shift (0.062 mas vs. the observed 0.273 mas sag). No orbital jerk is yet detected, the 27 Gaia RVS velocities are flat (−0.21 ± 0.15 km/s/yr), and the nearest background star stayed ≥ 3.1″ away through 2020. Joint astrometry, RVS, and HST limits favor a planetary companion of **0.97 (+1.49/−0.65) M_Jup** (99.5% < 13 M_Jup) at **6.9 (+3.4/−3.0) AU** (**~1.06″** projected separation; predicted RV semi-amplitude ~23 m/s).

## Discussion & Conclusion

Because only constant acceleration is measured over five years and no precision radial velocities exist, GJ 1128 remains an unconfirmed follow-up candidate (and future Gaia DR5 reductions must mask the faint background star it passed in 2022–2023). A 2–3 year southern radial-velocity campaign (NIRPS, HARPS, or ESPRESSO) or a ~1-hour JWST F444W coronagraphic observation at ~1.1″ can directly test this cold giant.
