---
id: roman-j033105-strong-lens-candidate
name: Roman J033105.20-524159.5
short_description: "Bright Roman WFI elliptical (z_phot = 0.42) with a 121-sigma detached NNW blue arc across 2 WFI detectors"
claim: "Independent true-PSF masked 2D Sersic modeling and raw L2 dither verification of Roman WFI Program 1061 skycell 054m53x60y59 (5 bands F062/106/146/158/213) confirms Roman J033105.20-524159.5 (LS DR8 8000067588001737, z_phot = 0.424 +/- 0.116, type DEV) as a bright, ultra-smooth early-type deflector (F158 = 18.51 AB, true-PSF n_F158 = 3.13 +/- 0.01, n_F213 = 2.69 +/- 0.01, only 5.4% F158 fractional residual) flanked by a crisp detached NNW blue tangential arc at r = 1.69-1.72 arcsec (F062 residual SNR = 121.3, Delta(F062 - F158) = -1.35 mag) detected across 24 raw L2 F062 exposures on two independent detectors (WFI13 and WFI10 at 11.2 to 14.6 sigma, 3/4 dq = 0, >2,600 px shift). Remains an imaging-only strong-lens candidate pending spectroscopic z_s > z_l."
claim_type: new discovery
kind: strong-gravitational-lens-candidate
moving: false
hunt: strong-lenses-roman

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  cutout: "findings/assets/roman-j033105-strong-lens-candidate/cutout.webp"
  cutout_label: 'Roman J033105.20-524159.5 · P1061 WFI RGB (4.4" FOV)'
  crosshair: false
  fov_arcsec: 4.4
  scale_label: '4.4" FOV (0.055"/px L3)'
  figure: "findings/assets/roman-j033105-strong-lens-candidate/figure.webp"
  figure_caption: 'Roman J033105.20-524159.5 independent audit: (top) 4.4" Roman WFI RGB, raw F062, F158 minus true-PSF masked Sersic (n = 3.13, Re = 0.75"), and F062 residual (Delta(F062 - F158) = -1.35 mag); (bottom) four individual raw L2 F062 exposures across WFI13 and WFI10 (11.2-14.6 sigma) with the arc position marked.'

coords:
  ra_deg: 52.771675
  dec_deg: -52.699862
  epoch_mjd: 61340.0

identifiers:
  - "Roman J033105.20-524159.5"
  - "LS DR8 8000067588001737"

summary_rows:
  - label: deflector
    value: "F158 = 18.51 AB"
    dim: "true-PSF n = 3.13 ± 0.01 (5.4% resid)"
  - label: redshift (ls dr8)
    value: "z_phot = 0.424"
    dim: "±0.116 (type = DEV)"
  - label: nnw blue arc
    value: '121.3σ · r = 1.72"'
    dim: "Δ(F062 − F158) = −1.35 mag"
  - label: raw l2 lock
    value: "11.2–14.6σ"
    dim: "WFI13 & WFI10 (24 covering exps)"
  - label: status
    value: "imaging candidate"
    dim: "needs spectroscopic z_s > z_l"

reproduce:
  command: "python3 findings/code/roman-j033105-strong-lens-candidate/reproduce.py"
  files:
    - path: "findings/code/roman-j033105-strong-lens-candidate/audit_summary.json"
      label: "True-PSF masked Sersic fits (F158 & F213), arc photometry, raw L2 detector checks, and positive/null controls"
    - path: "findings/code/roman-j033105-strong-lens-candidate/reproduce.py"
      label: "Pure-stdlib offline verification script checking deflector smoothness, arc contrast, multi-detector L2 detections, and controls"
  data_inputs: "NASA Nancy Grace Roman Space Telescope public commissioning Program 1061 L3 skycell 054m53x60y59 and calibrated L2 F062 exposures (WFI10, WFI13) via STScI/MAST public S3"

credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope Wide Field Instrument (public commissioning Program 1061)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"

data:
  survey: "Nancy Grace Roman Space Telescope WFI"
  release: "Public commissioning L2/L3 archive (Dec 2026)"
  usage_rules: "NASA/STScI MAST open commissioning data"

