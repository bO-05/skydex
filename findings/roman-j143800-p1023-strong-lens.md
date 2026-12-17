---
id: roman-j143800-p1023-strong-lens
name: Roman J143800.72+535501.9
short_description: "Multi-band Roman WFI strong-lens candidate in unmined Program 1023 (theta_E = 1.07 arcsec) with opposing parity arcs"
claim: "An independent empirical-PSF polar-harmonic and simultaneous multi-band SIE+shear search across 2,155 previously unmined extragalactic Roman WFI commissioning skycells (12.50 deg^2, 146,713 red deflectors; 3/3 positive controls recovered, 0/60 red-elliptical null false positives) identifies one imaging-only Grade B+ galaxy-scale strong gravitational lens candidate in Program 1023: Roman J143800.72+535501.9 (skycell 220p53x57y42), showing two detached opposing blue tangential arcs (NE outer minimum at 1.20 arcsec and SW inner saddle at 0.89 arcsec, Delta_PA = 174.9 deg, PSF-matched Delta(F062 - F158) = -2.45 mag, opposite analytical Jacobian parity detA = +0.172 vs -0.111, theta_E = 1.072 arcsec in 3-band / 1.103 arcsec in 8-band, mu = 11.64x) verified across 2/2 raw L2 WFI16 dithers (98.9-99.6% dq = 0, 12.2-14.1 sigma) with zero prior strong-lens matches. Remains an imaging-only candidate pending spectroscopic z_s > z_l."
claim_type: new discovery
kind: strong-gravitational-lens-candidate
moving: false
hunt: strong-lenses-roman

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  cutout: "findings/assets/roman-j143800-p1023-strong-lens/cutout.webp"
  cutout_label: 'Roman J143800.72+535501.9 · P1023 WFI RGB (4.8" FOV)'
  crosshair: false
  fov_arcsec: 4.8
  scale_label: '4.8" FOV (0.055"/px L3)'
  figure: "findings/assets/roman-j143800-p1023-strong-lens/figure.webp"
  figure_caption: 'Roman J143800.72+535501.9 (Program 1023): (top) Roman WFI RGB (NE 1.20" and SW 0.89" arcs), F158 and F062 empirical-PSF Sersic residuals, and joint multi-band SIE+shear model with critical curve, caustic, and opposite image parity; (bottom) post-SIE F062 residual, 8-band coherent SIE signal, and 2/2 raw calibrated L2 WFI16 dithers (98.9-99.6% dq = 0).'

coords:
  ra_deg: 219.502981
  dec_deg: 53.917171
  epoch_mjd: 61340.0

identifiers:
  - "Roman J143800.72+535501.9"
  - "Roman P1023 220p53x57y42"

summary_rows:
  - label: einstein radius
    value: 'θ_E = 1.072"'
    dim: '8-band 1.103", μ = 11.6–12.3×'
  - label: opposing arcs
    value: 'NE 1.20" / SW 0.89"'
    dim: "ΔPA = 174.9°, Δ(F062−F158) = −2.45"
  - label: jacobian parity
    value: "+0.172 / −0.111"
    dim: "outer minimum vs inner saddle"
  - label: raw l2 lock
    value: "12.2–14.1σ (WFI16)"
    dim: "2/2 dithers, 98.9–99.6% dq = 0"
  - label: virgin sweep
    value: "2,155 skycells"
    dim: "12.50 deg², 3/3 pos, 0/60 null"

reproduce:
  command: "python3 findings/code/roman-j143800-p1023-strong-lens/reproduce.py"
  files:
    - path: "findings/code/roman-j143800-p1023-strong-lens/audit_summary.json"
      label: "3-band and 8-band empirical-PSF SIE+shear parameters, Jacobian parity, raw L2 dither metrics, and 0/60 null bounds"
    - path: "findings/code/roman-j143800-p1023-strong-lens/reproduce.py"
      label: "Pure-stdlib offline verification script checking lens parity, color contrast, raw L2 persistence, and null controls"
  data_inputs: "NASA Nancy Grace Roman Space Telescope public commissioning L3 skycells and calibrated L2 exposures (Programs 1009, 1023, 1042, 1083, 1085, 1093) via STScI/MAST public S3"

credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope Wide Field Instrument (public commissioning Program 1023)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and two independent blind AI referee audits; not human peer-reviewed)"

