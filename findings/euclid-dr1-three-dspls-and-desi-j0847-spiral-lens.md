---
id: euclid-dr1-three-dspls-and-desi-j0847-spiral-lens
name: EUCL-DR1-L021583
batch_count: 4
short_description: "Three blind-refereed Euclid DR1 Silver/Silver+ DSPL candidates plus a 4-exposure DESI spectroscopic edge-on spiral lens"
claim: "Independent PSF-matched two-plane chromatic modeling across 3,240 ECLIPSE Euclid DR1 Grade-A lenses (excluding all 84/84 arXiv:2611.20166 DSPLs, 4 prior Skydex entries, and 32,838 lenscat entries; 5/5 positive controls recovered, 0/24 null false positives) isolates three new Silver/Silver+ double-source-plane strong-lens candidates: EUCL-DR1-L021583 (inverted-color inner red arc at ~1.0 arcsec + outer curved blue arc at 2.3 arcsec, |Delta(VIS-H)| = 2.5-3.5 mag, Delta_BIC_curv = +465/+92), EUCL-DR1-L000201 (inner blue lens + crimson VIS-dropout outer feature, PSF-matched |Delta(VIS-H)| = 2.92 mag), and EUCL-DR1-L007163 (300-330 deg inner blue ring + redder ENE arc, |Delta(Y-H)| = 0.64 mag). In parallel, multi-exposure DESI DR1 screening behind massive inclined spirals identifies DESI 39627847337250625 (SDSS J084741.49+022305.0, z_l = 0.2700 edge-on spiral) with 4 locked >5-sigma background emission lines at z_s = 0.75718 across 4/4 independent DESI exposures over 3 nights (26.8 sigma coadd)."
claim_type: new discovery
kind: double-source-plane-and-spiral-lens-candidates
moving: false
hunt: einstein-spirals-multiply-lensed

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/cutout_l021583.webp"
      label: 'EUCL-DR1-L021583 · Euclid VIS 2-Sersic Resid (8" FOV)'
    - src: "findings/assets/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/cutout_l000201.webp"
      label: 'EUCL-DR1-L000201 · Euclid H/Y/VIS RGB (8" FOV)'
    - src: "findings/assets/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/cutout_l007163.webp"
      label: 'EUCL-DR1-L007163 · Euclid H/Y/VIS RGB (8" FOV)'
    - src: "findings/assets/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/cutout_j0847.webp"
      label: 'DESI 39627847337250625 · HSC i/r/g RGB (8" FOV)'
  crosshair: false
  fov_arcsec: 8.0
  scale_label: '8.0" FOV (0.10"/px Euclid / 0.168"/px HSC)'
  figure: "findings/assets/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/figure.webp"
  figure_caption: 'Empirical field-star PSF host-subtracted VIS and NIR_H residuals (1-Sersic, 2-Sersic, and unsharp mask) for Silver+ inverted-color DSPL candidate EUCL-DR1-L021583, resolving an inner red arc (~1.0") and an outer curved blue arc (2.3", Delta_BIC_curv = +465/+92).'

coords:
  ra_deg: 52.45193
  dec_deg: -45.30435
  epoch_mjd: 60500.0

identifiers:
  - "EUCL-DR1-L021583"
  - "EUCL-DR1-L000201"
  - "EUCL-DR1-L007163"
  - "DESI 39627847337250625"
  - "SDSS J084741.49+022305.0"

summary_rows:
  - label: sample
    value: "3 DSPL + 1 spiral"
    dim: "3,240 ECLIPSE + DESI DR1"
  - label: lead dspl
    value: "EUCL-DR1-L021583"
    dim: '|Δ(VIS−H)| = 2.5–3.5, curBIC +465'
  - label: silver dspls
    value: "L000201 & L007163"
    dim: "54.8σ & 37.2σ PSF-matched color"
  - label: spiral lens
    value: "z_s = 0.75718 (26.8σ)"
    dim: "4/4 DESI exps over 3 nights"
  - label: controls
    value: "5/5 pos · 0/24 null"
    dim: "0/84 arXiv:2611.20166 overlap"

reproduce:
  command: "python3 findings/code/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/reproduce.py"
  files:
    - path: "findings/code/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/catalog.csv"
      label: "Coordinates, arc radii, PSF-matched color contrasts, spectral metrics, and prior-art checks for all 4 candidates"
    - path: "findings/code/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/controls.json"
      label: "3,240-lens search totals, exclusion counts (84 arXiv:2611.20166, 32,838 lenscat), and 5/5 positive / 0/24 null controls"
    - path: "findings/code/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/reproduce.py"
      label: "Pure-stdlib offline verification script validating dual-plane ordering, color contrasts, and control bounds"
  data_inputs: "ESA Euclid DR1 MER VIS/Y/J/H cutouts and ECLIPSE Grade-A lens catalog, DESI DR1 coadds and per-exposure cframe FITS, and Subaru HSC-SSP PDR3 g,r,i cutouts"

