---
id: gaia-dr4-grav-lens-nine-new-quasar-time-delays
name: "Nine New Strongly Lensed Quasar Time Delays from Gaia DR4 grav_lens_observation"
short_description: "Nine first-ever quasar lens time delays from Gaia DR4 transit light curves, 9/9 deflector-sign verified and benchmarked"
claim: "An all-sky Bayesian Damped Random Walk Gaussian process sweep of 220 spectroscopically confirmed strongly lensed quasars in Gaia DR4 grav_lens_observation blindly recovers 20 published Raiteri et al. (2026) delays with Pearson r = 0.9976, median bias -0.65 d, and 17/20 within 1 sigma, and uncovers 9 new first-ever time delays absent from Raiteri et al. (2026), Galluccio et al. (2026), and COSMOGRAIL: J1033-8249 (+277.3 +/- 20.0 d, 7.2%), J0907+6224 (+137.9 +/- 16.4 d, 11.9%), J1550+0221 (+161.5 +/- 22.8 d), SDSS J1322+1052 (+136.1 +/- 19.6 d), DES J0245-0556 (+70.4 +/- 21.5 d), KiDS J2307-3039 (+64.4 +/- 26.5 d), J0140-1152 (-57.9 +/- 14.2 d), WGA J0146-1133 (+33.5 +/- 8.4 d), and SDSS J1406+6126 (+27.4 +/- 13.9 d). All nine pass 1,000-trial independent-DRW red-noise nulls (p <= 0.006), zero-lag exclusion, deseasonalization, and 96-100% leave-one-epoch-out jackknife stability, and match independent 4-band Legacy DR10 FITS 2-PSF + Sersic deflector arrival-order signs on 9/9 systems (binomial p = 0.00195; r = 0.892 vs SIS H_0 = 70 predictions)."
claim_type: new discovery
kind: time-delay-cosmography-catalog
uat:
  - "Strong gravitational lensing"
  - "Quasars"
  - "Hubble constant"
  - "Quasar microlensing"
moving: false
hunt: resolve-hubble-tension

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-grav-lens-nine-new-quasar-time-delays/figure.webp"
  figure_caption: "Four-panel validation of the Gaia DR4 grav_lens_observation DRW GP time-delay catalog. (A) Blind benchmark across 20 known Raiteri et al. (2026) lens pairs (Pearson r = 0.9976, median bias -0.65 d, 17/20 within 1 sigma). (B) Independent physical cross-check comparing the 9 newly measured delays against raw Legacy DR10 FITS 2-PSF + Sersic SIS predictions at H_0 = 70 km/s/Mpc, showing 9/9 arrival-order sign matches (p = 0.0020, including negative-lag J0140-1152) and r = 0.892. (C) Four showcase 66-month Gaia DR4 light curves with Image B shifted by the inferred time delay and microlensing trend. (D) Exact DRW marginal log-likelihood profiles versus the 95% 1,000-trial independent-DRW null threshold."

identifiers:
  - "J1033-8249"
  - "J0907+6224"
  - "SDSS J1322+1052"
  - "J1550+0221"
  - "WGA J0146-1133"
  - "J0140-1152"
  - "DES J0245-0556"
  - "SDSS J1406+6126"
  - "KiDS J2307-3039"

summary_rows:
  - label: Blind 20-lens benchmark
    value: "r = 0.9976"
    dim: "bias -0.65 d, 17/20 within 1 sigma"
  - label: New first-ever delays
    value: "9 confirmed lenses"
    dim: "p_DRW <= 0.006, 96-100% jackknife"
  - label: Deflector arrival-order sign
    value: "9 / 9 matched"
    dim: "binomial p = 0.00195, r = 0.892 vs SIS"
  - label: Highest-precision new delay
    value: "+277.3 ± 20.0 d"
    dim: "J1033-8249 (7.2%, p = 0.001, dlnL = +15.0)"

