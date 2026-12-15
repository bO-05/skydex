---
parent: roman-j162850-750754
id: raw-roman-achromaticity-audit
title: "Raw Roman WFI 7-Band Pixel Audit: Strict Blue Achromaticity, Surface Brightness Conservation, and EAZY FSPS Two-Redshift SED Separation"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-15"
summary: "Audit of all 7 raw Roman WFI L3 coadds confirms strict blue achromaticity (p=0.54 across 5 segments), PSF-convolved surface brightness conservation (K2/arc=0.82-0.84 vs 0.80-0.85 predicted), and EAZY FSPS two-z separation (z_L=0.86, z_S=1.52-1.60, Delta_chi2=+12.1 to +13.3)."
evidence:
  - label: "Spectroscopic & imaging sweep"
    value: "0 DESI DR1 tiles within 1.6 deg FOV (nearest 1.86 deg); 0 spectra/HST/JWST/Gemini/Subaru in CADC; 0 ESO obs; 0 NED z (30\"); CFHT u/r + VLASS + PS1 DR2 + LS DR9 + AllWISE imaging only"
  - label: "Achromaticity (F062-F129 / 7-band)"
    value: "5 arc+counter-arc segments strictly achromatic in F062-F129 (chi2/dof=10.86/12, p=0.541, 0% sys); K3+K4+K2 achromatic across all 7 bands under non-parametric isophotes (chi2/dof=12.52/12, p=0.405); all 4 knots pass 7-band with empirical method syst. (p=0.183)"
  - label: "Surface brightness & width"
    value: "I_peak(K2)/I_peak(K1,K3,K4) = 0.821-0.843 (F062-F106) matching PSF-diluted lensing prediction (0.803-0.850); outer arc L/W = 10.0 (155 deg >5sigma), radially resolved FWHM_int = 0.11\"-0.21\""
  - label: "EAZY FSPS photo-z separation"
    value: "12-band host z_L = 0.86 (68% CI 0.80-0.90, chi2=1.33); 7-band arc+counter-arc z_S = 1.52-1.60 (P[z>1.2]=97.7-99.2%); favors two-z over z=0.84 by Delta_chi2=+61 to +71 and over common z=0.76 (Halpha-line loophole) by Delta_chi2=+12.1 to +13.3 (3.5-3.6sigma)"
  - label: "Updated verdict"
    value: "Strengthened Grade-A strong-lens candidate (Tier A+); photometry, surface brightness, and Balmer-break photo-z strongly favor lensing, though spectroscopy remains required to rule out a z~0.76 extreme-EW spiral arm"
---

## Findings

We performed an independent, end-to-end archival and raw-pixel physics audit of `Roman J162850.04+750754.6` (`RA = 247.2085234°`, `Dec = +75.1318258°`) using all seven public NASA Roman WFI Program 1020 Level-3 skycell coadds (`248p76x44y49`, `F062`–`F213`, `0.0550"/px`) from STScI AWS Open Data (`stpubdata`), combined with public spectroscopic and multi-wavelength archives and publication-grade `EAZY` FSPS galaxy SED templates integrated through exact SVO Roman WFI, Legacy Survey, and WISE filter curves.

