---
id: jwst-dja-v46-six-highz-broadline-agn-lrd
name: "CANUCS-M1149-5205784"
batch_count: 6
short_description: "Six uncataloged z = 3.73-6.71 broad-line AGN / LRD black holes from a uniform 8,826-spectrum JWST DJA v4.6 sweep"
claim: "A uniform archive-wide sweep across all 8,826 high-redshift (z = 3.5-9.5) public JWST NIRSpec medium- and high-resolution grating spectra (G235M/H, G395M/H) in the DAWN JWST Archive (DJA) v4.6 blindly recovers 86 previously cataloged broad-line AGNs and calibration benchmark J061547 (explicitly excluded from novelty) and identifies 6 uncataloged, newly public v4.6 broad-Halpha massive black hole candidates at z = 3.7276-6.7122 (FWHM_broad = 1,507-2,922 km/s, Delta-BIC = 35-3,873, S/N = 6.9-35.1 sigma), each independently confirmed by a narrow-[O III] 5007 outflow veto (7.9-77.6 sigma wind deficit), clean two-sided 2D slit wings, compact NIRCam morphology or V-shaped LRD continuum, and multi-epoch MAST persistence (459-1,464 d observed) ruling out supernovae, including a serendipitous z = 3.7276 AGN behind the Milky Way Bok globule Barnard 335."
claim_type: new discovery
kind: highz-broadline-agn-lrd
uat:
  - "Active galactic nuclei"
  - "Supermassive black holes"
  - "High-redshift galaxies"
  - "James Webb Space Telescope"
moving: false

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/jwst-dja-v46-six-highz-broadline-agn-lrd/figure.webp"
  figure_caption: "Top 6 rows: Six uncataloged DJA v4.6 high-redshift broad-line AGN / Little Red Dot candidates ordered from z = 6.7122 down to z = 3.7276. Left: 1D Halpha + [N II] profiles with joint narrow + broad fits (dashed red = broad Halpha). Center: [O III] 5007 outflow veto comparing observed narrow profiles (blue) against fixed-ratio wind predictions scaled from broad Halpha (dashed crimson; rejected at 7.9-77.6 sigma). Right: Raw 2D Halpha SCI slit spectra showing clean two-sided wings on the source trace with inset 2-arcsec NIRCam RGB cutouts. Bottom left: 800-trial empirical injection-recovery completeness curves on 40 real quiet DJA v4.6 spectra. Bottom right: Virial black hole mass versus redshift for the 6 novel candidates (red stars), 85 blindly recovered archive Halpha BLAGNs (grey), and excluded calibration benchmark J061547 (blue diamond)."

coords:
  ra_deg: 177.424791
  dec_deg: 22.301313
  epoch_mjd: 60439.0

identifiers:
  - "CANUCS-M1149-5205784"
  - "J114941.95+221804.7"
  - "GDN-SPURS-9214-2004"
  - "J123607.79+621259.1"
  - "EGS-8047-14115"
  - "J141944.39+524945.7"
  - "CANUCS-M1149-5226816"
  - "J114937.57+221719.3"
  - "EGS-4106-69562"
  - "J141926.18+525235.8"
  - "B335-5552-5119"
  - "J193711.39+073510.9"

summary_rows:
  - label: archive swept
    value: "8,826 spectra"
    dim: "DJA v4.6 G235M/H + G395M/H (z = 3.5-9.5)"
  - label: novel verified
    value: "6 BLAGNs (new v4.6)"
    dim: "z = 3.73-6.71; all absent from DJA v4.4 & prior censuses"
  - label: BH mass range
    value: "4.7e6-1.1e8 Msun"
    dim: "log10 M_BH = 6.67-8.04 (GH05), unlensed"
  - label: outflow veto
    value: "7.9-77.6 sigma"
    dim: "[O III] 5007 wind deficit across all 6 + MAST persistence"
  - label: completeness
    value: "92.5% / 97.5%"
    dim: "800 injections at F_b = 1e-17 / 2e-17 (1800 km/s)"

