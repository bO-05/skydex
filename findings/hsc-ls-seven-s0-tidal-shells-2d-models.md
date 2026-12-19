---
id: hsc-ls-seven-s0-tidal-shells-2d-models
name: UGC 01006
batch_count: 7
short_description: "7 uncatalogued S0 tidal shell & plume systems confirmed via 5-model 2D fitting across Subaru HSC-DR3 and DECam LS-DR10"
claim: "A competing 5-model 2D forward-modeling and held-out cross-telescope search across 370 untouched isolated nearby lenticular galaxies (S0, E-S0, S0-a; z = 0.010-0.050, |b| > 35 deg, >= 2.0 deg from all 28 prior Skydex extragalactic-tidal-features coordinates; 212 dual-covered in Subaru HSC-SSP PDR3 and Blanco DECam LS-DR10; pre-calibrated on 10 real tidal positives and 15 real physical impostors with 14/15 = 93.3% impostor rejection) discovers 7 previously uncatalogued dual-facility tidal shell, loop, and plume systems led by UGC 01006 (held-out cross-telescope SNR = 34.5/27.1 sigma, Delta BIC = 971/12,118 vs smooth halo) and IC 0986 (interleaved 3-shell system, 9.84 deg from prior entries). Measured debris spans R = 7.1-21.3 kpc at dereddened mu_r,0 = 24.4-25.9 mag arcsec^-2 (HSC) and 24.2-25.9 mag arcsec^-2 (DECam), stellar colors (g-r)_0 = 0.62-0.83 mag, debris mass fractions f_debris = 0.15%-1.75%, and dynamical lookback ages t_age = 0.12-0.50 Gyr, with zero prior tidal detections across SIMBAD, NED, Nair+2010, EFIGI, Buta+2017, Arp, VV, and 8 published tidal catalogs."
claim_type: new discovery
kind: extragalactic-tidal-features
moving: false
known_host: true
hunt: extragalactic-tidal-features

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

uat:
  - "Tidal tails"
  - "Galaxy mergers"
  - "Lenticular galaxies"
  - "Galaxy interactions"
  - "Galaxy stellar halos"
  - "Galaxy photometry"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/hsc-ls-seven-s0-tidal-shells-2d-models/cutout_ugc01006.webp"
      label: 'UGC 01006 (S0-a, z=0.0194) · Subaru HSC-DR3 grz (0.25"/px, concentric multi-shells)'
    - src: "findings/assets/hsc-ls-seven-s0-tidal-shells-2d-models/cutout_ic0986.webp"
      label: 'IC 0986 (E-S0, z=0.0249) · Subaru HSC-DR3 grz (0.25"/px, interleaved concentric shells)'
    - src: "findings/assets/hsc-ls-seven-s0-tidal-shells-2d-models/cutout_pgc048754.webp"
      label: 'PGC 048754 (E-S0, z=0.0476) · Subaru HSC-DR3 grz (0.25"/px, 19 kpc E/SE & W plumes)'
    - src: "findings/assets/hsc-ls-seven-s0-tidal-shells-2d-models/cutout_pgc032340.webp"
      label: 'PGC 032340 (S0-a, z=0.0384) · Subaru HSC-DR3 grz (0.25"/px, bipolar E & W tidal tails)'
  crosshair: false
  fov_arcsec: 128
  scale_label: '128" FOV (0.25"/px Subaru HSC-DR3 cutouts)'
  figure: "findings/assets/hsc-ls-seven-s0-tidal-shells-2d-models/figure.webp"
  figure_caption: "Panels 1-7: All seven newly discovered S0 tidal shell and plume systems, showing Subaru HSC-DR3 g,r,z asinh imaging (left) paired with Blanco DECam LS-DR10 smooth-halo residuals and cyan HSC-discovered contours (right; held-out cross-telescope SNR, primary/secondary shell radii, and minimum Delta BIC vs H_smooth_halo labeled). Panel 8: Frozen 5-model calibration separating the 7 Gold S0 discoveries and real Atkinson+2013 positives from 15 real physical impostors (14/15 = 93.3% vetoed)."

coords:
  ra_deg: 21.47040
  dec_deg: 1.50845
  epoch_mjd: 60000.0

identifiers:
  - "UGC 01006"
  - "IC 0986"
  - "PGC 048754"
  - "CGCG 017-066"
  - "PGC 032340"
  - "PGC 003393"
  - "CGCG 384-043"
  - "PGC 034956"
  - "CGCG 039-160"
  - "PGC 1107506"

summary_rows:
  - label: sample
    value: "7 tidal S0 galaxies"
    dim: "from 370 scanned (212 dual HSC x DECam)"
  - label: sky disjointness
    value: "2.21-9.84 deg"
    dim: ">= 2.0 deg from all 28 prior tidal coords"
  - label: cross-tel lock
    value: "7.0-34.5 sigma HO"
    dim: "100 shifted-sky nulls; Delta BIC = 116-12,118"
  - label: benchmark
    value: "14/15 imp. vetoed"
    dim: "93.3% real impostor rejection (PSF/cirrus/ETG)"
  - label: shell physics
    value: "R = 7.1-21.3 kpc"
    dim: "f_debris = 0.15-1.75%, t_age = 0.12-0.50 Gyr"