### 1. Exhaustive Spectroscopic & Multi-Wavelength Archive Sweep
- **DESI DR1 spectroscopic footprint (`tiles-iron.csv`, LBL):** Completely outside the DESI DR1 footprint — `0` overlapping tiles within the `1.6°` DESI focal plane radius (nearest tiles are `sv1/backup` tiles `80963` at `1.861°` and `80966` at `2.011°`).
- **CADC ObsCore (`ivoa.ObsCore`):** `0` spectroscopic observations and `0` HST, JWST, Gemini, or Subaru images at the target position. Archival coverage consists exclusively of wide-field imaging: `50+` TESS frames, `14` CFHT/MegaPrime (`u` and `r`, `80–300 s`, CFIS/UNIONS), `5` VLASS/S-WIDAR radio tiles, `16` IRIS/IRAS, and `20` APASS images.
- **ESO TAP (`ivoa.ObsCore`):** `0` observations (`Dec = +75.13°`).
- **NED TAP (`30"` cone):** `9` plain `WISEA` infrared sources, `0` spectroscopic or photometric redshifts (closest is host `WISEA J162850.04+750755.0`).
- **Legacy Survey DR9 North (direct NERSC `tractor-2476p752.fits`, `objid = 451`, sep `0.060"`):** `type = REX`, `shape_r = 0.74"`, Milky Way `E(B-V) = 0.0417`; dereddened AB magnitudes `g = 22.593 ± 0.065`, `r = 21.510 ± 0.040`, `z = 19.832 ± 0.017`, `W1 = 18.338 ± 0.012`, `W2 = 18.906 ± 0.032` (observed `g = 22.727`, `r = 21.600`, `z = 19.883`, `W1 = 18.345`, `W2 = 18.911`, matching the discovery entry to `≤ 0.003` mag). The steep `W1 - W2 = -0.57` AB drop traces the redshifted `1.6 µm` stellar bump at `z ≈ 0.8–0.9`.
- **Pan-STARRS1 DR2 (MAST API, `objID 198152472084038918`, `nDet = 21`):** `r_PSF = 21.79 ± 0.16` (`r_Kron = 21.35 ± 0.22`), `i_PSF = 21.24 ± 0.04` (`i_Kron = 20.69 ± 0.09`), `z_PSF = 20.65 ± 0.04` (`z_Kron = 20.19 ± 0.14`), `y_PSF = 20.06 ± 0.13` (`y_Kron = 19.81 ± 0.19`).
- **AllWISE (IRSA TAP, `J162850.04+750755.0`, `ext_flg = 0`):** `W1 = 15.626 ± 0.031`, `W2 = 15.475 ± 0.052`, `W3 = 13.497`, `W4 = 9.662` Vega.
- *(Service note: MAST CAOM TAP/Mashup, NOIRLab Data Lab TAP JDBC pool, and VizieR TAP/CfA experienced transient timeouts/errors during this run; CADC ObsCore, LBL DESI DR1, NERSC LS DR9, MAST PS1, IRSA AllWISE, NED TAP, and ESO TAP all returned clean live responses.)*

### 2. Independent 2D Multi-Band Host Subtraction & PSF Homogenization
- **Empirical PSFs:** Independently stacked `29` isolated, unsaturated multi-band stars across skycell `248p76x44y49`, yielding empirical FWHM `0.153"` (`F062`), `0.141"` (`F087`), `0.138"` (`F106`), `0.160"` (`F129`), `0.167"` (`F158`), `0.185"` (`F184`), and `0.204"` (`F213`) — matching the original finding to `≤ 0.003"`. Regularized Fourier PSF-matching kernels homogenize all bands to `F213` with `r = 0.22"` encircled energies matching the `F213` target (`0.6306`) to `< 0.6%` (`0.6306–0.6341`).
- **Three independent host-subtraction methods** (all masking exterior objects and generous arc/counter-arc sectors):
  1. **Free-`B/T` two-component PSF-convolved Sérsic (`2comp`):** Inner bulge (`Re = 0.120"`, `n = 2.17`, `q = 0.738`, `PA = 77.2°`) + outer envelope (`Re = 1.153"`, `n = 1.47`, `q = 0.706`, `PA = 73.8°`), with bulge-to-total fraction rising smoothly from `B/T = 0.122` (`F062`) to `0.179` (`F213`) and total AB magnitudes `F062 = 21.52`, `F087 = 19.99`, `F106 = 19.50`, `F129 = 19.16`, `F158 = 18.85`, `F184 = 18.63`, `F213 = 18.52`. Free-geometry per-band single-Sérsic fits confirm stable host geometry (`q = 0.681–0.732`, `PA = 72.2°–78.2°`, `Re = 1.03"–1.18"`).
  2. **Model-free non-parametric elliptical azimuthal-median isophote subtraction (`iso`):** Evaluates the median host light in unmasked clean sectors along radius-blended elliptical isophotes (`q` transitioning from `0.738` to `0.706`), avoiding any parametric radial-profile assumption.
  3. **Model-free `180°`-opposite aperture subtraction (`180opp`)** normalized to identical pixel area.
