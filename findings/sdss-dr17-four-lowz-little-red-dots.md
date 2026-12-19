---
id: sdss-dr17-four-lowz-little-red-dots
name: "SDSS J104638.57+314619.4"
batch_count: 4
short_description: "Four new X-ray- and radio-quiet low-redshift Little Red Dot AGN analogs from untouched SDSS DR17 spectra"
claim: "Applying a blind five-model competing-hypothesis framework (4/4 TPR on confirmed SDSS LRDs, 0/32 FPR across four real impostor classes) to 1,104,939 legacy SDSS-DR17 / BOSS-DR17 z = 0.08–0.45 spectra strictly outside DESI DR1 (628 compact red broad-line spectra fitted) isolates four previously unclaimed, multi-line-locked, pure-PSF, X-ray- and radio-quiet low-redshift (z = 0.3047–0.4359) Little Red Dot AGN analog candidates led by SDSS J104638.57+314619.4 (eRASS1_DE log L_X/L_bb < -1.04); all four show V-shaped rest-frame continua (beta_opt = +0.20 to +0.44, beta_UV = -1.30 to -0.77), Balmer breaks (BB_Fnu = 1.12–2.06), steep broad Balmer lines (FWHM_Ha = 2,373–7,236 km/s, Ha/Hb = 5.7–8.9), and 0/6 X-ray, 0/3 radio, and 0 ZTF alert detections."
claim_type: new discovery
status: candidate
kind: little-red-dot-agn-analog
moving: false
hunt: low-z-little-red-dots
uat:
  - "Active galactic nuclei"
  - "Compact galaxies"
  - "Supermassive black holes"
  - "Radio quiet quasars"

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

viewer: figure

images:
  cutout: "findings/assets/sdss-dr17-four-lowz-little-red-dots/cutout.webp"
  cutout_label: "SDSS J104638.57+314619.4 · LS DR10 grz RGB (24″ FOV)"
  crosshair: true
  fov_arcsec: 24.0
  scale_label: "24″ FOV (0.262″/px LS DR10)"
  figure: "findings/assets/sdss-dr17-four-lowz-little-red-dots/figure.webp"
  figure_caption: "Four unclaimed SDSS-DR17 / BOSS-DR17 low-z LRD AGN analog candidates selected via a blind five-model competing-hypothesis framework: (a) Fe-masked optical slope beta_opt vs. rest-UV slope beta_UV showing 4/4 blind recovery of confirmed SDSS LRDs, 0/32 false positives across normal QSO, reddened QSO, host Sy2/starburst, and stellar impostors, and the four new candidates in the V-shaped LRD regime; (b) optical-to-withheld-WISE SEDs highlighting blackbody turnovers (including T_bb = 3,673 K for J1527+4401); (c) Milky-Way-dereddened rest-frame 1D spectra with Balmer break and multi-line [O III] 4959,5007 locks; (d) broad Halpha + [N II] profiles (FWHM = 2,373–7,236 km/s, including blueshifted Balmer absorption in J1509+4316); (e–h) 24″ Legacy Surveys DR10 grz cutouts with 6.5″ WISE beam circles, local-star PSF ratios, and X-ray luminosity upper limits."

coords:
  ra_deg: 161.660700
  dec_deg: 31.772061
  epoch_mjd: 60000.0

identifiers:
  - "SDSS J104638.57+314619.4"
  - "SDSS 6448-56365-975"
  - "SDSS specobjid 7260070712068823040"
  - "Gaia DR4 737486021193749376"
  - "SDSS J152728.55+440119.0"
  - "SDSS 8515-58192-148"
  - "SDSS specobjid -8859665547574093824"
  - "Gaia DR4 1394503145741650816"
  - "SDSS J150947.41+431625.5"
  - "SDSS 6048-56072-616"
  - "SDSS specobjid 6809612063247456256"
  - "SDSS J155012.34+540325.4"
  - "SDSS 8419-58249-48"
  - "SDSS specobjid -8967779425465378816"
  - "Gaia DR4 1597406948516290176"

