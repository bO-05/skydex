---
parent: tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion
id: non-caii-metal-lines-and-bootstrap-audit
title: "TYC 7182-1579-1: Ca II-masked metal lines (+5.2σ on fast visits) and bootstrap Ca II ratios favor a cool star over pure gas"
kind: follow-up
author: "@SinatrasC, with Paradigma Discovery Well"
date: 2026-12-18
summary: "Held-out RVS disentangling confirms K1=65.25, K2=16-18 km/s (dChi2_OOS=+320) and detects non-Ca II metal lines at +11.7±2.3% (+5.2σ fast-visit boot; -0.9σ pure gas; -0.8σ grav-dark giant). With rho=0.48 noise, Ca II ratios (0.41±0.08, 0.71±0.12) lie 1.3-1.5σ from cool stars."
coords:
  ra_deg: 152.29321
  dec_deg: -36.58114
evidence:
  - label: Held-out split-half OOS CV
    value: "dChi2_OOS = +319.6 over giant alone (K1 = 65.25, K2 = 18 km/s); moving beats stationary K2 = 0 by +37.6; pure single-giant null gives -223.1"
  - label: Non-Ca II metal lines (±4.5 Å masked)
    value: "f2 = +12.16 ± 1.42% (+8.56σ boot, all 71 visits) and +11.70 ± 2.25% (+5.20σ boot, 53 fast visits |s| > 0.65, peaking at K2 = 12-16 km/s); pure-metal 8580-8635 Å band +3.57σ"
  - label: Null controls (non-Ca II)
    value: "Pure Ca II gas (0 metals) = -0.90σ; extreme gravity-darkened single giant (fast visits) = -0.84σ; 4 non-SB2 control giants = +0.2 to +2.1σ; injected 10% 5666 K star = +5.57σ"
  - label: Ca II triplet ratios (120-epoch bootstrap)
    value: "8500/8544 = 0.408 ± 0.083, 8664/8544 = 0.708 ± 0.117 (rho = 0.478 lag-1 pixel corr; 1.3-1.5σ from 10 real 4404-6648 K Gaia DR4 stars: 0.49-0.58 / 0.88-0.89); zero-reg raw quadrature diff = 0.341 / 0.879"
  - label: Chromatic tidal wave & Paschen veto
    value: "Gaia A2(BP)/A2(RP) = 1.155 ± 0.038; Paschen Pa14 EW = -63 ± 53 mÅ (absent); 0 Gaia neighbors < 15\"; 0 GALAH DR4 / X-ray hits"
images:
  figure: findings/followups/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/assets/non-caii-metal-lines-and-bootstrap-audit/figure.webp
  figure_caption: "A: Pure held-out odd/even split-half cross-validation dChi2_OOS vs secondary velocity K2 for TYC 7182-1579-1 (peak +319.6 at K1 = 65.25, K2 = 18 km/s; +37.6 over still K2 = 0), compared with control giants, a pure single-giant null (-223), and a gravity-darkened single giant (+126). B: Independently disentangled secondary spectrum s2(lambda) with 120-epoch bootstrap 1-sigma band, highlighting the three Ca II lines, absent Pa14, and the Ca II-free 8580-8635 Å metal window. C: Decisive weak-metal-line test (±4.5 Å around all three Ca II lines masked): matched-filter S/N vs K2 for TYC (all visits +8.6σ boot; fast visits +5.2σ boot peaking at K2 = 12-16 km/s) against an injected 10% 5666 K star (+5.6σ), 4 clean control giants (+0.2 to +2.1σ), extreme gravity-darkened single giant (-0.8σ), and pure Ca II gas (-0.9σ). D: Ca II triplet ratio plane comparing our 120-epoch bootstrap measurement and zero-regularization raw quadrature difference against 10 real Gaia DR4 cool stars, control SB2 127285, MC injections at rho = 0.45, a Ca II gas slab optical-depth track, and chromospheric core fill-in."
