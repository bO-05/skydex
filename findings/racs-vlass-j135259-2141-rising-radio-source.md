---
id: racs-vlass-j135259-2141-rising-radio-source
name: Off-nuclear five-year GHz radio flare in a faint blue galaxy
short_description: An unrecorded extragalactic radio source climbed fifteenfold over five years just off-center of a faint blue galaxy.
claim: Multi-epoch VLASS (< 0.46 to 3.20 mJy/beam at 3 GHz, 21.2σ) and ASKAP RACS (0.53 to 8.06 mJy/beam at 1.37 GHz, +26.70σ) imaging reveals an unreported five-year radio transient with an optically thin 1.4–3 GHz spectrum (α_1.4-3 = −1.18 peak, −0.68 integrated). Localized 1.25″ from the center of a WISE-faint (W2 undetected) r = 20.09 blue disk galaxy without optical flares or X-ray counterparts, it is a candidate off-nuclear synchrotron transient or obscured AGN.
claim_type: new discovery
status: candidate
kind: radio-transient
uat:
  - Radio transient sources
  - Extragalactic radio sources
  - Tidal disruption
moving: false
discoverer: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
discovered_date: "2026-12-18"
viewer: data-plot
images:
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 208.24703673
  dec_deg: -21.69317152
  epoch_mjd: 60582.81354
identifiers:
  - "RACS J135259.29-214135.4"
  - "VLASS J135259.29-214135.4"
  - "RACS_1342-23_865"
  - "RACS_1342-23_715"
  - "RACS_1357-18_8108"
  - "DESI DR10 2083m217-1135"
summary_rows:
  - label: ASKAP 1.37 GHz rise
    value: 0.53 → 8.06 mJy/beam (+26.70σ)
    dim: RACS_1342-23 (2021–2024)
  - label: VLASS 3.0 GHz rise
    value: < 0.46 → 1.55 → 3.20 mJy/beam (21.2σ)
    dim: 2019–2024 (4.73 mJy integrated)
  - label: Late 2024 SED
    value: Optically thin α = −1.18 (pk) to −0.68 (int)
    dim: 1.37–3.0 GHz (52 d sep)
  - label: Host offset
    value: 1.250″ WNW of r = 20.09 SER center
    dim: W1 = 20.67 AB, W2 undetected
  - label: Optical / X-ray
    value: 0 ZTF alerts, 0 HEASARC, eRASS1 52.4″ N
    dim: quiescent in ZTF DR
viewer_data:
  export_pill: ASKAP and VLASS multi-epoch radio light curve (RACS J135259-2141)
  plot:
    title: RACS/VLASS J135259.29-214135.4 multi-epoch radio light curve
    x_label: MJD
    y_label: Peak flux density (mJy/beam)
    series:
      - label: ASKAP RACS_1342-23 / 1357-18 (0.89–1.66 GHz)
        points:
          - [59263.8, 0.530]
          - [59601.0, 2.262]
          - [59674.8, 1.909]
          - [59724.5, 3.436]
          - [60316.0, 6.668]
          - [60635.0, 8.064]
      - label: VLASS 3 GHz (Quick Look)
        points:
          - [58668.1, -0.073]
          - [59622.5, 1.549]
          - [60582.8, 3.196]
reproduce:
  command: "python3 -I -B findings/code/racs-vlass-j135259-2141-rising-radio-source/verify.py"
  files:
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/verify.py
      label: Standard-library verifier checking ASKAP +26.70 sigma rise, VLASS flux growth, SED slope, and plot points
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/radio_photometry.csv
      label: VLASS1.2–3.2 cutout fits and 34 CASDA ASKAP forced-photometry rows
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/measurements.json
      label: DR10 host Tractor parameters, RFC calibrator scaling, field frame tie, and X-ray/optical summaries
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/searches.json
      label: Archive novelty searches, positive controls, and ATLAS timeout gap log
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/archive.json
      label: Public CADC, CASDA, Legacy DR10, and IRSA dataset identifiers
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/manifest.json
      label: Byte sizes and integrity digests for bundled files
  data_inputs:
    - CADC VLASS1.2, VLASS2.2, VLASS3.2 Quick Look pbcor.tt0 cutouts (T05t21.J135208-213000)
    - CSIRO CASDA ASKAP RACS native scheduling-block forced photometry (16 included SBs)
    - DESI Legacy Survey DR10 brick 2083m217 Tractor catalog
    - ALeRCE, IRSA ZTF DR, NEOWISE-R, VizieR, NED, SIMBAD, and HEASARC TAP
credit:
  observed_by: CSIRO ASKAP RACS, NRAO VLASS, DESI Legacy Survey, ZTF
  measured_by: Josh Ludan, with AI agents (Claude, Gemini)
  found_by: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
data:
  survey: CSIRO ASKAP RACS, NRAO VLASS, DESI Legacy Survey DR10
  release: RACS native SB images, VLASS1.2–3.2 QL, Legacy DR10
  usage_rules: Public CSIRO CASDA, NRAO CADC, and NOIRLab archival releases; cite source surveys.