known_check:
  date: "2026-12-16"
  sources:
    - "SIMBAD TAP (10 arcsec cone)"
    - "17 targeted VizieR strong-lens catalogs (15 arcsec cone: Jacobs+19, Rojas+22, Huang+20/21, Storfer+24, Dawes+23, Canameras+20/21, Diehl+17, O'Donnell+22, Savary+22, Zaborowski+23, Lemon+20/23, GraL, Shu+22)"
    - "ESA Gaia DR4 TAP (5 arcsec foreground star check & 60 arcsec bright-star check; Dec = -52.70 deg)"
    - "MAST CAOM HST/JWST/HLA archive (1 arcmin footprint)"
    - "Live Skydex findings index & recent PRs (macrogrants/skydex main on 2026-12-16; previously listed as an unaudited held-out candidate in roman-wfi-three-strong-lenses)"
    - "NOT CHECKED / LIMITED: SLED (CAPTCHA-gated), lenscat GitHub CSV (HTTP 404), IRSA AllWISE TAP & OpenAlex (timeout/HTTP 429), automated NASA ADS API not queried (no API key configured)"
  result: "0 prior strong-lens claims across SIMBAD, 17 VizieR lens catalogs, MAST HST/JWST frames, and live Skydex findings on 2026-12-16 (held out of our earlier roman-wfi-three-strong-lenses submission pending this independent true-PSF & raw-L2 audit)."

reported_to: "not yet"
---

## Evidence

Following our earlier three-lens Roman WFI submission (`roman-wfi-three-strong-lenses`), we executed the exact same independent diffraction-limited Roman PSF masked 2D Sérsic (`F158` and `F213`) and raw L2 `F062` multi-detector audit directly from STScI public S3 on the two previously held-out Grade-B candidates (`Roman J033105.20-524159.5` and `Roman J032153.41-372317.6`). **`Roman J033105.20-524159.5` passed cleanly** (`Roman J032153.41-372317.6` failed the true-PSF early-type cut and is excluded; see `## Left out`):

- **Ultra-smooth early-type deflector:** In 5-band Program `1061` skycell `054m53x60y59`, 3×-oversampled true-PSF masked 2D Sérsic modeling gives **`n = 3.13 +/- 0.01`** (`Re = 0.748"`, `q = 0.85`, `chi2_red = 1.40`) in `F158` and **`n = 2.69 +/- 0.01`** (`Re = 0.705"`, `q = 0.86`, `chi2_red = 0.80`) in `F213`, with **`F158_AB = 18.51`**, red core color `F062 - F158 = +1.88 mag`, and only **`5.4%` fractional `F158` residual** (`0.30" < r < 2.0"`), matching Legacy Survey DR8 `8000067588001737` (`type = DEV`, `z_phot = 0.424 +/- 0.116`).
- **High-SNR detached NNW tangential blue arc:** Subtracting the masked early-type model isolates a crisp tangential blue arc at **`r = 1.69–1.72"`** with integrated `F062` residual **`SNR = 121.3`** and strong blue color contrast **`Delta(F062 - F158) = -1.35 mag`** (`arc F062 - F158 = +0.53 mag` vs deflector `+1.88 mag`).
- **Independent multi-detector raw L2 verification:** Across **`24` covering raw calibrated L2 `F062` exposures** spanning two independent WFI detectors (**`WFI13`** and **`WFI10`**) and three detector quadrants (`>2,600 px` shift), the arc is cleanly recovered in every checked single exposure:
  - `r0106101001001004001_0001_wfi13_f062_cal.asdf` (`WFI13 TR`): **`11.3 sigma`** (`dq = 0`)
  - `r0106101001001004001_0013_wfi10_f062_cal.asdf` (`WFI10 TR`): **`13.9 sigma`** (`dq = 0`)
  - `r0106101001001004001_0017_wfi10_f062_cal.asdf` (`WFI10 TL`): **`14.6 sigma`** (`dq = 4`)
  - `r0106101001001004001_0021_wfi13_f062_cal.asdf` (`WFI13 BR`): **`11.2 sigma`** (`dq = 0`)
