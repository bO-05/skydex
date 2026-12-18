---
id: hsc-ls-extreme-udg-j022120-xmm-lss
name: HSC-UDG J022120.8-052708
short_description: "Uncatalogued ultra-diffuse galaxy in XMM-LSS confirmed across Subaru HSC-DR3 and DECam LS-DR10"
claim: "A dual-facility Subaru HSC-DR3 and DESI Legacy Survey DR10 multiscale wavelet and forced-template search across 6.425 deg^2 of disjoint sky (321 tiles; 0/321 sign-inverted dual-facility null false positives; 7 blind known UDGs recovered and excluded; 480 real-sky synthetic injections) discovers HSC-UDG J022120.8-052708 in XMM-LSS (Re = 7.44 +/- 0.15 arcsec, mu_0,g,0 = 26.23 mag arcsec^-2, n = 0.42, q = 0.66, (g-r)_0 = 0.68), confirmed independently in DECam g,r,i,z at 26.6 sigma empirical 100-null SNR (mu_0,g,0 = 26.14) with zero matches in SIMBAD, NED, or 13 VizieR LSB and galaxy catalogs. Spectroscopic or surface-brightness-fluctuation distance confirmation is needed to distinguish NGC 895 group membership (Re = 1.09 kpc at 30.2 Mpc) from a background giant ultra-diffuse galaxy (Re = 3.94-5.02 kpc at 109-139 Mpc)."
claim_type: new discovery
kind: ultra-diffuse-galaxy-candidate
moving: false
hunt: lsb-dwarf-galaxies

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

uat:
  - "Low surface brightness galaxies"
  - "Dwarf galaxies"
  - "Dwarf spheroidal galaxies"
  - "Galaxy photometry"
  - "Galaxy structure"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/hsc-ls-extreme-udg-j022120-xmm-lss/cutout_hsc.webp"
      label: 'HSC-UDG J022120.8-052708 · Subaru HSC-DR3 grz (0.168"/px)'
    - src: "findings/assets/hsc-ls-extreme-udg-j022120-xmm-lss/cutout_ls.webp"
      label: 'HSC-UDG J022120.8-052708 · Blanco DECam LS-DR10 grz (0.262"/px)'
  crosshair: false
  fov_arcsec: 43
  scale_label: '43" FOV (0.168"/px Subaru HSC-DR3)'
  figure: "findings/assets/hsc-ls-extreme-udg-j022120-xmm-lss/figure.webp"
  figure_caption: "Top: native 43 arcsec cutouts of HSC-UDG J022120.8-052708 in Subaru HSC-DR3 grz and Blanco DECam LS-DR10 grz, the HSC PSF-convolved Sersic model, and the flat 1.05 sigma residual inside two effective radii. Bottom: dereddened g-band radial surface-brightness profiles from both telescopes and the 480-injection real-sky completeness grid."

coords:
  ra_deg: 35.336755
  dec_deg: -5.452211
  epoch_mjd: 60000.0

identifiers:
  - "HSC-UDG J022120.8-052708"

summary_rows:
  - label: candidate
    value: "HSC-UDG J022120.8-052708"
    dim: "Re = 7.44\", mu_0,g,0 = 26.23, q = 0.66"
  - label: decam lock
    value: "26.6 sigma (100-null)"
    dim: "g,r,i,z detected; mu_0,g,0 = 26.14"
  - label: sky searched
    value: "6.425 deg^2 (321 tiles)"
    dim: "3.363 deg^2 forced-LS; >=2 deg disjoint"
  - label: controls
    value: "0/321 null · 7 known"
    dim: "480 injections: C = 69% at Re = 7.5\""
  - label: prior-art check
    value: "0 archive hits"
    dim: "SIMBAD, NED, 13 VizieR catalogs (DF44 ok)"

