---
id: tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound
name: "Real-Pixel Calibrated TESS FFI Kilonova Search Across 41 Nearby Galaxies (248 Sectors)"
batch_count: null
short_description: "248-sector TESS FFI kilonova search across 41 nearby galaxies: 0 survivors, 1,600+ real-pixel injections & R_KN bound"
claim: "A competing-model difference-imaging search of 248 valid on-chip NASA TESS full-frame-image (FFI) galaxy-sectors across 41 nearby luminous GLADE galaxies (d = 10.6-40.7 Mpc, including NGC 4993; 5,541.9 clean galaxy-days = 29.20 L_K-weighted MWEG-yr raw exposure; median 4-hr 5-sigma depth T = 17.59 mag) yields 0 uncatalogued kilonova candidates after blind 5-model held-out vetting (111/133 triggers rejected in Stage 1) and pixel-level forensic auditing (22/22 remaining triggers killed as bright-core pointing dipoles, perigee ramps, cross-galaxy sector coincidences, multi-sector repeaters, or VSX AGN). Calibrated end-to-end with 1,600+ real-pixel AT 2017gfo PSF injections (plus blind real-SN recovery of SN 2018fhw at SNR = 22.1 as H_SN and real-pixel AT 2017gfo recovery in NGC 4993 S64 at 40.7 Mpc, SNR = 7.4 as H_KN), this sets 95% volumetric kilonova rate upper limits of R_KN < 0.266 MWEG^-1 yr^-1 (3.09 x 10^6 Gpc^-3 yr^-1; E_eff = 11.25 MWEG-yr) for fiducial AT 2017gfo, < 2.64 x 10^6 Gpc^-3 yr^-1 for polar-bright (-0.5 mag), and < 3.53 x 10^6 Gpc^-3 yr^-1 for equatorial-faint (+0.5 mag) kilonovae."
claim_type: null-result
status: confirmed
kind: kilonova-search-rate-limit
hunt: kilonovae-in-tess
moving: false
known_host: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"
uat:
  - "Transient sources"
  - "Time domain astronomy"
  - "Compact objects"
  - "Neutron stars"
viewer: figure
images:
  cutout: null
  fov_arcsec: 231
  survey: dss2
  figure: "findings/assets/tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound/figure.webp"
  figure_caption: "Four-panel summary of the 248-sector TESS FFI kilonova search: (A) blind recovery of real Type Ia SN 2018fhw (S01, SNR = 22.1 -> H_SN) and real-pixel AT 2017gfo injected into its actual host NGC 4993 (S64, 40.7 Mpc, SNR = 7.4 -> H_KN); (B) 11x11 Before/During/After difference cutouts contrasting the localized AT 2017gfo PSF against bright-core pointing-dipole impostor NGC 1411 S97 (mirror-pixel r = -0.41); (C) end-to-end real-pixel AT 2017gfo recovery efficiency vs distance across three viewing-angle regimes; (D) complete taxonomy of all 133 live triggers (0 surviving kilonovae) and calibrated 95% rate upper limits."
coords:
  ra_deg: 197.448700
  dec_deg: -23.383800
  epoch_mjd: null
identifiers:
  - "NGC 4993"
  - "NGC 2442"
  - "NGC 1672"
  - "NGC 1549"
  - "NGC 1566"
  - "SN 2018fhw"
summary_rows:
  - label: "footprint"
    value: "248 sectors / 41 galaxies"
    dim: "GLADE d = 10.6-40.7 Mpc, 5,541.9 clean galaxy-days (29.20 MWEG-yr raw)"
  - label: "kilonova survivors"
    value: "0 / 133 triggers"
    dim: "111 Stage-1 model kills + 22 Stage-2 forensic kills (dipoles/gaps/AGN)"
  - label: "fiducial R_KN (95%)"
    value: "< 0.266 MWEG^-1 yr^-1"
    dim: "< 3.09 x 10^6 Gpc^-3 yr^-1 (E_eff = 11.25 MWEG-yr, 38.5% e2e eff.)"
  - label: "polar / equat. R_KN"
    value: "< 2.64 / 3.53 x 10^6"
    dim: "Gpc^-3 yr^-1 for -0.5 / +0.5 mag AT 2017gfo viewing angles"
  - label: "blind controls"
    value: "SN 2018fhw + NGC 4993"
    dim: "Real SN -> H_SN (22.1 sigma); 40.7 Mpc KN in NGC 4993 -> H_KN (7.4 sigma)"