summary_rows:
  - label: sample
    value: "4 X-ray/radio-quiet LRD candidates"
    dim: "z = 0.3047–0.4359, strictly non-DESI SDSS-DR17 / BOSS-DR17"
  - label: lead object
    value: "SDSS J104638.57+314619.4 (z = 0.4359)"
    dim: "eRASS1_DE log(L_X/L_bb) < −1.04, β_opt = +0.44, BB = 2.06"
  - label: blind benchmark
    value: "TPR = 4/4 (100%) · FPR = 0/32 (0%)"
    dim: "5-model BIC engine vs. normal/red QSO, Sy2/SB, and CV/WD+M"
  - label: compactness
    value: "0.74–1.04× local PSF stars"
    dim: "Δθ_g-z = 0.018″–0.051″; Gaia DR4 RUWE = 1.03–1.10 (3/4)"
  - label: vetting
    value: "0/6 X-ray · 0/3 radio · 0 ZTF"
    dim: "3C 273 verified; 6 X-ray/radio + 2 [O III] alias + 1 blend cut"

reproduce:
  command: "python3 findings/code/sdss-dr17-four-lowz-little-red-dots/reproduce.py"
  files:
    - path: "findings/code/sdss-dr17-four-lowz-little-red-dots/catalog.csv"
      label: "Complete spectroscopic, SED, morphological, Gaia DR4, and multi-wavelength table for all 4 candidates"
    - path: "findings/code/sdss-dr17-four-lowz-little-red-dots/benchmark_and_audit.json"
      label: "Denominators, blind 4-positive/32-impostor benchmark, 3C 273 X-ray/radio calibration, and 9 rejected post-model impostors"
    - path: "findings/code/sdss-dr17-four-lowz-little-red-dots/reproduce.py"
      label: "Pure-stdlib offline verification script asserting every benchmark, multi-line redshift lock, compactness, and X-ray/radio gate"
  repo: null
  data_inputs: "NOIRLab Data Lab TAP (sdss_dr17.specobj, ls_dr10.tractor, sdss_dr17.x1p5__specobj__desi_dr1__zpix); NOIRLab SPARCL (SDSS-DR17 / BOSS-DR17 1D spectra); Legacy Surveys DR10 grz FITS & JPG cutouts and unWISE forced photometry; ESA Gaia DR4 TAP; CfA VizieR eRASS1 Main, 4XMM-DR14, CSC 2.1, 2SXPS, 2RXS, XMM-Slew, FIRST, NVSS, VLASS, GALEX; ALeRCE ZTF; CfA SIMBAD TAP; arXiv API."

credit:
  observed_by: "Sloan Digital Sky Survey (SDSS-DR17 / BOSS-DR17), DESI Legacy Imaging Surveys (DR10), NASA WISE/unWISE, ESA Gaia (DR4), and eROSITA-DE (eRASS1)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted 5-model spectroscopic, SED, PSF, and multi-wavelength audit; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted discovery and independent validation; not human peer-reviewed)"

data:
  survey: "SDSS-DR17 / BOSS-DR17, Legacy Surveys DR10, unWISE, eRASS1_DE, and Gaia DR4"
  release: "SDSS DR17, LS DR10, eRASS1 DR1, Gaia DR4"
  usage_rules: "All spectra, FITS cutouts, and archival cross-match catalogs are open public data products"

known_check:
  date: "2026-12-18"
  sources:
    - "51 published low-z LRD exclusions compiled from Lin et al. (2025, arXiv:2507.10659), Lin et al. (2026, arXiv:2605.21574 / Zenodo 20309302), and all 3 prior Skydex low-z-little-red-dots submissions"
    - "NOIRLab Data Lab DESI DR1 exclusion join (sdss_dr17.x1p5__specobj__desi_dr1__zpix IS NULL)"
    - "CfA SIMBAD TAP, arXiv API, ALeRCE ZTF, and 3C 273-calibrated CfA VizieR 6-catalog X-ray (eRASS1 Main, 4XMM-DR14, CSC 2.1, 2SXPS, 2RXS, XMM-Slew) and 3-catalog radio (FIRST, NVSS, VLASS) cross-matches"
  result: "0/4 appear in DESI DR1, arXiv, or any published or Skydex low-z LRD catalog (nearest published LRD is 2.63–12.19 deg away), and 0/4 are detected in X-ray, radio, or ZTF alert catalogs on 2026-12-18; all 4 carry generic automated SDSS QSO catalog rows in SIMBAD with zero prior LRD classification."

reported_to: "not yet"
---

## Evidence

