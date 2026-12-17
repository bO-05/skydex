---
id: post-csc-chandra-nearby-galaxy-hlx-null-and-mcg0203061-x1
name: "Post-CSC 2.2 Chandra Off-Nuclear HLX Null (456 Galaxies) & MCG -02-03-061 X-1"
short_description: "456 nearby galaxies bound off-nuclear hyper-luminous X-ray sources below 0.66%, plus one new spiral-arm source"
claim: "A uniform off-nuclear (r > 2.5\", within 1.15 R_25) point-source search across 570 post-CSC 2.2 (2024-2026) public Chandra ACIS observations covering 456 verified on-chip nearby HECATE galaxies (1 < D <= 105 Mpc; 1,116.8 arcmin^2 unique galaxy area and 1,357.5 arcmin^2 matched [1.8, 3.0] R_25 control annuli) finds zero novel hyper-luminous X-ray sources (HLXs, L_X >= 1e41 erg/s) after blindly recovering known Type IIn supernova AT 2020ywx (1.45e41 erg/s) and tadpole-dwarf ULX LEDA 36252 / Kiso 5639 (4.44e40 erg/s), establishing completeness-calibrated 95% CL upper bounds of f_HLX < 0.66% per galaxy (N_eff = 455.5 / 456) and < 3.2e-3 per 10^10 M_sun (M_eff = 9.32e12 M_sun). At L_X >= 2e40 erg/s, 9 in-galaxy detections match the 9 control-annulus sources (8.72 expected random interlopers), leaving one uncataloged serendipitous off-nuclear survivor: MCG -02-03-061 (PGC 3584) X-1 (ObsID 28248, 15.6\" / 7.1 kpc = 0.39 R_25 on the outer blue spiral arm, C = 12, P_B = 3.2e-24, KS p = 0.980, L_X = 4.08e40 erg/s, arm-subtracted log(f_X/f_O) = +1.03, zero Gaia DR4/CSC 2.2/4XMM/Milliquas matches)."
claim_type: null-result
kind: off-nuclear-hlx-calibrated-null
uat:
  - "Intermediate-mass black holes"
  - "Ultraluminous x-ray sources"
  - "X-ray point sources"
  - "Spiral galaxies"
moving: false

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/post-csc-chandra-nearby-galaxy-hlx-null-and-mcg0203061-x1/figure.webp"
  figure_caption: "A: Completeness-calibrated N_eff(L_X) and 95% CL upper bound f_HLX (< 0.66%/gal at 1e41 erg/s) across 456 verified on-chip nearby galaxies. B: In-galaxy (< 1.15 R_25, N = 9) versus matched control-annulus (1.8-3.0 R_25, N = 9; 8.72 expected random interlopers) L_X distributions showing blind recovery of AT 2020ywx and sole novel extreme-ULX survivor MCG -02-03-061 X-1. C: Legacy DR10 + Chandra 0.5-7 keV overlay of MCG -02-03-061 X-1 at 15.6\" (7.1 kpc, 0.39 R_25). D: Steady arrival-time CDF (KS p = 0.980) and photon energy histogram (0.83-5.41 keV)."

coords:
  ra_deg: 15.01273
  dec_deg: -11.08252
  epoch_mjd: 60581.0

identifiers:
  - "MCG -02-03-061 (PGC 3584) X-1"
  - "Post-CSC 2.2 HECATE D <= 105 Mpc (456 on-chip galaxies)"

summary_rows:
  - label: verified galaxies
    value: "456 on-chip"
    dim: "570 post-CSC 2.2 ObsIDs, 1 < D <= 105 Mpc"
  - label: 95% CL HLX bound
    value: "< 0.66% / gal"
    dim: "N_eff = 455.5 (>=1e41 erg/s), 0 novel HLXs"
  - label: mass-normalized bound
    value: "< 3.2e-3 / 10^10 Msun"
    dim: "M_eff = 9.32e12 Msun"
  - label: interloper parity
    value: "9 in-gal vs 9 ctrl"
    dim: "8.72 expected random interlopers (>=2e40 erg/s)"
  - label: sole <1e41 survivor
    value: "MCG -02-03-061 X-1"
    dim: "4.08e40 erg/s, 7.1 kpc, log(fX/fO) = +1.03"