credit:
  observed_by: "ESA Euclid Consortium (DR1), DESI Collaboration (DR1), and Subaru HSC-SSP (PDR3)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent blind AI referee audits; not human peer-reviewed)"

data:
  survey: "Euclid DR1, DESI DR1 & Subaru HSC-SSP PDR3"
  release: "Public DR1 / PDR3 archives (Dec 2026)"
  usage_rules: "ESA Euclid, NOIRLab/NERSC DESI, and NAOJ HSC open archives"

known_check:
  date: "2026-12-16"
  sources:
    - "arXiv:2611.20166 (direct TeX coordinate scan of all 84 Euclid DR1 DSPLs)"
    - "Live Skydex findings index (all 4 prior einstein-spirals-multiply-lensed entries excluded)"
    - "lenscat (32,838 published strong lenses)"
    - "CfA SIMBAD TAP, NED & DESI DR1"
    - "arXiv and web full-text alias searches"
  result: "0 prior DSPL claims for L021583, L000201, or L007163 (single-plane Euclid lens IDs only), and 0 prior lens claims for DESI 39627847337250625 (1 SIMBAD galaxy entry SDSS J084741.49+022305.0, 11.65 arcmin from nearest lenscat lens)."

reported_to: "not yet"
---

## Evidence

We ran two orthogonal compound-lens and spiral-lens channels — independently audited from raw ESA Euclid DR1 `VIS/Y/J/H`, DESI DR1 raw `cframe` exposures, and Subaru HSC-SSP PDR3 imaging by zero-contamination blind AI referees (**AI-refereed, same model family, not human peer-reviewed**):

1. **Euclid DR1 Double-Source-Plane Lens (DSPL) Channel:** Screening **3,240** untouched ECLIPSE Euclid DR1 Grade-A lenses (strictly excluding all `84/84` `arXiv:2611.20166` DSPLs, all `4` prior Skydex entries, and `32,838` `lenscat` lenses) with PSF-matched (`VIS` convolved to `NIR_H`) multi-radius chromatic gradients, empirical-PSF `1-Sersic` / `2-Sersic` / unsharp-mask verification, and curved-arc vs straight-disk `Delta_BIC` testing isolates **three new Silver/Silver+ DSPL candidates**:
   - **`EUCL-DR1-L021583`** (`Euclid DR1 J032948.462-451815.64`, **Silver+ Inverted-Color DSPL**): Detached inner red arc (`r1 ~ 1.0"`, `VIS - H = +3.01 to +3.98`, correlated-noise-corrected `H` SNR `8.2–12.7`) paired with an outer curved blue arc (`r2 = 2.28–2.38"`, `VIS - H = +0.24 to +0.54`, `Delta_BIC_curv = +465.1` in `VIS` and `+91.7` in `H`), yielding `|Delta(VIS - H)| = 2.5–3.5 mag` (`> 10` correlated-noise-corrected SNR).
   - **`EUCL-DR1-L000201`** (`Euclid DR1 J024038.623-350648.62`, **Silver DSPL**): Inner blue lens (`r1 = 1.11"`) plus an extreme VIS-dropout crimson outer feature (`r2 = 1.95"`, PSF-matched `|Delta(VIS - H)| = 2.92 mag` at `54.8 sigma`, `|Delta(Y - H)| = 1.65 mag` at `22.5 sigma`).
   - **`EUCL-DR1-L007163`** (`Euclid DR1 J032827.779-551800.68`, **Silver DSPL**): Incomplete `~300–330 deg` inner blue ring (`r1 = 1.11"`) plus a redder ENE feature (`r2 = 1.59"`, PSF-matched `|Delta(VIS - H)| = 0.37 mag` at `37.2 sigma`, `|Delta(Y - H)| = 0.64 mag` at `36.2 sigma`).
2. **Spectroscopic Edge-On Spiral Lens Channel:** Screening DESI DR1 multi-exposure spectra behind massive inclined spiral galaxies isolates **`DESI 39627847337250625`** (`SDSS J084741.49+022305.0`, `z_l = 0.26997`, `log M_* = 11.01`, HSC edge-on disk `q = 0.21–0.29`, `D/T = 0.57–0.83`): **4 locked `>5 sigma` background emission lines** (`[O II] 3727/3729`, `Hbeta`, `[O III] 4959`, `[O III] 5007`) at **`z_s = 0.757175 +/- 0.000026`** are independently recovered in **`4 / 4` raw DESI `cframe` exposures across 3 nights and 2 survey programs** (`main/dark` `EXPID 116308, 116309, 116432` + `main/bright` `EXPID 125319`; coadd matched-filter SNR `26.8`, per-exposure `13.4–17.5`).

**Controls:** Blindly recovered `2 / 2` known Euclid DSPLs (`DES J0248-3955`, `EUCL J0232-3529`) and `3 / 3` known Euclid Einstein spirals (`L001005`, `L020596`, `L001346`), with `0 / 12` single-plane lens null false positives and `0 / 12` barred/inclined spiral null false positives.

## Measured