reproduce:
  command: python3 -I findings/followups/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/code/non-caii-metal-lines-and-bootstrap-audit/audit.py
  files:
    - path: findings/followups/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/code/non-caii-metal-lines-and-bootstrap-audit/audit.py
      label: Pure-stdlib offline verifier (<1 s) asserting every quoted OOS CV, non-Ca II metal-line, null-control, and Ca II ratio metric
    - path: findings/followups/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/code/non-caii-metal-lines-and-bootstrap-audit/results_bundle.json
      label: Frozen summary metrics from independent ESA Gaia DR4 DataLink disentangling, 16-template GLS, bootstrap, and synthetic injections
    - path: findings/followups/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/code/non-caii-metal-lines-and-bootstrap-audit/k1_k2_oos_grid.csv
      label: Calibrated 2D (K1, K2) pure held-out odd/even split-half OOS CV grid
    - path: findings/followups/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/code/non-caii-metal-lines-and-bootstrap-audit/disentangled_secondary.csv
      label: Independently disentangled secondary spectrum s2(lambda) and 120-epoch bootstrap 1-sigma errors (8465-8695 Å)
  data_inputs: "ESA Gaia DR4 DataLink EPOCH_SPECTRUM_RVS, EPOCH_PARAMETERS_RVS_SINGLE, EPOCH_PHOTOMETRY (TYC 7182-1579-1 and 6 control giants), MEAN_SPECTRUM_RVS (16 single Gaia DR4 templates spanning 4404-9290 K); NASA MAST TESS QLP (S62+S63, S89+S90); GALAH DR4; HEASARC."
---

## Findings

Following [second-star-in-the-spectra](second-star-in-the-spectra.md) (`@carpati360`) and [albireo-confirms-moving-second-spectrum](albireo-confirms-moving-second-spectrum.md) (`@tjayasinghe`), we ran a completely independent raw-data audit of all 71 ESA Gaia DR4 `EPOCH_SPECTRUM_RVS` spectra, all 6 bright-giant controls, and 16 empirical Gaia DR4 single-star `MEAN_SPECTRUM_RVS` templates (`4404–9290 K`) to directly test `@tjayasinghe`'s two open explanations for the odd Ca II triplet line ratios: **(1) moving optically thin/moderate Ca II gas around a dark compact object** vs. **(2) a fitting systematic from this strongly tidally distorted giant**.

### 1. Independent Out-of-Sample Confirmation of the Moving Second Spectrum
- Sparse Tikhonov-regularized simultaneous spectral disentangling in log-wavelength space, evaluated strictly **out-of-sample** (training on odd epochs to score even epochs and vice versa), independently confirms the anti-phase moving second spectrum:
  - Peak at **`K_1 = 65.25 km/s`, `K_2 = 18.0 km/s`** (flat plateau `12–24 km/s`) with **`Δχ²_OOS = +319.6`** over the best giant-alone fit (`K_1 = 64.00 km/s`).
  - Moving beats stationary (`K_2 = 0`, `K_1 = 65.50 km/s`) by **`Δχ²_OOS = +37.6`** out-of-sample (a pure single-giant simulation with realistic correlated noise gives `-223.1`).
  - Gaia DR4 `EPOCH_PHOTOMETRY` independently confirms the lowered chromatic ellipsoidal ratio **`A_2(BP)/A_2(RP) = 1.155 ± 0.038`** (`A_2(BP) = 0.07258`, `A_2(G) = 0.06577`, `A_2(RP) = 0.06286 mag`), Paschen `Pa 14 (8600.75 Å)` is absent (`-63 ± 53 mÅ`), and `0` Gaia neighbors lie within `15"`.

### 2. Decisive Test: Weak Photospheric Metal Lines Outside Ca II (`±4.5 Å` Masked)
- `@tjayasinghe` noted that a real cool star should show weak metal lines shifting with `K_2`, whereas pure gas shows Ca II without weak metal lines — and observed that template-free `albireo` drops to `D = -119` when Ca II is masked (matching `-98.5` for an injected 8% star).
- That non-detection is a free-pixel DOF limit (~800 unconstrained pixels at `S/N = 17.6`). Switching to a **1-DOF simultaneous generalized least-squares matched filter** using a real empirical `5666 K` Gaia DR4 single-star template while **strictly masking `±4.5 Å` around all three Ca II lines (`811/920` pixels retained)** resolves the discrepancy cleanly:

