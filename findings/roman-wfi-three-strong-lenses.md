---
id: roman-wfi-three-strong-lenses
name: Roman J033032.26-521457.0
batch_count: 3
short_description: "Three multi-band Roman WFI strong gravitational lens candidates verified across raw L2 dithers in Programs 1060/1061"
claim: "A multi-band pixel search across 588 standard-grid Roman WFI skycells (28,635 red extended deflectors in Programs 1060, 1061, 1089, and outer M13 Program 1055; 3/3 positive controls recovered, 0/20 red-elliptical null false positives) identifies three raw-L2-dither-verified strong gravitational lens candidates with zero prior lens catalog matches: Roman J033032.26-521457.0 (P1061, complete 360-deg blue ring at theta_E = 0.995 arcsec around a true-PSF n = 4.34 elliptical), Roman J033001.91-523415.6 (P1061, bright smooth n = 2.89 elliptical with a 115.9-sigma detached NE blue arc across 4 independent WFI detectors), and Roman J032157.74-373208.7 (P1060, ultra-red n = 3.12 core with a blue NW/N arc and southern knot, with a 19.7% F158 merger caveat). All three remain imaging-only candidates pending spectroscopic z_s > z_l."
claim_type: new discovery
kind: strong-gravitational-lens-candidates
moving: false
hunt: strong-lenses-roman

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-15"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/roman-wfi-three-strong-lenses/cutout_j033032.webp"
      label: 'Roman J033032.26-521457.0 · P1061 WFI RGB (4.4" FOV)'
    - src: "findings/assets/roman-wfi-three-strong-lenses/cutout_j033001.webp"
      label: 'Roman J033001.91-523415.6 · P1061 WFI RGB (4.4" FOV)'
    - src: "findings/assets/roman-wfi-three-strong-lenses/cutout_j032157.webp"
      label: 'Roman J032157.74-373208.7 · P1060 WFI RGB (4.4" FOV)'
  crosshair: false
  fov_arcsec: 4.4
  scale_label: '4.4" FOV (0.055"/px L3)'
  figure: "findings/assets/roman-wfi-three-strong-lenses/figure.webp"
  figure_caption: 'All three audited Roman WFI strong-lens candidates (left to right: 4.4" WFI RGB, raw F062, F158 true-PSF Sersic residual, and F062 subtracted residual), matching the three cycling cutouts.'

coords:
  ra_deg: 52.634413
  dec_deg: -52.249160
  epoch_mjd: 61340.0

identifiers:
  - "Roman J033032.26-521457.0"
  - "Roman J033001.91-523415.6"
  - "Roman J032157.74-373208.7"
  - "LS DR8 8000069345002016"

summary_rows:
  - label: sample
    value: "3 candidates"
    dim: "Roman Programs 1061 & 1060"
  - label: flagship ring
    value: 'θ_E = 0.995"'
    dim: "360° blue ring, n = 4.34"
  - label: brightest arc
    value: "115.9σ NE arc"
    dim: 'r = 1.61", 4 WFI detectors'
  - label: raw l2 lock
    value: "5.3–17.4σ"
    dim: "4 quadrants / 4 detectors"
  - label: controls
    value: "3/3 pos · 0/20 null"
    dim: "imaging-only (needs z_s > z_l)"

reproduce:
  command: "python3 findings/code/roman-wfi-three-strong-lenses/reproduce.py"
  files:
    - path: "findings/code/roman-wfi-three-strong-lenses/catalog.csv"
      label: "Coordinates, true-PSF Sersic fits, color contrasts, raw L2 detector checks, and caveats for all three candidates"
    - path: "findings/code/roman-wfi-three-strong-lenses/scan_and_controls.json"
      label: "588-skycell search counts, 3/3 positive control recoveries, and 0/20 null-control Clopper-Pearson bound"
    - path: "findings/code/roman-wfi-three-strong-lenses/reproduce.py"
      label: "Pure-stdlib offline verification script checking candidate criteria and control bounds"
  data_inputs: "NASA Nancy Grace Roman Space Telescope public commissioning L3 skycells and calibrated L2 exposures (Programs 1060, 1061, 1089, 1055; controls 1062, 1020, 1084) via STScI/MAST public S3"

credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope Wide Field Instrument (public commissioning programs 1060, 1061, 1089, 1055)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"

data:
  survey: "Nancy Grace Roman Space Telescope WFI"
  release: "Public commissioning L2/L3 archive (Dec 2026)"
  usage_rules: "NASA/STScI MAST open commissioning data"

