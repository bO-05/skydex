---
id: atrous-hsc-ls-seven-lsb-udg-dwarfs
name: HSC J145512.23+022234.4
batch_count: 7
short_description: "7 uncatalogued dual-facility HSC-DR3 x LS-DR10 UDGs & extreme LSB dwarfs found via B3-spline a-trous wavelets"
claim: "An independent B3-spline a-trous wavelet (J = 3..6) and annular ring-median LSB pipeline across 1,182 dual-covered Subaru HSC-SSP PDR3 and DESI Legacy Survey DR10 tiles (2.217 deg^2 covering 82 untouched z < 0.03 galaxy groups and 7 isolated fields; 3/4 Greco+18 controls + 9 unsolicited known UDGs recovered and excluded, 0/24 null false positives) discovers 7 previously uncatalogued, neighbor-masked, dual-facility ultra-diffuse and extreme LSB dwarf candidates (0 hits across 18 curated LSB/UDG catalogs; 3 unconditional blind AI-referee HOLDS led by 2.16 kpc quenched UDG HSC J145512.23+022234.4 and 1.66 kpc UDG HSC J112051.93+002634.0, plus 4 reconciled HOLDS WITH CAVEATS). Spectroscopic distances remain required to confirm z < 0.03 group membership."
claim_type: new discovery
kind: ultra-diffuse-and-lsb-dwarf-candidates
moving: false
hunt: lsb-dwarf-galaxies

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/atrous-hsc-ls-seven-lsb-udg-dwarfs/cutout_j145512.webp"
      label: "HSC J145512.23+022234.4 · HSC-DR3 gri (Quenched UDG, 2.16 kpc)"
    - src: "findings/assets/atrous-hsc-ls-seven-lsb-udg-dwarfs/cutout_j112051.webp"
      label: "HSC J112051.93+002634.0 · HSC-DR3 gri (Quenched UDG, 1.66 kpc)"
    - src: "findings/assets/atrous-hsc-ls-seven-lsb-udg-dwarfs/cutout_j112341.webp"
      label: "HSC J112341.01-011234.5 · HSC-DR3 gri (Quenched LSB Dwarf)"
    - src: "findings/assets/atrous-hsc-ls-seven-lsb-udg-dwarfs/cutout_j012522.webp"
      label: "HSC J012522.06+014149.0 · HSC-DR3 gri (NGC 533 LSB Dwarf)"
  crosshair: false
  fov_arcsec: 32
  scale_label: '32" FOV (0.168"/px Subaru HSC-DR3)'
  figure: "findings/assets/atrous-hsc-ls-seven-lsb-udg-dwarfs/figure.webp"
  figure_caption: 'Dual-facility Subaru HSC-DR3 (0.168"/px) and DESI Legacy Survey DR10 (0.262"/px) neighbor-masked 2D PSF-convolved Sersic fits and smooth 1.5"-smoothed residuals for six newly discovered uncatalogued UDGs and extreme LSB dwarfs.'

coords:
  ra_deg: 223.80095
  dec_deg: 2.37621
  epoch_mjd: 60000.0

identifiers:
  - "HSC J145512.23+022234.4"
  - "HSC J112051.93+002634.0"
  - "HSC J112341.01-011234.5"
  - "HSC J095138.08+010725.0"
  - "HSC J145449.27+030043.5"
  - "HSC J112536.76-004437.8"
  - "HSC J012522.06+014149.0"

summary_rows:
  - label: sample
    value: "7 dual-facility dwarfs"
    dim: "3 unconditional HOLDS + 4 caveated"
  - label: flagship udg
    value: "Re = 2.16 kpc"
    dim: "μ_0,g = 25.6–26.2, n = 0.66, 0 hits"
  - label: area searched
    value: "1,182 HSC×LS tiles"
    dim: "2.217 deg², 82 z < 0.03 groups"
  - label: prior-art check
    value: "0 / 18 catalogs"
    dim: "9 blind known UDGs caught & excluded"
  - label: controls
    value: "3/4 pos · 0/24 null"
    dim: "needs spec-z for group membership"

reproduce:
  command: "python3 findings/code/atrous-hsc-ls-seven-lsb-udg-dwarfs/reproduce.py"
  files:
    - path: "findings/code/atrous-hsc-ls-seven-lsb-udg-dwarfs/catalog.csv"
      label: "J2000 coordinates, projected z < 0.03 groups, neighbor-masked HSC/LS Sersic fits, physical radii, and referee verdicts for all 7 dwarfs"
    - path: "findings/code/atrous-hsc-ls-seven-lsb-udg-dwarfs/controls.json"
      label: "1,182-tile area, 18-catalog dedup counts, Greco+18 controls, and 0/24 null bounds"
    - path: "findings/code/atrous-hsc-ls-seven-lsb-udg-dwarfs/reproduce.py"
      label: "Pure-stdlib offline verification script validating surface-brightness, Sersic-index, and control gates"
  data_inputs: "Subaru HSC-SSP PDR3 g,r,i and DESI Legacy Survey DR10 g,r,z cutouts across 82 untouched Tempel+17 z < 0.03 groups and 7 isolated fields, Gaia DR4, AllWISE W3, Planck 857 GHz"