reproduce:
  command: "python3 findings/code/hsc-ls-seven-s0-tidal-shells-2d-models/reproduce.py"
  files:
    - path: "findings/code/hsc-ls-seven-s0-tidal-shells-2d-models/catalog.csv"
      label: "Coordinates, redshifts, 5-model BICs, held-out SNRs, dual-facility SB/colors, shell radii, debris masses, and merger ages for all 7 systems"
    - path: "findings/code/hsc-ls-seven-s0-tidal-shells-2d-models/benchmark_and_controls.json"
      label: "Frozen 5-model thresholds, 25-galaxy real-positive and real-impostor benchmark table, 28 prior Skydex coordinates, and 14 excluded survivors"
    - path: "findings/code/hsc-ls-seven-s0-tidal-shells-2d-models/reproduce.py"
      label: "Pure-stdlib offline verification script auditing flat-LCDM distances, shell radii, debris fractions, HQ87 dynamical clocks, 5-model gates, sky disjointness, and benchmark controls"
  data_inputs: "Subaru HSC-SSP PDR3 g,r,z and Blanco DECam DESI Legacy Surveys DR10 g,r,z cutouts for isolated SGA-2020 lenticular galaxies, ESA Gaia DR4 bright stars (G < 13.5), IRSA SandF11 dust & IRAS 100 um maps"

credit:
  observed_by: "Subaru HSC-SSP (PDR3), Blanco DECam / DESI Legacy Imaging Surveys (DR10), SGA-2020, ESA Gaia (DR4), and IRSA/IRAS"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "Subaru HSC-SSP PDR3 & DESI Legacy Survey DR10"
  release: "Public PDR3 / DR10 archives"
  usage_rules: "NAOJ HSC-SSP and NOIRLab DESI Legacy Surveys public archives"

known_check:
  date: "2026-12-18"
  sources:
    - "SIMBAD, NED cross-IDs, and arXiv preprint search across UGC/IC/CGCG/PGC/WISEA designations"
    - "Nair & Abraham (2010, J/ApJS/186/427) interaction bitmask and EFIGI (Baillard+2011, J/A+A/532/A74)"
    - "Atkinson+2013, Kado-Fong+2018, Bilek+2020, Sola+2022, Desmons+2024, Tal+2009, Morales+2018, Malin & Carter 1983, Arp Atlas, Vorontsov-Velyaminov (VV), Buta+2017 CVRHS rings"
    - "Live Skydex findings index (28 prior extragalactic-tidal-features coordinates strictly >= 2.21 deg away; all other Skydex findings >= 0.45 deg away)"
  result: "Zero prior tidal shell, stream, plume, merger, or outer ring-lens detections across all 7 promoted galaxies (IC 0986 and PGC 034956 carry Nair+2010 Int=2 'No Interaction Signature'; PGC 032340, PGC 003393, and PGC 1107506 carry Nair+2010 Int=0; 14 other automated survivors were excluded by prior art, Buta+2017 ring-lens classification, or visual vetting)."

reported_to: "not yet"
---

## Evidence

From 599 untouched isolated nearby lenticular galaxies (`S0`, `E-S0`, `S0-a`, `SB0`, `SAB0`; `z = 0.010–0.050`, `r <= 15.0`, `|b| > 35°`, `d_star > 45"`, `d_neighbor >= 65"`, and `>= 2.0°` from all 28 prior Skydex `extragalactic-tidal-features` coordinates), we screened the 370 brightest targets across Subaru HSC-SSP PDR3 and Blanco DECam LS-DR10 `g,r,z` imaging (212 dual-covered). Twenty-one passed our frozen 5-model gates; prior-art and visual vetting removed 14, leaving **7 uncatalogued tidal shell and plume systems** (all `>= 2.21°` from prior tidal entries and `>= 0.45°` from all Skydex findings):

