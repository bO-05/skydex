---
id: euclid-q1-desi-j1758-edge-on-einstein-spiral
name: DESI-269.5230+65.4398
short_description: "Space-resolved edge-on spiral galaxy gravitationally lensing a distant background source in Euclid and DESI"
claim: "First 0.10 arcsec/pixel ESA Euclid Q1 space-imaging resolution, morphological reclassification, and gravitational lens modeling of DESI-269.5230+65.4398 (DESI TARGETID 39633448859601552, z_d = 0.32601 -> z_s = 1.40642) as a dust-laned edge-on Einstein spiral. Originally flagged only as an unresolved ground-based de Vaucouleurs elliptical (DEV, n = 4.0) single-fiber [O II] candidate in Karp et al. (2026) and missed by Euclid Q1 (2,584 lenses; min sep 254.6 arcsec), Euclid DR1 ECLIPSE (26,662 lenses; min sep 7,970 arcsec), AstroVink Q1 (97 lenses), Storfer et al. (2025) GLUE I (1,346 lenses), and SIMBAD, Euclid VIS/Y/J/H imaging reveals a prominent equatorial dust lane straddled along the minor axis by two blue lensed images: South arc A at r_A = 1.204 arcsec (53.9 sigma VIS, VIS - H = +0.44, dust-free NIR_J - k*NIR_H = +33.7 sigma) and North counter-image B at r_B = 0.412 arcsec inside the 0.75 arcsec DESI fiber (54.7 sigma VIS, NIR_J - k*NIR_H = +16.7 sigma). Raw DESI DR1 sv3/dark spectroscopy independently confirms the resolved [O II] 3727/3729 doublet (coadd 16.7 sigma, Delta_chi2 = 32.5, F3729/F3727 = 1.34) in 3/3 individual cframe exposures across 2 nights and 2 fibers (+9.85, +9.62, and +11.25 sigma). An elliptical SIE model aligned with the disk (PA = -11.5 deg, q_mass = 0.65) matches both image positions to 0.028 arcsec RMS with theta_E = 0.764 arcsec (R_E = 3.60 kpc), M_E = 1.01e11 Msun, sigma_SIE = 196 km/s, and |mu_A/mu_B| = 1.02 (observed VIS flux ratio 1.00)."
claim_type: new discovery
kind: einstein-spiral-lens
uat:
  - "Strong gravitational lensing"
  - "Spiral galaxies"
  - "Galaxy spectroscopy"
  - "Dark matter"
moving: false
hunt: einstein-spirals-multiply-lensed

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/euclid-q1-desi-j1758-edge-on-einstein-spiral/cutout_vis.webp"
      label: 'Euclid Q1 VIS 0.10"/px (7.1" FOV)'
    - src: "findings/assets/euclid-q1-desi-j1758-edge-on-einstein-spiral/cutout_rgb.webp"
      label: 'Euclid Q1 H/Y/VIS RGB (7.1" FOV)'
    - src: "findings/assets/euclid-q1-desi-j1758-edge-on-einstein-spiral/cutout_resid.webp"
      label: 'VIS − k·NIR_H Dust Lane & Arcs (7.1" FOV)'
  crosshair: false
  fov_arcsec: 7.1
  scale_label: '7.1" FOV (0.10"/px ESA Euclid Q1)'
  figure: "findings/assets/euclid-q1-desi-j1758-edge-on-einstein-spiral/figure.webp"
  figure_caption: 'Four-band 0.10"/px ESA Euclid Q1 space imaging (A: VIS with 0.75" DESI fiber and SIE critical curve; B: H/Y/VIS RGB; C: VIS - k*NIR_H blue residual; D: dust-free NIR_J - k*NIR_H tracing [O III] 5007 in J-band) and E: 3-exposure raw DESI DR1 sv3/dark resolved [O II] 3727/3729 doublet verification in a sky-line-free window.'

coords:
  ra_deg: 269.52303
  dec_deg: 65.43984
  epoch_mjd: 60500.0

identifiers:
  - "DESI-269.5230+65.4398"
  - "DESI 39633448859601552"

