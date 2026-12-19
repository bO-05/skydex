---
id: wallaby-four-isolated-hi-dark-halos
name: WALLABY J132506-212109
batch_count: 4
short_description: "Four isolated radio hydrogen clouds with no optical galaxy counterparts in deep Legacy Surveys DR10 imaging"
claim: "Four high-significance, isolated 30-arcsecond ASKAP WALLABY HI detections in the NGC 5044 field (SNR_box = 5.5-27.4, velocity half-splits >= 3.8 sigma, rms_3D <= 1.91 mJy/beam) lack optical galaxy counterparts down to 27.41-27.90 mag arcsec^-2 in Legacy Surveys DR10 and Tractor photo-z vetting, yielding 3-sigma gas-to-light lower limits M_HI/L_g > 36-137."
claim_type: new discovery
kind: HI dark galaxy candidate
uat:
  - H I line emission
  - Neutral hydrogen clouds
  - Galaxy dark matter halos
  - Low surface brightness galaxies
moving: false
hunt: hi-dark-galaxies
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"
viewer: figure
images:
  cutout: "findings/assets/wallaby-four-isolated-hi-dark-halos/cutout.webp"
  cutout_label: "Legacy Surveys DR10 g,r,z · WALLABY J132506-212109 (N up, E left)"
  crosshair: true
  fov_arcsec: 78.6
  survey: legacy
  blink_surveys:
    - legacy
    - ps1
    - unwise
  scale_label: '20" (~11.3 kpc at 117 Mpc)'
  figure: "findings/assets/wallaby-four-isolated-hi-dark-halos/figure.webp"
  figure_caption: "Legacy Surveys DR10 RGB and inverted smoothed g-band cutouts with 30\" ASKAP WALLABY unmasked HI contours (marking the unrelated 9.1\" z_phot=1.61 PSF source on J132506's southern rim), unmasked 1D HI spectra with blue/red half-split S/N, 3-sigma M_HI/L_g lower limits calibrated against Cloud-9 and Coma P controls, and 3D isolation versus interior cube noise-mirror symmetry (including 3 transparently excluded Tier-2 candidates)."
coords:
  ra_deg: 201.27847
  dec_deg: -21.35335
identifiers:
  - WALLABY J132506-212109
  - WALLABY J131854-183512
  - WALLABY J133916-205049
  - WALLABY J133823-233440
summary_rows:
  - label: sample
    value: "4 Tier-1 HI-dark halos"
    dim: "SNR_box = 5.5–27.4 · split ≥ 3.8σ"
  - label: lead_velocity
    value: "8175.8 km/s"
    dim: "d = 116.8 Mpc (W50 = 177 km/s)"
  - label: nearest_halo
    value: "34.9 Mpc"
    dim: "J131854-183512 (0 Tractor < 13\")"
  - label: hi_mass_range
    value: "log(M_HI/M_sun) = 8.34-10.12"
    dim: "H0 = 70 km/s/Mpc"
  - label: optical_limit
    value: "mu_g,3sig = 27.41-27.90"
    dim: "mag arcsec^-2 (LS-DR10 + Tractor photo-z)"
  - label: gas_to_light
    value: "M_HI/L_g > 36-137 (3-sigma)"
    dim: "vs. 0.1-2.5 for normal disks"
  - label: isolation_3d
    value: "298 kpc to 10.7 Mpc"
    dim: "nearest 3D WALLABY neighbor"
reproduce:
  command: "python3 findings/code/wallaby-four-isolated-hi-dark-halos/reproduce.py"
  files:
    - path: findings/code/wallaby-four-isolated-hi-dark-halos/reproduce.py
      label: Offline reproduction of unmasked HI metrics, strict Tier-1 S/N and half-split gates, and control checks
    - path: findings/code/wallaby-four-isolated-hi-dark-halos/catalog.csv
      label: Complete catalog of 4 Tier-1 halos, 3 excluded Tier-2 candidates, 2 controls, and LS-DR10 Tractor photo-z audit notes
    - path: findings/code/wallaby-four-isolated-hi-dark-halos/spectra.json
      label: Unmasked 1D ASKAP WALLABY HI spectra for all 4 Tier-1 halos
  repo: null
  data_inputs: "Public ASKAP WALLABY 3D HI cubes, SoFiA masks, and moment-0 maps via CADC (ivo://cadc.nrc.ca/WALLABY); calibrated DESI Legacy Imaging Surveys DR10 g,r,z FITS cutouts and NOIRLab Astro Data Lab ls_dr10.tractor + ls_dr10.photo_z catalogs; Pan-STARRS1 DR2 stack/mean catalog via MAST; SFD/SandF extinction via IRSA."