known_check:
  date: "2026-12-17"
  sources: TNS, NED, SIMBAD, NASA ADS, Gordon+2025, VAST DR1, CASDA AS110, RFC 2026d, NVSS, FIRST, eRASS1, 2RXS, HEASARC, Skydex
  result: |
    Zero matches in TNS, ADS, Gordon+2025, VAST DR1, NVSS, FIRST, AT20G, or Skydex. Single-epoch 2022
    RACS continuum components exist in CASDA without prior variability attribution; nearest SIMBAD/eRASS1
    source lies 44.8″–52.4″ north (>23σ away). See findings/code/racs-vlass-j135259-2141-rising-radio-source/searches.json.
reported_to: not yet
---

## Plain-language summary

Over five years of southern sky surveys, a previously unrecorded radio source near the outskirts of a faint blue galaxy grew roughly fifteenfold into late 2024. Because the host shows no active black-hole infrared dust colors or optical flares, this slow GHz rise points to an off-center relativistic explosion, an intermediate-mass black hole tidal disruption event, or a deeply hidden active nucleus.

## Introduction

Slowly rising off-nuclear GHz transients provide rare probes of off-axis gamma-ray bursts, wandering or intermediate-mass black holes, and dust-obscured nuclear outbursts. Here we characterize an unreported, monotonically brightening radio flare localized `1.250″` west-northwest of a faint, WISE-faint disk galaxy.

## Methods

We extracted forced peak and 2D Gaussian flux densities across CADC VLASS Epochs 1.2–3.2 (`3 GHz` Quick Look) and homogeneous native CSIRO ASKAP RACS images (`0.89–1.66 GHz`, `2021–2024`), cross-matched against Legacy DR10 (`2083m217`), ZTF DR, ALeRCE, NEOWISE-R, VizieR, SIMBAD, NED, and HEASARC. Calibrator `RFC J1354-2123` (`0.42°` away) and three steady continuum field sources (`F1–F3`) served as flux-scale and astrometric controls (with `F3` tying VLASS to DR10 within `0.498″`), while mosaic coadds and off-edge `NaN` cutouts were excluded.

## Results

ASKAP native photometry on tile `RACS_1342-23` (`1367.5 MHz`) confirms a monotonic `+26.70σ` rise from `0.530 ± 0.193 mJy/beam` (`2021-02-18`) through `3.436 ± 0.198 mJy/beam` (`2022-05-25`) to `8.064 ± 0.206 mJy/beam` (`39.2σ`, `2024-11-21`), echoed one week later on adjacent `SB68604` (`8.522 ± 0.379 mJy/beam`). VLASS `3 GHz` climbs from `< 0.46 mJy/beam` (`2019-07-04`) to `1.549 ± 0.133` (`2022-02-12`) and `3.196 ± 0.151 mJy/beam` (`4.727 mJy` integrated, `21.2σ`, `2024-09-29`), yielding an optically thin `1.4–3 GHz` spectrum (`α_1.4-3 = −1.18` peak, `−0.68` integrated across `52 d`; `0.94 GHz` preceded by `319 d`, leaving any low-frequency turnover unconstrained) while `RFC J1354-2123` and `F1–F3` hold within `±10%` of their means. The blue DR10 disk host (`r = 20.093`, `n = 0.686`, `shape_r = 2.311″`, `W1 = 20.67 AB`, `W2` `1.2σ`) has zero ZTF alerts (`30` quiet DR epochs) and zero X-ray detections.

| Survey / Epoch | Frequency (GHz) | MJD | Peak Flux (mJy/beam) | S/N |
|---|---:|---:|---:|---:|
| VLASS 1.2 QL | `3.00` | `58668.1` | `-0.073 ± 0.154` | `< 3σ` |
| ASKAP `SB23101` | `1.37` | `59263.8` | `0.530 ± 0.193` | `2.8σ` |
| ASKAP `SB56869` | `0.94` | `60316.0` | `6.668 ± 0.206` | `32.4σ` |
| VLASS 3.2 QL | `3.00` | `60582.8` | `3.196 ± 0.151` | `21.2σ` |
| ASKAP `SB68302` | `1.37` | `60635.0` | `8.064 ± 0.206` | `39.2σ` |

## Discussion

This optically silent, five-year radio turn-on with an optically thin `1.4–3 GHz` spectrum offset `1.25″` from a star-forming disk without AGN dust colors favors an off-nuclear synchrotron transient or heavily obscured active nucleus. Caveats include the unknown redshift, potential disk asymmetry centroid bias (`shape_r = 2.31″`) alongside southern VLASS QL astrometric systematics (`0.50″` `F3` tie residual; E2.2 vs E3.2 offset `1.44″` vs `1.25″`), static 2022 CASDA RACS entries lacking variability tags, upstream ATLAS timeout, and `18` dropped mosaic/edge ASKAP frames. An optical spectrum of the `r = 20.09` host (VLT/FORS2, Magellan/IMACS, or Keck/LRIS) plus VLA A-configuration C/X-band (`4–12 GHz`) imaging will measure the redshift, `0.2″` offset, and broadband spectrum.
