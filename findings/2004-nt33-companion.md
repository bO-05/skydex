---
id: 2004-nt33-companion
name: A candidate moon of (444030) 2004 NT33
short_description: Webb saw a faint signal switch sides beyond Neptune
claim: Two JWST/NIRSpec visits show a candidate companion at separations of about 0.24″ and 0.21″ in the 3.4–4.1 μm band. Gravitational binding remains
  unconfirmed.
claim_type: new discovery
kind: Candidate trans-Neptunian satellite
uat:
- Trans-Neptunian objects
moving: true
discoverer: Krishiv Thakuria (@Krishiv-Thakuria)
discovered_date: '2026-12-14'
viewer: data-plot
images:
  cutout: findings/assets/2004-nt33-companion/2022-12-06.webp
  cutout_label: JWST NIRSpec · 2022-12-06 · 2.91–3.05 μm · interpolated
  cutouts:
  - src: findings/assets/2004-nt33-companion/2022-12-06.webp
    label: JWST NIRSpec · 2022-12-06 · 2.91–3.05 μm · interpolated
    crosshair: &id001
    - 0.5286311686081548
    - 0.7510806679438842
  - src: findings/assets/2004-nt33-companion/2024-11-07.webp
    label: JWST NIRSpec · 2024-11-07 · 2.91–3.05 μm · interpolated
    crosshair:
    - 0.4240086018051604
    - 0.2950320246865846
  crosshair: *id001
  fov_arcsec: 1.0
  scale_label: 1″ field · false color
coords:
  ra_deg: 333.75795583957773
  dec_deg: 22.26275671992533
  epoch_mjd: 60621.3148536603
identifiers:
- '444030'
- 2004 NT33
- K04N33T
summary_rows:
- label: Webb visits
  value: 2 visits, 8 exposures
- label: Epoch spacing
  value: 702 days
- label: Change in direction
  value: About 166°
viewer_data:
  plot:
    mode: scatter
    x_label: East offset (mas)
    y_label: North offset (mas)
    series:
    - label: '2022-12-06'
      points:
      - - -4.58
        - -268.56
      - - -2.1
        - -242.49
      - - -30.09
        - -254.15
      - - -10.26
        - -261.58
    - label: '2024-11-07'
      points:
      - - 56.89
        - 216.66
      - - 77.15
        - 214.85
      - - 64.47
        - 208.31
      - - 86.1
        - 203.06
reproduce:
  command: python3 findings/code/2004-nt33-companion/verify.py 2004-NT33
  files:
  - path: findings/code/2004-nt33-companion/positions.csv
    label: positions.csv
  - path: findings/code/2004-nt33-companion/exposures.csv
    label: exposures.csv
  - path: findings/code/2004-nt33-companion/visits.csv
    label: visits.csv
  - path: findings/code/2004-nt33-companion/verify.py
    label: Reproduce the tables from the pinned public repo
  repo: https://github.com/Krishiv-Thakuria/2004-NT33/tree/764471a006fbd9a38546cbc2867cccc9ee0664f5
  data_inputs: Public MAST JWST s3d products, exact identifiers and URLs in inputs/manifest.csv of the pinned repository.
credit:
  observed_by: JWST 2418 (PI Noemí Pinilla-Alonso) and 4627 (PI Michael E. Brown)
  measured_by: Krishiv Thakuria (@Krishiv-Thakuria) with OpenAI Codex
  found_by: Krishiv Thakuria (@Krishiv-Thakuria)
data:
  survey: JWST NIRSpec IFU
  release: Public calibrated MAST data, programs 2418 and 4627
  usage_rules: Derived public cutouts and measurements. Credit NASA, ESA, CSA, STScI and the observing teams.
known_check:
  date: '2026-12-16'
  sources:
  - JPL Small-Body Satellites
  - Johnston satellite and binary lists
  - Skydex index
  - arXiv
  - OpenAlex
  - SIMBAD
  - Gaia DR3
  - ALeRCE
  - SkyBoT
  - JPL Horizons
  result: No companion report identified by designation. JPL returned 537 satellites including Actaea. A Skydex Planet Nine audit mentions only the primary.
    JPL Horizons (500@-170, astrometric RA and Dec at both MJD-AVG times) agrees with Webb tracking coordinates within 0.03 arcsec. Coordinates and IDs
    describe the moving primary at the 2024 visit. The geocentric SkyBoT check recovered NT33 with a 54.6 arcsec offset, so its cone cannot clear the Webb
    sightline. Gaia and ZTF matches at 8.5–8.8 arcsec from the tracking position are outside the plotted field at that midpoint. SIMBAD returned zero within
    30 arcsec. Zenodo, VSX and NED unavailable. No complete coordinate-based literature, ExoFOP or MPC archive clearance. Priority unresolved.
reported_to: not yet
---

## Plain-language summary

A faint patch of light appeared south of the distant world 2004 NT33 in December 2022 and north of it in November 2024. A moon could explain both observations, but we cannot yet tell whether gravity holds the two objects together.

## Introduction

Webb tracked this Kuiper Belt object during two visits 702 days apart. The possible companion blends into the primary, so the key question is whether the extra light comes from a second object or from how the instrument spreads light.

## Methods

We fitted two elliptical Gaussian profiles of common shape to wavelength medians from the public NIRSpec cubes and checked the direction of the asymmetry separately using a sky-subtracted third moment. In the eight individual exposures we restricted fitted separations to 1.65–4 pixels, which can bias the offsets plotted here. The cutouts show interpolated infrared brightness near 3 μm, a range chosen after inspecting the spectra.

## Results

The reference fits give the positions below, with potential systematic errors of tens of milliarcseconds. The asymmetry points southward in all four earlier exposures and northward in all four later ones. During the 2024 visit a fixed background source would shift about 13.5″ relative to the target, while the fitted offset changed by about 0.03″.

| Visit | Separation at 3.4–4.1 μm | Direction east of north |
|---|---:|---:|
| 6 Dec 2022 | 0.24″ | 186° |
| 7 Nov 2024 | 0.21″ | 20° |

## Discussion

The [original controls](https://github.com/Krishiv-Thakuria/wonder/blob/af7c13ef9b4f1c0a0c35fb416c132de10667e20c/discover-a-previously-unknown-moon-orbiting-a-dwarf-planet-o/NT33.md) found stronger asymmetry in two of 31 other prism targets and neither of two grating targets. These retrospective checks cannot exclude optical effects or an unbound alignment, and we omitted ambiguous ground-based images from the position table. Independent detector-level analysis with a calibrated point-source model and additional resolved visits would test the moon interpretation.
