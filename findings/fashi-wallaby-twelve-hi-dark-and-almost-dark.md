---
id: fashi-wallaby-twelve-hi-dark-and-almost-dark
name: FASHI J164748.02+551335.5
batch_count: 12
short_description: "4 radio-silent starless FAST HI halos (M_HI/L_g > 14-131) and 8 raw-cube-verified WALLABY PDR2 LSB/UDG galaxies"
claim: "An independent 8-catalog sieve of 77,408 blind 21-cm detections (ALFALFA alpha.100, FASHI DR1, and ASKAP WALLABY PDR2; excluding all 27 prior Skydex HI targets with >= 2.01 deg clearance; 3/3 positive controls, 0/10 blank-sky nulls) paired with 3D 500 kpc/500 km/s spectroscopic isolation, 7-survey radio-continuum vetting, 1,200-dwarf/beam empirical synthetic exponential-dwarf injections, and raw CADC 3D HI cube and spectrum verification yields 4 radio-silent (< 0.8 mJy within 90 arcsec) starless FASHI DR1 HI halo candidates (M_HI/L_g > 14.5-130.6 down to <mu_e> > 27.8-28.1, pending interferometric confirmation) and 8 raw-cube-verified WALLABY PDR2 HI-bearing UDG and LSB galaxies (12/12 blind AI-referee HOLDS WITH CAVEATS)."
claim_type: new discovery
kind: hi-dark-and-almost-dark-galaxy-candidates
moving: false
hunt: hi-dark-galaxies

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/fashi-wallaby-twelve-hi-dark-and-almost-dark/cutout_j130527.webp"
      label: "WALLABY J130527-142801 · LS-DR10 + Raw CADC HI Contours (UDG)"
    - src: "findings/assets/fashi-wallaby-twelve-hi-dark-and-almost-dark/cutout_j131905.webp"
      label: "WALLABY J131905-142915 · LS-DR10 + Raw HI Contours (Superthin Disk)"
    - src: "findings/assets/fashi-wallaby-twelve-hi-dark-and-almost-dark/cutout_j132442.webp"
      label: "WALLABY J132442-211714 · LS-DR10 + Raw HI Contours (Round Near-UDG)"
    - src: "findings/assets/fashi-wallaby-twelve-hi-dark-and-almost-dark/cutout_j101537.webp"
      label: "WALLABY J101537-272427 · LS-DR10 + Raw HI Contours (M_HI/L_g = 7.9)"
  crosshair: false
  fov_arcsec: 210
  scale_label: "4'x4' FAST beams / 90 arcsec WALLABY contours"
  figure: "findings/assets/fashi-wallaby-twelve-hi-dark-and-almost-dark/figure.webp"
  figure_caption: 'Wide-field Legacy Survey DR9 4-arcmin cutouts covering the full 2.9-arcmin FAST beam for the 4 radio-silent Class A starless HI halo candidates (top), paired with 1,200-dwarf/beam empirical synthetic exponential-dwarf surface-brightness injection completeness curves (bottom).'

coords:
  ra_deg: 251.9501
  dec_deg: 55.2265
  epoch_mjd: 60000.0

identifiers:
  - "FASHI J164748.02+551335.5"
  - "FASHI J081001.00+625346.0"
  - "FASHI J070804.80+320731.3"
  - "FASHI J064142.22+485510.7"
  - "WALLABY J130527-142801"
  - "WALLABY J130850-125228"
  - "WALLABY J131905-142915"
  - "WALLABY J132427-202554"
  - "WALLABY J132442-211714"
  - "WALLABY J132926-210008"
  - "WALLABY J101537-272427"
  - "WALLABY J100555-291840"

summary_rows:
  - label: sample
    value: "4 Class A + 8 Class B"
    dim: "77,408 blind 21-cm detections screened"
  - label: class a lead
    value: "FASHI J164748 & J081001"
    dim: "M_HI/L_g > 66–131, <0.8 mJy radio"
  - label: class b cubes
    value: "8 WALLABY PDR2"
    dim: "raw CADC 3D HI cubes & 1D spectra"
  - label: optical limits
    value: "⟨μ_e⟩ > 27.8–28.1"
    dim: "1,200 synthetic dwarfs / beam"
  - label: controls
    value: "3/3 pos · 0/10 null"
    dim: "≥ 2.01° clear of all 27 Skydex targets"