- **Blind five-model benchmark:** Five forward physical models (`H_LRD_envelope`, `H_normal_QSO`, `H_reddened_QSO`, `H_host_starburst`, `H_stellar_blend`) were evaluated on Milky-Way-dereddened 1D optical spectra with WISE photometry held strictly out of sample. Tested blindly on `4` confirmed SDSS low-`z` LRDs (`J1025+1402`, `J1022+0841`, `J1047+0739`, `J1717+3807`) and `32` real impostors (`8` normal QSOs, `8` reddened QSOs, `8` Sy2/starburst galaxies, `8` `z ~ 0` CVs/WD+M stars), the engine achieved **`TPR = 4/4` (`100%`)** (margins `+23.4` to `+100.4`) and **`FPR = 0/32` (`0%`)**.
- **Untouched SDSS-DR17 / BOSS-DR17 funnel:** From `1,104,939` `SDSS-DR17` `sciencePrimary` `z = 0.08–0.45` galaxy/QSO spectra (`39,018` QSO/broad-line) in NOIRLab Data Lab cross-matched to Legacy Surveys DR10, we excluded all DESI DR1 overlap (`sdss_dr17.x1p5__specobj__desi_dr1__zpix IS NULL`) and `51` published/Skydex low-`z` LRDs, fetched `100%` (`628/628`) of compact red broad-line 1D spectra via SPARCL (including `snmedian = 1.5–4.0` and `GALAXY BROADLINE` / `QSO STARBURST`), and ran the frozen five-model engine. Exactly `13/628` favored `H_LRD_envelope` (`466` normal QSO, `40` reddened QSO, `86` host/starburst, `23` stellar).
- **Multi-wavelength, PSF, and multi-line vetting:** Using `3C 273` to verify our CfA VizieR path (`eRASS1_Main`, `4XMM-DR14`, `2RXS`, `FIRST`, `NVSS`; held-out rates `0/4` X-ray/radio for confirmed LRDs vs. `6/8` X-ray for normal QSOs and `3/8` radio for reddened QSOs), we cut `6/13` X-ray/radio-active AGN, `2/13` `[O III] → Hα` redshift aliases, and `1/13` visual blend, leaving **four multi-line-locked (`[O III] λ5007` `+19.1σ` to `+54.0σ`), pure-PSF (`0.74–1.04×` local stars, `Δθ_g-z = 0.018″–0.051″`), X-ray-, radio-, and ZTF-quiet candidates**.

## Measured

| Candidate (`Plate-MJD-Fiber`) | `z` | `β_opt` / `β_UV` | `BB` | `FWHM_Hα` (`ΔBIC`) | `Hα/Hβ` | `[O III]` S/N | `T_bb` (`ΔBIC_optNIR`) | `W1−W2` / `W3` | PSF · `Δθ_g-z` | X-ray UL (`L_X/L_bb`) |
| --- | ---: | :---: | ---: | :---: | ---: | ---: | :---: | :---: | :---: | --- |
| **SDSS J104638.57+314619.4** (`6448-56365-975`) | `0.4359` | `+0.44±0.06` / `-0.93±0.37` | `2.06` | `4324` (`162`) | `7.7` | `+33.4σ` | `3423 K` (`-4.9`) | `+0.78` / `2.0σ` | `0.79/0.91×` · `0.018″` | `eRASS1_DE` `<43.57` (`<-1.04`) |
| **SDSS J152728.55+440119.0** (`8515-58192-148`) | `0.4215` | `+0.20±0.05` / `-0.77±0.18` | `1.12` | `5036` (`361`) | `5.7` | `+54.0σ` | `3673 K` (`+57.6`) | `+0.29` / `1.9σ` | `0.74/0.84×` · `0.020″` | `2RXS` `<44.14` (`<-0.30`) |
| **SDSS J150947.41+431625.5** (`6048-56072-616`) | `0.4287` | `+0.39±0.09` / `-1.00±0.46` | `1.92` | `7236` (`283`) | `7.5` | `+46.3σ` | `3550 K` (`+5.6`) | `+0.83` / `3.5σ` | `0.78/0.82×` · `0.049″` | `2RXS` `<44.16` (`<-0.18`) |
| **SDSS J155012.34+540325.4** (`8419-58249-48`) | `0.3047` | `+0.30±0.06` / `-1.30±0.37` | `1.55` | `2372` (`615`) | `8.9` | `+19.1σ` | `2806 K` (`-30.2`) | `+0.96` / `2.1σ` | `0.85/1.04×` · `0.051″` | `2RXS` `<43.79` (`<-0.33`) |