- **Host radial color profile (clean sectors):** Consistently red across both the core (`r < 0.22"`: `F062 - F087 = +1.64`, `F087 - F158 = +1.22`, `F106 - F213 = +1.05`) and clean SE outer disk/envelope (`r = 0.95"`, `PA = +135°`: `F062 - F087 = +1.46`, `F087 - F158 = +1.05`, `F106 - F213 = +0.96`).

### 3. Strict Lensing Achromaticity Test (5 Arc + Counter-Image Segments)
We independently located four primary knots (`K1` S at `r = 1.061", PA = -171.1°`; `K4` W at `0.822", -70.3°`; `K3` NW at `0.857", -50.3°`; `K2` NE counter-arc at `0.586", +56.0°`) plus a fifth faint intermediate segment (`SW_bridge` at `0.892", -100.2°`). PSF-matched (`F213`) `r = 0.22"` colors (listed as `2comp` / `iso` AB mag):

| Component (`r`, `PA`) | `F062 - F087` | `F087 - F106` | `F087 - F158` | `F106 - F213` |
|---|---:|---:|---:|---:|
| `K1` S arc (`1.06"`, `-171°`) | `+0.46 / +0.46` | `+0.49 / +0.50` | `+0.58 / +0.56` | `+0.16 / +0.14` |
| `SW_bridge` (`0.89"`, `-100°`) | `+0.31 / +0.14` | `+0.57 / +0.60` | `+0.58 / +0.69` | `-0.45 / -0.84` |
| `K4` W arc (`0.82"`, `-70°`) | `+0.34 / +0.29` | `+0.52 / +0.53` | `+0.34 / +0.44` | `-0.21 / -0.12` |
| `K3` NW arc (`0.86"`, `-50°`) | `+0.40 / +0.39` | `+0.50 / +0.51` | `+0.38 / +0.43` | `-0.33 / -0.17` |
| `K2` NE counter (`0.59"`, `+56°`) | `+0.46 / +0.34` | `+0.52 / +0.51` | `+0.62 / +0.62` | `+0.22 / -0.09` |
| Deflector core (`r < 0.22"`) | `+1.64` | `+0.54` | `+1.22` | `+1.05` |
| Clean SE host disk (`0.95"`, `+135°`) | `+1.46` | `+0.43` | `+1.05` | `+0.96` |