reproduce:
  command: "python3 findings/code/hsc-ls-extreme-udg-j022120-xmm-lss/reproduce.py"
  files:
    - path: "findings/code/hsc-ls-extreme-udg-j022120-xmm-lss/reproduce.py"
      label: "Pure-stdlib offline verification script checking photometry, radial profiles, completeness, and distance scenarios"
    - path: "findings/code/hsc-ls-extreme-udg-j022120-xmm-lss/survey_summary.json"
      label: "Machine-readable dual-facility Sersic parameters, 100-null calibration, archive dedup, and survey controls"
    - path: "findings/code/hsc-ls-extreme-udg-j022120-xmm-lss/radial_profiles.csv"
      label: "Elliptical radial g-band surface-brightness profiles from native HSC-DR3 and DECam LS-DR10"
    - path: "findings/code/hsc-ls-extreme-udg-j022120-xmm-lss/injection_completeness.csv"
      label: "480 real-image synthetic UDG injection-recovery completeness grid across Re and mu_0,g"
  data_inputs: "Subaru HSC-SSP PDR3 g,r,z cutouts, DESI Legacy Imaging Surveys DR10 g,r,i,z cutouts, IRSA SandF11 dust maps, ESA Gaia DR3, GALEX AIS, SIMBAD, NED, and VizieR LSB catalogs"

credit:
  observed_by: "Subaru HSC-SSP (PDR3), Blanco DECam / DESI Legacy Imaging Surveys (DR10), ESA Gaia (DR3), IRSA/IRAS, and GALEX"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "Subaru HSC-SSP PDR3 & DESI Legacy Survey DR10"
  release: "Public PDR3 / DR10 archives"
  usage_rules: "NAOJ HSC-SSP and NOIRLab DESI Legacy Surveys open public archives"

known_check:
  date: "2026-12-17"
  sources:
    - "SIMBAD TAP (CDS and CfA mirrors; Dragonfly 44 positive control recovered at 0.3 arcsec)"
    - "NED cone search (Dragonfly 44 positive control recovered at 0.12 arcsec)"
    - "VizieR 13-catalog sweep: SMUDGes V/I, Greco+18, Tanoglidis+21 DES (23,790 rows), Li+23, Paudel+23, MATLAS, SGA-2020, GLADE+, HECATE, GALEX AIS, SDSS DR16, Euclid Q1"
    - "19,472-entry local curated LSB/UDG catalog and live Skydex findings index (>= 2 deg separation from all LSB findings)"
  result: "Zero LSB, UDG, or local-galaxy matches at HSC-UDG J022120.8-052708 across all archives; nearest SIMBAD entry is a z = 0.548 galaxy 21.9 arcsec away, nearest Gaia star is G = 20.58 at 8.5 arcsec south (masked), and nearest NED entries are z = 0.923 (4.3 arcsec) and z = 0.219 (8.6 arcsec) background infrared sources."

reported_to: "not yet"
---

## Plain-language summary

Ultra-diffuse galaxies are as large as the Milky Way's outer suburbs yet so faint they vanish in standard galaxy surveys. Combining deep Subaru HSC-DR3 and Blanco DECam LS-DR10 imaging across 6.4 square degrees of low-dust sky, we discover a previously uncatalogued, old ultra-diffuse galaxy (`HSC-UDG J022120.8-052708`) independently verified across seven optical bands at 26.6σ significance.

## Introduction

Wide-field LSB catalogs (`Greco+18`, `Tanoglidis+21`, `Li+23`, `SMUDGes`) capture most large galaxies brighter than $\mu_{0,g} \approx 26.0\text{ mag arcsec}^{-2}$. Pushing below $\mu_{0,g} = 26.0$ with forced dual-telescope verification tests both the true uncatalogued UDG population and artifact suppression against Galactic cirrus and telescope scattered light.

## Methods

