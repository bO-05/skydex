---
id: roman-pid1089-competing-model-lens-search
name: "Calibrated 5-Model Strong-Lens Search in Roman PID 1089 & PID 1055 (0.345 deg²)"
short_description: "Calibrated 5-model lens search over 537 LRGs (0.345 deg²) in Roman PID 1089/1055: 0 strict lenses, 0/24 ring FPs."
claim: "A calibrated five-model competing-hypothesis strong-lens search across 0.3452 deg^2 (64 untouched multi-band NASA Roman WFI skycells, 537 massive red LRGs in PID 1089 and PID 1055) finds zero strict native-S/N lens survivors at a zero-ring-impostor benchmark bar (14/40 SLACS lenses recovered vs 0/24 real ring galaxies, ROC-AUC = 0.718), setting a 95% CL upper bound of < 24.8 blue SLACS-like lenses deg^-2 (< 1.59% per massive red LRG)."
claim_type: null-result
kind: strong-lensing-search
moving: false
hunt: strong-lenses-roman
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"
reported_to: "not yet"
uat:
  - Strong gravitational lensing
  - Einstein rings
  - Ring galaxies
  - Elliptical galaxies
  - Gravitational lensing shear
viewer: figure
images:
  figure: "findings/assets/roman-pid1089-competing-model-lens-search/competing_models_overview.webp"
  cutout: "findings/assets/roman-pid1089-competing-model-lens-search/l2_dithers_cutout.webp"
reproduce:
  command: "python3 findings/code/roman-pid1089-competing-model-lens-search/reproduce.py"
  data_inputs: "NASA Roman WFI public L3 skycells & L2 calibrated dithers (MAST/STScI PID 1089 & PID 1055); NOIRLab Legacy Surveys DR10/DR9 massive red galaxy catalogs; matched-resolution HST SLACS (40 lenses) and physical ring galaxy (24 rings) control cutouts"
  files:
    - path: "findings/code/roman-pid1089-competing-model-lens-search/reproduce.py"
      label: "Pure-stdlib offline verification script reproducing all benchmark, injection-recovery, Stage 2, upper-limit, and case-study numbers"
    - path: "findings/code/roman-pid1089-competing-model-lens-search/benchmark_64_5model.csv"
      label: "64-object real-sky benchmark (40 SLACS lenses vs. 24 real ring galaxies) across 5 competing hypotheses and 6 holdout rotations"
    - path: "findings/code/roman-pid1089-competing-model-lens-search/stage2_32_roman_targets.csv"
      label: "All 32 visually vetted Roman WFI Stage 2 targets with noise-matched and native 5-model CV scores and counter-image checks"
    - path: "findings/code/roman-pid1089-competing-model-lens-search/injection_recovery_40slacs.csv"
      label: "End-to-end 40-SLACS real-lens injection-recovery calibration on empirical PID 1089 F062/F158 sky noise"
    - path: "findings/code/roman-pid1089-competing-model-lens-search/vetted_4_case_studies.json"
      label: "7-band PSF-matched Roman photometry, 300-draw same-z null/two-z power simulations, L2 F062 dither logs, and prior-art queries for 4 case studies"
credit:
  observed_by: "NASA Roman Space Telescope (WFI MAST/STScI PID 1089 & PID 1055), HST SLACS, and DESI Legacy Imaging Surveys"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
data:
  survey: "NASA Roman WFI (PID 1089 & PID 1055) & DESI Legacy Surveys DR9/DR10"
  release: "MAST/STScI public Roman commissioning L2/L3 archives"
  usage_rules: "Public NASA/STScI and NOIRLab archival data releases"
known_check:
  date: "2026-12-18"
  sources:
    - "All 12 prior Skydex strong-lenses-roman submissions (zero skycell overlap)"
    - "CfA SIMBAD, NED, VizieR strong-lens catalogs, Euclid Q1/DR1 ECLIPSE, and DESI DR1"
  result: "0.3452 deg^2 of completely unsearched Roman WFI PID 1089/1055 skycells with zero prior strong-lens claims; 0/32 targets pass the zero-ring-impostor competing-model gate at native S/N."
---

## Summary

We conducted a calibrated, modelling-first search for galaxy-scale strong gravitational lenses across **0.3452 deg²** of previously unsearched, deep 7–8 band NASA Roman Wide Field Instrument (WFI) imaging from public programs **PID 1089** (`59` active L3 skycells at $b = -50.8^\circ$, `0.3166 deg²`, median exposure `224.6 s` in `F062` and `670.7 s` in `F158`) and clean outer fields of **PID 1055** (`5` active skycells $>0.25^\circ$ from M13, `0.0285 deg²`), completely disjoint from all 12 prior Skydex `strong-lenses-roman` submissions. Evaluating **537** massive red early-type deflectors (`mag_z < 20.5`, `r - z > 0.9`, median $z_{\mathrm{phot}} = 0.597$, IQR `0.493–0.732`) through a two-stage pipeline calibrated against **40 confirmed HST SLACS lenses** and **24 real physical ring galaxies**, we find **zero** systems passing our zero-ring-impostor competing-model gate at native Roman signal-to-noise. Accounting for our empirically measured **35.0%** end-to-end recovery of blue SLACS-like arcs, this places a 95% confidence upper bound of **$< 24.8\ \mathrm{deg}^{-2}$** (**$< 1.59\%$** per massive red deflector), consistent with canonical galaxy-scale strong-lens sky densities ($\sim 1\text{–}5\ \mathrm{deg}^{-2}$) and directly quantifying how physical impostors evade single-band visual triage.

