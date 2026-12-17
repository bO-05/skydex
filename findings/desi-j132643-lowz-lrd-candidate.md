---
id: desi-j132643-lowz-lrd-candidate
name: DESI J132643.10-042651.0
short_description: "Unclaimed z = 0.3244 pure-PSF Balmer-break low-z LRD candidate with broad Halpha, Balmer absorption, and 0/10 X-ray hits"
claim: "Screening 11,978,801 spectroscopic records (DESI DR1, SDSS DR16Q, and SDSS-V DR19; 7,885 raw 1D spectra fitted after excluding 129 published 2024-2026 and Skydex low-z LRDs) with strict emission-line and optical Fe II continuum masking, Balmer-break and multi-line redshift vetting, local-star PSF purity, 22-epoch NEOWISE-R W1 quiescence, and live 10-catalog X-ray vetting isolates one bright-MIR low-z Little Red Dot candidate: DESI J132643.10-042651.0 (DESI 39627679443454212, Gaia DR4 3635235928215353600, z = 0.32439, l = 319.37 deg, 0 SIMBAD/NED/prior-art matches). It exhibits strictly Fe-masked red optical continuum beta_opt = +1.05 to +1.36, strong Balmer break BB = 1.94-2.50, spectral UV upturn beta_UV = -0.83 +/- 0.58, broad Halpha (FWHM = 1,154-1,232 km/s, Delta_chi2 = 180-762) with blueshifted Balmer absorption (dv = -583 km/s, Delta_chi2 = 20.7-24.4), pure PSF (0.92-1.05x local stars, RUWE = 0.998), 22-epoch NEOWISE W1 quiescence (p_var = 0.800-0.991), and 0/10 X-ray detections inside eRASS1_DE (log L_X < 43.24)."
claim_type: new discovery
kind: low-z-little-red-dot-candidate
moving: false
hunt: low-z-little-red-dots

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  cutout: "findings/assets/desi-j132643-lowz-lrd-candidate/cutout.webp"
  cutout_label: 'DESI J132643.10-042651.0 · LS DR10 grz RGB (24" FOV)'
  crosshair: true
  fov_arcsec: 24.0
  scale_label: '24" FOV (0.262"/px LS DR10)'
  figure: "findings/assets/desi-j132643-lowz-lrd-candidate/figure.webp"
  figure_caption: 'DESI J132643.10-042651.0 (z = 0.32439): (top) raw DESI DR1 1D rest-frame spectrum showing the steep Fe-masked red optical continuum, 3645 A Balmer break, UV upturn, and zoomed broad Halpha with blueshifted Balmer absorption; (bottom) 22-epoch NEOWISE-R W1 (quiescent, p_var = 0.80) and W2 light curves.'

coords:
  ra_deg: 201.679576
  dec_deg: -4.447544
  epoch_mjd: 60000.0

identifiers:
  - "DESI J132643.10-042651.0"
  - "DESI 39627679443454212"
  - "Gaia DR4 3635235928215353600"

summary_rows:
  - label: redshift
    value: "z = 0.32439"
    dim: "DESI DR1 (0 SIMBAD/NED hits)"
  - label: continuum & break
    value: "β_opt = +1.05..+1.36"
    dim: "BB = 1.94–2.50, β_UV = −0.83 ± 0.58"
  - label: broad hα & abs
    value: "1,154–1,232 km/s"
    dim: "blueshifted abs −583 km/s (Δχ² = 24.4)"
  - label: compactness
    value: "0.92–1.05× PSF"
    dim: "Gaia DR4 RUWE = 0.998, AEN = 0"
  - label: x-ray & mir
    value: "0/10 X-ray · W1 quiet"
    dim: "log L_X < 43.24 (eRASS1_DE), p = 0.80–0.99"

reproduce:
  command: "python3 findings/code/desi-j132643-lowz-lrd-candidate/reproduce.py"
  files:
    - path: "findings/code/desi-j132643-lowz-lrd-candidate/audit_summary.json"
      label: "Line/Fe-masked continuum slopes, Balmer-break and absorption fits, PSF/Gaia metrics, NEOWISE variability, and 10-catalog X-ray limits"
    - path: "findings/code/desi-j132643-lowz-lrd-candidate/reproduce.py"
      label: "Pure-stdlib offline verification script validating all 10 selection and anti-impostor gates"
  data_inputs: "DESI DR1, SDSS DR16Q, and SDSS-V DR19 1D spectra; Legacy Survey DR10 cutouts; ESA Gaia DR4; IRSA AllWISE & NEOWISE-R; ESA ESASky X-ray TAP (eRASS1_DE, 2SXPS, 4XMM-DR14, CSC 2.1.1, 2RXS)"