credit:
  observed_by: "Subaru HSC-SSP (PDR3), DESI Legacy Imaging Surveys (DR10), ESA Gaia (DR4), AllWISE, and Planck HFI"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent blind AI referee audits; not human peer-reviewed)"

data:
  survey: "Subaru HSC-SSP PDR3 & DESI Legacy Survey DR10"
  release: "Public PDR3 / DR10 archives (Dec 2026)"
  usage_rules: "NAOJ HSC-SSP and NOIRLab DESI Legacy Surveys open archives"

known_check:
  date: "2026-12-16"
  sources:
    - "SMUDGes II/III/V (Zaritsky+21/22/23; J/ApJS/261/11, J/ApJS/267/27)"
    - "Tanoglidis et al. 2021 (J/ApJS/252/18), Greco et al. 2018, Li et al. 2023, GOBLIN 2025"
    - "ELVES (Carlsten+22), MATLAS (Habas+20, Poulain+21, Marleau+25), Paudel+23, Zhang+25"
    - "Euclid Q1/DR1 catalogs, CfA SIMBAD TAP, NED"
    - "Live Skydex findings index (all prior lsb-dwarf-galaxies entries excluded; >= 9.0-15.5 deg away)"
  result: "0 curated LSB/UDG catalog matches across all 18 checked catalogs (HSC J145512.23+022234.4 and HSC J145449.27+030043.5 are also absent from Yang+25 cat5; Yang+25 raw boxes credited where present)."

reported_to: "not yet"
---

## Evidence

Applying an independent **2D separable B3-spline à-trous wavelet decomposition (`J = 3, 4, 5, 6` spanning `2.69"–21.50"`) + annular ring-median background (`30"–48"`) + fine-wavelet diffusive inpainting** pipeline across **1,182 dual-covered Subaru HSC-SSP PDR3 (`0.168"/px`) × DESI Legacy Survey DR10 (`0.262"/px`) tiles (`2.217 deg^2` covering `82` untouched `z < 0.03` Tempel+17 galaxy groups and `7` isolated fields)** discovers **7 previously uncatalogued, neighbor-masked, dual-facility UDGs and extreme LSB dwarfs**.

All **7** survived independent zero-contamination blind AI refereeing (**AI-refereed, same model family, not human peer-reviewed**): **3 unconditional `HOLDS`** plus **4 reconciled `HOLDS WITH CAVEATS`**. All 7 have `0` curated hits across 18 published LSB/UDG catalogs, smooth single-Sérsic residuals (`0` background cluster knots), and flat dust/cirrus backgrounds (`E(B-V) = 0.025–0.053`, `WISE W3` flat).

**Controls:** Blindly recovered `3 / 4` targeted Greco+18 UDGs (`Re` within `4.8–7.3%`, `g - r` within `0.01–0.03 mag`) plus **9 unsolicited blind known UDGs** (`SMUDGes`, `Tanoglidis+21`, `GOBLIN`, `Li+23`) caught and excluded by our 18-catalog dedup sieve, with **`0 / 24`** false positives across sign-inverted sky and Galactic-cirrus/bright-star null controls.

## Measured

### Tier 1 — Unconditional Blind-Referee `HOLDS` (3 Systems)

| Designation | RA, Dec (deg) | Projected Group (`z`, `D`) | HSC-DR3 `g` (`Re`, `μ_0,g`, `n`, `g−r`) | LS-DR10 `g` (`Re`, `μ_0,g`, sep) | `Re` (kpc) | Class & Prior-Art Status |
|---|---|---|---|---|---:|---|
| **`HSC J145512.23+022234.4`** | `223.80095, +2.37621` | `T17_84984 / LEDA 1225921` (`0.0273`, `124 Mpc`) | `3.22–3.45"`, `25.61–26.24`, `0.66`, `0.68` | `4.14–4.17"`, `25.58–25.96`, `0.14"` | `2.10–2.16` | Giant quenched UDG (`0` hits in ALL catalogs incl. Yang+25; `0` GALEX). |
| **`HSC J112051.93+002634.0`** | `170.21639, +0.44278` | `T17_63469 / KPAIR J1120` (`0.0255`, `116 Mpc`) | `2.96–3.08"`, `25.44–25.47`, `0.68`, `0.63` | `3.13–3.15"`, `25.14–25.35`, `0.09"` | `1.62–1.66` | Canonical quenched UDG (`0` curated hits; Yang+25 box credited; `0` GALEX). |
| **`HSC J112341.01-011234.5`** | `170.92086, -1.20958` | `T17_67073 / SDSSCGB 113.2` (`0.0198`, `89 Mpc`) | `3.17–3.20"`, `25.68–25.71`, `0.63`, `0.57` | `2.97–3.29"`, `25.28–25.43`, `0.35"` | `1.28–1.35` | Extreme quenched sub-UDG LSB dwarf (`0` curated hits; `0` GALEX). |

### Tier 2 — Blind-Referee `HOLDS WITH CAVEATS` (4 Systems, Reconciled)