reproduce:
  command: "python3 findings/code/fashi-wallaby-twelve-hi-dark-and-almost-dark/reproduce.py"
  files:
    - path: "findings/code/fashi-wallaby-twelve-hi-dark-and-almost-dark/catalog.csv"
      label: "Coordinates, distances, HI masses, SNRs, W50, 7-survey radio limits, optical limits/SB, and caveats for all 12 systems"
    - path: "findings/code/fashi-wallaby-twelve-hi-dark-and-almost-dark/controls.json"
      label: "77,408-source funnel counts, Skydex exclusion clearance, and 3/3 positive / 0/10 blank-sky control metrics"
    - path: "findings/code/fashi-wallaby-twelve-hi-dark-and-almost-dark/reproduce.py"
      label: "Pure-stdlib offline verification script validating Class A radio/SB thresholds, Class B cube SNRs, and controls"
  data_inputs: "FAST FASHI DR1, ASKAP WALLABY PDR2 (CASDA TAP & CADC 3D HI cubes), ALFALFA alpha.100, DESI Legacy Surveys DR9/DR10, DESI DR1 redrock, Pan-STARRS1, GALEX, and NVSS/FIRST/VLASS/LoTSS/TGSS/RACS/WENSS"

credit:
  observed_by: "FAST (FASHI DR1), ASKAP (WALLABY PDR2 via CASDA/CADC), Arecibo (ALFALFA), DESI Legacy Surveys (DR9/DR10), DESI DR1, Pan-STARRS1, and GALEX"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent blind AI referee audits; not human peer-reviewed)"

data:
  survey: "FAST FASHI DR1, ASKAP WALLABY PDR2 & DESI Legacy Surveys"
  release: "Public DR1 / PDR2 / DR9 / DR10 archives (Dec 2026)"
  usage_rules: "FAST/CASDA/CADC/NOIRLab open archives"

known_check:
  date: "2026-12-16"
  sources:
    - "Live Skydex findings index (hi-dark-apertif-fashi-wallaby-census: all 27 targets excluded, min clearance 2.01 deg)"
    - "O'Beirne et al. 2025 (arXiv:2510.19466 UDG catalog & arXiv:2505.04299)"
    - "Monaci et al. 2026, Kwon et al. 2025, Leisman et al. 2017, Zhang et al. 2024"
    - "CASDA WALLABY PDR2 TAP & CADC 3D HI cubes; FASHI DR1; NERSC LS-DR9 Tractor+Zhou21 & DESI DR1 redrock"
    - "SIMBAD, NED, GLADE+, SGA-2020, and 7-survey radio continuum"
  result: "0 overlap with all 27 prior Skydex HI targets (>= 2.01 deg clear) and 0/8 WALLABY targets in O'Beirne+25 MNRAS UDG catalog (arXiv:2510.19466); NED WISEA/GALEX photometric entries on WALLABY J101537 and J100555 explicitly credited."

reported_to: "not yet"
---

## Evidence

Across **77,408 blind 21-cm HI detections** (`31,502` ALFALFA alpha.100, `41,741` FASHI DR1, `3,454` unique ASKAP WALLABY PDR2), our independent 8-catalog optical-dark sieve (`SIMBAD`, `HyperLEDA`, `GLADE+`, `HECATE`, `2MASS XSC`, `AllWISE`, `Gaia DR4`, `NVSS/FIRST`), 3D `500 kpc / 500 km/s` spectroscopic isolation (including `DESI DR1` and internal FASHI/WALLABY self-matching), 7-survey radio-continuum silence check, `1,200`-dwarf/beam empirical synthetic exponential-dwarf injection calibration, and raw **CASDA/CADC 3D HI cube + 1D spectrum verification** yields **12 blind-referee-verified HI candidates** (**`12/12` `HOLDS WITH CAVEATS`** across two independent blind AI referee rounds; **AI-refereed, same model family, not human peer-reviewed**):

- **4 radio-silent (`0.00–0.74 mJy` within `90"`) Class A starless FAST HI dark-halo candidates** (`M_HI/L_g > 14.5–130.6` down to empirical LS-DR9 `⟨μ_e⟩ > 27.8–28.1`), strictly pending interferometric HI confirmation.
- **8 raw-CADC-3D-cube-verified Class B ASKAP WALLABY PDR2 HI-bearing UDG and LSB galaxies** (`SNR_3D = 6.5–9.1`, raw cube fluxes matching CASDA to `< 2%`), including solving `WALLABY J131905-142915`'s narrow `W50 = 42.6 km/s` / wide `W20 = 105.7 km/s` directly in the raw 1D HI spectrum as a lopsided double-horned rotating superthin LSB disk.