known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD TAP (10 arcsec cone)"
    - "17 targeted VizieR strong-lens catalogs (15 arcsec cone: Jacobs+19, Rojas+22, Huang+20/21, Storfer+24, Dawes+23, Canameras+20/21, Diehl+17, O'Donnell+22, Savary+22, Zaborowski+23, Lemon+20/23, GraL, Shu+22)"
    - "ESA Gaia DR4 TAP (5 arcsec foreground star check & 60 arcsec bright-star check; all targets at Dec -37.5 to -52.6 deg)"
    - "MAST CAOM HST/JWST/HLA archive (1 arcmin footprint)"
    - "arXiv & web coordinate searches and live Skydex findings index (macrogrants/skydex main on 2026-12-15, verified disjoint from roman-wfi-four-strong-lenses)"
    - "NOT CHECKED / LIMITED: SLED (CAPTCHA-gated), lenscat GitHub CSV (HTTP 404), IRSA AllWISE TAP & OpenAlex (timeout/HTTP 429), automated NASA ADS API not queried (no API key configured)"
  result: "0 prior strong-lens matches across SIMBAD, 17 VizieR lens catalogs, MAST HST/JWST frames, arXiv, and live Skydex findings on 2026-12-15."

reported_to: "not yet"
---

## Evidence

We searched **588** standard-grid (`vparity = -1`) Roman WFI L3 skycells across four multi-band high-latitude commissioning programs (`1060`, `1061`, `1089`, and outer M13 `1055` at `r > 6'`), scoring **28,635** red extended deflector galaxies with elliptical-isophote and PSF-convolved 2D elliptical Sérsic subtraction. After visual triage, multi-band L3 forensics, calibrated native `0.11"/px` raw L2 dither persistence checks, and independent blind-referee re-derivation with true empirical-PSF masked Sérsic modeling (updating `Roman J033001.91-523415.6` to `n = 2.89`), **three strong gravitational lens candidates** survive (`3/3` blind-referee `HOLDS WITH CAVEATS`, strictly as imaging-only candidates):

1. **`Roman J033032.26-521457.0`** (`Program 1061`, skycell `054m53x61y66`, 5 bands `F062/106/146/158/213`): Complete 360-degree detached blue Einstein ring (`theta_E = 0.995 +/- 0.020"`, `r ~ 0.90-0.97"`, `Delta(F062 - F158) = -1.47 mag`, SIE `dchi2_eff = 412.9`, `mu = 16.5x`) encircling a smooth red early-type galaxy (`F158 = 20.30 AB`, true-PSF masked Sérsic `n = 4.34` in `F158` and `3.32` in `F213`, `LS DR8 z_phot = 0.975 +/- 0.372`). Independently confirmed in raw L2 `F062` exposures across all four quadrants of `WFI09` (`2,791 px` shift) plus `WFI06` at `5.3-7.5 sigma` (`0` Gaia stars).
2. **`Roman J033001.91-523415.6`** (`Program 1061`, skycell `054m53x62y61`, 5 bands): Textbook detached NE tangential blue arc (`r = 1.61-1.65"`, integrated `SNR = 115.9`, `Delta(F062 - F158) = -1.37 mag`) around a bright, ultra-smooth early-type galaxy (`F158 = 17.94 AB`, only `4.4%` fractional `F158` residual, true-PSF masked Sérsic `n = 2.89` in `F158` and `2.49` in `F213`). Independently recovered across **four distinct WFI detectors** (`WFI11, WFI02, WFI12, WFI03`) at `14.6-17.4 sigma` (`dq = 0` on all exposures).
3. **`Roman J032157.74-373208.7`** (`Program 1060`, skycell `052m38x66y56`, 4 bands `F062/146/158/213`): Ultra-red early-type core (`F158 = 20.25 AB`, `F062 - F158 = +4.49 mag`, true-PSF masked Sérsic `n = 3.12` in `F158`, `2.61` in `F213`) flanked by a curved NW/N blue arc (`0.78"`) and compact southern blue knot (`1.15"`, `Delta(F062 - F158) = -4.18 mag`, SIE `theta_E = 1.016 +/- 0.020"`, `mu = 9.65x`, `dchi2_eff = 275.7`), verified across all four quadrants of raw L2 `WFI17` (`2,742 px` shift, `9.1-11.9 sigma`, `dq = 0` on `4/4`). Disclosed caveat: `19.7%` diffuse `F158` residual substructure and peak knot `Delta PA = 132 deg` leave a disturbed merger alternative open pending spectroscopy.