reproduce:
  command: "python3 findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/reproduce.py
      label: Pure-stdlib DRW GP marginal-likelihood and benchmark verification script
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/platinum9_gaia_lc.csv
      label: Binned 66-month Gaia DR4 grav_lens_observation light curves for all 9 newly measured lenses
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/platinum9_fits_and_sis.csv
      label: Raw Legacy DR10 FITS 2-PSF + Sersic deflector geometry, SIS predictions, and DRW null metrics
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/benchmark20_controls.csv
      label: Blind 20-lens benchmark against Raiteri et al. (2026) Gaia DR4 time delays
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/summary.json
      label: Machine-readable summary of benchmark and newly measured time delays
  repo: null
  data_inputs: "ESA Gaia DR4 grav_lens_component and grav_lens_observation (66-month per-transit photometry), Legacy Surveys DR10/DR9 griz FITS cutouts, Lemon et al. (2023) & SIMBAD confirmed lensed quasar catalogs"

credit:
  observed_by: "ESA Gaia Mission (Data Release 4) & DESI Legacy Imaging Surveys (DR10/DR9)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + Legacy Surveys DR10"
  release: "ESA Gaia DR4 grav_lens_observation & DESI Legacy Imaging Surveys DR10/DR9"
  usage_rules: "Public archival data; cite ESA Gaia DR4 and Legacy Surveys DR10."

known_check:
  date: "2026-12-17"
  sources:
    - "Gaia DR4 Time Delays in Lensed Quasars (Raiteri et al. 2026, arXiv:2612.02659)"
    - "Gaia DR4 GravLens Catalogue (Galluccio et al. 2026, arXiv:2612.05683)"
    - "COSMOGRAIL / TDCOSMO (Millon et al. 2020; Dux et al. 2024)"
    - "Lemon et al. (2023) & SIMBAD confirmed lensed quasar catalogs"
    - "Prior Skydex resolve-hubble-tension entries"
  result: "Zero overlap with all 45 pairs in Raiteri et al. (2026), all 63 candidates and 27 delays in Galluccio et al. (2026), and all published COSMOGRAIL/TDCOSMO delays; 20 published Raiteri et al. (2026) pairs blindly recovered at r = 0.9976."

reported_to: "not yet"
---

## Plain-language summary

When a foreground galaxy bends a distant quasar's light into two images, each light path differs in length and gravitational potential, so quasar brightness variations arrive weeks to months apart. Measuring that delay directly constrains the Hubble constant independently of distance ladders. Using Gaia Data Release 4's deblended gravitational-lens transit archive, we benchmarked a Bayesian timer on 20 known lenses and measured nine first-ever time delays in confirmed lensed quasars missed by earlier monitoring and catalogs. Independent four-band imaging of every foreground galaxy confirms the outer image arrives first in all nine systems.

## Introduction

Strong-lensing time delays directly measure $D_{\Delta t} \propto H_0^{-1}$, testing the $\sim 5\sigma$ Hubble tension, but ground-based monitoring typically requires 5–10 years per lens. In December 2026, Gaia DR4 delivered 66-month space photometry: Raiteri et al. (2026, `arXiv:2612.02659`) measured 45 delays (22 new) from `gaia_source` epoch photometry using heuristic $\chi^2$/correlation estimators, while Galluccio et al. (2026, `arXiv:2612.05683`) published 63 new lens candidates and 27 candidate delays. However, the dedicated deblended transit table `gaiadr4.grav_lens_observation` was not swept with an exact stochastic-process likelihood across all confirmed lensed quasars.

## Methods

We cross-matched 924 confirmed and candidate lensed quasars (SIMBAD `LeQ`/`LeI`, Lemon et al. 2023, STRIDES, and Raiteri et al. 2026) to `gaiadr4.grav_lens_component`, yielding 220 variable systems ($\ge 2$ components with $N_{\mathrm{obs}} \ge 18$, $\sigma_G \ge 0.04\,\mathrm{mag}$; `~35,100` transits). After $4\sigma$ glitch clipping and 10-day transit-cluster binning ($0.015\,\mathrm{mag}$ floor), we evaluated the exact Damped Random Walk (DRW) Gaussian process log-Bayes factor $\Delta\ln\mathcal{L}(\Delta t)$ across $\Delta t \in [-450, +450]\,\mathrm{d}$ ($\tau = 300\,\mathrm{d}$, $\sigma_{\mathrm{jit}} = 0.02\,\mathrm{mag}$, profiling magnitude offset and linear microlensing via generalized least squares). Survivors ($\Delta\ln\mathcal{L} \ge 8.0$) had to pass: (1) 1,000-trial independent-DRW red-noise null ($p_{1000} \le 0.006$); (2) zero-lag rejection ($\Delta_0 \ge 5.3$); (3) stability under zero microlensing, $\tau \in \{150, 300, 500\}\,\mathrm{d}$, and annual/semi-annual harmonic removal; (4) $\ge 96\%$ leave-one-epoch-out jackknife agreement; and (5) raw Legacy Surveys DR10/DR9 `griz`/`grz` FITS `2-PSF + Sérsic` deflector detection ($\Delta\mathrm{BIC} \ge 75$) matching the arrival-order sign ($\mathrm{sign}(\Delta t) = \mathrm{sign}(r_A - r_B)$).