| Galaxy (Alt ID) | Type | RA, Dec (deg) | `z` | HO SNR (`H→D/D→H`) | `ΔBIC_halo` | `μ_r,0` (`HSC/DECam`) | `(g-r)_0` | `R_1 (R_2)` kpc | `f_deb` | `t_age` | Morphology |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **UGC 01006** | S0-a | 21.4704, +1.5085 | 0.0194 | 34.5/27.1σ | 971/12,118 | 24.73/24.91 | 0.63/0.65 | 9.6 (5.8) | 1.75% | 0.26 Gyr | Concentric multi-shells & loop |
| **IC 0986** | E-S0 | 212.8593, +1.2865 | 0.0249 | 7.0/13.6σ | 287/596 | 24.64/25.11 | 0.62/0.65 | 7.1 | 0.18% | 0.12 Gyr | Interleaved 3-shell system |
| **PGC 048754** (CGCG 017-066) | E-S0 | 206.2953, +0.1192 | 0.0476 | 20.3/11.0σ | 116/2,876 | 24.43/24.19 | 0.77/0.71 | 19.0 | 0.17% | 0.26 Gyr | Opposing E/SE & W plumes |
| **PGC 032340** | S0-a | 162.2192, +0.8532 | 0.0384 | 16.9/18.7σ | 497/504 | 25.29/25.19 | 0.73/0.83 | 15.8 (6.4) | 0.64% | 0.12 Gyr | Bipolar E & W tidal tails |
| **PGC 003393** (CGCG 384-043) | S0 | 14.2162, +0.0058 | 0.0448 | 7.8/8.3σ | 1,330/614 | 25.87/25.92 | 0.68/0.78 | 14.7 (21.3) | 0.52% | 0.50 Gyr | Deep-LSB S & N outer shells |
| **PGC 034956** (CGCG 039-160) | S0 | 170.7934, +2.8028 | 0.0395 | 7.6/7.3σ | 173/461 | 24.56/25.08 | 0.79/0.79 | 9.7 (13.9) | 0.37% | 0.34 Gyr | SW/SE shell & NE counter-arc |
| **PGC 1107506** | S0-a | 182.7567, −1.8799 | 0.0340 | 7.5/11.7σ | 194/313 | 25.08/25.23 | 0.79/0.81 | 10.3 (11.7) | 0.15% | 0.18 Gyr | Southern shell & N counter-arc |

On **IC 0986**, the masked aperture cleanly avoids an HSC left-border reflection streak while DECam independently resolves both the `7.1 kpc` primary caustic and outer concentric arcs to `~20 kpc`. On **PGC 034956**, a companion `> 30"` NW is masked. Small `Δμ_r = 0.15–0.52 mag` inner-shell offsets reflect Subaru (`0.6"`) vs DECam (`1.2"`) seeing convolution in `H_smooth_halo`, while `(g-r)_0` agrees within `0.00–0.10 mag`.

## Competing 2D Models, Calibration & Physics

Each target is tested independently in calibrated `nmgy arcsec^-2` (`AB ZP = 22.5`) across five competing models: **`H_smooth_halo`** (PAVA-monotonic radial profile + free `m = 2, 4` harmonics), **`H_psf_wing`** (empirical Montes+2021 / DECam host + Gaia DR4 `G < 13.5` star aureoles), **`H_cirrus`** (`I_100 < 2.8 MJy sr^-1`, `E(B-V) < 0.045`, edge ratio `< 0.65`, stellar `(g-r)_0 ∈ [0.38, 1.05]`), **`H_artifact`** (zero-leakage held-out cross-telescope matched-filter SNR `>= 5 σ` vs 100 shifted-sky nulls in both directions, `r_roi >= 0.65`, `r_odd >= 0.35`), and **`H_tidal`** (VarPro 2D shell/arc + optional counter-shell fit with `ΔBIC > 50/35` over `H_smooth_halo` and `> 40/30` over `H_psf_wing`). Frozen before discovery on 10 real tidal positives and 15 real physical impostors, the gate rejected **14/15 (93.3%) impostors** (`3/3` smooth ETGs, `4/4` PSF wings, `4/4` cirrus, `3/4` projected pairs) and recovered **5/10** positives.

Under Planck 2018 flat ΛCDM (`H_0 = 67.4`, `Ω_m = 0.315`) and Bell+2003 Chabrier-IMF `M/L_r`, the hosts span `log(M_*/M_sun) = 10.21–11.38` with red-sequence debris `log(M_*,deb/M_sun) = 8.09–8.81` (`f_debris = 0.15%–1.75%`). In a logarithmic halo (`T_half = sqrt(2π) R / v_c`), Hernquist & Quinn (1987) interleaved-shell phase clocks (`UGC 01006`, `PGC 032340`, `PGC 003393`, `PGC 034956`) and single-feature orbital timescales yield recent merger ages `t_age = 0.12–0.50 Gyr`. Deep IFU or HI follow-up is needed to measure debris metallicities and distinguish minor-merger accretion from disk perturbation.

## Left out & Verification

Fourteen automated survivors were excluded (full ledger in `benchmark_and_controls.json`): 4 prior-art interacting systems (`PGC 005079`/`VV 509`, `PGC 034348`, `NGC 5366`, `NGC 0868`), 1 conservative exclusion (`PGC 040797` / `CGCG 014-041`, classified as outer ring-lens `(RL)SA(l)0+` in Buta+2017 despite strong southern odd-mode asymmetry), and 9 visual kills (2 companion halos, 2 inner disk/ghosts, 4 edge-on S0 disk thickenings, 1 compact core residual). Run `python3 findings/code/hsc-ls-seven-s0-tidal-shells-2d-models/reproduce.py` offline to verify all distances, shell physics, 5-model gates, `>= 2.0°` sky disjointness, and benchmark controls.
