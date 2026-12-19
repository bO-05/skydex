---
id: desi-dr1-seven-lowz-little-red-dots
name: "DESI J120239.63+280406.5"
batch_count: 7
short_description: "Seven new X-ray- and radio-quiet low-redshift Little Red Dot AGN analogs from DESI DR1"
claim: "Screening 1,356,234 DESI DR1 FastSpecFit v4.0 dark and Survey Validation spectra (124 raw 1D coadds fitted after excluding 132 published 2024-2026 and Skydex low-z LRDs) isolates seven previously unclaimed, pure-PSF, X-ray- and radio-quiet low-redshift (z = 0.2349-0.7113) Little Red Dot AGN analog candidates led by DESI J120239.63+280406.5; all seven exhibit Fe-masked red optical continua (beta_opt = +0.43 to +1.60), Balmer breaks (BB_Fnu = 1.23-1.99), broad Balmer lines (FWHM = 1,868-3,808 km/s) without [O III] outflows, blackbody optical-to-MIR turnovers (T_bb = 2,779-4,600 K, Delta_BIC = +15.2 to +147.3 over reddened QSOs), and 0/7 X-ray plus 0/3 radio detections (including 3 deep eRASS1_DE limits with log L_X/L_bb < -0.70 to -0.75)."
claim_type: new discovery
kind: little-red-dot-agn-analog
moving: false
hunt: low-z-little-red-dots
uat:
  - "Active galactic nuclei"
  - "Compact galaxies"
  - "Supermassive black holes"
  - "Radio quiet quasars"

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  cutout: "findings/assets/desi-dr1-seven-lowz-little-red-dots/cutout.webp"
  cutout_label: "DESI J120239.63+280406.5 · LS DR10 grz RGB (24″ FOV)"
  crosshair: true
  fov_arcsec: 24.0
  scale_label: "24″ FOV (0.262″/px LS DR10)"
  figure: "findings/assets/desi-dr1-seven-lowz-little-red-dots/figure.webp"
  figure_caption: "Seven unclaimed DESI DR1 low-z LRD candidates led by DESI J120239.63+280406.5 (z = 0.2349, eRASS1_DE): (a) Milky-Way-dereddened rest-frame spectrum with blue UV and Fe-masked red optical slopes; (b) broad Halpha fit (FWHM = 2,030 km/s, Halpha/Hbeta = 30.5); (c) optical-to-unWISE SED showing a T_bb = 2,779 K blackbody turnover preferred over a reddened QSO by Delta_BIC = +56.2; (d) normalized rest-frame DESI DR1 spectra of all 7 candidates; (e) X-ray-to-blackbody luminosity limits vs. T_bb compared with 4 blind Lin+26 controls and 5 rejected eRASS1-detected X-ray AGN."

coords:
  ra_deg: 180.665124
  dec_deg: 28.068461
  epoch_mjd: 60000.0

identifiers:
  - "DESI J120239.63+280406.5"
  - "DESI 39628438406957157"
  - "DESI J125308.61+253205.6"
  - "DESI 39628384568869155"
  - "DESI J075730.25+342650.2"
  - "DESI 39632970054634273"
  - "DESI J222924.90+310400.5"
  - "DESI 39628503850682128"
  - "DESI J205827.10+023412.0"
  - "DESI 39627850403286400"
  - "DESI J021217.21+263841.1"
  - "DESI 39628409327847221"
  - "DESI J102001.02+814539.0"
  - "DESI 39633559530506235"

summary_rows:
  - label: sample
    value: "7 X-ray/radio-quiet LRD candidates"
    dim: "z = 0.2349–0.7113 (3 deep eRASS1_DE + 4 East/2RXS)"
  - label: lead object
    value: "DESI J120239.63+280406.5 (z = 0.2349)"
    dim: "β_UV = −1.71, β_opt = +1.11, Hα/Hβ = 30.5, T_bb = 2,779 K"
  - label: continuum & sed
    value: "β_opt = +0.43..+1.60 · BB = 1.23–1.99"
    dim: "T_bb = 2,779–4,600 K (ΔBIC_BB = +15.2 to +147.3)"
  - label: compactness
    value: "0.82–1.10× local PSF stars"
    dim: "0 neighbors inside 6.5″ WISE beam; 0 ZTF alerts"
  - label: controls & x-ray
    value: "4/4 Lin+26 blind · 0/7 X-ray · 0/3 radio"
    dim: "3C 273 verified CfA VizieR path; 8 X-ray/radio impostors cut"