reproduce:
  command: "python3 findings/code/tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound/reproduce.py"
  files:
    - path: "findings/code/tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound/reproduce.py"
      label: "Pure-stdlib offline verifier recomputing exposure, real-pixel efficiencies, and 90%/95% volumetric rate bounds"
    - path: "findings/code/tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound/survey_sectors.csv"
      label: "All 248 valid on-chip galaxy-sectors with coordinates, distances, L_K, 4-hr 5-sigma depths, and per-sector real-pixel efficiencies"
    - path: "findings/code/tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound/distance_efficiency.csv"
      label: "Distance-vs-recovery efficiency curve (10-80 Mpc, 360 real-pixel injections across 3 viewing-angle luminosity models)"
    - path: "findings/code/tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound/forensic_22_triggers.csv"
      label: "Complete Stage-2 forensic audit table of all 22 preliminary H_KN triggers with quantitative kill diagnostics"
    - path: "findings/code/tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound/summary_calibration.json"
      label: "Frozen Stage-1/Stage-2 calibration summary, blind controls, real-pixel impostor benchmark, and final R_KN bounds"
  data_inputs: "NASA MAST TESSCut FFI cutouts (11x11 px, Cycles 1-7); CfA VizieR GLADE 2.4 (VII/281/glade2) & AAVSO VSX (B/vsx/vsx); ESA Gaia DR4 TAP; ALeRCE ZTF Broker; arXiv API"
credit:
  observed_by: "NASA TESS (MAST TESSCut FFIs); ESA Gaia; ZTF; GLADE"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
data:
  survey: "TESS FFIs; GLADE; Gaia DR4; AAVSO VSX; ZTF ALeRCE"
  release: "TESS Cycles 1-7 (Sectors 1-108); GLADE 2.4; Gaia DR4"
  usage_rules: "Public archival data only"
known_check:
  date: "2026-12-18"
  sources:
    - "Skydex live hunt index (https://skydex.org/hunts.txt?id=kilonovae-in-tess): 0 prior submissions"
    - "arXiv API (verified Mo et al. 2023 arXiv:2302.04881, Villar et al. 2017 arXiv:1710.11576, Abbott et al. 2017 arXiv:1710.05833, Metzger 2019 arXiv:1910.01617, Vallely et al. 2019 arXiv:1903.08665)"
    - "CfA VizieR AAVSO VSX (B/vsx/vsx), ESA Gaia DR4 TAP, and ALeRCE ZTF Broker checked on all 22 preliminary triggers"
    - "Disclosure: IMCCE SkyBoT returned HTTP 403 during automated queries and SIMBAD TAP returned empty rows on one schema query; moving-object vetoes were enforced directly via 2D centroid drift, neighbor-pixel transfer, and cross-galaxy epoch coincidence"
  result: "First calibrated TESS FFI nearby-galaxy kilonova search and real-pixel volumetric rate bound submitted to kilonovae-in-tess (0 prior Skydex submissions; Mo et al. 2023 arXiv:2302.04881 searched targeted GW O3 localization regions rather than a blind GLADE multi-cycle nearby-galaxy rate census)."
reported_to: "not yet"
---

## Evidence