reproduce:
  command: "python3 findings/code/post-csc-chandra-nearby-galaxy-hlx-null-and-mcg0203061-x1/reproduce.py"
  files:
    - path: findings/code/post-csc-chandra-nearby-galaxy-hlx-null-and-mcg0203061-x1/reproduce.py
      label: Pure-stdlib Poisson bound, control-annulus, and MCG -02-03-061 X-1 verifier
    - path: findings/code/post-csc-chandra-nearby-galaxy-hlx-null-and-mcg0203061-x1/sensitivity_curve.csv
      label: Verified on-chip N_eff(L_X) and 95% CL upper bounds from 2e40 to 1e42 erg/s
    - path: findings/code/post-csc-chandra-nearby-galaxy-hlx-null-and-mcg0203061-x1/in_galaxy_and_control_sources.csv
      label: All 9 in-galaxy and 9 control-annulus detections with veto dispositions
    - path: findings/code/post-csc-chandra-nearby-galaxy-hlx-null-and-mcg0203061-x1/summary.json
      label: Survey parameters, CSC 2.2 flux cross-calibration, and MCG -02-03-061 X-1 photons
  repo: null
  data_inputs: "Chandra Data Archive Level-2 ACIS event files (MJD >= 60310, 2024-2026), CXC CALDB Cycle 23-27 ACIS ARFs, HECATE v1.1, SGA-2020, ESA Gaia DR4, Legacy Surveys DR10 FITS cutouts, CSC 2.2, 4XMM-DR14, eRASS1, and Milliquas."

credit:
  observed_by: "NASA Chandra X-ray Observatory, Legacy Surveys (DR10), and ESA Gaia Mission (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind-referee audit; not human peer-reviewed)"

data:
  survey: "Chandra ACIS (Post-CSC 2.2) + HECATE v1.1 + Legacy Surveys DR10"
  release: "Public Chandra Level-2 ACIS archive (2024-01-01 to 2026-12-16)"
  usage_rules: "Public NASA/CXC, Legacy Surveys, and ESA Gaia archival data."

known_check:
  date: "2026-12-17"
  sources:
    - "CSC 2.2, 4XMM-DR14, eROSITA eRASS1, Milliquas, TNS, and ESA Gaia DR4"
    - "SIMBAD, OpenAlex, Zenodo API, and Skydex internal catalog (1,331 findings)"
  result: "ESO 243-49 HLX-1, AT 2020ywx, and LEDA 36252 / Kiso 5639 recovered strictly as blind positive controls; 0 novel HLXs (>=1e41 erg/s); sole uncataloged sub-HLX survivor MCG -02-03-061 X-1 has zero prior catalog, OpenAlex, Zenodo, or Skydex matches."

reported_to: "not yet"
---

## Plain-language summary

Wandering intermediate-mass black holes stripped from merged satellite galaxies can shine as hyper-luminous X-ray sources (HLXs) far from a galaxy's center. Searching `456` nearby galaxies in `2024–2026` Chandra X-ray images, we find zero new HLXs—tightening their occurrence to below `0.66%` per galaxy—and isolate one uncataloged extreme ultraluminous X-ray candidate (`MCG -02-03-061 X-1`) sitting on an outer spiral arm.

## Introduction

Hyper-luminous X-ray sources ($L_X \ge 10^{41}\ \mathrm{erg\,s^{-1}}$) like `ESO 243-49 HLX-1` are premier off-nuclear IMBH candidates, yet background quasars and interacting supernovae heavily contaminate raw galaxy cross-matches. Auditing the newly public post-CSC 2.2 (`2024–2026`) Chandra archive with on-chip matched control annuli provides an independent, interloper-calibrated occurrence bound.

## Methods