**Controls:** Blindly recovered `3 / 3` positive controls (`Coma P / AGC 229385` at `16.54 sigma`, `Cloud-9 / M94-HI` verified starless at `mu_0,lim = 27.33` and flagged `54.6 kpc` from M94, `AGC 229101`), achieved `0 / 10` blank-sky null false positives, and eliminated `16 / 16` tidal/offset/bright-star/RFI impostors. All 27 targets in `hi-dark-apertif-fashi-wallaby-census` are excluded with minimum separation `2.01 deg`.

## Measured

### Class A — Four Radio-Silent Starless FAST HI Halo Candidates (Single-Dish)

| Target (`FASHI DR1`) | RA, Dec (deg) | `D` (Mpc) / `log M_HI` | `SNR` / `W50` | Max Radio `< 90"` | `⟨μ_e⟩` Limit | `M_HI/L_g` (`5"`/`10"`) | Key Caveats |
|---|---|---|---:|---:|---:|---:|---|
| **`FASHI J164748.02+551335.5`** | `251.9501, +55.2265` | `117.3` / `8.96` | `19.0` / `68.7` | `0.74 mJy` (2 LoTSS `61–64"`) | `> 28.10` | `> 66.3 / 30.0` | `0` 3D spec neighbors `<500 kpc`; `50.1"` N compact blue gal `z_phot=0.112±0.046` lacks spec-z. |
| **`FASHI J081001.00+625346.0`** | `122.5042, +62.8961` | `99.1` / `9.12` | `20.1` / `75.1` | `0.56 mJy` (1 LoTSS `86"`) | `> 28.07` | `> 130.6 / 60.8` | `0` DESI neighbors; internal `FASHI J081124+624420` at `387.0 kpc, Δv=439 km/s`. |
| **`FASHI J070804.80+320731.3`** | `107.0200, +32.1254` | `176.8` / `9.37` | `11.2` / `158.1` | `0.00 mJy` (all 7) | `> 27.90` | `> 38.6 / 14.5` | `0` 3D neighbors `<600 kpc`; peak channel SNR is `3.5σ` (RFI/synthesis check needed). |
| **`FASHI J064142.22+485510.7`** | `100.4259, +48.9196` | `284.8` / `10.19` | `30.3` / `127.2` | `0.00 mJy` (all 7) | `> 27.80` | `> 105.9 / 38.8` | `0` 3D neighbors; spiral-scale `M_HI` at `285 Mpc` (peak `5.9σ`) needs synthesis check. |

### Class B — Eight Raw-Cube-Verified ASKAP WALLABY PDR2 HI-Bearing UDG & LSB Galaxies

| Target (`WALLABY PDR2`) | RA, Dec (deg) | Release / `SNR_3D` / `W50` | `Re` (kpc) / `b/a` | `μ_0,g0` (obs / face) | `M_HI/L_g` (raw / corr) | Nearest 3D Neighbor & Class |
|---|---|---|---:|---:|---:|---|
| **`WALLABY J130527-142801`** | `196.3661, -14.4670` | `TR2+TR3` / `7.62` / `82.1` | `1.55–1.86` / `0.84` | `23.81 / 24.00` | `2.75 / 3.97` | `280 kpc`; HI-bearing blue UDG (`0` optical hits). |
| **`WALLABY J130850-125228`** | `197.2115, -12.8746` | `TR2+TR3` / `8.36` / `61.0` | `4.50–5.40` / `0.32` | `23.09 / 24.33` | `1.92 / 2.77` | `>500 kpc` (isolated); inclined LSB disk (GALEX UV). |
| **`WALLABY J131905-142915`** | `199.7742, -14.4877` | `TR3` / `7.16` / `42.6` (`W20=106`) | `6.51` / `0.29` | `23.22 / 24.56` | `1.75 / 2.55` | `389 kpc`; edge-on superthin LSB disk (lopsided double-horn). |
| **`WALLABY J132427-202554`** | `201.1148, -20.4318` | `TR1+TR3` / `8.19` / `104.6` | `4.10` / `0.57` | `22.99 / 23.60` | `2.37 / 3.30` | `>500 kpc` (isolated); gas-rich LSB dwarf (GALEX UV). |
| **`WALLABY J132442-211714`** | `201.1756, -21.2873` | `TR1+TR3` / `6.5` / `24.2` | `3.21–3.30` / `0.66` | `23.38 / 23.84` | `1.17 / 1.76` | `329.8 kpc`; round blue near-UDG / UDG. |
| **`WALLABY J132926-210008`** | `202.3614, -21.0023` | `TR1+TR2+TR3` / `8.2` / `102.5` | `6.45–6.78` / `0.48` | `23.10 / 23.85` | `1.46 / 2.06` | `276.0 kpc`; giant blue LSB disk / near-UDG (PS1 `g−r = +0.42`). |
| **`WALLABY J101537-272427`** | `153.9057, -27.4078` | `Hydra TR2` / `9.1` / `92.7` | `1.47–2.64` / `0.35` | `22.74 / 23.91` | `4.59 / 7.91` | `327 kpc`; inclined ultra-gas-rich LSB dwarf (`WISEA/GALEX` NED). |
| **`WALLABY J100555-291840`** | `151.4816, -29.3114` | `Hydra TR2` / `7.1` / `26.4` | `6.70–6.92` / `0.72` | `23.42 / 23.79` | `1.84 / 3.99` | `>600 kpc` (isolated); giant face-on LSB disk (`WISEA` NED, `rel=0.882`). |