reproduce:
  command: "python3 findings/code/desi-dr1-seven-lowz-little-red-dots/reproduce.py"
  files:
    - path: "findings/code/desi-dr1-seven-lowz-little-red-dots/catalog.csv"
      label: "Compact table of all 7 DESI DR1 low-z LRD candidates"
    - path: "findings/code/desi-dr1-seven-lowz-little-red-dots/audit_summary.json"
      label: "Full spectral/SED fits, PSF ratios, 3C 273 X-ray/radio control, 4 blind Lin+26 controls, and 8 rejected impostors"
    - path: "findings/code/desi-dr1-seven-lowz-little-red-dots/reproduce.py"
      label: "Offline pure-stdlib script verifying all selection, control, and anti-impostor gates"
  repo: null
  data_inputs: "DESI DR1 FastSpecFit v4.0 (9 dark/SV catalogs, 1,356,234 spectra) and raw 1D iron healpix coadds (NERSC); Legacy Surveys DR10 grz FITS cutouts and unWISE forced photometry; ESA Gaia DR3; CfA VizieR eRASS1 Main/Hard, 4XMM-DR14s, CSC 2.1, 2SXPS, 2RXS, XMM-Slew, VLASS, FIRST, NVSS, Milliquas, SDSS DR16Q; ALeRCE ZTF; SIMBAD; NED; arXiv."

credit:
  observed_by: "DESI Collaboration (DR1), DESI Legacy Imaging Surveys (DR10), NASA WISE/unWISE, ESA Gaia (DR3), and eROSITA-DE (eRASS1)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted spectral, SED, PSF, and multi-wavelength audit; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"

data:
  survey: "DESI DR1, Legacy Surveys DR10, unWISE, eRASS1_DE, and Gaia DR3"
  release: "DESI DR1 Iron / FastSpecFit v4.0 (Aug 2026), LS DR10, eRASS1 DR1, Gaia DR3"
  usage_rules: "All spectra, FITS cutouts, and cross-match catalogs are open public archival products"

known_check:
  date: "2026-12-17"
  sources:
    - "132 published 2024–2026 and Skydex low-z LRDs (incl. arXiv:2507.10659, 2604.14551, 2605.14233, 2605.21574 / Zenodo 20309302, 2606.04712, 2606.26098, 2608.05267, and live Skydex llms.txt)"
    - "SIMBAD TAP, NED, SDSS DR16Q (VII/289), Milliquas (VII/294), and arXiv API"
    - "3C 273-calibrated CfA VizieR X-ray & radio cross-matches (eRASS1 Main/Hard, 4XMM-DR14s, CSC 2.1, 2SXPS, 2RXS, XMM-Slew, VLASS, FIRST, NVSS) plus HEASARC Chandra/XMM/Swift observation logs"
  result: "0/7 match any published or Skydex low-z LRD (nearest is 2.00–17.71 deg away), SIMBAD, NED, SDSS DR16Q, arXiv, X-ray, or radio catalog on 2026-12-17; DESI J021217.21+263841.1 has one unstudied photometric Milliquas listing."

reported_to: "not yet"
---

## Plain-language summary

We searched 1.36 million DESI galaxy and quasar spectra and found seven compact, point-like active black holes at moderate cosmic distances (`z = 0.23–0.71`) that mirror the mysterious "Little Red Dots" discovered by JWST in the early universe. Each source glows red in optical light with a blackbody-like infrared turnover, shows fast-moving hydrogen gas near a supermassive black hole, and stays silent in archival X-ray and radio surveys.

## Introduction

Low-redshift analogs of JWST's Little Red Dots (LRDs) allow high-signal-to-noise studies of dense black-hole envelopes, Balmer breaks, and extreme X-ray weakness across wavelengths. Prior DESI DR1 searches (`arXiv:2605.21574`, `arXiv:2605.14233`, `arXiv:2604.14551`) left systematic selection blind spots by requiring strong `[O III] λ5007` (`EW > 10–20 Å`), high `[O III]/[O II]` (`> 5`), `z < 0.45`, or bright `W1 < 15.5` mid-infrared counterparts.

## Methods

We screened `1,356,234` spectra across nine DESI DR1 FastSpecFit v4.0 dark and Survey Validation catalogs for compact (`FIBERFLUX_R / FLUX_R >= 0.55`), low-extinction (`E(B-V) < 0.15`), broad-Balmer objects with rising `F_λ` continuum and narrow `[O III]` without `[O III]`-EW or `z < 0.45` caps. After excluding `132` published and Skydex low-z LRDs, we fitted `124` raw 1D DESI coadd spectra (Milky-Way CCM89 dereddened, strictly emission-line and optical `Fe II` masked) plus optical-to-unWISE blackbody-versus-reddened-QSO SEDs, measured local-star PSF ratios on Legacy DR10 `grz` FITS cutouts, visually inspected every spectrum and cutout, and ran `3C 273`-calibrated CfA VizieR 7-catalog X-ray and 3-catalog radio checks. Our blind pipeline recovered `4/4` `arXiv:2605.21574` controls (`J0243+0349`, `J1909+5831`, `J1137+5520`, `J1017+3114`) at top Stage-1 rank.