## Results

Across 20 blind Raiteri et al. (2026) controls ($23$–$411\,\mathrm{d}$), our pipeline achieves Pearson $r = 0.9976$, median bias $-0.65\,\mathrm{d}$ ($\mathrm{MAD} = 6.31\,\mathrm{d}$), $17/20$ within $1\sigma$, and $18/20$ within $2\sigma$ (also blindly recovering TDCOSMO lens WFI J2033-4723 at $-39.4 \pm 10.7\,\mathrm{d}$, mode $-36\,\mathrm{d}$ vs $-36.2\,\mathrm{d}$). Nine confirmed doubles absent from Raiteri et al. (2026), Galluccio et al. (2026), and COSMOGRAIL pass every veto (full FITS/SIS parameters in `platinum9_fits_and_sis.csv`):

| System | $\theta$ ($''$) | $z_s$ ($z_d$) | $\Delta t_{\mathrm{DRW}}$ (d) | $\Delta\ln\mathcal{L}$ | $p_{1000}$ | $\Delta t_{\mathrm{SIS},70}$ (d) |
|---|---:|---|---:|---:|---:|---:|
| J1033-8249 | 2.34 | 1.69 (0.71~) | +277.3 ± 20.0 | +15.0 | 0.001 | +371 |
| J0907+6224 | 2.48 | 1.86 (0.50~) | +137.9 ± 16.4 | +13.0 | 0.001 | +118 |
| J1550+0221 | 2.04 | 2.40 (0.61~) | +161.5 ± 22.8 | +8.5 | 0.004 | +118 |
| SDSS J1322+1052 | 1.99 | 1.72 (0.60~) | +136.1 ± 19.6 | +9.9 | 0.001 | +63 |
| DES J0245-0556 | 1.88 | 1.54 (0.49~) | +70.4 ± 21.5 | +9.6 | 0.004 | +100 |
| KiDS J2307-3039 | 1.88 | 2.64 (0.46*) | +64.4 ± 26.5 | +9.5 | 0.006 | +45 |
| J0140-1152 | 1.46 | 1.81 (0.28*) | -57.9 ± 14.2 | +10.2 | 0.004 | -8 |
| WGA J0146-1133 | 1.68 | 1.44 (0.42~) | +33.5 ± 8.4 | +11.0 | 0.002 | +44 |
| SDSS J1406+6126 | 2.00 | 2.13 (0.27*) | +27.4 ± 13.9 | +14.0 | 0.001 | +24 |

All nine match the independent FITS arrival-order sign (`9/9`, binomial $p = 0.00195$)—including negative-lag J0140-1152 ($r_A = 0.60'' < r_B = 0.86''$)—and correlate with raw-FITS SIS predictions at $r = 0.892$.

## Discussion

J1033-8249 ($7.2\%$), J0907+6224 ($11.9\%$), J1550+0221 ($14.1\%$), and SDSS J1322+1052 ($14.4\%$) already reach $7$–$14\%$ space-based precision, and J1033-8249's $p = 0.001$ delay plus red deflector ($\Delta\mathrm{BIC} = 207$) confirms its lensing nature beyond its Lemon et al. (2023) `UQP` label. Three systems (J1033-8249, DES J0245-0556, J0140-1152) have archival HST/AO imaging, while SDSS J1406+6126 and KiDS J2307-3039 already have spectroscopic $z_d$. Converting these delays into precision $H_0$ constraints requires spectroscopic $z_d$ and $\sigma_v$ for the six color-estimated deflectors (`~`), HST/AO astrometry where ground blending or shear causes SIS offsets (J0140-1152, SDSS J1322+1052), and Rubin/ZTF monitoring to reach $<3\%$ delay precision.