Following the `kilonovae-in-tess` plan (Mo et al. 2023, `arXiv:2302.04881`; Villar et al. 2017, `arXiv:1710.11576`), we searched **263** `11x11` px MAST `TESSCut` FFI cutouts across **41** luminous `GLADE` galaxies (`d = 10.6-40.7 Mpc`, `|b| > 20 deg`, `K = 6.8-9.3`, `L_K = 0.7-4.3 L*`, embedding `AT 2017gfo`'s host `NGC 4993`). An on-chip sky guard (`median >= 10 e-/s`) removed `15` zero-flux edge strips (including `NGC 4993` S37), leaving **`248` valid galaxy-sectors** (`5,541.9` clean galaxy-days = `29.20 L_K`-weighted `MWEG`-yr raw; median 4-hr `5 sigma` depth **`T = 17.59 mag`**).

Each cutout was masked (`QUALITY == 0`), median-binned to 4-hr frames, and cleaned by iterative `3 sigma`-clipped regression against outer-ring (`72` border pixels) scattered-light (`n=3`) and bright-star pointing-jitter (`n=2`) PCA modes. A multi-peak central `3x3` PSF scanner tested five competing models trained on **even** cadences and scored on withheld **odd** cadences: `H_KN` (`t_rise = 0.1-1.5 d`, `t_fade = 1.2-10.5 d`), `H_flare` (`<=0.18 / <=0.45 d`), `H_SN` (`>=2.2 / >=10 d`), `H_asteroid` (2D centroid drift `dr >= 0.65 px` or `>=4.5 sigma` neighbor transfer), and `H_scattered` (outer-ring bump `>=3.8 sigma`).

- **Blind controls & impostors:** Real Type Ia `SN 2018fhw` (S01; Vallely et al. 2019, `arXiv:1903.08665`) was blindly recovered at **`SNR = 22.1`** (`T = 16.75 mag`) and classified **`H_SN`** (`dchi2_odd(SN-KN) = -9.6`). Real-pixel `AT 2017gfo` injected into `NGC 4993` S64 (`40.7 Mpc`, `+0.5 px`) was recovered at **`SNR = 7.4`** as **`H_KN`** (`dchi2_odd = +197 / +23 / +159` vs flat/flare/SN) despite an unrelated `12.9 sigma` glint in the same sector. Uninjected controls (`4` real SNe, `AU Mic`, `Proxima Cen`, `NGC 4993`) yielded `0/8` false positives; on `60` real-pixel synthetic impostors, Stage 1 rejected `26/30` asteroids and `20/30` impulsive flares, with remaining spikes caught by Stage-2 raw cadence checks (`FWHM < 2 hr`).
- **0 / 133 surviving kilonovae:** Stage 1 rejected `111/133` live triggers (`46` scattered light, `28` noise/glitch, `16` asteroids, `13` flares, `5` edge ramps, `3` SNe). Stage-2 forensic checks (`forensic_22_triggers.csv`) eliminated all `22/22` preliminary `H_KN` hits (`10` bright-core dipoles, `9` perigee ramps `<=1.5 d`, `9` multi-sector repeaters, `8` cross-galaxy same-sector coincidences e.g. `S66 BTJD 3111.76`, `7` PCA artifacts, `4` unbinned spikes, `2` VSX AGN/SN hosts incl. `NGC 1566`). The last two failed pixel checks: `NGC 1515` S69 stayed elevated (`after/during = +1.15`, `6.8 sigma` raw background step), while `NGC 1411` S97 (`core = 1,598 e-/s`) showed a mirror-pixel pointing dipole (`corr = -0.41`, opposite pixel `-30.3 e-/s`, vs `+0.19` for `AT 2017gfo`).

## Measured

| Model (`M_T,peak`) | Raw (`MWEG-yr`) | `E_eff,S1` | `eta_S2` | `E_eff,e2e` | Eff. | `R_90` (`MWEG^-1 yr^-1`) | `R_95` (`MWEG^-1 yr^-1`) | `R_95` (`Gpc^-3 yr^-1`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Fiducial `AT 2017gfo` (`-15.75`)** | 29.20 | 16.88 | 0.667 | **11.25** | 38.5% | `< 0.205` | **`< 0.266`** | **`< 3.09 x 10^6`** |
| **Polar-Bright (`-16.25`)** | 29.20 | 19.74 | 0.667 | **13.16** | 45.1% | `< 0.175` | **`< 0.228`** | **`< 2.64 x 10^6`** |
| **Equatorial-Faint (`-15.25`)** | 29.20 | 14.79 | 0.667 | **9.86** | 33.8% | `< 0.234` | **`< 0.304`** | **`< 3.53 x 10^6`** |

Calibrated via `1,600+` real-pixel `AT 2017gfo` PSF injections (`360` distance-curve `10-80 Mpc`, `1,240` per-sector at true `d_g`, plus `120` Stage-2 forensic pass-through runs giving `eta_S2 = 56/84 = 0.667`) and `n_MWEG = 1.16 x 10^7 Gpc^-3` (`M_K* = -23.4`).

## Limits & Open Questions

No `AT 2017gfo`-like kilonova occurred above `T ~ 17.6 mag` in `11.25` effective `MWEG`-years. Our optical-only ceiling (`< 3.09 x 10^6 Gpc^-3 yr^-1`) sits ~`3` orders of magnitude above the GW O3 BNS rate (`10-1,700 Gpc^-3 yr^-1`), showing that blind TESS searches must scale to `~2,500-5,000` nearby galaxies across Cycles 1-7 and veto **bright-core mirror-pixel dipoles** and **cross-galaxy simultaneous-epoch artifacts** (or apply Alard-Lupton PSF convolution to raise `eta_S2 > 0.85`).

## Reproduce

Run `python3 findings/code/tess-ffi-nearby-galaxy-kilonova-search-and-rate-bound/reproduce.py` (pure stdlib, offline, `< 0.2 s`) to verify all `248` galaxy-sectors, `E_eff`, `R_90/R_95`, `0/22` forensic survivors, and both positive controls.

## Corrections

- **2026-12-18:** Initial calibrated release (first submission to `kilonovae-in-tess`).