credit:
  observed_by: "ASKAP WALLABY Survey Team; DESI Legacy Imaging Surveys (DECaLS/DES); Pan-STARRS1"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"
data:
  survey: "ASKAP WALLABY + DESI Legacy Imaging Surveys DR10 + Pan-STARRS1 DR2"
  release: "WALLABY PDR1/PDR2 (CADC public source cubes), LS-DR10 (Tractor + photo_z), PS1 DR2"
  usage_rules: "Public archival data releases; open community scientific reuse with survey attribution."
known_check:
  date: "2026-12-17"
  sources:
    - SIMBAD
    - NED
    - HyperLEDA
    - HECATE v1.1
    - SGA-2020
    - 2MRS
    - "Legacy Surveys DR10 Tractor + photo_z (NOIRLab Astro Data Lab)"
    - Pan-STARRS1 DR2
    - NVSS
    - arXiv
    - "O'Beirne et al. (2025, arXiv:2505.04299)"
    - "Skydex archive"
  result: "0 optical galaxies in SIMBAD (<35\"), HyperLEDA, HECATE, SGA-2020, 2MRS, or NED (<45\" on 3/4; NED returned HTTP 503 on J131854-183512, which has 0 LS-DR10 Tractor sources within 13.0\"); 0 NVSS continuum sources (<60\"); 0 arXiv mentions; 0 overlap with all 56 dark/LSB WALLABY sources in O'Beirne et al. (2025) and all prior Skydex HI entries (nearest >= 7.0 arcmin)."
reported_to: "not yet"
---

## Plain-language summary

We combed through 1,808 public radio hydrogen cubes from the Australian ASKAP WALLABY survey and isolated four high-significance gas clouds with no visible host galaxy in deep optical sky images. Pinpointed to 30 arcseconds, these candidates hold 220 million to 13 billion solar masses of neutral hydrogen with at least 36 to 137 times more gas than starlight, making them prime targets for studying dark matter halos where star formation nearly or completely failed.

## Introduction

Standard cosmology predicts dark matter halos that retain neutral hydrogen (HI) without forming a luminous stellar disk, yet single-dish 21 cm surveys often suffer from 3-arcminute beam confusion with offset galaxies or tidal debris. Interferometric blind HI surveys such as WALLABY localize gas to 30 arcseconds, enabling decisive optical surface-brightness limits, Tractor photometric-redshift vetting of faint field sources, and 3D tidal-isolation tests across wide southern fields.

## Methods

We screened all 1,808 public ASKAP WALLABY 3D source cubes at CADC against HECATE v1.1, SGA-2020, 2MRS, whole-sky SIMBAD, all 56 dark/LSB sources in O'Beirne et al. (2025, arXiv:2505.04299), and all prior Skydex HI catalogs, then applied a calibrated Pan-STARRS1 DR2 extended-galaxy veto (`mag < 19.3` within 23 arcsec) to remove uncataloged bright spirals. For surviving empty-sky cubes we downloaded raw unmasked 3D cubes and SoFiA masks, enforcing strict Tier-1 reliability gates: interior noise (`rms_3D < 2.0 mJy/beam`), unmasked box-integrated significance (`SNR_box >= 5.0`) with `S_HI,box > S_HI,3D`, independent positive emission in both blue and red velocity halves (`SNR >= 3.5` each), and a positive moment-0 peak exceeding the deepest negative noise trough in the same cubelet. We measured extinction-corrected (Schlafly & Finkbeiner 2011) `g,r,z` photometry and empirical correlated-sky 10-arcsec surface-brightness limits directly on calibrated Legacy Surveys DR10 FITS cutouts, vetted every optical source within 22 arcsec via NOIRLab Astro Data Lab `ls_dr10.tractor` and `ls_dr10.photo_z`, and validated the pipeline on two known starless controls: Cloud-9 (`g` aperture `SNR = 0.4`, `mu_g,3sig = 27.94`, `M_HI/L_g > 42`) and Coma P (`SNR = 0.1`, `mu_g,3sig = 28.11`, `M_HI/L_g > 660`).

## Results

