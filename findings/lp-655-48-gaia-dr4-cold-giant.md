---
id: lp-655-48-gaia-dr4-cold-giant
name: LP 655-48 b (GJ 10655 / Gaia-ASOI-03635)
short_description: "AI-assisted (unreviewed): Gaia DR4 + 4 binary vetoes confirm a 0.50 M_Jup cold-giant candidate at 9.75 pc"
subtitle: "AI-assisted archival analysis (not yet peer-reviewed) · Gaia DR4 orbit refinement and 4-pillar refutation of an M7+M7 binary"
claim: >-
  AI-assisted archival analysis (not yet peer-reviewed) of 82 Gaia DR4 transits confirms a 3.1 yr, 0.50 M_Jup
  cold-giant orbit around the 9.75 pc M7.1Ve dwarf LP 655-48 (Gaia-ASOI-03635), while Gaia IPD, Keck/NIRC2 AO,
  VLT/UVES spectroscopy, and a 311-star 15-pc CMD jointly refute the 17.6% equal-mass M7+M7 binary hypothesis.
claim_type: archival vetting & binary-veto characterization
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
  scale_label: '20" (~195 AU at 9.75 pc)'
  figure: findings/assets/lp-655-48-gaia-dr4-cold-giant/figure.webp
  figure_caption: >-
    Gaia DR4 orbit and four-pillar binary veto for LP 655-48 b: (A–B) Bayesian photocenter orbit and FoV-split
    astrometry vs. the starspot ceiling, (C) 311-star 15-pc CMD, (D) Keck/NIRC2 Ks AO image and contrast curve,
    (E) multi-epoch RVs and single-lined VLT/UVES CCF, and (F) 2026–2030 RV ephemeris.
coords:
  ra_deg: 70.098611
  dec_deg: -5.501635
  epoch_mjd: 57936.375
identifiers:
  - LP 655-48
  - GJ 10655
  - Gaia-ASOI-03635
  - Gaia DR4 3200303384927512960
  - 2MASS J04402325-0530082
  - TIC 298907057
summary_rows:
  - label: review status
    value: "AI-assisted candidate (unreviewed)"
    dim: "Astrometric orbit vetted against twin binaries; awaiting precision RVs"
  - label: host star
    value: "M7.1Ve, d = 9.75 pc (M_* = 0.093 M_sun)"
    dim: "G = 14.92, J = 10.66, Ks = 9.55; P_rot = 12.02 hr (TESS & Gaia)"
  - label: Bayesian orbit
    value: "0.50 (+0.10/−0.07) M_Jup, P = 1134 d (0.97 AU)"
    dim: "Δln Z = +32.6 vs null; e = 0.31, i = 71°, K₁ = 47 m/s"
  - label: M7+M7 binary veto
    value: "Refuted 4 ways (p_dark > 99.9999%)"
    dim: "Gaia IPD (2nd pct), Keck/NIRC2 Ks AO, VLT/UVES + 5-epoch RVs (866:1), 15-pc CMD"
  - label: follow-up window
    value: "Oct 2026 RV extremum (±55 m/s)"
    dim: "Falls squarely in Oct–Feb season for CARMENES, NIRPS, MAROON-X, or HPF"
known_check:
  date: "2026-12-16"
  sources:
    - "NASA Exoplanet Archive (0 confirmed planets)"
    - "Gaia DR4 NSS / Gaia-ASOI-03635 (Sozzetti et al. 2026; 0.60 M_Jup MAP, p_dark = 82.4%)"
    - "KOA Keck II/NIRC2 (H188N2L, PI M. Liu), ESO Phase 3 VLT/UVES, Shkolnik+2012, Deshpande+2012, TESS"
  notes: >-
    Flagged in Gaia DR4 as Gaia-ASOI-03635 with a 17.6% luminous-binary probability. This analysis performs
    a full Bayesian refit (correcting mild MAP eccentricity/mass bias) and rules out the ~120 mas M7+M7 twin
    via four independent archival datasets.
reproduce:
  command: python3 findings/code/lp-655-48-gaia-dr4-cold-giant/verify_offline.py
  files:
    - path: findings/code/lp-655-48-gaia-dr4-cold-giant/verify_offline.py
      label: Zero-network verifier for 82-transit orbit, FoV split, jackknife, spot ceiling, and RV veto
    - path: findings/code/lp-655-48-gaia-dr4-cold-giant/gaia_dr4_epochs.csv
      label: 82 clean Gaia DR4 along-scan astrometry transits with FoV tags (2014.8–2020.0)
    - path: findings/code/lp-655-48-gaia-dr4-cold-giant/rv_and_binary_veto.json
      label: Multi-epoch RVs, VLT/UVES CCF, Keck/NIRC2 contrast, Gaia IPD, and 15-pc CMD summary
  data_inputs: >-
    ESA Gaia DR4 EPOCH_ASTROMETRY & EPOCH_PHOTOMETRY (3200303384927512960); KOA Keck II/NIRC2 Ks (2008-11-03,
    PI M. Liu); ESO Phase 3 VLT/UVES (Oct/Dec 2007); Keck/HIRES (Shkolnik+2012); Keck/NIRSPEC (Deshpande+2012);
    CNS5 15-pc sample; TESS Sectors 5, 32, 98, 109.
