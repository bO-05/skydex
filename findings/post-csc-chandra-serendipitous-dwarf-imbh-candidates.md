---
id: post-csc-chandra-serendipitous-dwarf-imbh-candidates
name: "PGC 2188447"
batch_count: 3
short_description: "Three previously uncataloged hard X-ray dwarf-galaxy black-hole candidates in 2024-2026 Chandra images"
claim: "A uniform cross-match of 2,238 high-latitude post-CSC 2.2 (2024-01-01 to 2026-12-16; MJD >= 60310) public Chandra ACIS-imaging observations against 1,197 on-chip DESI DR1 Extragalactic Dwarfs (892 ObsIDs stacked), 324 HECATE dwarfs, and 197 SGA-2020 dwarfs identifies three serendipitous, previously uncataloged nuclear hard X-ray sources absent from CSC 2.1/2.2, 4XMM-DR14, eRASS1, and Milliquas: PGC 2188447 (tidally disrupted blue dwarf, log M* = 9.50, ObsID 29879, C = 20, P_B = 8.7e-28, tie-registered offset 0.24\", HR = +0.30, L_X(0.5-7) = 2.16e40 erg/s = 11.8x Lehmer+16 XRB), DESI 39627802395285182 (optically pure-SF low-mass dwarf, z = 0.09725, log M* = 8.55, ObsID 29918, C = 5, P_B = 2.7e-6, tie-registered offset 0.36\", HR = +0.20, L_X(0.5-7) = 9.72e40 erg/s = 157x Lehmer+16 and 35x low-Z XRB), and multi-epoch confirmed DESI 39627655259099346 (2011 + six April 2026 NGC 4941 exposures, C = 7, P_B = 3.3e-7, tie-registered offset 0.31\", HR = +0.43, L_X(0.5-7) = 6.52e40 erg/s = 13.4x Lehmer+16; borderline mass log M*_CIGALE = 9.47 vs log M*_SAGA = 9.90)."
claim_type: new discovery
kind: dwarf-galaxy-imbh-candidates
uat:
  - "Intermediate-mass black holes"
  - "Dwarf galaxies"
  - "X-ray active galactic nuclei"
  - "X-ray point sources"
moving: false

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/post-csc-chandra-serendipitous-dwarf-imbh-candidates/figure.webp"
  figure_caption: "Top: 30\" x 30\" Legacy Surveys DR10 cutouts of PGC 2188447, DESI 39627802395285182, and DESI 39627655259099346 overlaid with Chandra ACIS 0.5-7 keV photons (colored by energy) and 1.5\" apertures. Bottom left: Observed 2-10 keV luminosity versus Lehmer+ (2016) XRB budget with positive controls NGC 4395 and Henize 2-10. Bottom center: DESI DR1 rest-frame Halpha/[N II] spectrum of optically hidden dwarf DESI 39627802395285182. Bottom right: Stacked hard photon energy histograms (0.5-6.5 keV)."

coords:
  ra_deg: 239.17340
  dec_deg: 41.87971
  epoch_mjd: 61179.0

identifiers:
  - "PGC 2188447"
  - "DESI 39627802395285182"
  - "DESI 39627655259099346"

summary_rows:
  - label: post-CSC 2.2 sample
    value: "1,197 + 324 dwarfs"
    dim: "DESI DR1 (892 ObsIDs) + HECATE (2024-2026)"
  - label: lead tidal dwarf
    value: "PGC 2188447"
    dim: "20 hard cts, 0.24\" tie, 11.8x Lehmer+16 XRB"
  - label: optically hidden dwarf
    value: "DESI 39627802395285182"
    dim: "logM = 8.55, 157x XRB, pure-SF DESI BPT"
  - label: multi-epoch dwarf
    value: "DESI 39627655259099346"
    dim: "2011 + 6x Apr 2026 obs, 7 cts, 13.4x XRB"
  - label: prior X-ray overlap
    value: "0 / 3"
    dim: "absent from CSC 2.2, 4XMM, eRASS1, Milliquas"

