---
id: gaia-dr4-extragalactic-halo-bds
name: LP 994-82 (Gaia DR4 4854056078118801280)
batch_count: 5
short_description: "AI-discovered (unreviewed): 5 extragalactic halo brown-dwarf candidates (36–77 M_Jup), incl. an extreme usdM host"
subtitle: "AI-assisted archival candidates (not yet peer-reviewed) · 4 new accreted-halo brown-dwarf candidates + true-mass confirmation of G 178-27 b"
claim: >-
  AI-assisted analysis (not yet peer-reviewed) of Gaia DR4 epoch astrometry identifies five substellar
  brown-dwarf companion candidates (36–77 M_Jup) orbiting metal-poor stars with accreted-halo or retrograde
  Milky Way kinematics: four new candidates led by LP 994-82 (35.6 M_Jup) plus a 32.6-year joint RV+astrometry
  true-mass confirmation of G 178-27 b (59.1 M_Jup).
claim_type: "new discovery (4 candidates) + true-mass/retrograde confirmation (1 prior SB1)"
kind: extragalactic-halo-brown-dwarf-companions
uat:
  - "Brown dwarfs"
  - "Substellar companion stars"
  - "Halo stars"
  - "Space astrometry"
moving: false
hunt: extragalactic-origin-host-planets
discoverer: "Joel Kronander (@JoelKronander)"
discovered_date: "2026-12-15"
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
  scale_label: '20" (~7,640 AU at 382 pc)'
  figure: findings/assets/gaia-dr4-extragalactic-halo-bds/figure.webp
  figure_caption: >-
    Summary of the five extragalactic halo brown-dwarf candidates: (A) 2MASS colors highlighting the extreme
    ultra-subdwarf host DR4 3571734390068950144, (B) companion mass posteriors vs. solar and metal-poor
    hydrogen-burning limits, (C) Bayesian evidence and post-orbit 3ψ scan-harmonic checks, and (D) predicted
    radial-velocity amplitudes vs. apastron separations.
coords:
  ra_deg: 48.416370
  dec_deg: -39.124122
  epoch_mjd: null
identifiers:
  - LP 994-82
  - Gaia DR4 4854056078118801280
  - TIC 159894569
  - Gaia DR4 2382775086190671744
  - TIC 47555923
  - Gaia DR4 6598797447316094336
  - TIC 62481662
  - Gaia DR4 3571734390068950144
  - TIC 289930663
  - G 178-27
  - Gaia DR4 1481594740223134464
  - TIC 27490143
  - TYC 3036-805-1
  - SB9 1696
summary_rows:
  - label: review status
    value: "AI-assisted candidates (unreviewed)"
    dim: "Substellar brown dwarfs (36–77 M_Jup), not <13 M_Jup planets"
  - label: lead candidate
    value: "LP 994-82 b: 35.6 ± 3.2 M_Jup, P = 733.5 d"
    dim: "GSE radial plunger (V_φ = −3 km/s, v_Toomre = 400 km/s, [M/H] ≈ −1.2)"
  - label: batch scope
    value: "4 new halo BD candidates + G 178-27 b (59.1 M_Jup)"
    dim: "Includes extreme usdM host DR4 3571734390068950144 (H−K = −0.08)"
  - label: vetting
    value: "Δln Z = +46 to +119; 9 archival surveys clear"
    dim: "0 multipeak/blended transits; negligible 3ψ harmonics; 0 TESS/ZTF/GALEX anomalies"
  - label: follow-up
    value: "Predicted K₁ = 1.0–5.4 km/s (2–3 RV epochs)"
    dim: "Confirms orbits, checks for SB2 twins, and measures exact [Fe/H]"
