---
id: snia-host-models-hubble-tension-audit
name: "Cross-Survey Competing-Model Audit of SN Ia Host Systematics and the Hubble Tension"
short_description: "Dual-origin SN Ia host law wins 7/8 cross-survey tests (4,625 SNe Ia), yet bounds SH0ES ΔH0 to −0.01 ± 0.11 km/s/Mpc"
claim: "Across 4,625 strictly disjoint Type Ia supernovae from Pantheon+SH0ES, DES-SN5YR (Dovekie), and ZTF SN Ia DR2, a dual-origin standardization model combining host-dependent dust R_V and red scatter with a +0.0327 ± 0.0056 mag (+5.84σ) dust-free blue (c < 0) step wins 7/8 zero-overlap cross-survey held-out tests (ΣΔ2lnL = +1,593.3 vs +1,513.0 for pure dust and +319.0 for pure mass step). Propagating every competing model through the official 1701×1701 Pantheon+SH0ES STAT+SYS covariance yields ΔH0 = −0.006 ± 0.108 km/s/Mpc under the winning model (maximal worst-case 100%-star-forming local-age bound −1.05 km/s/Mpc), ruling out Rung-2/3 SN Ia host standardization as the driver of the ~6.2 km/s/Mpc Hubble tension."
claim_type: null-result
status: candidate
kind: hubble-tension-snia-audit
hunt: resolve-hubble-tension
moving: false
label: "Pantheon+SH0ES × DES-SN5YR × ZTF DR2"
uat:
  - "Type Ia supernovae"
  - "Hubble constant"
  - "Interstellar dust extinction"
  - "Standard candles"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"
viewer: figure
images:
  cutout: null
  figure: "findings/assets/snia-host-models-hubble-tension-audit/figure.webp"
  figure_caption: "Four-panel competing-model audit across 4,625 disjoint SNe Ia (Pantheon+SH0ES, DES-SN5YR Dovekie, ZTF DR2): (A) summed zero-overlap held-out Δ(2 ln L_OOS) across 8 cross-survey pairs; (B) host-mass step vs SALT color c proving a +5.84σ blue dust-free step atop a steeper red-SN dust slope; (C) full-covariance SH0ES H0 immunity across all models, blind transfers, and worst-case local-age bounds; (D) 180-world blind synthetic identifiability and calibration-impostor confusion matrix."
summary_rows:
  - label: "disjoint SN Ia sample"
    value: "4,625 SNe Ia (3 surveys)"
    dim: "Pantheon+ non-DES (1,223), DES-5YR non-P+ (1,353), ZTF DR2 (2,049)"
  - label: "OOS winning model"
    value: "H_dual_origin (7/8 pairs)"
    dim: "ΣΔ2lnL = +1,593.3 vs +1,513.0 pure dust, +319.0 mass step"
  - label: "dust-free blue step"
    value: "+0.0327 ± 0.0056 mag"
    dim: "+5.84σ at c < 0 (N = 2,678); +3.08σ at c < −0.05 (χ²_het = 0.11)"
  - label: "SH0ES full-cov ΔH0"
    value: "−0.006 ± 0.108 km/s/Mpc"
    dim: "H_dual_origin; max 100%-SF local-age bound −1.05 km/s/Mpc (<17% gap)"
reproduce:
  command: "python3 findings/code/snia-host-models-hubble-tension-audit/reproduce.py"
  files:
    - path: "findings/code/snia-host-models-hubble-tension-audit/reproduce.py"
      label: "Offline pure-stdlib verifier asserting OOS totals, 3-survey blue meta-analysis, full-cov SH0ES ΔH0 bounds, and 180-world confusion matrix"
    - path: "findings/code/snia-host-models-hubble-tension-audit/cross_survey_oos.csv"
      label: "Zero-overlap 8-pair cross-survey held-out Δ(2 ln L_OOS) matrix across all 8 competing and ablated models"
    - path: "findings/code/snia-host-models-hubble-tension-audit/shoes_h0_models.csv"
      label: "Full 1701×1701 STAT+SYS covariance SH0ES H0 and paired ΔH0 across models and blind DES/ZTF transfers"
    - path: "findings/code/snia-host-models-hubble-tension-audit/summary_tables.json"
      label: "Frozen parameter fits, 3-survey disjoint color-binned steps, local-environment checks, sensitivity tests, and 180-world confusion matrix"
  data_inputs: "Pantheon+SH0ES DataRelease (Pantheon+SH0ES.dat, Pantheon+SH0ES_STAT+SYS.cov); DES-SN5YR Dovekie (DES-Dovekie_Metadata.csv, IDSURVEY=10); ZTF SN Ia DR2 (ztfcosmo.in2p3.fr tables: snia_data.csv, globalhost_data.csv, localhost_data.csv)"
credit:
  observed_by: "Pantheon+SH0ES Consortium; Dark Energy Survey (DES-SN5YR Dovekie); Zwicky Transient Facility (ZTF SN Ia DR2)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