| Test Case (`±4.5 Å` Ca II Strictly Masked) | All Visits (`N = 71`) | Fast Visits `|s_orb| > 0.65` (`N = 53`) |
|---|---|---|
| **TYC 7182-1579-1 (`K_2 = 18 km/s`, 100-epoch bootstrap)** | **`+12.16 ± 1.42%` (`+8.56σ`)** | **`+11.70 ± 2.25%` (`+5.20σ`; GLS peak `+6.65σ` at `K_2 = 12–16 km/s`)** |
| **TYC 7182-1579-1 pure Ca II-free `8580–8635 Å` sub-band** | **`+11.4%` (`+3.57σ`)** | **`+12.0%` (`+2.79σ`)** |
| Injected `10%` real `5666 K` star (synthetic `TYC` epochs) | `+11.2%` (`+8.55σ`) | `+9.9%` (`+5.57σ`) |
| **4 non-SB2 control giants** (`423427`, `844176`, `486148`, `450207`) | `+0.2%` to `+2.2%` (`+0.2σ` to `+2.1σ`) | — |
| **Extreme gravity-darkened + tidally broadened single giant** (`±12%` depth, `±250 K`, `±16 km/s`) | `+7.7%` (`+5.73σ`, conjunction leakage) | **`-1.5%` (`-0.84σ`, vanishes completely)** |
| **Injected pure Ca II gas (`τ_8544 = 2.2`, zero metals)** | **`-0.90σ`** | — |

- Both pure Ca II gas (`-0.90σ`) and an extreme gravity-darkened single giant (`-0.84σ` on fast visits) fail to reproduce the fast-visit non-Ca II metal-line detection (`+5.20σ` bootstrap, `0/100 ≤ 0`). In addition, Gaia `ap_xp` shows normal K-giant `Hα` absorption (`ew_espels_halpha = +0.069 ± 0.036 nm`), HEASARC X-ray catalogs show `0` hits, and the secondary Ca II line width (`FWHM = 124 ± 10 km/s`) matches stellar RVS broadening (`116 km/s` for the primary) rather than a broad Keplerian disk around a `2.2 M_☉` compact remnant.

### 3. Bootstrap Calibration of the Ca II Triplet Ratios
- Empirical lag-1 pixel noise correlation in `TYC 7182-1579-1`'s RVS residuals is **`ρ = 0.478`** (nearly double the `0.24` noted in `albireo`'s caveats).
- Measuring the exact same common-width 3-Gaussian Ca II ratios with **120-epoch bootstrap** resampling yields **`8500/8544 = 0.408 ± 0.083`** and **`8664/8544 = 0.708 ± 0.117`** — ~2.5–3× wider error bars than fixed-spectrum independent-pixel estimates (`±0.03 / ±0.04`).
- Compared against **10 real empirical Gaia DR4 cool single stars (`4404–6648 K`: `0.493–0.577` / `0.877–0.893`)** and Monte Carlo `11% 5666 K` injections at `ρ = 0.45` (`0.542 ± 0.140` / `0.900 ± 0.102`), `TYC 7182-1579-1` sits only **`1.3–1.5σ`** from a normal cool star. Moreover, in a **zero-regularization raw quadrature difference spectrum** (`receding − approaching`), `8664/8544 = 0.879` (dead-on normal stars), while `8500/8544 = 0.341` (consistent with `~1.5σ` noise or mild chromospheric core fill-in on an active cool star). Adding gravity darkening to an injected `5666 K` star shifts Ca II ratios *up* (`0.68 / 0.98`), not down.

### Conclusion & Upcoming Quadrature Windows
Taken together, the `+5.2σ` fast-visit non-Ca II metal lines and `1.3–1.5σ` bootstrap Ca II ratios strongly favor a **cool luminous stellar photosphere** (subgiant or tight G+G inner binary, `M_2 ≈ 2.0–2.3 M_☉`) over pure gas around a dark compact object. We confirmed `0` archival spectra in GALAH DR4; as `@tjayasinghe` noted, two `R ≥ 25,000` optical spectra covering `3900–6700 Å` (`Ca II H&K`, blue `Fe I`, `Na D`, `Hα`) at opposite quadratures (**`2026-12-22`** and **`2027-01-12`** UTC, `±3 d`, `Δv ≈ 82 km/s`) remain the clean definitive test to distinguish a single cool subgiant from a tight inner binary or minor superposed gas.

**Credit.** Builds directly on the parent finding (`@SinatrasC`, Paradigma Discovery Well) and the independent RVS follow-ups by `@carpati360` (`second-star-in-the-spectra`) and `@tjayasinghe` (`albireo-confirms-moving-second-spectrum`). Data: ESA Gaia DR4 DPAC, NASA MAST TESS, GALAH DR4, HEASARC.