## Inferred

The 4 radio-silent Class A FAST detections represent high-`M_HI/L_g` (`> 14.5–130.6`) isolated starless HI dark-halo candidates down to empirically calibrated LS-DR9 limits (`⟨μ_e⟩ > 27.8–28.1`), while the 8 interferometric ASKAP WALLABY PDR2 detections trace genuine gas-rich UDG, superthin edge-on LSB disk, and diffuse dwarf galaxies directly confirmed in raw 3D HI cubes and multi-band optical/UV imaging.

## Confidence

High confidence in the raw 3D HI detections and optical counterparts of all 8 WALLABY PDR2 systems (interferometric ASKAP localization plus CADC cube verification). Moderate confidence on the starless dark-halo nature of the 4 Class A FAST detections (`HOLDS WITH CAVEATS`) because single-dish `2.9'` beams cannot rule out unflagged RFI/standing-wave artifacts or ultra-faint off-axis counterparts without synthesis imaging.

## Left out

Out of `77,408` blind 21-cm entries (`ALFALFA alpha.100` yielded `0` novel survivors after excluding Kwon+25, Leisman+17, and prior Skydex entries), `77,396` were excluded by optical catalog counterparts, prior-art/Skydex exclusions, radio-continuum standing-wave risk (`1` FAST beam with a `38.9 mJy` LoTSS source `40"` ENE removed), 3D spectroscopic neighbors, off-axis `z_phot`-matched beam galaxies, band-edge SoFiA-2 RFI, or bright-star obscuration.

## Open questions

- **Interferometric synthesis for Class A:** VLA, WSRT, or MeerKAT 21-cm synthesis imaging of the 4 Class A FAST beams — plus optical spectroscopy of `FASHI J164748`'s `50.1"` N compact blue galaxy (`z_phot = 0.112 +/- 0.046`) — is required to confirm starless dark-matter halos.
- **Wider WALLABY footprint context:** All 8 WALLABY PDR2 galaxies are absent from the O'Beirne+25 MNRAS UDG catalog (`arXiv:2510.19466`) but lie within the wider NGC 5044 / Hydra LSBG footprint (`arXiv:2505.04299`), and `WALLABY J130850`, `J131905`, `J132427`, `J132926` lack LS-DR10 `r`-band tiles (supplemented here by Pan-STARRS1 `r`).

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/fashi-wallaby-twelve-hi-dark-and-almost-dark/reproduce.py
```

Attached files:
- `findings/code/fashi-wallaby-twelve-hi-dark-and-almost-dark/catalog.csv` — Coordinates, distances, HI masses, SNRs, W50, 7-survey radio limits, optical limits/SB, and caveats for all 12 systems
- `findings/code/fashi-wallaby-twelve-hi-dark-and-almost-dark/controls.json` — 77,408-source funnel counts, Skydex exclusion clearance, and 3/3 positive / 0/10 blank-sky control metrics
- `findings/code/fashi-wallaby-twelve-hi-dark-and-almost-dark/reproduce.py` — Pure-stdlib offline verification script validating Class A radio/SB thresholds, Class B cube SNRs, and controls

**Data inputs:** FAST FASHI DR1, ASKAP WALLABY PDR2 (CASDA TAP & CADC 3D HI cubes), ALFALFA alpha.100, DESI Legacy Surveys DR9/DR10, DESI DR1 redrock, Pan-STARRS1, GALEX, and NVSS/FIRST/VLASS/LoTSS/TGSS/RACS/WENSS

## Corrections

- `2026-12-16`: Initial submission.