data:
  survey: "Nancy Grace Roman Space Telescope WFI"
  release: "Public commissioning L2/L3 archive (Dec 2026)"
  usage_rules: "NASA/STScI MAST open commissioning data"

known_check:
  date: "2026-12-16"
  sources:
    - "SIMBAD TAP & NED (15 arcsec cone)"
    - "lenscat (32,838 published strong lenses) & VizieR strong-lens catalogs"
    - "ESA Gaia DR4 TAP (5 arcsec foreground star check)"
    - "MAST CAOM HST/JWST/Euclid archive (15 arcsec cone)"
    - "Live Skydex findings index (all 10 prior strong-lenses-roman submissions excluded)"
    - "arXiv and web full-text coordinate alias searches"
  result: "0 prior strong-lens matches across lenscat, SIMBAD, NED, VizieR, MAST, arXiv, and live Skydex findings on 2026-12-16 (1 WISEA IR source entry in NED with no lensing claim)."

reported_to: "not yet"
---

## Evidence

We audited all **53** public STScI Roman WFI commissioning programs on `s3://stpubdata/roman/public/`, mapped **6,720** previously unmined extragalactic (`|b| > 15 deg`) multi-band skycells across **9** virgin programs outside the 8 already-mined programs (`P1020, P1049, P1055, P1060, P1061, P1062, P1084, P1089`), and screened **2,155 virgin skycells (`12.50 deg^2`, `146,713` red early-type deflectors)** across Programs `1009, 1023, 1042, 1083, 1085, 1093`.

Using an independent 3x-oversampled empirical-PSF polar-unwrapped azimuthal-harmonic (`m = 1..4`) residual engine coupled to adversarial Bulge+Disk (`Delta_BIC_disk`), curved-arc vs straight-disk (`Delta_BIC_curv`), simultaneous multi-band SIE+shear modeling, and two independent zero-contamination blind AI referee audits (**AI-refereed, same model family, not human peer-reviewed**), **`Roman J143800.72+535501.9`** (`Program 1023`, skycell `220p53x57y42`, 8 WFI filters `F062` through `F213`) survives as a clean imaging-only Grade B+ strong gravitational lens candidate:

- **Detached opposing blue tangential arcs:** After empirical-PSF host subtraction, two opposing blue arcs (`PSF-matched Delta(F062 - F158) = -2.45 mag`) straddle the red central galaxy (`q = 0.87`): an outer **NE arc at `r = 1.20"`** and an inner **SW counter-arc at `r = 0.89"`** (`Delta_PA = 174.9 deg`, WCS skycell orientation `PA_X = +89.2 deg` East-right).
- **Multi-band SIE+shear mass model & opposite parity:** Neighbor-masked simultaneous 3-band (`F062, F158, F213`) empirical-PSF SIE+shear modeling gives `theta_E = 1.072"` (`1.103 +/- 0.005"` across all 8 WFI filters), `e_l = 0.240`, external shear `gamma_ext = 0.062`, total magnification `mu = 11.64x` (`12.34x` in 8-band), and `Delta_chi2 = 3,537` (`dchi2_eff = 2,859.5` across all 8 filters), with analytical opposite Jacobian parity across the tangential critical curve (`detA_NE = +0.172` outer minimum vs `detA_SW = -0.111` inner saddle).
- **Raw L2 dither persistence (`WFI16`):** Independently confirmed in **`2 / 2` raw calibrated L2 `_cal.asdf` exposures** in `F062` (`98.9–99.6% dq = 0`, aperture SNR `12.2` and `14.1`) and `F158` (`>95.8% dq = 0`, SNR `12.0` and `12.2`), ruling out cosmic rays, hot pixels, persistence, and drizzle artifacts.
- **Controls:** Blindly recovered **`3 / 3`** published Roman strong-lens positive controls (`PC1_J162850` measured `0.802"` vs published `0.798"`) with **`0 / 60`** false positives across matched isolated red-elliptical null controls (one-sided 95% Clopper-Pearson upper bound `4.87%`).

## Measured