credit:
  observed_by: "ESA Gaia (DR4); W. M. Keck Observatory (NIRC2/HIRES/NIRSPEC); ESO VLT/UVES; NASA TESS; 2MASS; WISE"
  measured_by: "ESA DPAC (Gaia DR4); AI-assisted archival analysis by Joel Kronander (unreviewed)"
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Bayesian modeling of 82 Gaia DR4 astrometric transits of the 9.75 pc M7.1Ve dwarf LP 655-48 (Gaia-ASOI-03635) confirms a 3.1-year orbital reflex (Δln Z = +32.6 over linear motion) corresponding to a 0.50 M_Jup planet at 0.97 AU (K₁ ≈ 47 m/s). Four independent archival vetoes—Gaia IPD quadrupole limits, Keck II/NIRC2 Ks adaptive optics, ESO Phase 3 VLT/UVES spectroscopy plus multi-epoch RVs, and a 311-star 15-pc color–magnitude diagram—jointly refute the 17.6% equal-mass M7+M7 binary alternative (p_dark > 99.9999%).

## Plain language

Just 32 light-years away, the ultra-cool red dwarf star LP 655-48 traces a clean 3.1-year wobble in Gaia's observations, pointing to a half-Jupiter-mass planet orbiting near Earth's distance from the Sun. Because Gaia's catalog left a 17.6% chance that two nearly identical stars could mimic that wobble, we checked archival Keck adaptive-optics images, Very Large Telescope spectra, and 311 nearby stars—ruling out twin stars four different ways and leaving a prime target for radial-velocity confirmation starting in late 2026.

## Introduction

Gaia DR4 flagged the ultra-cool M7.1Ve dwarf LP 655-48 (GJ 10655 / Gaia-ASOI-03635) as a 0.60 M_Jup planet candidate while leaving a 17.6% chance of an equal-mass M7+M7 binary whose ~120 mas orbit cancels most of its photocenter motion.

## Methods

We refitted 82 perspective-corrected Gaia DR4 along-scan transits (5.24 yr = 1.7 cycles) via nested sampling alongside FoV splits, an 82-transit jackknife, 1,000 epoch permutations, scan-angle harmonics, and a black-hemisphere starspot ceiling. To test the ~120 mas M7+M7 twin hypothesis, we compared Gaia's IPD harmonic amplitude against 15-pc singles, reduced 2008 Keck II/NIRC2 Ks adaptive-optics images, analyzed two archival ESO Phase 3 VLT/UVES spectra alongside Keck/HIRES, NIRSPEC, and Gaia RVS epochs, and built a 311-star 15-pc color–magnitude diagram. We also analyzed four TESS sectors and Gaia epoch photometry to measure stellar rotation and check for activity cycles.

## Results

The Keplerian orbit is overwhelmingly preferred (**Δln Z = +32.6**; 0/1,000 permutation FAP; FoV1/FoV2 Thiele–Innes cosine 0.975), refining Gaia's MAP solution to **M_p = 0.50 (+0.10/−0.07) M_Jup**, **P = 1134 (+32/−26) d** (**a = 0.97 ± 0.02 AU**, **e = 0.31 ± 0.19**, **i = 71° ± 5°**, **K₁ = 47 m/s**), 21× above the maximum starspot shift. All four binary vetoes reject an M7+M7 twin: Gaia shows 0/87 multipeak transits and an IPD amplitude in the 2nd percentile of singles; Keck/NIRC2 shows a single circular 70×62 mas PSF (5σ ΔKs = 1.99 mag at 45 mas); VLT/UVES shows single symmetric lines (ΔRV = −0.20 ± 0.24 km/s over 53 d) with multi-epoch RVs favoring the planet over a K₁ ≈ 6.2 km/s binary by **866:1** (Δln Z = +6.8); and the star sits on the single-star locus (+3.0σ to +4.0σ fainter than a twin). Both TESS and Gaia recover rapid stellar rotation at **P_rot = 0.5007 d** (12.02 hr) with no 3.1-year photometric cycle.

## Discussion & Conclusion

While astrometry alone leaves a 180° node degeneracy that flips the sign of the predicted radial-velocity curve, LP 655-48 b stands out as a strongly vetted cold-giant candidate around a <0.10 M_sun star. Near-infrared radial-velocity monitoring (CARMENES, NIRPS, MAROON-X, or HPF) during its Oct 2026–Feb 2027 season—spanning the predicted **±55 m/s velocity extremum near October 2026**—can confirm the planet and break the node sign directly.