credit:
  observed_by: "DESI Collaboration (DR1), DESI Legacy Imaging Surveys (DR10), ESA Gaia (DR4), eROSITA-DE (eRASS1), and NASA NEOWISE-R"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and two independent blind AI referee audits; not human peer-reviewed)"

data:
  survey: "DESI DR1, Legacy DR10, Gaia DR4, eRASS1_DE & NEOWISE-R"
  release: "Public DR1 / DR4 / DR10 / eRASS1 archives (Dec 2026)"
  usage_rules: "NOIRLab/NERSC DESI, ESA Gaia/ESASky, and NASA IRSA open archives"

known_check:
  date: "2026-12-16"
  sources:
    - "129 published 2024-2026 low-z LRDs across 15 arXiv papers (incl. arXiv:2507.10659, 2605.21574, 2605.14233, 2611.34144)"
    - "Live Skydex findings index (incl. sdssv-euclid-six-lowz-little-red-dots)"
    - "CfA SIMBAD TAP & NED (15 arcsec cone)"
    - "ESA ESASky TAP (10 X-ray catalogs: eRASS1 main/hard, 2SXPS, 4XMM-DR14/s, CSC 2.1.1/2.0, 2RXS, XMM-Slew)"
  result: "0 prior SIMBAD, NED, X-ray, arXiv, or Skydex matches on 2026-12-16 (nearest published low-z LRD is 10.92 deg away)."

reported_to: "not yet"
---

## Evidence

Screening **11,978,801** spectroscopic records (`9.05M` DESI DR1 inside public `eRASS1_DE` and pointed East X-ray footprints, `750k` SDSS DR16Q, and `2.18M` SDSS-V DR19) and fitting **7,885** raw 1D spectra with ten strict anti-impostor gates — independently verified twice from raw public archives by zero-contamination blind AI referees (**AI-refereed, same model family, not human peer-reviewed**) — isolates **`DESI J132643.10-042651.0`** (`DESI 39627679443454212`, `z = 0.32439`, `l = 319.37 deg, b = +57.29 deg`, `DESI spectype = GALAXY`, `0` SIMBAD/NED matches) as the sole unclaimed bright-MIR quiescent low-z LRD candidate passing every gate:

- **Strictly Fe II & emission-line masked continuum + Balmer break:** Optical continuum slope `beta_opt,Fe = +1.045 to +1.355 +/- 0.024` across independent mask definitions, strong Balmer break `BB = 1.94–2.50 +/- 0.17`, and rest-frame spectral UV upturn `beta_UV = -0.83 +/- 0.58` (`-1.98 +/- 0.81` over `3050–3600 A`).
- **Broad `Halpha` with blueshifted Balmer absorption:** Locked `Halpha` and `Hbeta` at `z = 0.32439`, broad `Halpha` `FWHM = 1,154–1,232 km/s` (`Delta_chi2 = 180–762` over narrow-only, `Halpha_b / Hbeta_b = 4.69`), and a classic LRD blueshifted Balmer absorption trough (`Delta_chi2 = 20.7–24.4`, `dv = -583 to -648 km/s`).
- **Pure point-source compactness:** Legacy Survey DR10 `r/z` PSF ratio `0.92–1.05x` relative to 44 local Gaia DR4 stars; Gaia DR4 `3635235928215353600` (`G = 20.52`, `RUWE = 0.998`, `AEN = 0.000 mas`, `pm_sig = 2.11`, `ipd_frac_multi_peak = 0`); AllWISE cleanly centered (`sep = 0.168"`).
- **X-ray non-detection inside `eRASS1_DE` & `W1` quiescence:** `0 / 10` live ESASky X-ray detections (`eRASS1` main/hard, `2SXPS`, `4XMM-DR14`, `CSC 2.1.1`, `2RXS`, `XMM-Slew`; `log L_X(2–10 keV) < 43.24`), paired with 22-epoch NEOWISE-R `W1` quiescence (`p_var = 0.800–0.991`, `Delta_W1 = 0.09 mag`).
- **Controls:** Recovered `37` published LRDs at Stage 1, and `3 / 3` deep-vetted `arXiv:2605.21574` DESI positive controls passed `9 / 9` spectral, PSF, Gaia, and X-ray gates.

## Measured