## Results

Seven pure-PSF, isolated (`0` neighbors within `6.5″`), X-ray- and radio-quiet low-z LRD candidates survive every gate (`3` inside `eRASS1_DE` with deep `log(L_X/L_bb) < −0.70` to `−0.75`, led by V-shaped `DESI J120239.63+280406.5` with `Hα/Hβ = 30.5`, plus `4` Eastern-sky `2RXS`-quiet analogs including massive blueshifted Balmer absorber `DESI J021217.21+263841.1` at `dv = −455 km/s`, `ΔBIC_abs = +575`):

| Candidate (`DESI TARGETID`) | `z` | `β_opt,Fe` / `β_UV` | `BB_Fν` | Broad Balmer (`ΔBIC`) | Key Feature | `T_bb` (`ΔBIC_BB`) | PSF / `Δθ_g-z` | X-ray UL (`L_X/L_bb`) |
| --- | ---: | :---: | ---: | --- | --- | --- | :---: | --- |
| **DESI J120239.63+280406.5** (`39628438406957157`) | `0.2349` | `+1.11±0.05` / `-1.71±0.86` | `1.23` | Hα 2030 (96) | Hα/Hβ=30.5 | `2779 K` (`+56.2`) | `0.99×` / `0.135″` | eRASS1 <42.26 (-0.75) |
| **DESI J125308.61+253205.6** (`39628384568869155`) | `0.3732` | `+1.04±0.07` / `+0.01±0.88` | `1.99` | Hα 3379 (165) | [O III] EW≈0 | `3821 K` (`+147.3`) | `1.06×` / `0.059″` | eRASS1 <42.72 (-0.70) |
| **DESI J075730.25+342650.2** (`39632970054634273`) | `0.6817` | `+0.43±0.05` / `+0.45±0.20` | `1.74` | Hβ 2451 (159) | [O III]=522 km/s | `4550 K` (`+36.1`) | `0.82×` / `0.113″` | eRASS1 <43.35 (-0.75) |
| **DESI J222924.90+310400.5** (`39628503850682128`) | `0.4703` | `+0.80±0.04` / `-1.07±0.16` | `1.24` | Hα 1868 (210) / Hβ 1581 | [O III]=288 km/s | `3771 K` (`+127.8`) | `1.10×` / `0.310″` | 2RXS <44.09 (-0.12) |
| **DESI J205827.10+023412.0** (`39627850403286400`) | `0.4505` | `+1.44±0.04` / `+3.13±0.30` | `1.90` | Hα 3808 (10123) / Hβ 4159 | Hα/Hβ=6.8 | `4289 K` (`+16.4`) | `1.10×` / `0.046″` | 2RXS <44.05 (-0.48) |
| **DESI J021217.21+263841.1** (`39628409327847221`) | `0.4618` | `+0.50±0.03` / `+0.75±0.10` | `1.30` | Hα 3518 (25375) / Hβ 3289 | abs -455 km/s (ΔBIC 575) | `4600 K` (`+15.2`) | `1.03×` / `0.052″` | 2RXS <44.08 (-0.10) |
| **DESI J102001.02+814539.0** (`39633559530506235`) | `0.7113` | `+1.60±0.06` / `+0.99±0.23` | `1.54` | Hβ 2278 (1503) | [O III]=625 km/s | `3808 K` (`+30.5`) | `0.96×` / `0.085″` | 2RXS <44.53 (+0.26) |

## Discussion

Eight spectroscopically promising DESI candidates were caught and rejected by our `3C 273`-verified X-ray/radio audit (`5` `eRASS1_Main` X-ray AGN, `1` `CSC 2.1 + 2SXPS + FIRST` AGN, `1` `2SXPS` AGN, and `1` `VLASS + NVSS` radio-loud AGN), alongside FeLoBAL, merging-host, and stellar-absorption impostors documented in `audit_summary.json`. Key caveats are that the `4` Eastern-sky candidates (`l < 180°`) currently have only shallow `2RXS` X-ray limits (`log L_X < 43.76–44.53`), `DESI J222924.90+310400.5` shows a `0.31″` `g–z` offset consistent with a faint UV clump, and `DESI J021217.21+263841.1` carries an unstudied photometric Milliquas entry. Pointed `10–20 ks` Chandra or XMM-Newton exposures and near-IR (`JHK`) spectroscopy (`Paβ`/`Paα`) are the decisive next tests to confirm `> 1 dex` X-ray weakness and dense photospheric gas across all seven systems.