| Designation | RA, Dec (deg) | Projected Group (`z`, `D`) | Reconciled Dual-Facility `Re` & `μ_0,g` | Reconciled Class & Caveats |
|---|---|---|---|---|
| **`HSC J095138.08+010725.0`** | `147.90865, +1.12361` | `T17_71798 / Z 7-48` (`0.0216`, `98 Mpc`) | HSC `3.49"`, `25.56`; LS `3.21"`, `25.93` (`0.81"` sep) | Borderline quenched near-UDG (`1.52 kpc`, `1.30 kpc` circ; `z_phot = 0.63 ± 0.30`). |
| **`HSC J145449.27+030043.5`** | `223.70528, +3.01208` | `T17_9908 / SDSS-C4 1194` (`0.0279`, `127 Mpc`) | HSC `2.40–3.63"`, `25.36`; LS `2.57–2.71"`, `25.65` (`0.35"` sep) | Smooth near-UDG (`1.44 kpc` mean; `0` in ALL catalogs incl. Yang+25; `z_phot = 0.72`). |
| **`HSC J112536.76-004437.8`** | `171.40318, -0.74383` | `T17_21738 / Z 11-93` (`0.0268`, `122 Mpc`) | HSC `2.68–3.08"`, `24.42`; LS `2.30–2.48"`, `24.71` (`0.30"` sep) | Blue star-forming near-UDG/dwarf (`1.44 kpc`, mildly clumpy core `rχ²=1.41`, `GALEXMSC`). |
| **`HSC J012522.06+014149.0`** | `21.34191, +1.69695` | `NGC 533` (`0.0185`, `76.2 Mpc` ang.) | Masked HSC `2.30–2.64"`, `25.00`; LS `2.20–2.27"`, `25.17` (`0.05"` lock) | Ultra-smooth sub-UDG LSB dwarf (`0.88 kpc` after masking `7.8"` NNE neighbor; `z_phot = 0.32–0.56`). |

## Inferred

Assuming physical association with their projected `z < 0.03` galaxy groups, `HSC J145512.23+022234.4` (`Re = 2.10–2.16 kpc`, `mu_0,g = 25.6–26.2`) and `HSC J112051.93+002634.0` (`Re = 1.62–1.66 kpc`, `mu_0,g = 25.4`) satisfy canonical quenched UDG criteria, `HSC J095138`, `J145449`, and `J112536` straddle the `1.44–1.52 kpc` near-UDG boundary, and `HSC J112341` (`1.28–1.35 kpc`) and `HSC J012522` (`0.88 kpc`) represent smooth quenched sub-UDG LSB dwarfs.

## Confidence

High confidence in the physical reality, dual-telescope structural consistency, and uncatalogued status of all 7 smooth LSB galaxies (`3` unconditional `HOLDS` + `4` reconciled `HOLDS WITH CAVEATS`, `0/24` null false positives). Moderate confidence on `z < 0.03` group membership until spectroscopic redshifts or globular-cluster/SBF distances break the faint quiescent-dwarf photo-z degeneracy.

## Left out

Across `4,667` raw wavelet triggers in `1,182` HSC-DR3 × LS-DR10 tiles (plus an audit of 6 untouched Roman commissioning programs confirming zero `z < 0.03` dual-facility overlap outside excluded EDFS/PFAC), `4,660` triggers did not enter this release: `9` blind known-UDG recoveries excluded by curated catalog dedup, `4,647` quantitative/visual rejections (HSB cores, compact/clumpy/edge-on galaxies, distant cluster blends, centroid mismatches, and scattered-light gradients), and `4` smaller secondary sub-UDG triggers omitted because they were not independently blind-refereed.

## Open questions

- **Distance confirmation:** Broadband `grz` photo-z pipelines (`Zhou+21`, `Duncan+22`) carry broad `z_phot = 0.12–0.72` posteriors on faint smooth dwarfs (`g - r ~ 0.6`); deep optical spectroscopy (Keck/DEIMOS, VLT/MUSE) or globular-cluster / HI follow-up is needed to confirm `z < 0.03` group membership.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/atrous-hsc-ls-seven-lsb-udg-dwarfs/reproduce.py
```

Attached files:
- `findings/code/atrous-hsc-ls-seven-lsb-udg-dwarfs/catalog.csv` — J2000 coordinates, projected z < 0.03 groups, neighbor-masked HSC/LS Sersic fits, physical radii, and referee verdicts for all 7 dwarfs
- `findings/code/atrous-hsc-ls-seven-lsb-udg-dwarfs/controls.json` — 1,182-tile area, 18-catalog dedup counts, Greco+18 controls, and 0/24 null bounds
- `findings/code/atrous-hsc-ls-seven-lsb-udg-dwarfs/reproduce.py` — Pure-stdlib offline verification script validating surface-brightness, Sersic-index, and control gates

**Data inputs:** Subaru HSC-SSP PDR3 g,r,i and DESI Legacy Survey DR10 g,r,z cutouts across 82 untouched Tempel+17 z < 0.03 groups and 7 isolated fields, Gaia DR4, AllWISE W3, Planck 857 GHz

## Corrections

- `2026-12-16`: Initial submission.