| Candidate | Class & Grade | RA, Dec (deg) | Radii / Redshifts | Verified Signal & Key Caveat |
|---|---|---|---|---|
| `EUCL-DR1-L021583` | DSPL (`Silver+`) | `52.45193, -45.30435` | `r1 ~ 1.0"`, `r2 = 2.33"` (`η = 2.22`) | `|Δ(VIS−H)| = 2.5–3.5 mag` (`>10σ` corr), `ΔBIC_curv = +465/+92`; NE antipode is redder (`VIS−H = +1.89`). |
| `EUCL-DR1-L000201` | DSPL (`Silver`) | `40.16093, -35.11351` | `r1 = 1.11"`, `r2 = 1.95"` (`η = 1.76`) | PSF-matched `|Δ(VIS−H)| = 2.92` (`54.8σ`), `|Δ(Y−H)| = 1.65` (`22.5σ`); no discrete West counter-image (`< 3.2%`). |
| `EUCL-DR1-L007163` | DSPL (`Silver`) | `52.11575, -55.30019` | `r1 = 1.11"`, `r2 = 1.59"` (`η = 1.43`) | `~300–330°` inner ring, `|Δ(Y−H)| = 0.64` (`36.2σ`); zero SW counter-image (`< 0.9%`), East red group galaxy at `2.4"`. |
| `DESI 39627847337250625` | Spiral lens cand. | `131.92286, +2.38478` | `z_l = 0.2700 → z_s = 0.75718` | `4/4` DESI exps over `3` nights (`26.8σ` coadd); ground HSC (`0.77"`) has `-15.8σ` dust lane & `HSC-r` streak. |

## Inferred

Joint 2-plane SIE+shear models yield cosmological scaling ratios `beta = 0.730` (`theta_E1 = 0.94"`, `theta_E2 = 1.29"`) for `EUCL-DR1-L000201` and `beta = 0.585` (`theta_E1 = 0.87"`, `theta_E2 = 1.50"`) for `EUCL-DR1-L007163`, while `EUCL-DR1-L021583` (`eta = 2.22`, `Delta_BIC_dual = +5,512`) represents a rare inverted-color configuration (inner dusty/red source + outer blue curved arc). For `DESI 39627847337250625`, Tully-Fisher / bulge+halo mass scaling predicts `theta_E ~ 0.43–0.68"`, well inside the `0.75"` DESI fiber radius.

## Confidence

High confidence in the `z_s = 0.75718` background emission-line system behind `DESI 39627847337250625` (`4/4` independent exposures across 3 nights) and in the PSF-matched multi-band chromatic separations of all three Euclid DR1 DSPL candidates (`HOLDS WITH CAVEATS` across blind AI refereeing). Moderate confidence on compound multiple imaging in all four systems until spectroscopy (`z_s1 != z_s2`) or space-based/IFU imaging confirms counter-images.

## Left out

All other automated DSPL and spiral-lens leads from our 3,240-lens Euclid DR1 and DESI DR1 sweeps failed PSF-matched two-plane color separation, curved-arc vs straight-disk `Delta_BIC`, empirical-PSF `2-Sersic`/unsharp-mask subtraction, visual inspection, or zero-contamination blind referee vetting (eliminating single-plane lenses with elliptical host-envelope residuals, straight edge-on group disks, paired unlensed companions, off-field diffraction spikes, and NISP bad-pixel holes) and are excluded.

## Open questions

- **Outer counter-images & dual redshifts:** None of the three Euclid DSPL candidates yet has a color-matched discrete outer counter-image (`L000201`'s outer feature favors a straight Sersic profile by `Delta_BIC = -340`; `L007163` has an adjacent East red group galaxy at `2.4"`). Deep JWST/ALMA imaging or spectroscopy (`z_s1 != z_s2`) is needed to rule out singly imaged projected galaxies.
- **Space imaging for `DESI 39627847337250625`:** Ground-based HSC PDR3 (`0.77"` seeing) minor-axis residuals sit directly on a `-15.8 sigma` equatorial dust-lane negative trough plus an `HSC-r` cosmic-ray/satellite streak, with zero archival HST/JWST/Euclid/Roman frames; HST/Euclid/AO imaging or MUSE/KCWI IFU mapping of `[O III]` is required to prove multiple imaging above the dust lane.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/reproduce.py
```

Attached files:
- `findings/code/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/catalog.csv` — Coordinates, arc radii, PSF-matched color contrasts, spectral metrics, and prior-art checks for all 4 candidates
- `findings/code/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/controls.json` — 3,240-lens search totals, exclusion counts (84 arXiv:2611.20166, 32,838 lenscat), and 5/5 positive / 0/24 null controls
- `findings/code/euclid-dr1-three-dspls-and-desi-j0847-spiral-lens/reproduce.py` — Pure-stdlib offline verification script validating dual-plane ordering, color contrasts, and control bounds

**Data inputs:** ESA Euclid DR1 MER VIS/Y/J/H cutouts and ECLIPSE Grade-A lens catalog, DESI DR1 coadds and per-exposure cframe FITS, and Subaru HSC-SSP PDR3 g,r,i cutouts

## Corrections

- `2026-12-16`: Initial submission.