**Controls:** Blindly recovered **3 / 3** published Roman strong-lens positive controls (`Program 1062 Lens A`, `J162850`, `J173416`) with `0 / 20` false positives across matched isolated red-elliptical null controls (one-sided 95% Clopper-Pearson upper bound `13.9%`).

## Measured

| Designation | Prog | Skycell | RA, Dec (deg) | Defl `F158` | `n_F158` (PSF) | `F158` resid | `theta_E` / `r_arc` (") | `Delta(F062-F158)` | Raw L2 Dither Verification |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| `Roman J033032.26-521457.0` | 1061 | `054m53x61y66` | `52.634413, -52.249160` | 20.30 | 4.34 | 19.2% | `0.995 ± 0.020` | `-1.47` | 4 quads `WFI09` + `WFI06` (`5.3–7.5σ`) |
| `Roman J033001.91-523415.6` | 1061 | `054m53x62y61` | `52.507972, -52.571011` | 17.94 | 2.89 | 4.4% | `1.61–1.65` | `-1.37` | 4 dets `WFI11/02/12/03` (`14.6–17.4σ`) |
| `Roman J032157.74-373208.7` | 1060 | `052m38x66y56` | `50.490564, -37.535737` | 20.25 | 3.12 | 19.7% | `1.016 ± 0.020` | `-4.18` | 4 quads `WFI17` (`9.1–11.9σ`, `dq=0`) |

All three cutouts in `images.cutouts` match the three rows in `images.figure` 1-to-1.

## Inferred

Assuming flat `Lambda-CDM` (`H_0 = 70 km s^-1 Mpc^-1`, `Omega_m = 0.3`) and fiducial `z_s = 2.0-3.0`, `Roman J033032.26-521457.0` at `z_phot = 0.975` gives `R_E ~ 7.9 kpc` and `sigma_SIE ~ 280-335 km/s` (`M_E ~ 4.5-6.5 x 10^11 M_sun`), consistent with a massive early-type deflector at `z ~ 1`. `Roman J032157.74-373208.7`'s ultra-red core (`F062 - F158 = +4.49 mag`) similarly points to `z_l ~ 0.8-1.1` if passively evolving.

## Confidence

High confidence that all blue rings/arcs/knots are genuine astrophysical light rather than cosmic rays, hot pixels, persistence, or detector artifacts (multi-quadrant / 4-detector raw L2 verification). Moderate confidence on the strong-lensing interpretation because **no spectroscopy exists for any target**:
- `Roman J033032.26-521457.0`: a face-on Hoag-type / S0 star-forming ring at `z_ring = z_core` remains a viable alternative.
- `Roman J033001.91-523415.6`: without a confirmed opposite counter-image, a projected edge-on blue background galaxy remains viable.
- `Roman J032157.74-373208.7`: `19.7%` diffuse `F158` residual light and `Delta PA = 132 deg` leave a disturbed galaxy merger open.

## Left out

- Two additional lower-priority Grade-B candidates (`Roman J033105.20-524159.5` and `Roman J032153.41-372317.6`) were held out because they have not yet undergone independent blind-referee raw-L2 audit.
- `11` forensically killed impostors (including barred spiral `Roman J032430.53-370715.3`) and `124` visual spirals/rings/spikes were excluded.
- Previously reported systems (`DR4Gaia032326.933-370534.72`, `FA3128-1`, `AGN_02607`) were excluded.

## Open questions

1. Slit or IFU spectroscopy (VLT/MUSE, X-shooter, or JWST/NIRSpec) to test `z_s > z_l` via `[O II]` or `Lyman-alpha` emission from the blue arcs/ring against the red deflector absorption redshift.
2. Full multi-band pixelated source reconstruction with empirical same-detector Roman ePSFs to test mass-to-light alignment and quantify merger vs lens goodness of fit on `Roman J032157.74-373208.7`.

## Reproduce

Run `python3 findings/code/roman-wfi-three-strong-lenses/reproduce.py` (Python standard library only, offline). It verifies the three audited candidates' true-PSF Sérsic indices, color contrasts, raw L2 detections, 3/3 positive-control recovery, and exact 0/20 Clopper-Pearson 95% null upper bound.

## Corrections

- **2026-12-15:** Initial staged release incorporating true-PSF masked Sérsic refits (`n = 4.34`, `2.89`, `3.12`) and explicit `19.7%` `F158` merger caveat on `Roman J032157.74-373208.7`.
