---
id: lp-368-128-gaia-carmenes-jwst
name: LP 368-128 b (LHS 2090 / Gaia-ASOI-06577)
short_description: "AI-assisted (unreviewed): Gaia DR4 + CARMENES + JWST GO 8826 evidence for a 0.14 M_Jup, ~6 yr planet at 6.36 pc"
subtitle: "AI-assisted archival analysis (not yet peer-reviewed) · Joint Gaia DR4 astrometry, CARMENES RVs, and JWST GO 8826 coronagraphy"
claim: >-
  AI-assisted joint analysis (not yet peer-reviewed) of Gaia DR4 epoch astrometry, overlapping CARMENES
  radial velocities, and public JWST GO 8826 coronagraphy favors a 0.14 M_Jup (~44 M_earth) planet on a
  ~6 yr, 1.5 AU orbit around the 6.36 pc M6.5Ve dwarf LP 368-128 (Gaia-ASOI-06577).
claim_type: archival corroboration & joint orbit characterization
status: candidate
kind: exoplanet-candidate
uat:
  - "Astrometric exoplanet detection"
  - "Extrasolar gaseous planets"
  - "Radial velocity"
  - "M dwarf stars"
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
  scale_label: '20" (~127 AU at 6.36 pc)'
  figure: findings/assets/lp-368-128-gaia-carmenes-jwst/figure.webp
  figure_caption: >-
    Joint Gaia DR4, CARMENES DR1, and JWST GO 8826 analysis of LP 368-128 b: (A–B) sky reflex orbit and
    FoV-split Gaia astrometry vs. the maximum starspot ceiling, (C) CARMENES RV drift, (D–E) mass-period
    posterior with JWST limits and broken 180° node degeneracy, and (F) JWST F444W residual map.
coords:
  ra_deg: 135.095412
  dec_deg: 21.831816
  epoch_mjd: 57936.375
identifiers:
  - LP 368-128
  - LHS 2090
  - Gaia DR4 685103912857072640
  - Gaia-ASOI-06577
  - 2MASS J09002359+2150054
  - Karmn J09003+218
summary_rows:
  - label: review status
    value: "AI-assisted candidate (unreviewed)"
    dim: "Joint corroboration of Gaia-ASOI-06577; awaiting post-turnaround RVs"
  - label: host star
    value: "M6.5Ve, d = 6.36 pc (M_* = 0.098 M_sun)"
    dim: "G = 13.43, Ks = 8.44; single-star CMD, no archival stellar companion"
  - label: joint orbit
    value: "0.14 ± 0.02 M_Jup (44 M_earth), P = 6.0 yr"
    dim: "a = 1.53 AU, i = 99°, Ω = 184° ± 8° (180° flip broken by RVs)"
  - label: evidence & JWST
    value: "Δln Z = +20.5 vs null; JWST 95% < 0.24 M_Jup"
    dim: "Predicted 2025.9 sep 0.21″ sat inside MASK335R's 0.63″ mask"
known_check:
  date: "2026-12-16"
  sources:
    - "NASA Exoplanet Archive (0 confirmed planets)"
    - "Gaia DR4 NSS / Gaia-ASOI-06577 (astrometric-only candidate)"
    - "CARMENES DR1 (Ribas et al. 2023); JWST GO 8826 (PI K. Lawson)"
    - "HST/FGS 11944, HST/NICMOS 9485 (Dieterich et al. 2012), TESS (14 sectors)"
  notes: >-
    Flagged as astrometric-only candidate Gaia-ASOI-06577 in Gaia DR4 with no confirmed planet in NEA.
    This analysis adds overlapping CARMENES RVs to break the 180° node degeneracy and public JWST GO 8826
    F444W limits to cap the companion mass.