We ran a uniform off-nuclear ($r_{\rm nuc} > 2.5''$, within elliptical $1.15\,R_{25}$) point-source detector (`C >= 6`, $P_B \le 10^{-5}$, `>= 4` distinct frames, `>= 2` chip pixels, `0.5–7.0 keV`, Cycle 23–27 CXC CALDB ARFs) across `570` clean post-CSC 2.2 Chandra ACIS observations covering `456` verified on-chip nearby HECATE galaxies (`1 < D <= 105 Mpc`, `1,116.8 arcmin^2` unique galaxy area; `131` off-chip FOV matches and `14` bright cluster cores excluded). We simultaneously ran the exact detector on matched outer control annuli (`[1.8, 3.0] R_25`, `1,357.5 arcmin^2`) and computed per-galaxy Poisson completeness $N_{\rm eff}(L_X) = \sum P(\mathrm{Pois}(\mu_i) \ge 6)$.

## Results

Positive-control and CSC 2.2 checks verified `ESO 243-49 HLX-1`, blindly recovered interacting Type IIn supernova `AT 2020ywx` (`1.45e41 erg/s`, sole in-galaxy detection above $10^{41}\ \mathrm{erg\,s^{-1}}$ vs `4` control-annulus interlopers) and tadpole-dwarf ULX `LEDA 36252 / Kiso 5639` (`4.44e40 erg/s`), and detected `4.4×` and `12.4×` brightenings of known CSC 2.2 ULXs in `NGC 4496A` and `NGC 4689`. Zero novel off-nuclear HLXs survive, yielding tight 95% CL bounds:

| $L_X$ Threshold (`0.5–7 keV`) | $N_{\rm eff}$ (`/ 456`) | $\ge 95\%$ Complete | 95% CL $f_{\rm HLX}$ / gal | $M_{\rm eff}$ ($M_\odot$) | 95% CL / $10^{10}\,M_\odot$ |
|---|---:|---:|---:|---:|---:|
| `2e40 erg/s` | `430.6` | `367` | `< 0.70%` | `8.49e12` | `< 0.0035` |
| `5e40 erg/s` | `452.9` | `447` | `< 0.66%` | `9.22e12` | `< 0.0032` |
| **`1e41 erg/s` (HLX)** | **`455.5`** | **`453`** | **`< 0.66%`** | **`9.32e12`** | **`< 0.0032`** |
| `2e41 erg/s` | `456.0` | `456` | `< 0.66%` | `9.34e12` | `< 0.0032` |

At $L_X \ge 2\times 10^{40}\ \mathrm{erg\,s^{-1}}$, `9` unique in-galaxy sources match `9` control-annulus sources (`8.72` expected random interlopers). Eight are vetoed as known transients, CSC 2.2 ULXs, or nuclei, leaving one uncataloged serendipitous survivor: **`MCG -02-03-061` (`PGC 3584`) `X-1`** (`ObsID 28248`, `6.0 ks`, `15.59"` / `7.12 kpc` / `0.39 R_25` west on the outer blue spiral arm; `C = 12` in `1.5"`, `13` in `2.0"`, $P_B = 3.2\times 10^{-24}$, steady `KS p = 0.980`, `HR = 0.00`, $L_{0.5\text{–}7} = 4.08_{-1.16}^{+1.56}\times 10^{40}\ \mathrm{erg\,s^{-1}}$, arm-subtracted Legacy DR10 counterpart `g = 22.67, r = 22.42` giving $\log(f_X/f_O) = +1.03$).

## Discussion

The exact `9` vs `9` in-galaxy-to-control-annulus parity proves that optical, Gaia, and catalog vetoes are essential for any off-nuclear HLX claim. A complementary `200 Mpc` SGA-2020 sweep (`358` ObsIDs) likewise found zero mimic-vetoed novel HLXs. For `MCG -02-03-061 X-1`, $\log(f_X/f_O) = +1.03$ rules out a foreground star; optical spectroscopy of the faint blue counterpart and a second X-ray epoch will distinguish an extreme spiral-arm ULX from a faint ($r = 22.4$) background quasar.