reproduce:
  command: "python3 findings/code/post-csc-chandra-serendipitous-dwarf-imbh-candidates/reproduce.py"
  files:
    - path: findings/code/post-csc-chandra-serendipitous-dwarf-imbh-candidates/reproduce.py
      label: Pure-stdlib statistical, flux, and Lehmer XRB verification script
    - path: findings/code/post-csc-chandra-serendipitous-dwarf-imbh-candidates/candidates.csv
      label: Photometry, astrometry, luminosity, and XRB-excess table for candidates and controls
    - path: findings/code/post-csc-chandra-serendipitous-dwarf-imbh-candidates/photons_and_ties.json
      label: Individual Chandra photon tables, Gaia DR4 field ties, and DESI spectral audit
  repo: null
  data_inputs: "Chandra Data Archive Level-2 ACIS event files (MJD >= 60310, 2024-2026), CXC CALDB Cycle 23-27 ACIS ARFs, DESI DR1 Extragalactic Dwarfs VAC & coadd spectra, HECATE v1.1, SGA-2020, ESA Gaia DR4, Legacy Surveys DR10, CSC 2.2, 4XMM-DR14, eRASS1, and Milliquas."

credit:
  observed_by: "NASA Chandra X-ray Observatory, DESI Collaboration (DR1), Legacy Surveys (DR10), and ESA Gaia Mission (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind-referee audit; not human peer-reviewed)"

data:
  survey: "Chandra ACIS (Post-CSC 2.2) + DESI DR1 + HECATE + Legacy Surveys DR10"
  release: "Public Chandra Level-2 ACIS archive (2024-01-01 to 2026-12-16) and DESI DR1"
  usage_rules: "Public NASA/CXC, DESI, Legacy Surveys, and ESA Gaia archival data."

known_check:
  date: "2026-12-17"
  sources:
    - "Chandra Source Catalog (CSC 2.1 / 2.2), 4XMM-DR14, eROSITA eRASS1, Milliquas"
    - "SIMBAD, OpenAlex, Zenodo API, and Skydex internal catalog (1,331 findings)"
    - "Chandra Cycle 24-27 proposal logs (targeted dwarf-AGN programs explicitly excluded)"
  result: "Zero prior X-ray catalog, Milliquas, OpenAlex, Zenodo, or Skydex detections for all three serendipitous sources; NGC 4395 and Henize 2-10 recovered strictly as positive controls."

reported_to: "not yet"
---

## Plain-language summary

Intermediate-mass black holes inside dwarf galaxies are a missing link in supermassive black hole growth, but star formation often hides them in optical light. Searching `2,238` newly public Chandra X-ray observations taken after the latest Chandra catalog cutoff (`2024–2026`), we uncover three previously uncataloged hard X-ray nuclei inside dwarf galaxies—including an optically star-forming dwarf radiating `157×` more X-rays than its stars can explain.

## Introduction

Finding accreting intermediate-mass black holes (IMBHs, $M_{\rm BH} \sim 10^{4}\text{–}10^{6}\,M_\odot$) in local dwarf galaxies ($M_* \le 10^{9.5}\,M_\odot$) constrains early black-hole seeding mechanisms (Greene et al. 2020). Because CSC 2.2 ends at `2023-12-31`, more than `43 Ms` of `2024–2026` public Chandra ACIS imaging remains systematically unsearched against DESI DR1 and local dwarf catalogs.

## Methods