## Inferred

- **Deep eROSITA X-ray deficit:** Lead candidate `SDSS J104638.57+314619.4` (`l = 195.65°`, `eRASS1_DE`) has `log(L_bb / erg s⁻¹) = 44.61` and `log L_X < 43.57`, yielding **`log(L_X/L_bb) < −1.04`** and `α_OX < −1.20`.
- **Dense envelope diversity:** `J1527+4401` displays a sharp `T_bb = 3,673 K` blackbody turnover (`ΔBIC_optNIR = +57.6`, `ΔBIC_full = +48.0`, `W1 − W2 = +0.29`, `W3` `1.9σ`) and `4.3σ` UV upturn. `J1509+4316` exhibits blueshifted Balmer absorption (`Δv = −691 km/s`, `ΔBIC_abs = +32.5`, `BB = 1.92`). `J1550+5403` combines low narrow-line metallicity (`log([N II]/Hα) = −0.74`), `Hα/Hβ = 8.9`, and dropping `W3/W1 = 0.71` (`2.1σ`). Three of four have unresolved Gaia DR4 counterparts (`G = 20.51–20.93`, `RUWE = 1.03–1.10`).

## Confidence

- **High for compact, multi-line-locked, X-ray/radio-quiet V-shaped broad-Balmer AGN nature; moderate-to-high for pure blackbody-envelope LRD status.** Caveats: (1) only `J1046+3146` lies in `eRASS1_DE`, whereas the three Eastern-sky objects (`l = 71.7°–85.0°`) rely on shallower `2RXS` limits (`log L_X/L_bb < −0.18` to `−0.33`); (2) in uncoupled optical-to-WISE fits, `J1046+3146` (`ΔBIC_optNIR = −4.9`) and `J1550+5403` (`−30.2`) remain consistent with warm dust despite `W3` non-detections (`2.0–2.1σ`); (3) `J1527+4401` has a faint speck near the `6.5″` WISE beam edge (`nb_pk = 0.237`); and (4) all four carry generic automated SDSS QSO rows in SIMBAD with zero prior LRD claims or arXiv hits.

## Left out

- **Nine post-model impostors rejected:** `6` X-ray/radio-active AGN (`SDSS 8533-58017-616`, `1773-53112-199`, `10240-58158-404`, `2651-54507-103`, `2366-53741-1`, `6013-56074-606`); `2` SDSS `[O III] → Hα` redshift aliases (`SDSS J085719.53+503544.7`, `z_SDSS = 0.3004` vs. true `z = 0.704`; `SDSS J213248.27+091020.8`, `z_SDSS = 0.2032` vs. true `z = 0.577`, with `[O III] 5007` S/N `−1.8σ / −3.5σ`); and `1` visual double-source blend (`SDSS J133950.81+630032.4`, `Δθ_g-z = 0.163″`, `β_UV = +1.17`, `W1 − W2 = −0.31`).

## Open questions

- Pointed `10–20 ks` Chandra/XMM-Newton exposures on `J1527+4401`, `J1509+4316`, and `J1550+5403` to test for `> 1 dex` X-ray deficits.
- Near-IR (`JHK`) and `R >= 5,000` optical spectroscopy to measure `Paβ`/`Paα` ratios, confirm the `−691 km/s` absorber in `J1509+4316`, and constrain the `1–3 µm` peak in `J1046+3146` and `J1550+5403`.

## Reproduce

- Run `python3 findings/code/sdss-dr17-four-lowz-little-red-dots/reproduce.py` (offline pure stdlib) against [`catalog.csv`](findings/code/sdss-dr17-four-lowz-little-red-dots/catalog.csv) and [`benchmark_and_audit.json`](findings/code/sdss-dr17-four-lowz-little-red-dots/benchmark_and_audit.json). All source spectra, cutouts, and cross-match catalogs are public archival products.

## Corrections

- 2026-12-18: Initial entry staged for hunt `low-z-little-red-dots` from non-DESI legacy `SDSS-DR17` / `BOSS-DR17` spectra.