reproduce:
  command: python3 findings/code/lp-368-128-gaia-carmenes-jwst/verify_offline.py
  files:
    - path: findings/code/lp-368-128-gaia-carmenes-jwst/verify_offline.py
      label: Zero-network verification script (astrometry, FoV split, RV slope/activity, 180° node veto)
    - path: findings/code/lp-368-128-gaia-carmenes-jwst/gaia_dr4_epochs.csv
      label: 55 clean Gaia DR4 along-scan astrometry transits (2014.9–2020.0)
    - path: findings/code/lp-368-128-gaia-carmenes-jwst/carmenes_dr1_vis_rv.csv
      label: 23 CARMENES DR1 VIS radial velocities and activity indicators (2016.1–2020.9)
    - path: findings/code/lp-368-128-gaia-carmenes-jwst/jwst_go8826_contrast.json
      label: Calibrated JWST GO 8826 F444W and F200W 5σ contrast curves and SE source vetting
  data_inputs: >-
    ESA Gaia DR4 EPOCH_ASTROMETRY (685103912857072640); CARMENES DR1 VIS (Ribas et al. 2023);
    JWST Cycle 4 GO 8826 NIRCam calints via MAST (PI K. Lawson); 2MASS; AllWISE; HST; TESS.
credit:
  observed_by: "ESA Gaia (DR4); CARMENES Consortium (DR1); NASA/ESA/CSA JWST NIRCam (GO 8826, PI K. Lawson); 2MASS; WISE; HST; TESS"
  measured_by: "ESA DPAC (Gaia DR4); CARMENES DR1 (Ribas et al. 2023); AI-assisted archival analysis by Joel Kronander (unreviewed)"
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Combining 55 Gaia DR4 astrometric transits, 23 overlapping CARMENES radial velocities, and newly public JWST NIRCam coronagraphy confirms a coherent 3D reflex signal on the 6.36 pc M6.5Ve dwarf LP 368-128 (Gaia-ASOI-06577), favoring a 0.14 M_Jup (~44 M_earth) planet on a ~6.0 yr orbit. The radial velocities break Gaia's 180° ascending-node degeneracy, while JWST F444W limits cap the companion mass below 0.24 M_Jup (95% confidence) and place the predicted planet inside the coronagraphic mask.

## Plain language

Only 21 light-years away, the tiny red dwarf star LP 368-128 is both curving northward in Gaia's star maps and drifting steadily in speed as tracked by the CARMENES spectrograph. Together with new James Webb Space Telescope images that rule out heavier wide-orbit companions, these two independent lines of motion point to a cold planet roughly half Saturn's mass circling the star every six years.

## Introduction

Gaia DR4 flagged the nearby M6.5Ve star LP 368-128 as an astrometric planet candidate (Gaia-ASOI-06577), but astrometry alone leaves a 180° orbital-orientation degeneracy and weak constraints on wider companions.

## Methods

We jointly fitted 55 perspective-corrected Gaia DR4 transits (2014.9–2020.0) and 23 overlapping CARMENES DR1 radial velocities (2016.1–2020.9) using nested sampling to compare linear, constant-acceleration, compact-orbit, and wide-orbit models. We tested field-of-view splits, leave-one-out jackknives, chromospheric activity correlations, and maximum starspot photocenter shifts. We also reduced public December 2025 JWST GO 8826 NIRCam coronagraphy (F444W and F200W) against three simultaneous M-dwarf PSF references to constrain wide-orbit masses and vet a nearby southeast source.

## Results

Gaia measures a northward acceleration of **+0.153 ± 0.019 mas/yr²** while CARMENES records a matching **−13.9 ± 4.1 m/s/yr** radial-velocity drift uncorrelated with Hα, FWHM, or BIS, favoring a compact Keplerian orbit over linear motion (**Δln Z = +20.5**) and constant acceleration (+4.3). The joint solution yields **M_p = 0.139 (+0.019/−0.018) M_Jup** (**44 ± 6 M_earth**), **P = 6.0 (+1.4/−1.1) yr** (**a = 1.53 AU**), **i = 99° ± 9°**, and **Ω = 183.6° ± 7.7°**, breaking the 180° node flip; the 0.58 mas sky excursion is 15× larger than the maximum black-hemisphere starspot shift. JWST F444W limits (20.3–23.7 mag beyond 0.55″) cap the unconstrained companion mass below **0.24 M_Jup** (95%), explain the non-detection via the 0.21″ predicted separation inside the 0.63″ mask, and vet the nearby southeast source as an extended background galaxy.

## Discussion & Conclusion

Because neither Gaia nor CARMENES yet spans a full post-turnaround orbital cycle, the exact period and eccentricity remain modestly degenerate. Roughly 5–10 additional near-infrared radial velocities in 2026–2028—followed by Gaia DR5's 10.5-year baseline—will confirm the turnaround and finalize the orbit.