data:
  survey: "Pantheon+SH0ES; DES-SN5YR (Dovekie); ZTF SN Ia DR2"
  release: "Brout et al. 2022; DES Collaboration 2025 Dovekie; Rigault et al. 2025 ZTF DR2"
  usage_rules: "Public archival catalogs only"
known_check:
  date: "2026-12-18"
  sources:
    - "Skydex resolve-hubble-tension hunt index (4 existing findings: J1931-1653, Gaia DR4 9 quasar time delays, Gaia DR4 Cepheid/Mira Rung-1 audit, Gaia DR4 bright-ZP SH0ES audit)"
    - "Primary literature: Brout & Scolnic (2021), Brout et al. (2022), Riess et al. (2022), DES Collaboration (2024/2025 Dovekie), Rigault et al. (2020, 2025), Nicolas et al. (2021)"
  result: "Zero overlap with existing Skydex resolve-hubble-tension submissions (all 4 test Rung-1 Gaia parallaxes or quasar time delays). Prior literature studied individual surveys in-sample; this audit performs the first zero-overlap 3-survey held-out competing-model benchmark (Pantheon+ × DES-Dovekie × ZTF DR2) with explicit scatter/slope ablations, 180-world synthetic identifiability calibration, and full-covariance SH0ES ΔH0 propagation."
reported_to: "not yet"
---

## Evidence

We test whether Rung-2/3 Type Ia supernova (SN Ia) host-galaxy standardization systematics can account for the ~5σ Hubble tension across three independent public cosmology releases: **Pantheon+SH0ES** (`N = 1,371` Hubble-flow SNe at `z_HD > 0.023`, `76` SH0ES Cepheid-calibrator light curves in `42` hosts, and the official `1701×1701` `STAT+SYS` covariance), **DES-SN5YR Dovekie** (`IDSURVEY = 10`, `PROB_SNNV19 > 0.5`, `N = 1,501`), and **ZTF SN Ia DR2** (`sn_type = snia-cosmo`, `N = 2,049` converted to CMB frame via the Planck 2018 dipole, verified `< 10^-5` on shared Pantheon+ SNe; `N = 802` volume-limited at `z <= 0.06`). Because Pantheon+ `biasCor_m_b` embeds a `70.4 mmag` dust mass step, all models fit raw SALT2/SALT3 `(m_B, x_1, c)` observables with full per-SN covariances, excising `148` shared DES-3YR CIDs and `2` ZTF overlaps before cross-survey evaluation (`N = 4,625` disjoint SNe Ia).

We compare eight Gaussian MLE models with profiled scatter: `H_null` (linear Tripp), `H_mass_step` (constant `γ_M`), `H_scatter_only` (single `β` + red scatter `σ_red(c)`), `H_dust_mean_only` (`β_hi ≠ β_lo`, constant `σ`), `H_dust_RV` (`β_hi ≠ β_lo` + `σ_red(c)`, zero step at `c_0 = −0.08`), `H_age_stretch` (broken `α` + `P(old | x_1, M_*)`), `H_dual_origin` (`H_dust_RV` + intrinsic `γ_int`), and `H_joint_cal` (adding linear `β_z z c`).

## Measured

| Model | Summed OOS Δ(2 ln L) | P+ ΔH₀ (km/s/Mpc) | DES Blind ΔH₀ | ZTF Blind ΔH₀ | SH0ES H₀ (P+ fit) |
|---|---:|---:|---:|---:|---:|
| `H_null` | `+0.0` | `+0.000` | `+0.000` | `+0.000` | `74.09 ± 1.06` |
| `H_mass_step` | `+319.0` | `+0.064 ± 0.140` | `+0.102` | `+0.108` | `74.16 ± 1.06` |
| `H_age_stretch` | `+287.6` | `+0.248 ± 0.104` | `+0.410` | `+0.621` | `74.34 ± 1.06` |
| `H_dust_mean_only` | `+314.3` | — | — | — | — |
| `H_scatter_only` | `+1,261.6` | — | — | — | — |
| `H_dust_RV` | `+1,513.0` | `−0.049 ± 0.094` | `−0.035` | `−0.055` | `74.05 ± 1.06` |
| **`H_dual_origin`** | **`+1,593.3`** | **`−0.006 ± 0.108`** | **`+0.012`** | **`+0.033`** | **`74.09 ± 1.06`** |
| `H_joint_cal` | `+644.6` | `−0.025 ± 0.124` | `−0.066` | `−0.040` | `74.07 ± 1.06` |