| Quantity | Value | Notes |
|---|---|---|
| Coordinates (ICRS) | `RA = 219.502981 deg, Dec = +53.917171 deg` | Program `1023`, skycell `220p53x57y42`, `0.055"/px` L3 |
| Opposing blue arcs (WCS verified) | `NE r = 1.20"`, `SW r = 0.89"` (`ΔPA = 174.9°`) | PSF-matched `Δ(F062 − F158) = −2.45 mag`; obs flux ratio `1.39–1.41` |
| Simultaneous SIE+shear fit | `θ_E = 1.072"` (3-band) / `1.103 ± 0.005"` (8-band) | `e_l = 0.240`, `γ_ext = 0.062`, `μ = 11.64–12.34×`, `Δχ² = 3,537` |
| Analytical Jacobian parity | `detA_NE = +0.172` (min) vs `detA_SW = −0.111` (saddle) | Opposite parity across tangential critical curve |
| Raw L2 `WFI16` dithers | `2 / 2` `F062` (`12.2σ, 14.1σ`), `2 / 2` `F158` (`12.0σ, 12.2σ`) | `98.9–99.6% dq = 0` in `F062`, `>95.8%` in `F158` |
| Controls & virgin survey area | `3 / 3` pos · `0 / 60` nulls (`2,155` skycells / `12.50 deg²`) | Combined virgin sky density `0.080 deg⁻²` (`95%` CI `[0.002, 0.446]`) |

## Inferred

The simultaneous 8-band coherent SIE signal, `174.9 deg` opposing arc geometry, `-2.45 mag` blue color contrast against the red central galaxy, and opposite analytical Jacobian parity (`detA_NE > 0`, `detA_SW < 0`) are consistent with a doubly imaged background star-forming galaxy lensed by a massive red early-type deflector at `theta_E ~ 1.07–1.10"`. Across the secondary `1,626`-skycell (`9.44 deg^2`) follow-up sweep that returned zero additional survivors passing all strict Bulge+Disk and curved-arc gates, the calibrated 95% CL upper bound is `< 0.318 deg^-2`.

## Confidence

High confidence that both blue arcs are genuine astrophysical light (`2/2` raw L2 `WFI16` dithers at `12.2–14.1 sigma`, `>= 98.9% dq = 0`). Moderate confidence on the gravitational-lensing classification (`HOLDS WITH CAVEATS` across two independent blind AI referee rounds) because **no spectroscopy (`z_l, z_s`) exists yet**, deep neighbor-masked `F158/F213` fits modestly favor a minor disk component (`D/T = 0.18–0.24`, `n_F158 = 2.19`, `n_F213 = 1.93`), and single-arc short-baseline curvature is modest (`Delta_BIC_curved = +16` in `F158`, `-15/-5` in `F062`).

## Left out

All other automated detections from our 2,155-skycell sweep failed our pre-registered empirical-PSF Bulge+Disk (`D/T`), curved-vs-straight `Delta_BIC`, raw L2 `dq = 0`, or zero-contamination blind referee gates (eliminating ringed S0/Sa galaxies, grand-design spirals, straight projected edge-on disks, bright-star spikes, and L2 bad-pixel clusters) and are excluded from this release.

## Open questions

- **Spectroscopic confirmation:** Slit or IFU spectroscopy is needed to measure `z_l` and confirm `z_s > z_l` on both the NE and SW blue arcs.
- **Flux-ratio anomaly & mild S0 envelope:** The observed inner-to-outer `F062` flux ratio (`1.39–1.41`) modestly exceeds the smooth single-clump SIE prediction (`0.76–1.12`), and deep `F158/F213` fits allow `D/T = 0.18–0.24`; deeper imaging or spectroscopy can distinguish substructure/differential extinction from a faint blue star-forming ring.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/roman-j143800-p1023-strong-lens/reproduce.py
```

Attached files:
- `findings/code/roman-j143800-p1023-strong-lens/audit_summary.json` — 3-band and 8-band empirical-PSF SIE+shear parameters, Jacobian parity, raw L2 dither metrics, and 0/60 null bounds
- `findings/code/roman-j143800-p1023-strong-lens/reproduce.py` — Pure-stdlib offline verification script checking lens parity, color contrast, raw L2 persistence, and null controls

**Data inputs:** NASA Nancy Grace Roman Space Telescope public commissioning L3 skycells and calibrated L2 exposures (Programs 1009, 1023, 1042, 1083, 1085, 1093) via STScI/MAST public S3

## Corrections

- `2026-12-16`: Initial submission.