![5-model real-sky benchmark, non-lens impostor breakdown, and 4 deep-vetted Roman WFI case studies](assets/roman-pid1089-competing-model-lens-search/competing_models_overview.webp)

## Calibrated 5-Model Competing-Model Benchmark

Single-band visual inspection and unconstrained lens-only fitting are frequently fooled by ring galaxies, two-arm spirals, and chance galaxy pairs. We evaluate every foreground-subtracted annulus (`0.55–1.45 R`) across **five explicit competing hypotheses**: null (`H_null`), singular isothermal ellipsoid plus external shear (`H_SIE+shear`), clumpy elliptical ring (`H_ring`), unconstrained two-component pair (`H_pair`), and a two-arm logarithmic spiral/tidal-tail model (`H_spiral`). Models are scored strictly by **4-fold withheld azimuthal sector cross-validation** across **6 boundary rotations** ($5^\circ$ steps), paired with an explicit full-field (`0.40–2.10 R`) **counter-image falsification veto** rejecting lens fits that predict phantom bright images (`obs/pred < 0.15`) or dump $>25\%$ of flux outside the annulus without data support.

Benchmarked at matched resolution (`FWHM = 0.22 R`, `SNR = 8`) on **40 real HST SLACS lenses vs. 24 real ring galaxies**, the 5-model median CV score achieves **ROC-AUC = 0.7182** with a maximum real-ring score of **`+0.0074`**. Requiring `>= 4/6` rotation wins, `median_cv_score > +0.02`, and no phantom counter-image retains **`14/40` (35.0%)** confirmed SLACS lenses while achieving **`0/24` (0.0%)** false positives on real ring galaxies. Resampling all 40 SLACS lenses onto the `0.055"/px` Roman grid with empirical `PID 1089` sky noise ($\sigma_{\mathrm{F062}} = 0.0216$, $\sigma_{\mathrm{F158}} = 0.0209$, host `F158/F062 = 6.88`) yields **`40/40` (100.0%)** Stage 1 blue-arc recovery ($\Delta(\mathrm{F062}-\mathrm{F158}) = -0.8\ \mathrm{mag}$), **`24/40` (60.0%)** neutral-arc recovery, and **`14/40` (35.0%)** end-to-end blue-arc completeness.

## Virgin Roman WFI Search & Deep-Vetted Case Studies

Across all 537 deflectors, Stage 1 multi-band blue-residual/tangential-arc triage saved **193** cutouts, which were visually inspected in full; **32** round elliptical-hosted systems (plus 3 in-field ring/spiral controls) entered Stage 2 5-model screening. Among the 32 Roman systems, **`H_ring`** was the best non-lens competitor in `15/32` (`46.9%`), **`H_pair`** in `10/32` (`31.3%`), and **`H_spiral`** in `7/32` (`21.9%`), while the counter-image veto flagged `5/32` phantom-image fits. Four top systems underwent full **7-band (`F062–F213`) PSF-matched photometry**, **300 same-redshift null and 300 two-redshift ($z_s=2$) power simulations**, prior-art cross-checks (SIMBAD, VizieR lens catalogs, NED, DESI DR1, and all 12 prior Skydex submissions), and **4 independent L2 `F062` dither exposures** each (`355–1877 px` from detector edges across `wfi04/05/09/13/14/17/18`):

| Case Study (`RA, Dec`) | $R$ | NM CV (`wins`) | Native CV (`wins`) | Best Competitor | 7-Band $\Delta\chi^2$ ($q_{95}$) | $p_{\mathrm{same}\text{-}z}$ / Power | L2 `F062` Dithers | Verdict |
|---|---:|---:|---:|---|---:|---:|---:|---|
| `P1089_10995207516462479` (`55.57555, -47.51010`) | 1.82" | `+0.048` (`4/6`) | `-0.063` (`1/6`) | `H_ring` | `4.67` (`3.76`) | `0.027` / `72%` | `4/4` real | Fails native S/N; weak `2.45σ` counter-spot |
| `P1089_10995206496194276` (`55.32892, -47.71556`) | 1.14" | `-0.036` (`0/6`) | `-0.072` (`0/6`) | `H_ring` | `25.30` (`4.82`) | `<0.003` / `48%` | `4/4` real | Real high-$z$ blue arc; no confirmed counter-image |
| `P1089_10995209569570941` (`55.61759, -47.07392`) | 0.95" | `-0.219` (`0/6`) | `-0.172` (`0/6`) | `H_pair` | `5.07` (`3.42`) | `0.023` / `97%` | `4/4` real | Refuted by `H_pair` (outer streak breaks SIE radii) |
| `P1089_10995208540918887` (`55.68757, -47.15775`) | 0.55" | `+0.002` (`3/6`) | `+0.002` (`3/6`) | `H_ring` | `0.00` (`1.41`) | `1.000` / `6%` | `4/4` real | Compact inner feature; near-zero color power |

![Individual Roman WFI L2 F062 dither verification across the 4 case studies](images/roman-pid1089-competing-model-lens-search/l2_dithers_cutout.webp)

All four arcs persist across independent L2 exposures (ruling out cosmic rays and detector artifacts), yet none satisfies multiply-imaged strong-lensing criteria: `P1089_10995207516462479` passes only when degraded to `SNR = 8` and fails at native Roman depth (`-0.063`, `1/6`), `P1089_10995209569570941` is a visually deceptive pair whose second feature violates SIE counter-image radius geometry (`-0.219`), and `P1089_10995206496194276` is a genuine background arc ($p_{\mathrm{same}\text{-}z} < 0.0033$) lacking a confirmed counter-image. Complete benchmark, injection-recovery, Stage 2, and multi-band tables are attached under `findings/code/roman-pid1089-competing-model-lens-search/`.