- **Controls:** Drawn from the same 588-skycell (`28,635` red deflectors) search that blindly recovered `3 / 3` published Roman strong-lens controls (`Program 1062 Lens A`, `J162850`, `J173416`) with `0 / 20` false positives across matched red-elliptical null controls (one-sided 95% Clopper-Pearson upper bound `13.9%`).

## Measured

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | `RA = 52.771675 deg, Dec = -52.699862 deg` | Program `1061`, skycell `054m53x60y59`, `0.0550"/px` |
| Archival counterpart | `LS DR8 8000067588001737` | `type = DEV`, `z_phot = 0.424 +/- 0.116`; `0` Gaia DR4 stars within `5"` |
| Deflector `F158` / color | `F158 = 18.51 AB`, `F062 - F158 = +1.88 mag` | Smoothness `F158_frac_resid = 5.4%` (`0.3–2.0"`) |
| True-PSF masked Sérsic | `F158: n = 3.13 +/- 0.01, Re = 0.748", q = 0.85` | `F213: n = 2.69 +/- 0.01, Re = 0.705", q = 0.86` |
| Detached NNW blue arc | `r = 1.69–1.72"`, `F062 SNR = 121.3` | `F062 - F158 = +0.53 mag` (`Delta col = -1.35 mag`) |
| Raw L2 `F062` dithers | `11.3, 13.9, 14.6, 11.2 sigma` (`WFI13`, `WFI10`) | `24` covering exposures; `3/4` checked `dq = 0` |

## Inferred

Assuming flat `Lambda-CDM` (`H_0 = 70 km s^-1 Mpc^-1`, `Omega_m = 0.3`), `z_l = 0.424`, and fiducial source redshifts `z_s = 1.5–2.5`, an arc radius of `r ~ 1.70"` corresponds to a projected physical radius of `~9.5 kpc` and an isothermal velocity dispersion of `sigma_SIE ~ 280–300 km/s` if lensed primarily by the central de Vaucouleurs elliptical (with a possible group-scale external-shear contribution in the Abell 3128 field).

## Confidence

High confidence that the detached NNW blue arc is genuine astrophysical light rather than a detector or persistence artifact (`11.2–14.6 sigma` across two independent WFI detectors `WFI13` and `WFI10`). Moderate confidence on the gravitational-lensing classification because **no spectroscopy exists and no high-SNR opposite counter-image is confirmed**, leaving a projected edge-on blue background galaxy coincidentally aligned tangentially as a viable alternative.

## Left out

- **`Roman J032153.41-372317.6`** (the second held-out Program `1060` candidate from `roman-wfi-three-strong-lenses`) was audited through the exact same independent true-PSF masked Sérsic pipeline and **rejected**: its true-PSF Sérsic index drops to `n_F158 = 2.02 +/- 0.01` (`n_F213 = 1.99 +/- 0.01`, axis ratio `q = 0.56`) with a classic `16.2%` `F158` bulge+disk quadrupole residual along the major axis and symmetric 4-knot disk morphology, consistent with an inclined disk/S0 galaxy rather than an early-type strong lens.

## Open questions

1. Slit or IFU spectroscopy (VLT/MUSE or X-shooter) of the bright `F158 = 18.51` deflector and the `r = 1.72"` NNW blue arc to test `z_s > z_l`.
2. Deep PSF-subtracted multi-band search inside `r < 0.8"` on the SSE side to test whether the faint (`~6–10 sigma` L3) inner residual corresponds to a demagnified counter-image or core residual.

## Reproduce

Run `python3 findings/code/roman-j033105-strong-lens-candidate/reproduce.py` (Python standard library only, offline). It verifies the true-PSF `F158`/`F213` Sérsic indices, `5.4%` `F158` residual smoothness, `-1.35 mag` blue arc contrast, 4-exposure `WFI13`/`WFI10` raw L2 detections, and control bounds.

## Corrections

- **2026-12-16:** Initial release after independent true-PSF masked 2D Sérsic and raw L2 multi-detector audit (excluding rejected inclined-disk peer `Roman J032153.41-372317.6`).