reproduce:
  command: "python3 findings/code/jwst-dja-v46-six-highz-broadline-agn-lrd/reproduce.py"
  files:
    - path: findings/code/jwst-dja-v46-six-highz-broadline-agn-lrd/reproduce.py
      label: Pure-stdlib verification of cosmology, BH masses, outflow vetoes, controls, and completeness
    - path: findings/code/jwst-dja-v46-six-highz-broadline-agn-lrd/candidates.csv
      label: Six novel verified DJA v4.6 broad-line AGN / LRD black hole measurements
    - path: findings/code/jwst-dja-v46-six-highz-broadline-agn-lrd/controls_and_excluded.csv
      label: Calibration benchmark J061547, recovered published controls, rejected outflows, and Tier-2 candidate
    - path: findings/code/jwst-dja-v46-six-highz-broadline-agn-lrd/completeness_grid.csv
      label: 800-trial real-background injection-recovery completeness grid
    - path: findings/code/jwst-dja-v46-six-highz-broadline-agn-lrd/summary.json
      label: Structured archive-wide sweep summary and calibration benchmark record
  repo: null
  data_inputs: "DAWN JWST Archive (DJA) v4.6 NIRSpec 1D/2D spec.fits (GO-4106, GO-4527, GO-5552, GO-8047, GO-9214) and MAST archival NIRCam imaging."

credit:
  observed_by: "JWST / STScI (GO-4106, GO-4527, GO-5552, GO-8047, GO-9214; archival NIRCam) and DAWN JWST Archive (DJA) v4.6 (msaexp reductions)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted spectral modeling, 2D slit audit, NIRCam morphology, and completeness calibration; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted archive-wide discovery and blind-referee audit; not human peer-reviewed)"

data:
  survey: "JWST NIRSpec & NIRCam (DAWN JWST Archive v4.6 + MAST)"
  release: "DJA v4.6 public msaexp reductions (99,478 spectra)"
  usage_rules: "Public JWST/STScI and DJA archival data; cite STScI MAST and Brammer et al. (DJA/msaexp)."

known_check:
  date: "2026-12-17"
  sources:
    - "Baccus & Xu (2026, DJA v4.4), Kocevski+2025, Kokorev+2024, Juodzbalis+2026, Taylor+2025, Matthee+2024, Harikane+2023, Maiolino+2024, de Graaff+2025, Barro+2024, LRD Watch DR1"
    - "byrohan/black-hole (2026-12-16; J061547 recovered as calibration benchmark and excluded)"
    - "SIMBAD, arXiv, OpenAlex, Zenodo API, and Skydex internal catalog (1,331 findings)"
  result: "86 published BLAGNs and calibration benchmark J061547 blindly recovered and excluded; all 6 reported systems are newly public in DJA v4.6 (0 in DJA v4.4) with zero prior catalog, OpenAlex, Zenodo, or Skydex matches."

reported_to: "not yet"
---

## Plain-language summary

The James Webb Space Telescope has revealed a surprising population of compact, dust-reddened "Little Red Dot" black holes active less than a billion years after the Big Bang. Sweeping all `8,826` high-redshift grating spectra in the newly expanded DAWN JWST Archive v4.6, we discover six previously uncataloged accreting black holes (`z = 3.73–6.71`), each confirmed to lack starburst outflows, persist across multiple years, and include one hiding behind the Milky Way dark cloud Barnard 335.

## Introduction

Recent JWST censuses through DJA v4.4 (Baccus & Xu 2026; Kocevski et al. 2025; Taylor et al. 2025) mapped broad-line AGNs (BLAGNs) and Little Red Dots (LRDs) across early legacy fields. The DJA v4.6 release adds `1,658` newly public high-$z$ grating spectra and `1,418` ungraded entries not covered by prior uniform searches.

## Methods

We uniformly fitted all `8,826` public DJA v4.6 `G235M/H` and `G395M/H` spectra at `3.5 <= z <= 9.5` in velocity space with joint narrow-plus-broad $\mathrm{H}\alpha + [\mathrm{N\,II}]$ (or $\mathrm{H}\beta + [\mathrm{O\,III}]$) models using empirical continuum-residual MAD error rescaling, LSF deconvolution, 200-trial bootstraps, and Gaussian-vs-exponential wing $\Delta\mathrm{BIC}$. Every survivor passed a mandatory narrow-$[\mathrm{O\,III}]\,\lambda5007$ outflow veto, raw 2D `spec.fits` trace audit (`|dy| <= 0.04"`), drizzled `F444W` PSF morphology (`FWHM = 0.155"`), and multi-epoch MAST persistence (`459–1,464 d` observed) ruling out supernovae. Completeness was calibrated via `800` synthetic broad-$\mathrm{H}\alpha$ injections into `40` real quiet DJA v4.6 spectra (`92.5%` at $1\times 10^{-17}$, `97.5%` at $2\times 10^{-17}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$ for `1,800 km/s`).