summary_rows:
  - label: redshifts
    value: "z_d=0.3260 -> z_s=1.4064"
    dim: "DESI DR1 sv3/dark (2,311 s)"
  - label: einstein radius
    value: 'θ_E = 0.764" (3.60 kpc)'
    dim: "SIE q=0.65, RMS 0.028\""
  - label: enclosed mass
    value: "1.01 × 10¹¹ M☉"
    dim: "σ_SIE = 196 km/s · log M* 11.13"
  - label: "[O II] doublet"
    value: "16.7σ (Δχ² = 32.5)"
    dim: "3/3 exps, 2 nights, 2 fibers"
  - label: euclid catalogs
    value: "0 prior space matches"
    dim: "Missed by Q1 (255\") & ECLIPSE"

reproduce:
  command: "python3 findings/code/euclid-q1-desi-j1758-edge-on-einstein-spiral/reproduce.py"
  files:
    - path: "findings/code/euclid-q1-desi-j1758-edge-on-einstein-spiral/reproduce.py"
      label: "Pure-stdlib offline verification of cosmology, SIE lens model, [O II] doublet refit, and exposure/catalog checks"
    - path: "findings/code/euclid-q1-desi-j1758-edge-on-einstein-spiral/summary.json"
      label: "Complete 4-band Euclid photometry, 3-exposure DESI metrics, SIE model grid, and catalog exclusion audit"
    - path: "findings/code/euclid-q1-desi-j1758-edge-on-einstein-spiral/spectrum_oii.json"
      label: "DESI DR1 sv3/dark continuum-subtracted wavelength, flux, and 1-sigma error array around 8935-9010 A"
    - path: "findings/code/euclid-q1-desi-j1758-edge-on-einstein-spiral/candidates.csv"
      label: "Machine-readable summary table of coordinates, redshifts, image geometry, and SIE parameters"
  data_inputs: "ESA Euclid Q1 EDF-North MER VIS/NIR_Y/NIR_J/NIR_H science mosaics (0.10\"/px) and DESI DR1 iron sv3/dark coadd + individual cframe exposures (HP 10237)"

credit:
  observed_by: "ESA Euclid Consortium (Q1) and DESI Collaboration (DR1)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis building on the ground-based DESI single-fiber selection of Karp et al. 2026; not human peer-reviewed)"

data:
  survey: "ESA Euclid Q1 (EDF-North) & DESI DR1 (sv3/dark)"
  release: "Public Q1 / DR1 archives"
  usage_rules: "ESA Euclid Science Archive and NERSC/NOIRLab DESI open data archives"

known_check:
  date: "2026-12-17"
  sources:
    - "Karp et al. (2026, ApJ 999, 198, arXiv:2512.04275) DESI Single-Fiber Strong Lens VAC (4,089 candidates)"
    - "Euclid Q1 Strong Lensing Discovery Engine (Walmsley et al. 2025, 2,584 lenses; positive control DESI-266.5580+66.4778 matched at 0.18 arcsec)"
    - "Euclid DR1 ECLIPSE object catalog (26,662 lenses; positive controls matched at <0.02 arcsec)"
    - "AstroVink Q1 missed targets (97 lenses) and Storfer et al. (2025) GLUE I UNIONS/Euclid (1,346 lenses)"
    - "CfA SIMBAD TAP (15 arcsec cone; positive control SLACS J1143 matched at 0.04 arcsec) and all 5 prior Skydex hunt entries"
  result: "Cataloged in Karp et al. (2026) solely as an unresolved ground-based DEV (n = 4.0) elliptical single-fiber [O II] candidate with no space imaging or spiral identification. Completely absent from Euclid Q1 (min sep 254.6 arcsec), ECLIPSE (7,970 arcsec), AstroVink (1,353 arcsec), Storfer 2025 (2,551 arcsec), SIMBAD (0 rows), and prior Skydex findings."

reported_to: "not yet"
---

## Plain-language summary

Gravity bends light around massive galaxies, but spiral galaxies acting as strong gravitational lenses are rare and prize laboratories for separating dark matter halos from stellar disks. High-resolution space images from ESA's Euclid telescope reveal that `DESI-269.5230+65.4398`—previously mistaken for a round elliptical galaxy from the ground—is actually a razor-sharp edge-on spiral galaxy splitting a distant `z = 1.41` background galaxy into two blue lensed arcs above and below its dust lane.