- **Cross-survey OOS & ablation:** `H_dual_origin` beats pure `H_dust_RV` in **`7 / 8`** zero-overlap pairs (`+1,593.3` vs `+1,513.0`), with **`79.2%`** (`+1,261.6`) of OOS gain driven by red-SN dust scatter (`σ_blue ≈ 0.08–0.10` vs `σ_red ≈ 0.11–0.13 mag`). Linear `β_z` (`H_joint_cal`) overfits cross-survey (`−138.2` DES→ZTF, `−191.6` ZTF→DES).
- **Disjoint 3-survey blue step (`N = 4,625`):** Mass steps are `+0.0542 ± 0.0052 mag` (`+10.51σ`) overall, persist at **`+0.0327 ± 0.0056 mag` (`+5.84σ`, `χ²_het = 0.72`)** for blue `c < 0` (`N = 2,678`) and **`+0.0218 ± 0.0071 mag` (`+3.08σ`, `χ²_het = 0.11`)** for `c < −0.05` (`N = 1,567`), and triple to **`+0.1032 ± 0.0144 mag` (`+7.18σ`)** for red `c > +0.05`. Blue (`c < 0`) local tracers strengthen further: ZTF local `(g−z) >= 1` (`+0.0463 ± 0.0087 mag`, `+5.31σ`) and DES passive `log sSFR < −10.5` (`+0.0497 ± 0.0131 mag`, `+3.78σ`).
- **Full-covariance SH0ES `H_0`:** Under `Pantheon+SH0ES_STAT+SYS.cov` (`m_b_corr` `73.63 ± 1.05 km/s/Mpc`), `H_dual_origin` yields **`ΔH_0 = −0.006 ± 0.108 km/s/Mpc`** (blind DES/ZTF transfer: `+0.012` to `+0.106`). Model-free blue-only (`73.61 ± 1.15`), red-only (`74.20 ± 1.65`), high-mass (`74.20 ± 1.21`), and low-mass (`72.09 ± 1.54`) SH0ES subsets all remain above Planck (`67.4 ± 0.5`). Assuming 100% star-forming Cepheid hosts against DES sSFR (`22.2%`) or ZTF local-color (`47.1%`) passive fractions bounds the maximal downward shift to `−0.37` to `−0.74 km/s/Mpc` (dust-free) and **`−1.05 km/s/Mpc`** (full local step, `< 17%` of the `6.23 km/s/Mpc` gap).

## Inferred

SN Ia residuals obey a **dual-origin law**: an extrinsic host-`R_V` and red-scatter dichotomy (`Δβ ≈ −0.30` to `−0.47`) plus a `~0.025–0.050 mag` intrinsic progenitor/age step. Because SH0ES calibrators are more massive (`65.8%` vs `48.7%` at `log M_* >= 10`) and color-matched (`⟨c⟩ = −0.013` vs `−0.020`) to the Hubble flow, mass and dust corrections cancel (`ΔH_0 = −0.01 ± 0.11 km/s/Mpc`), excluding SN Ia host standardization as the cause of the Hubble tension.

## Confidence

Across `180` blind synthetic multi-survey worlds (`30` MC/truth), our `ΔAIC_OOS` selector recovers **`84.7%` (`127/150`)** of physical truths (`H_dual_origin` `28/30 = 93%`, `H_age_stretch` `30/30`, `H_dust_RV` `24/30`, `H_mass_step` `22/30`), with **`0/60`** dust/mass-step cross-confusion and **`0/30`** false `H_dual_origin` calls under `β_z` calibration-drift impostors (`26/30` rejected as `H_null`). Both `γ_int > 0` and `Δβ < −0.28` persist across `c_0 ∈ [−0.10, −0.06]` and `Ω_m ∈ [0.28, 0.35]`, and on real held-out DES-SN5YR `z >= 0.8` (`N = 119`), `H_dust_RV` (`+17.8`) and `H_dual_origin` (`+14.4`) beat `H_null` while `H_mass_step` (`−3.0`) fails.

## Left out

Joint refitting of the 42-host Rung-1 Cepheid anchor covariance (Riess et al. 2022 `73.04` vs `73.63 km/s/Mpc` from fixed `CEPH_DIST`) is omitted; paired `ΔH_0` contrasts cancel the anchor offset. Direct 2-kpc IFU sSFR inside SH0ES hosts is bounded via the 100%-SF limit.

## Open questions

**Falsifiable Roman HLTDS / Rubin LSST (`z > 0.8`) test:** `H_dual_origin` predicts a `+0.025–0.055 mag` mass step in blue (`c < −0.05`) SNe jumping to `+0.10–0.13 mag` (`~1.4×` wider scatter) at red `c > +0.10`, separating it from pure `H_dust_RV` (`+0.008–0.012 mag` at `c = −0.06`) and flat `H_mass_step`.

## Reproduce

Run `python3 findings/code/snia-host-models-hubble-tension-audit/reproduce.py` (pure stdlib, offline) to verify all OOS totals, blue meta-analysis, full-covariance `ΔH_0` bounds, 180-world confusion matrix, and DES `z >= 0.8` scores.

## Corrections

- **2026-12-18:** Initial release.