Across `6.425 deg^2` (`321` disjoint `8.94 arcmin` tiles across XMM-LSS, VVDS-Fall, HECTOMAP, ELAIS-N1, COSMOS, and DEEP2-3; `>= 2 deg` from prior Skydex LSB entries), we masked compact sources, inpainted `0.524"/px` Subaru HSC-DR3 `g+r` tiles, ran a `5.2–21.0"` B3-spline wavelet detector, and verified smooth `soft_l1` Sérsic candidates on independent DECam LS-DR10 imaging (`4.023 deg^2` blind, `3.363 deg^2` forced-template). Controls recovered `NGC 1052-DF2`, `DF4`, `Zangetsu`, five `Greco+18` systems, and seven blind known UDGs (`0.13–0.90"` matches), while sign-inverted (`-image`) sky yielded `0 / 321` dual-facility false positives (`5` HSC-only triggers rejected by DECam). Archive lookups calibrated on `Dragonfly 44` confirmed zero matches in SIMBAD, NED, or 13 VizieR catalogs, low dust (`E(B-V)_SandF = 0.0221`, `IRAS 100 um = 1.41 MJy/sr`), no GALEX UV detection, and a masked `G = 20.58` star `8.5"` south.

## Results

Native `0.168"/px` (PSF `0.842"`) PSF-convolved Sérsic modeling of **`HSC-UDG J022120.8-052708`** (`RA = 35.336755°`, `Dec = -5.452211°`) yields `Re = 7.44 ± 0.15"`, `n = 0.42 ± 0.02`, `q = 0.66 ± 0.02`, SandF11-dereddened `mu_0,g,0 = 26.23 ± 0.06`, `<mu>_e,g,0 = 26.44`, `m_g,0 = 20.53`, and flat `1.05σ` residuals inside `2 Re`:

| Facility & Band | `Re` (arcsec) | `n` | `q` | `mu_0,g,0` | Colors (dereddened) | Significance |
|---|---:|---:|---:|---:|---|---|
| Subaru HSC-DR3 `g` | `7.44 ± 0.15` | `0.42` | `0.66` | `26.23` | `(g-r)_0 = 0.68`, `(r-z)_0 = 0.48` | `Δχ² = 7,092`, `RMS = 1.05σ` |
| Subaru HSC-DR3 `r` | `7.69 ± 0.16` | `0.47` | `0.66` | — | Matched `r, z > 60σ` | `Δχ² = 9,080`, `RMS = 1.08σ` |
| DECam LS-DR10 `griz` | Fixed to HSC | `0.42` | `0.66` | `26.14` | `(g-r)_0 = 0.72`, `(r-i)_0 = 0.29`, `(i-z)_0 = 0.25` | `26.6σ (g+r)` 100-null |

The HSC `g`-band profile matches the Sérsic model (`0.053 mag` median residual) out to `15.4"` (`2.1 Re`, `29.12 mag arcsec^-2`), agreeing with DECam within `0.1 mag` (`14.5σ` in `g`, `23.1σ` in `r`, `26.6σ` combined vs 100 shifted apertures). Injecting `480` synthetic UDGs into real HSC+DECam tiles yields zero bias (`dRe = 0.00 ± 0.76"`, `dmu_0,g = +0.01 ± 0.09 mag`), `50%` completeness at `mu_0,g,50 = 26.55` (`Re = 7.5"`), `C = 69%` at discovery, and an uncatalogued density of `0.43 deg^-2` (`95%` CI `0.01–2.41 deg^-2`, with `7/8 = 88%` of `mu_0,g <= 26.2` UDGs already cataloged).

## Discussion

Without a redshift, distance remains open: at the foreground `NGC 895 / PGC 8974` group (`30.2–34.2 Mpc`, `5.7'` away), `Re = 1.09–1.23 kpc` (`M_g,0 = -11.9` to `-12.1`); at any `D >= 41.3 Mpc`, it strictly exceeds `Re = 1.50 kpc`, reaching `Re = 3.94–5.02 kpc` (`M_g,0 = -14.7` to `-15.2`) if associated with `WISEA J022126.32-052510.1` (`109 Mpc`) or `WISEA J022122.71-052746.9` (`139 Mpc`, `48"` away). Deep IFU spectroscopy (VLT/MUSE, Keck/KCWI), Euclid/Rubin DDF globular-cluster counts, or MeerKAT MIGHTEE-HI limits will decisively break this distance degeneracy.