We cross-matched all `2,238` high-latitude ($|b| \ge 12^\circ$, $t_{\rm exp} \ge 2\ \mathrm{ks}$) post-CSC 2.2 (`MJD >= 60310`) public Chandra ACIS Level-2 event files (`0.5–7.0 keV`, `grade in {0,2,3,4,6}`, `status = 0`) against `1,197` verified on-chip DESI DR1 Extragalactic Dwarfs (`892` ObsIDs stacked), `324` HECATE dwarfs, and `197` SGA-2020 dwarfs, explicitly excluding targeted dwarf-AGN proposals. Fluxes use Cycle 23–27 CXC CALDB ARFs ($\Gamma = 1.7$, $N_H = 3\times 10^{20}\ \mathrm{cm}^{-2}$, 90% PSF correction), astrometry is Gaia-DR4 field-tie registered, and stellar X-ray binary (XRB) budgets follow Lehmer et al. (2016) plus a conservative low-metallicity Lehmer et al. (2021) bound.

## Results

Positive controls recovered `NGC 4395` (`C = 2,639`, `0.24"` offset) and `Henize 2-10` (`C = 185`, `0.72"`). Across `1,197` on-chip DESI DR1 dwarfs (`0.17%` serendipitous detection fraction) plus HECATE, three uncataloged nuclear hard X-ray sources (`HR = +0.20` to `+0.43`, all photons on distinct frames and chip pixels, `0` foreground Gaia stars, `0` CSC 2.2 / 4XMM / eRASS1 / Milliquas matches) survive every veto:

| Candidate (`RA, Dec`) | ObsIDs (`ks`) | $\log M_*$ | $C$ ($C_s/C_h$) | $P_B$ | Tie Offset | $L_{0.5\text{–}7}$ ($10^{40}$ erg/s) | $L_{2\text{–}10}/L_{\rm XRB}^{\rm L16}$ |
|---|---|---:|---|---:|---:|---:|---:|
| **`PGC 2188447`** (`239.1734°, +41.8797°`) | `29879` (`47.5`) | `9.50` | `20` (`7/13`) | `8.7e-28` | `0.24"` | `2.16 [1.68, 2.77]` | `11.8x` (`3.9x` low-$Z$) |
| **`DESI 39627802395285182`** (`333.1354°, +0.5243°`) | `29918` (`24.7`) | `8.55` | `5` (`2/3`) | `2.7e-06` | `0.36"` | `9.72 [5.36, 16.6]` | **`157.2x`** (`34.8x` low-$Z$) |
| **`DESI 39627655259099346`** (`195.9989°, -5.5905°`) | 7 obs (`72.0`) | `9.47`* | `7` (`2/5`) | `3.3e-07` | `0.31"` | `6.52 [3.97, 10.2]` | `13.4x` (`3.0x` low-$Z$) |

`PGC 2188447` (`D = 147.9 Mpc`, `58"` serendipitous) shows a prominent northwest tidal tail in Legacy DR10 (`KS p = 0.394`). `DESI 39627802395285182` (`z = 0.09725`, `log M* = 8.55`, `KS p = 0.779`) is purely star-forming on the DESI DR1 BPT diagram (`log([N II]/Hα) = -0.82`, `log([O III]/Hβ) = +0.39`, narrow `Hα` FWHM `88 km/s`, `SFR = 0.21 M_sun/yr`), with only `0.14` random Luo+ (2017) background interlopers expected across all `1,197` dwarfs (`p_chance = 6.9e-6` within `0.36"`). `DESI 39627655259099346` (`z = 0.11648`) is independently detected in both 2011 (`ObsID 12836`, `C = 2`) and six April 2026 exposures (`C = 5`), though its SAGA mass (`log M* = 9.90` vs CIGALE `9.47`) places it at the dwarf boundary.

## Discussion

Pixel-level inspection also excluded targeted dwarf `DESI 39633219846409232` after showing an apparent `5.7σ` `[Fe X] 6376 Å` feature actually peaks at `Si II 6371.4 Å`. Because `5–20` counts constrain hardness ratios rather than full X-ray spectral slopes, optical spectroscopy of `PGC 2188447`, deeper X-ray/VLA follow-up of optically hidden `DESI 39627802395285182`, and bulge/disk SED mass modeling of `DESI 39627655259099346` are the immediate next tests.