reproduce:
  command: python3 findings/code/gaia-dr4-extragalactic-halo-bds/verify_offline.py
  files:
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/verify_offline.py
      label: Zero-network raw-CCD orbit, 3ψ harmonic, and quarterly jackknife verifier
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/catalog.csv
      label: Summary table for all 5 halo brown-dwarf candidates
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/archival_survey_audit.json
      label: Nine-survey archival verification and literature-clearance ledger
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_4854056078118801280_epoch_astrometry.csv
      label: Gaia DR4 4854056078118801280 clean along-scan CCD astrometry (839 pts)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_2382775086190671744_epoch_astrometry.csv
      label: Gaia DR4 2382775086190671744 clean along-scan CCD astrometry (508 pts)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_6598797447316094336_epoch_astrometry.csv
      label: Gaia DR4 6598797447316094336 clean along-scan CCD astrometry (535 pts)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_3571734390068950144_epoch_astrometry.csv
      label: Gaia DR4 3571734390068950144 clean along-scan CCD astrometry (546 pts)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_1481594740223134464_epoch_astrometry.csv
      label: G 178-27 (Gaia DR4 1481594740223134464) clean along-scan CCD astrometry (967 pts)
  data_inputs: >-
    ESA Gaia DR4 TAP & DataLink (EPOCH_ASTROMETRY, EPOCH_PHOTOMETRY, nss_two_body_orbit, nss_masses,
    ap_rvs, ap_xp); Andrae et al. (2023); 2MASS; CatWISE2020; Legacy Survey DR10; PS1 DR2; GALEX;
    ZTF DR24; TESS; DESI DR1; GALAH DR4; SDSS DR18; LAMOST DR10; Tycho-2; Latham et al. (1992, 2002; SB9 #1696).
credit:
  observed_by: "ESA Gaia (DR4); NASA TESS, GALEX, WISE; 2MASS; Legacy DR10; ZTF; PS1; CfA Digital Speedometer (Latham et al. 1992, 2002)"
  measured_by: "ESA DPAC (Gaia DR4); AI-assisted archival analysis by Joel Kronander (unreviewed)"
  found_by: "Joel Kronander (@JoelKronander)"
data:
  survey: "ESA Gaia DR4 + 2MASS, CatWISE2020, Legacy DR10, GALEX, TESS, ZTF DR24, PS1 DR2"
  release: "Gaia DR4 (Dec 2026) and public archival releases"
  usage_rules: "All inputs are public, non-embargoed archival data releases."
known_check:
  date: "2026-12-15"
  sources: ["NASA Exoplanet Archive", "Skydex", "arXiv", "OpenAlex", "SB9", "DESI DR1", "GALAH DR4", "SDSS DR18", "LAMOST DR10"]
  result: >-
    Zero prior substellar companion claims for the four new targets. G 178-27 was a known SB1 (SB9 #1696,
    Latham et al. 1992, 2002) with unknown inclination; Gaia DR4 resolves its true substellar mass and
    retrograde halo orbit.
reported_to: "not yet"
---

*AI-assisted archival analysis (not yet independently peer-reviewed). Note: all five companions are substellar brown dwarfs (36–77 M_Jup), not <13 M_Jup planets.*

## Abstract

Gaia DR4 epoch astrometry identifies five brown-dwarf companion candidates (36–77 M_Jup) orbiting metal-poor stars with accreted-halo or retrograde Galactic kinematics, including four previously unreported systems led by the Gaia–Sausage–Enceladus star LP 994-82 (35.6 ± 3.2 M_Jup) and an ultra-subdwarf M host. The fifth entry combines Gaia DR4 with 1987–1996 CfA radial velocities to confirm the prior spectroscopic binary G 178-27 b as a 59.1 ± 4.0 M_Jup brown dwarf on a retrograde halo orbit.

## Plain language

Roughly 1% of nearby stars were born in smaller ancient galaxies that merged with the Milky Way billions of years ago. By tracking tiny orbital wobbles in Gaia's latest astrometry, we identified five likely brown dwarfs—objects heavier than giant planets but too small to shine as stars—orbiting these ancient extragalactic stars, offering rare benchmarks for how substellar companions formed in the iron-poor early universe.

## Introduction

Substellar companions around confirmed accreted-halo stars directly test whether brown dwarfs and giant planets could form in ancient, iron-poor dwarf galaxies before the Milky Way's disk assembled.

## Methods

We refitted 3,395 clean Gaia DR4 per-CCD along-scan measurements across the five hosts with Gaussian and heavy-tailed Bayesian orbit models, verifying stability with quarterly jackknives, epoch permutations, and post-orbit 3ψ scan-angle harmonics that test for partially resolved luminous binaries. We derived bias-corrected Galactic kinematics, checked luminous-binary and white-dwarf photocenter ceilings, and validated primary masses against metal-poor Baraffe et al. (1997) isochrones. We also queried nine public surveys (TESS, ZTF, GALEX, CatWISE, Pan-STARRS1, Legacy DR10, DESI, GALAH, and SDSS/LAMOST) at proper-motion-propagated positions to rule out eclipses, flares, UV-bright white dwarfs, and background blends.

## Results

All five orbits are strongly detected over single-star motion (**Δln Z = +46 to +119**) with zero multipeak or blended transits, negligible post-orbit 3ψ harmonics (Δχ² ≤ 3.6), and clean photometric, infrared, and UV checks across all nine archives. Assuming dark companions, masses span **35.6–77.1 M_Jup** on **81–836 d** orbits—below the metal-poor hydrogen-burning limit (~87–92 M_Jup)—with large predicted radial-velocity semi-amplitudes (**1.0–5.4 km/s**). For G 178-27 b, combining Gaia DR4 with 31 archival CfA velocities locks a 32.6-year solution (**P = 80.801 ± 0.008 d**, **59.1 ± 4.0 M_Jup**) on a pure-retrograde halo orbit (V_φ = −125 km/s).

| Target (Gaia DR4) | Host / Halo Kinematics | Period [d] | Mass [M_Jup] | Pred. K₁ [km/s] |
| :--- | :--- | :---: | :---: | :---: |
| **LP 994-82** (`4854056078118801280`) | GSE core (V_φ = −3, v_Toomre = 400 km/s) | 733.5 ± 11.6 | **35.6 ± 3.2** | 0.99 |
| **`2382775086190671744`** | Halo sdM (v_Toomre ≥ 279 km/s, RV-less) | 836.4 ± 5.2 | **58.8 ± 4.5** | 3.49 |
| **`6598797447316094336`** | GSE esdM (V_φ = +29, v_Toomre = 320 km/s) | 490.2 ± 1.1 | **77.1 ± 5.3** | 5.40 |
| **`3571734390068950144`** | Halo usdM (H−K = −0.08, v_Toomre ≥ 211 km/s) | 450.3 ± 1.7 | **76.0 ± 6.0** | 4.23 |
| **G 178-27 b** (`1481594740223134464`) | Retrograde (V_φ = −125 km/s, [M/H] ≈ −1.5) | 80.801 ± 0.008 | **59.1 ± 4.0** | 3.37 |

## Discussion & Conclusion

While LP 994-82 b (35.6 M_Jup) and G 178-27 b (59.1 M_Jup) are firmly substellar even at solar metallicity, the two ~76 M_Jup M-subdwarf companions sit near the solar hydrogen-burning limit and require spectroscopic `[Fe/H]` to confirm their substellar boundary, and two hosts lack systemic radial velocities. Just 2–3 high-resolution optical or near-infrared spectra per target will confirm the 1–5 km/s orbital reflex, check for double-lined stellar twins, and pin down host metallicities.