## Results

The sweep blindly recovered `86` published BLAGNs (including four THRILS GO-5507 sources and $z = 8.353$ LRD `4106_65402`) plus calibration benchmark `J061547` (`GO-4212` `3571/3572`, mean FWHM `1,885` vs published `1,873 km/s`, excluded from novelty), and rejected starburst outflows (`JADES-GDS-187956`, `AURORA-GDN-8769`). Six newly public v4.6 systems (`0` in v4.4) pass every gate:

| Object (PID) | $z_{\rm spec}$ | $\mathrm{FWHM}_b$ (km/s) | $\Delta\mathrm{BIC}$ (`exp-G`) | S/N$_b$ | `[O III]` Deficit | 2D Wings (B/R) | $\log M_{\rm BH}$ (GH05/R13) | MAST $\Delta t_{\rm obs}$ |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| **`GDN-SPURS-9214-2004`** (`9214`) | `6.7122` | `2,922 ± 85` | `3,873` (`+192.7`) | `33.0` | `77.6σ` | `45.9/58.2σ` | `8.04 / 8.19` | `459 d` |
| **`CANUCS-M1149-5205784`** (`4527`) | `6.0021` | `2,797 ± 184` | `216` (`+7.1`) | `17.1` | `18.5σ` | `6.6/11.7σ` | `7.76 / 7.95` | `739 d` |
| **`EGS-8047-14115`** (`8047`) | `5.9447` | `1,507 ± 222` | `60` (`-1.3`) | `6.9` | `28.5σ` | `2.7/2.1σ` | `6.67 / 6.94` | `1,284 d` |
| **`CANUCS-M1149-5226816`** (`4527`) | `4.6471` | `1,763 ± 144` | `195` (`+7.8`) | `14.5` | `7.9σ` | `6.4/7.3σ` | `6.87 / 7.13` | `739 d` |
| **`EGS-4106-69562`** (`4106`) | `4.5861` | `2,630 ± 53` | `3,869` (`+181.3`) | `35.1` | `35.2σ` | `100.9/101.6σ` | `7.65 / 7.85` | `1,464 d` |
| **`B335-5552-5119`** (`5552`) | `3.7276` | `1,831 ± 116` | `35` (`+5.2`) | `16.1` | `19.4σ` | `6.2/10.1σ` | `6.92 / 7.18` | `747 d` |

All five extragalactic-mosaic targets are compact (`r_e = 0.028–0.039"`), with both `CANUCS-M1149` objects in the unlensed flanking field ($\mu \approx 1.00\text{--}1.03$). `GDN-SPURS-9214-2004` exhibits a `>13σ` blueshifted $\mathrm{H}\alpha$ absorption trough at `-376 km/s` (dense neutral gas cocoon); `EGS-4106-69562` shows a V-shaped PRISM LRD continuum ($\beta_{\rm UV}=-1.13$, $\beta_{\rm opt}=+1.25$); and `B335-5552-5119` is a serendipitous AGN behind Galactic Bok globule Barnard 335 with companion `G235M` confirming narrow $\mathrm{H}\beta$ and $[\mathrm{O\,III}]$ (`10.8σ`).

## Discussion

Key caveats: `GDN-SPURS-9214-2004` shows a weak `+4.3σ` `[O III]` wing (`5.2%` of wind flux) alongside its dominant BLR; exponential wings in `GDN-SPURS-9214-2004` and `EGS-4106-69562` ($\Delta\mathrm{BIC}_{\rm exp-G} > +181$) allow electron-scattering $M_{\rm BH}$ revisions up to `0.5–1.0 dex`; and `B335-5552-5119`'s $M_{\rm BH}$ is a lower limit pending Barnard 335 foreground $A_V$ photometry. Tier-2 `CANUCS-M1149-5202403` ($z = 4.2238$, `43.4σ` broad $\mathrm{H}\alpha$) is held back solely for missing `G235M` `[O III]` coverage, making it a prime follow-up target.