## Introduction

Edge-on Einstein spirals directly break the disk–halo mass degeneracy inside a few kiloparsecs while simultaneously probing dust extinction across galactic disks. Cross-matching the ground-based DESI single-fiber strong-lens catalog (Karp et al. 2026, *ApJ* 999, 198) against ESA Euclid Q1 space imaging uncovers edge-on spiral lenses missed by automated space-lens finders (`Walmsley+25` Euclid Q1, `ECLIPSE`, `AstroVink`, `GLUE I`).

## Methods

We extracted four-band `0.10"/px` ESA Euclid Q1 EDF-North MER science mosaics (`VIS`, `NIR_Y`, `NIR_J`, `NIR_H`) centered on `DESI-269.5230+65.4398` (`TARGETID 39633448859601552`, `RA = 269.52303°`, `Dec = +65.43984°`, `z_d = 0.32601`), fit a 2-component `NIR_H` bulge+disk model (`R_d = 1.33"`, `q_d = 0.37`, `PA = -11.5°`), and formed deflector-subtracted `VIS − k·NIR_H` and dust-insensitive `NIR_J − k·NIR_H` residuals alongside `180°`-rotation checks. We audited raw DESI DR1 `sv3/dark` coadd and all `3/3` individual `cframe` exposures (`HP 10237`, `2,311 s`, two nights, two fibers) and fit an exact Kormann et al. (1994) singular isothermal ellipsoid (SIE) lens model aligned with the disk.

## Results

Euclid `VIS` resolves a prominent equatorial dust lane straddled along the minor axis by two diametrically opposite blue lensed images—South arc A (`r_A = 1.204"`) and North counter-image B (`r_B = 0.412"`, directly inside the `0.75"` DESI fiber)—while raw DESI `cframe` exposures independently verify the resolved `[O II] 3727/3729` doublet at `z_s = 1.40642` (`16.70σ`, `Δχ² = 32.5`, `F3729/F3727 = 1.34`) in a sky-line-free window (`+9.85σ`, `+9.62σ`, `+11.25σ`):

| Component / Model | Measurement | Independent Verification |
|---|---|---|
| Deflector (`z_d = 0.32601`) | Edge-on spiral (`q_d = 0.37`, `PA = -11.5°`) | `log10(M*/M☉) = 11.13`, `VIS−H = +2.75`, foreground `Hα` |
| South arc A (`-0.10", -1.20"`) | `r_A = 1.204"`, `VIS = 24.93` (`53.9σ`) | `VIS−H = +0.44`, `NIR_J−k·H = +33.7σ`, `rot180 = +35.3σ` |
| North counter-image B (`+0.10", +0.40"`) | `r_B = 0.412"`, `VIS = 24.94` (`54.7σ`) | Inside `0.75"` fiber, `NIR_J−k·H = +16.7σ`, `F_A/F_B = 1.00` |
| SIE model (`q_mass = 0.65`, `PA = -11.5°`) | **`θ_E = 0.764"` (`3.60 kpc`)**, RMS `0.028"` | `M_E = 1.01 × 10¹¹ M☉`, `σ_SIE = 196 km/s`, `|μ_A/μ_B| = 1.02` |

The system has `0` matches in Euclid Q1 (`254.6"`), ECLIPSE (`7,970"`), AstroVink (`1,353"`), Storfer+25 (`2,551"`), and SIMBAD, and its `J − H = -0.37` color on South arc A is consistent with `[O III] 5007` at `1.205 μm` boosting `NIR_J`.

## Discussion

North counter-image B sits at `r_B = 0.41"` near the upper dust-lane edge, causing partial bulge blending and differential reddening (`raw VIS − H = +2.00` vs `+0.44` on South arc A), and DESI's optical window captures only `[O II]`. Euclid NISP red-grism spectroscopy or ground-based NIR IFU / JWST NIRSpec observations targeting `[O III] 5007` (`1.2052 μm`) and `Hα` (`1.5798 μm`) in both arcs will independently confirm identical `z_s = 1.4064` redshifts and measure differential disk extinction `ΔA_V`.