Four isolated WALLABY detections pass every 3D cube, half-split, mirror-symmetry, and Tractor photometric-redshift gate, spanning 34.9 to 361.0 Mpc (`H0 = 70 km s^-1 Mpc^-1`) with `log10(M_HI / M_sun) = 8.34-10.12` and 3-sigma gas-to-light lower limits `M_HI / L_g > 36-137` (versus `0.1-2.5` for normal star-forming disks). Lead target `WALLABY J132506-212109` (`z_HI = 0.0273`) exhibits a clean double-horn unmasked HI profile (`SNR_box = 27.4`, blue/red split `20.4 / 18.4 sigma`, `mom0 = +4.51 sigma` vs. `-3.29 sigma`, 3D HI isolation `1.3 Mpc`) with zero Tractor sources inside 9.1 arcsec; the `g = 22.04` knot on its southern rim (`9.11"` offset) is an unresolved `TYPE = PSF` point source (`Re = 0.00"`) with `W1 - W2 = +1.77` and `z_phot = 1.61 [1.02, 2.36]` (a background quasar candidate, not a `z = 0.0273` host dwarf; all other sources within 19 arcsec have `g = 23.56-25.18` and `z_phot = 0.60-1.18`), leaving diffuse `M_HI/L_g > 136.7` (3-sigma). Nearest halo `WALLABY J131854-183512` (`34.9 Mpc`, `SNR_3D = 6.5`, `SNR_box = 10.3`, interior mirror `+4.07 vs. -3.60 sigma` with its `-4.03 sigma` pixel on the `y = 0` cubelet border) has zero LS-DR10 Tractor objects within 13.0 arcsec and is confirmed empty in Pan-STARRS1 DR2 `r`-band (`SNR = 0.0`, `M_HI/L_g > 124.5`). Both `J133916-205049` (only 1 Tractor source within 22 arcsec: `g = 25.35`, `z_phot = 0.86`) and `J133823-233440` (all sources within 22 arcsec `g >= 23.4`, `z_phot = 0.38-1.29`) are completely undetected across 20-arcsec optical apertures at `3.0-10.7 Mpc` 3D HI isolation.

| Target | RA, Dec (deg) | `v_sys` (km/s) | `W50` (km/s) | `log M_HI` | `SNR_3D` / `box` | Split `(B,R)` | `mu_g,3sig` | `M_HI/L_g` (3σ) | 3D Iso (kpc) |
|---|---|---|---|---|---|---|---|---|---|
| `WALLABY J132506-212109` | 201.2785, -21.3534 | 8175.8 | 177.4 | 9.27 | 5.7 / 27.4 | 20.4, 18.4 | 27.90 | > 136.7 | 1301 |
| `WALLABY J131854-183512` | 199.7233, -18.5937 | 2441.4 | 107.3 | 8.34 | 6.5 / 10.3 | 8.2, 6.5 | 27.74 | > 124.5 | 298 |
| `WALLABY J133916-205049` | 204.8171, -20.8471 | 22389.7 | 171.5 | 10.12 | 5.5 / 7.6 | 5.7, 5.1 | 27.67 | > 93.3 | 3029 |
| `WALLABY J133823-233440` | 204.5989, -23.5769 | 25267.6 | 105.7 | 10.00 | 4.6 / 5.5 | 3.9, 3.8 | 27.41 | > 35.7 | 10682 |

## Discussion

Three additional empty-sky WALLABY candidates were transparently excluded to Tier-2 (`WALLABY J134505-202927` for low unmasked `SNR_box = 3.6`, split `2.9/2.2 sigma`, elevated `rms_3D = 2.39 mJy/beam`, `S_box < S_3D`, and partial `r`-band tile edge; `WALLABY J134621-195905` for tile-edge noise `rms_3D = 4.95 mJy/beam`; and `WALLABY J103719-285417` for failing mirror symmetry at `+3.04 vs. -3.31 sigma`), alongside seven earlier candidates rejected on zoomed visual inspection for offset optical hosts. While `WALLABY J131854-183512` lies 298 kpc from its nearest NGC 5044 group HI neighbor (allowing an ancient tidal origin alongside a dark-halo interpretation), the three distant systems are 1.3-10.7 Mpc isolated and could still host ultra-diffuse stellar populations fainter than `27.9 mag arcsec^-2`. Deeper 1-hour MeerKAT or VLA HI imaging paired with 4-meter ultra-deep optical imaging (`mu_g > 29.5 mag arcsec^-2`, e.g., Rubin LSST) on `WALLABY J132506-212109` and `WALLABY J131854-183512` will decisively separate starless dark halos from extreme ultra-diffuse galaxies.