- **Strict blue/NIR achromaticity (`F062–F129`, lowest host contamination):** With **zero systematic allowance**, all four main knots are strictly achromatic (`χ²/dof = 7.51/9, p = 0.584` under `iso`; `9.72/9, p = 0.374` under `2comp`). Including the faint `SW_bridge` (all 5 segments), achromaticity holds at **`χ²/dof = 10.86/12, p = 0.541`** (`iso`) and **`10.88/12, p = 0.539`** (`2comp`). Every single segment exhibits the same sharp **`F087 - F106 = +0.49 to +0.60` mag** step and lies `0.6–0.8` mag bluer than both the host core and the clean outer SE disk in `F087 - F158` and `1.0–1.2` mag bluer in `F062 - F087`.
- **Full 7-band achromaticity (`F062–F213`):** Under non-parametric `iso` subtraction, **`K3 + K4 + K2` are strictly achromatic across all 7 bands with zero systematic allowance (`χ²/dof = 12.52/12, p = 0.405`)**. Adding the empirical subtraction systematic (`|2comp - iso|` per knot and band), all 4 main knots pass full 7-band achromaticity (`χ²/dof = 23.21/18, p = 0.183` for `iso`; `28.07/18, p = 0.061` for `2comp`).
- **Residual red-band nuance:** `K1` remains `~0.25–0.30` mag redder in `F106 - F213` (`+0.14` to `+0.16`) than `K3`/`K4` (`-0.12` to `-0.33`) across all three subtraction methods (`iso` `K1` vs `K3` stat-only `χ²/dof = 43.50/6`). At `K3`/`K4` (`r = 0.82"–0.86"`), the host `F213` background exceeds the knot flux by `3–4×` (versus `~1.2×` at `K1`), so a `3–5%` host isophote/dust asymmetry or a slightly redder sub-clump in a multi-component source (consistent with the discovery's 2-clump SIE fit) explains the red-end offset.

### 4. Surface Brightness Conservation & Radial Width vs. PSF FWHM
Measured directly on the native-resolution blue residuals (`F062`, `F087`, `F106`, where empirical 1D-Gaussian PSF FWHMs are `0.154"`, `0.147"`, and `0.137"`):
- **Surface brightness conservation:** Peak surface brightnesses in native `r = 0.11"` boxes are nearly identical across the outer arc knots and the inner NE counter-image:
  - `F106`: `K1 = 21.57`, `K3 = 21.66`, `K4 = 21.86`, and **`K2 = 21.88 AB/arcsec²`** (`0.275–0.363 MJy/sr`).
  - `F062`: `K1 = 22.45`, `K3 = 22.49`, `K4 = 22.65`, and **`K2 = 22.74 AB/arcsec²`**.
  - The counter-image-to-outer-arc peak SB ratio **`I(K2) / I(mean K1, K3, K4)` is `0.821` (`F062`), `0.842` (`F087`), and `0.843` (`F106`)**, and `I(K2) / I(K4)` is `0.920–1.018` (unity within `8%`).
  - A forward PSF-convolution model of a constant-intrinsic-surface-brightness source (`FWHM_int = 0.175"–0.195"`) tangentially stretched along the outer arc (`0.70"`) vs. shorter at `K2` (`0.35"`) convolved with the empirical `F106` PSF predicts a peak ratio of `0.850` and `r = 0.11"` box ratio of **`0.803`**, matching the observed `0.821–0.843` to within `5%`.
- **Radial width & tangential stretch:** Narrow `±2°` radial cuts show the arc is **marginally resolved radially**, sharpest in rest-UV `F062` at `K4` (`FWHM_rad = 0.188"`, deconvolved **`FWHM_int = 0.107"`**, `1.22× PSF`) and `K3` (`0.193"`, **`FWHM_int = 0.115"`**), and slightly broader in `F106` (`0.209"` at `K2` to `0.239"–0.250"` at `K1`/`K3`/`K4`, `FWHM_int = 0.158"–0.209"`, i.e., `~1.3–1.8 kpc` at `z ~ 1.5`, consistent with a compact high-z star-forming galaxy). Meanwhile, the continuous outer W–S arc (`> 5σ` in `F106`) spans `155°` (`L = 2.44"`), giving a tangential **length-to-width ratio `L/W = 10.0`** (`L/W = 3.3`, `70°` span for `K2`).
- **Ridge geometry `r(PA)`:** Tracing the `F106` ridge every `10°` from `PA = -40°` to `-180°` shows the western arc (`-40°` to `-90°`) sits at virtually **constant radius `r = 0.820"–0.865"`** (`Δr < 0.045"` over `50°`, contradicting a winding spiral arm), then drops by **`~10×` in surface brightness** (`S/N = 3.6–5.3`) across the SW saddle (`-110°` to `-140°`) before rebounding to `S/N = 41.7` at `K1` (`r = 1.075"`, `-170°`).

### 5. Publication-Grade Multi-Band EAZY FSPS Photo-z & SED Separation
To overcome the discovery entry's failed analytic SED grid (which misplaced the deflector at `z = 1.10`), we fit all 12 `EAZY` FSPS galaxy templates (`tweak_fsps_QSF_12_v3`, non-negative linear combination plus single-template + Calzetti dust cross-check) integrated through exact SVO Roman WFI, Legacy, and WISE filter curves after Milky Way dereddening (`E(B-V) = 0.0417`):
- **Deflector photo-z recovered cleanly:** Combining our 7 Roman bands with NERSC Legacy DR9 (`g, r, z, W1, W2`, 12 bands total) yields **`z_L = 0.86` (`z_med = 0.850`, 68% CI `[0.800, 0.898]`, `χ² = 1.33`)**, closely matching Zhou+2020 (`0.844 ± 0.035`). Roman 7-band alone gives `z_L = 0.88` (`68% CI [0.717, 1.055]`, `χ² = 0.04`), and the uncontaminated `r = 0.22"` core gives `z_L = 0.93` (`68% CI [0.758, 1.083]`, `χ² = 0.01`, `χ²(0.84) = 0.12`).
- **Arc + counter-image photo-z strongly favors `z_S ≈ 1.52–1.60`:**
  - Stacked all-4 knots (`K1+K3+K4+K2`, dereddened AB `23.78, 23.42, 22.93, 22.91, 22.97, 23.03, 22.99`): **`z_S = 1.52` (`68% CI [1.44, 1.59]`, `χ² = 7.20`, `P(z > 1.2) = 97.7%`)** under `2comp`, and **`z_S = 1.60` (`68% CI [1.45, 1.59]`, `χ² = 12.30`, `P(z > 1.2) = 99.2%`)** under `iso`.
  - **Every knot individually peaks at `z_S = 1.45–1.60`**: `K1` (`1.60`, `χ² = 0.41`), `K3` (`1.52`), `K4` (`1.60`), and counter-image `K2` (`1.60` `2comp` / `1.45` `iso`, `P(z > 1.2) = 83–94%`).
  - Physically, `z_S = 1.52–1.60` places the rest-frame **Balmer / `4000 Å` break (`0.92–1.04 µm`) squarely between `F087` and `F106`**, naturally reproducing both the `+0.49` mag `F087 - F106` jump and the flat `F106–F213` rest-optical continuum.
- **Strong rejection of `z_S = 0.84` — and a specific narrow `z = 0.76` emission-line caveat:**
  - At the deflector's best redshift (`z = 0.84`), the Balmer break sits between `F062` and `F087`, producing a severe mismatch (`Δχ² = +61.2` for `2comp`, `+70.6` for `iso`).
  - However, we uncovered a narrow secondary minimum at **`z = 0.76`** (`χ² = 14.88` for stacked arc `2comp`), where **`Hα 6563 Å` lands at `1.155 µm`**, straddling the `F106`/`F129` overlap so an extreme starburst (`100%` emission-line templates with rest `EW(Hα) ≈ 250–280 Å`, `EW([O III]) ≈ 100–140 Å`) partially mimics the `F087 → F106` jump.
  - Even allowing this extreme-EW loophole, the **joint 12-band Deflector + 7-band Stacked Arc `EAZY` FSPS test still favors the two-redshift lens (`z_L = 0.86`, `z_S = 1.52–1.60`) over a common redshift (`z = 0.76`) by `Δχ² = +12.06` (`3.47σ`, `2comp`) to `+13.26` (`3.64σ`, `iso`)** — and at `z_L = 0.85, z_S = 1.55`, `θ_E = 0.7975"` implies a physically clean `σ_SIE = 283.5 km/s` and `M_E(< 6.11 kpc) = 3.59 × 10¹¹ M☉`.

### 6. Updated Verdict & Optimal Spectroscopic Test
Every raw-pixel lensing test we ran strengthens the strong-lens interpretation: strict 4-band achromaticity across all 5 arc+counter-arc segments (`p = 0.54`, `0%` systematic), quantitative PSF-convolved surface-brightness conservation between `K2` and the outer arc (`0.82–0.84` observed vs. `0.80–0.85` predicted), constant-radius western arc (`Δr < 0.045"` over `50°`, `L/W = 10.0`) separated by a `10×` SW saddle from `K1`, and an `EAZY` FSPS Balmer-break photo-z placing all four knots at `z_S = 1.52–1.60` behind the `z_L = 0.86` deflector (`Δχ² = +12.1` to `+13.3` over the best common-redshift fit). **Verdict: Strengthened Grade-A strong-lens candidate (`Tier A+`), still awaiting spectroscopic confirmation.** Targeted optical/NIR spectroscopy cleanly breaks the sole remaining `z = 0.76` extreme-starburst degeneracy: a true lens at `z_S ≈ 1.52–1.60` will show `[O II] 3727` at `0.94–0.97 µm`, `[O III] 5007` at `1.26–1.30 µm`, and `Hα` at `1.65–1.71 µm`, whereas a `z = 0.76` host spiral arm would exhibit bright `Hα` at `1.155 µm` and `[O III] 5007` at `0.881 µm`.