| Quantity | Value | Notes |
|---|---|---|
| Coordinates & redshift | `201.679576, -4.447544` (`z = 0.32439`) | `l = 319.37°, b = +57.29°` (inside `eRASS1_DE`) |
| Fe-masked optical slope & BB | `β_opt,Fe = +1.05 to +1.36`, `BB = 1.94–2.50` | Strictly emission-line & optical Fe II masked |
| Spectral UV upturn | `β_UV = −0.83 ± 0.58` (`−1.98 ± 0.81` at `3050–3600 Å`) | Modest `1.4σ` full-UV precision |
| Broad `Hα` & Balmer absorption | `FWHM = 1,154–1,232 km/s` (`Δχ² = 180–762`) | Blueshifted abs `dv = −583 km/s` (`Δχ² = 20.7–24.4`) |
| PSF & Gaia DR4 | `0.92–1.05×` local stars; `RUWE = 0.998`, `AEN = 0` | `Gaia DR4 3635235928215353600` (`ipd_mp = 0`) |
| AllWISE & 22-ep NEOWISE-R | `W1 = 14.47, W1−W2 = +1.37, W2−W3 = +3.07` | `W1` quiet (`p = 0.80–0.99`); `W2` `p = 0.0047` (`0.0501` floored); `cc = 0h00` |
| X-ray (`10` ESASky catalogs) | `0 / 10` hits (`log L_X < 43.24`) | Pointed Chandra/XMM follow-up still needed |

## Inferred

The combination of a point-like optical/Gaia core, strong Balmer break (`BB ~ 2.0–2.5`), Fe-masked red optical continuum, broad `Halpha` with blueshifted Balmer absorption (`-583 km/s`), `W1` quiescence, and `eRASS1_DE` X-ray non-detection places `DESI J132643.10-042651.0` in the rare bright-MIR quiescent low-z LRD analog regime, while its strong `W1 - W2 = +1.37` and `W2 - W3 = +3.07` colors indicate a warmer dusty torus component than MIRI-flat high-z JWST LRDs.

## Confidence

High confidence in all measured optical spectral, PSF, Gaia, `W1`-quiescence, and `eRASS1_DE` non-detection properties (`HOLDS WITH CAVEATS` across two independent blind AI referee audits). Moderate confidence on strict high-z LRD physical equivalence pending deeper UV photometry/spectroscopy and pointed X-ray observations.

## Left out

All other automated candidates from our 11.98M-record multi-survey sweep failed our pre-registered Fe-masked optical slope, Balmer-break, multi-line redshift, spectral UV-upturn, NEOWISE-R MIR-quiescence, local-star PSF, live X-ray, cross-survey fiber-blend, or blind referee gates (eliminating strongly MIR-variable dusty Type-1 QSOs, flat-spectrum QSOs, single-line redshift aliases, non-contemporaneous offset GALEX matches, and foreground M-dwarf fiber blends) and are excluded.

## Open questions

- **Warm-torus MIR excess & marginal `W2` scatter:** `W2` shows marginal scatter (`rms = 0.042 mag`, `p_var = 0.0047` unfloored / `0.0501` with `0.015 mag` floor) alongside AllWISE `cc_flags = 0h00` (`W2` halo) and bright `W3 = 10.04`.
- **Deep UV & pointed X-ray follow-up:** The full-UV spectral slope (`-0.83 +/- 0.58`) is `1.4 sigma` below zero, `[O III] 5007` is weak/absent, and `eRASS1_DE` (`log L_X < 43.24`) is shallow; HST/UVIS (or deep `u`-band) and a `~15 ks` Chandra/XMM exposure are needed to confirm the UV turn-up and `> 1 dex` X-ray weakness.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/desi-j132643-lowz-lrd-candidate/reproduce.py
```

Attached files:
- `findings/code/desi-j132643-lowz-lrd-candidate/audit_summary.json` — Line/Fe-masked continuum slopes, Balmer-break and absorption fits, PSF/Gaia metrics, NEOWISE variability, and 10-catalog X-ray limits
- `findings/code/desi-j132643-lowz-lrd-candidate/reproduce.py` — Pure-stdlib offline verification script validating all 10 selection and anti-impostor gates

**Data inputs:** DESI DR1, SDSS DR16Q, and SDSS-V DR19 1D spectra; Legacy Survey DR10 cutouts; ESA Gaia DR4; IRSA AllWISE & NEOWISE-R; ESA ESASky X-ray TAP (eRASS1_DE, 2SXPS, 4XMM-DR14, CSC 2.1.1, 2RXS)

## Corrections

- `2026-12-16`: Initial submission.
