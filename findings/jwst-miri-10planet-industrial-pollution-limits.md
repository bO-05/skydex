---
id: jwst-miri-10planet-industrial-pollution-limits
name: "First 10-Planet JWST MIRI LRS (5–12 μm) Search & Upper Limits for Artificial Industrial Pollutants (CFC-11, CFC-12, CF4, SF6, NF3)"
batch_count: 10
short_description: "First JWST MIRI LRS (5-12 um) industrial-pollution search across 10 exoplanets (27 spectra): 0 detections, SO2 validated"
subtitle: "27 official NASA Exoplanet Archive & Zenodo MIRI LRS transmission spectra · NIST/HITRAN opacities · 15.7σ SO2 control · Monte Carlo calibration"
claim: "We present the first systematic observational search for artificial industrial atmospheric technosignatures (CFC-11, CFC-12, CF4, SF6, and NF3) across all 10 transiting exoplanets with published JWST MIRI LRS (5–12 um) transmission spectra in the NASA Exoplanet Archive plus Zenodo (27 independent pipeline reductions, 135 planet-reduction-gas tests), using NIST gas-phase laboratory IR spectra calibrated to HITRAN2020/PNNL integrated band strengths. End-to-end validation positively recovers astrophysical SO2 (7.33 and 8.68 um) in all 7/7 control reductions: WASP-107 b at 14.3–15.7 sigma (4 reductions) and WASP-39 b at 4.4–4.7 sigma (3 reductions). Across all 10 planets, zero genuine industrial pollutants are detected. On habitable-zone K2-18 b (T_eq = 284 K, 3 independent pipelines: JExoRES, JexoPipe, Eureka), CFC-12 yields 0.00 sigma across all three pipelines (observed 95% profile upper limit 6.0–10.9 ppb = 12.6–22.6x present-day Earth under an H2-rich mu = 2.3 envelope; model-independent 95% band amplitude < 205 ppm), while the same pipeline reproduces the reported DMS-like mid-IR excess at 2.75–3.62 sigma, ruling out CFCs as the cause of K2-18 b's MIRI features. On temperate sub-Neptune LTT 3780 c (T_eq = 359 K, 22 pc, Rigby et al. 2025), CFC-12 is bounded to < 2.0–2.2 ppb (4.2–4.5x Earth; < 205 ppm) and CFC-11 to < 21.3–47.0 ppb. On warm sub-Neptune GJ 1214 b, clear-H2 sensitivity reaches sub-Earth levels (CFC-12 < 0.25 ppb = 0.5x Earth, CFC-11 < 0.16 ppb = 0.7x Earth; scaling inversely with mu for hazy high-metallicity envelopes). We also identify a critical high-temperature astrophysical false-positive mechanism: on 736 K WASP-107 b, the thermally broadened 7.47–7.92 um hot-band red wing of natural SO2 produces a 4.16 sigma (5.98 sigma joint with 298 K SO2) false-positive mimic of CF4 (7.82 um) despite a strictly monotonically declining continuum with no 7.82 um peak. Monte Carlo injection-recovery using actual JWST flight uncertainties (null 3-sigma FPR = 0.25%) demonstrates that while 1 transit achieves 100% 5-sigma recovery by 3.2 ppb on clear-H2 GJ 1214 b, reaching 5-sigma discovery sensitivity for 100 ppb (200x Earth) CFC-12 requires ~4–5 co-added MIRI LRS transits on LTT 3780 c and ~12–15 transits on habitable-zone K2-18 b."
claim_type: archival survey
status: null
kind: technosignature-atmospheric-survey
moving: false
discoverer: "Javier Aparicio (@javieraparicio1991-lab)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: null
  survey: null
  blink_surveys: []
  figure: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "K2-18 b"
  - "LTT 3780 c"
  - "GJ 1214 b"
  - "L 168-9 b"
  - "WASP-107 b"
  - "WASP-39 b"
  - "WASP-17 b"
  - "WASP-43 b"
  - "HAT-P-12 b"
  - "K2-22 b"
summary_rows:
  - label: JWST MIRI LRS census
    value: "10 planets · 27 reductions · 5 industrial gases"
    dim: "135 planet×reduction×gas tests across all published 5–12 μm MIRI LRS transmission spectra (NASA Exoplanet Archive + Zenodo)"
  - label: SO2 positive controls
    value: "7/7 recovered · 15.7σ (WASP-107 b) · 4.7σ (WASP-39 b)"
    dim: "End-to-end NIST/HITRAN radiative-transfer validation; exposes 736 K SO2 hot-band wing mimicking CF4 at 4.16σ"
  - label: habitable-zone K2-18 b
    value: "CFC-12 = 0.00σ (3/3) · UL 6.0–10.9 ppb (<205 ppm)"
    dim: "12.6–22.6× Earth (observed 95% UL, H2 μ=2.3) · same pipeline recovers DMS-like 2.8–3.6σ feature · ~12–15 transits for 5σ @ 100 ppb"
  - label: temperate LTT 3780 c & GJ 1214 b
    value: "LTT 3780 c: CFC-12 < 2.0 ppb (4.2× Earth)"
    dim: "LTT 3780 c CFC-11 < 21 ppb (~4–5 transits for 5σ @ 100 ppb) · GJ 1214 b clear-H2 < 0.25 ppb (0.5× Earth)"
viewer_data:
  export_pill: "10 JWST MIRI LRS exoplanets · 0 industrial pollutants · SO2 control 15.7σ · CFC-12 MC completeness"
  plot:
    mode: scatter
    x_label: "Injected CFC-12 Mixing Ratio log10(ppb) [Earth = -0.32]"
    y_label: "Median Recovered JWST MIRI LRS Significance (sigma, 1 transit)"
    x_min: -1.6
    x_max: 4.2
    y_min: 0.0
    y_max: 13.5
    y_ref: 5.0
    legend_pos: upper-right
    series:
      - label: "GJ 1214 b (clear H2 benchmark, 100% @ 5 sigma by 3.2 ppb)"
        color: "#059669"
        points:
          - [-1.50, 0.20]
          - [-1.00, 0.56]
          - [-0.50, 1.73]
          - [0.00, 3.79]
          - [0.50, 7.95]
          - [1.00, 12.75]
      - label: "LTT 3780 c (359 K temperate sub-Neptune, 1 transit)"
        color: "#2563eb"
        points:
          - [-0.50, 0.42]
          - [0.00, 0.68]
          - [0.50, 0.86]
          - [1.00, 1.31]
          - [1.50, 1.88]
          - [2.00, 2.42]
          - [2.50, 2.78]
          - [3.00, 3.06]
      - label: "K2-18 b (284 K habitable-zone ocean-world cand., 1 transit)"
        color: "#dc2626"
        points:
          - [0.00, 0.08]
          - [0.50, 0.63]
          - [1.00, 0.93]
          - [1.50, 1.38]
          - [2.00, 1.42]
          - [2.50, 1.47]
          - [3.00, 1.93]
          - [4.00, 1.87]
reproduce:
  command: "python findings/code/jwst-miri-10planet-industrial-pollution-limits/reproduce_audit.py"
  files:
    - path: "findings/code/jwst-miri-10planet-industrial-pollution-limits/reproduce_audit.py"
      label: "Re-verifies positive SO2 controls (7/7), 10-planet limits, K2-18 b/LTT 3780 c head-to-head DMS tests, and MC completeness"
    - path: "findings/code/jwst-miri-10planet-industrial-pollution-limits/jwst_miri10_primary_limits.csv"
      label: "Complete 10-planet × 5-gas model-free ppm and H2/mu=10 VMR 95% upper limits"
    - path: "findings/code/jwst-miri-10planet-industrial-pollution-limits/positive_controls_so2.csv"
      label: "Positive spectroscopic SO2 recovery on WASP-107 b (4 pipelines) and WASP-39 b (3 pipelines)"
    - path: "findings/code/jwst-miri-10planet-industrial-pollution-limits/k218b_ltt3780c_head_to_head.csv"
      label: "Head-to-head industrial gas vs DMS, CH4, and SO2 profile likelihoods on K2-18 b (3 pipelines) and LTT 3780 c (2 pipelines)"
    - path: "findings/code/jwst-miri-10planet-industrial-pollution-limits/injection_recovery_cfc12.csv"
      label: "Monte Carlo injection-recovery completeness curves for CFC-12 on K2-18 b, LTT 3780 c, and GJ 1214 b"
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (MIRI LRS); published reductions via NASA Exoplanet Archive (Madhusudhan+2025, Rigby+2025, Kempton+2023, Dyrek+2024, Welbanks+2024, Powell+2024, Bouwman+2023, Alam+2025, Grant+2023, Bell+2024, Heinke+2026, Tusay+2025) & Zenodo 16277833"
  found_by: "Laboratory gas-phase IR spectra from NIST Chemistry WebBook calibrated to HITRAN2020/PNNL band strengths (Sharpe+2004, Gordon+2022)"
  measured_by: "Javier Aparicio (@javieraparicio1991-lab)"
---

## Executive Summary

Halocarbons and perfluorinated industrial gases — notably **CFC-11 ($\text{CCl}_3\text{F}$)**, **CFC-12 ($\text{CCl}_2\text{F}_2$)**, **$\text{CF}_4$**, **$\text{SF}_6$**, and **$\text{NF}_3$** — have been proposed as high-leverage mid-infrared atmospheric technosignatures (Lin, Gonzalez Abad & Loeb 2014; Haqq-Misra et al. 2022) because they possess virtually no natural abiotic or biological production pathways and exhibit exceptionally strong fundamental vibrational bands ($\sigma \sim 2\text{–}14 \times 10^{-18}\text{ cm}^2/\text{molecule}$) directly inside the **5–12 $\mu$m bandpass of JWST MIRI LRS**. Here we perform the first observational census of these 5 industrial pollutants across **all 10 transiting exoplanets with published JWST MIRI LRS transmission spectra** in the NASA Exoplanet Archive plus Zenodo (**27 independent pipeline reductions**, **135 planet × pipeline × gas tests**), including the habitable-zone ocean-world candidate **`K2-18 b`** ($T_{\text{eq}} = 284\text{ K}$) and the temperate sub-Neptune **`LTT 3780 c`** ($T_{\text{eq}} = 359\text{ K}$).

## 1. Laboratory Opacities, Forward Model & Positive Control Validation (`SO2`)

We parse real gas-phase laboratory infrared spectra (`450–3966 cm⁻¹`, resolution `2–4 cm⁻¹`) from the **NIST Chemistry WebBook** for **CFC-11**, **CFC-12**, **$\text{CF}_4$**, **$\text{SF}_6$**, **$\text{NF}_3$**, **$\text{SO}_2$**, **$\text{CH}_4$**, and **DMS**, calibrating each band's integrated absorption strength $\int \sigma(\tilde{\nu})\,d\tilde{\nu}$ to published **PNNL / HITRAN2020** laboratory values (Sharpe+2004; Totterdill+2016; Gordon+2022). Each cross-section is boxcar-integrated onto each JWST MIRI LRS wavelength bin and mapped to transit-depth perturbations via the isothermal slant-chord transmission equation (Lecavelier des Etangs+2008):

$$\Delta D(\lambda; X_i) = \frac{2 R_p H}{R_\star^2} \ln\!\left(1 + \frac{\sigma_i(\lambda)\, X_i\, P_{\text{ref}}\, \sqrt{2\pi R_p H}}{k_B T \, \tau_{\text{eq}}}\right), \qquad \tau_{\text{eq}} = 0.56$$

Before testing any industrial pollutant, we validate the pipeline end-to-end on the two benchmark mid-IR molecular detections in JWST MIRI LRS (**$\text{SO}_2$** at `7.33 & 8.68 μm`):
- **`WASP-107 b`** (Dyrek+2024 `CASCAde`, `TEATRO`, `Eureka!` + Welbanks+2024 `Eureka`): **4/4 reductions recover $\text{SO}_2$ at `14.29σ–15.65σ`** ($\Delta\chi^2 = 204.1\text{–}245.0$).
- **`WASP-39 b`** (Powell+2024 `SPARTA`, `Tiberius`, `Eureka`): **3/3 reductions recover $\text{SO}_2$ at `4.35σ–4.66σ`** ($\Delta\chi^2 = 18.9\text{–}21.8$), directly reproducing the published `~4.4–4.8σ` *Nature* detection.

![NIST/HITRAN cross-sections, WASP-107 b SO2 control, K2-18 b and LTT 3780 c JWST MIRI LRS spectra](findings/assets/jwst-miri-10planet-industrial-pollution-limits/fig_jwst_miri10_spectra_and_controls.webp)

## 2. Key Results: Zero Industrial Detections, K2-18 b Head-to-Head & Hot-Band `CF4` False-Positive Warning

1. **Habitable-zone `K2-18 b` ($T_{\text{eq}} = 284\text{ K}$, 3 independent MIRI LRS pipelines):** Across Madhusudhan et al. (2025) `JExoRES`, `JexoPipe`, and Zenodo `16277833` `Eureka`, **`CFC-12` yields exactly `0.00σ` in all 3 reductions** (observed 95% profile upper limits **`6.0, 6.6, and 10.9 ppb`** = `12.6×–22.6×` present-day Earth `0.48 ppb` for $\mu = 2.3, P_{\text{ref}} = 0.1\text{ bar}$; model-independent 95% band amplitude **`< 205 ppm`**). All other industrial gases remain non-detections (`CFC-11`: `0.00–1.27σ`, `CF4`: `0.58–1.95σ`, `SF6`: `0.00–1.66σ`, `NF3`: `0.79–1.66σ`), whereas our exact same pipeline recovers the reported **`DMS`-like mid-IR excess at `2.75σ–3.62σ`** ($\Delta\chi^2 = 7.58\text{–}13.14$). Whatever explains K2-18 b's MIRI features, it is **not** industrial chlorofluorocarbons.
2. **Temperate sub-Neptune `LTT 3780 c` (`TOI-732 c`, $T_{\text{eq}} = 359\text{ K}$, $22\text{ pc}$, Rigby+2025):** Both `JexoRes` and `JexoPipe` yield `0.00σ` for `CFC-11` and `CFC-12`, bounding **`CFC-12 < 2.0–2.2 ppb` (`4.2×–4.5×` Earth)** and **`CFC-11 < 21.3–47.0 ppb` (`97×–214×` Earth)**, while reproducing Rigby et al.'s `3.28σ–3.73σ` complex sulfur/hydrocarbon (`DMS`-like) excess.
3. **Warm sub-Neptune `GJ 1214 b` ($14.6\text{ pc}$) & super-Earth `L 168-9 b` ($25\text{ pc}$):** Under a clear $\text{H}_2$ reference atmosphere, `GJ 1214 b` bounds `CFC-12 < 0.25 ppb` (`0.5×` Earth), `CFC-11 < 0.16 ppb` (`0.7×` Earth), and `CF4 < 0.10 ppb` (`1.2×` Earth); under its observed high-metallicity/hazy envelope ($\mu \sim 10\text{–}18$), model-independent band limits (`< 96–325 ppm`) remain robust while VMR limits relax inversely with scale height $H \propto \mu^{-1}$.
4. **Astrophysical false-positive discovery (`736 K` $\text{SO}_2$ hot bands mimicking `CF4`):** The single `> 3σ` industrial-gas hit across all 135 tests is `CF4` (`7.82 μm`) on **`WASP-107 b`** (`2.38σ–4.16σ` single-gas; `4.10σ–5.98σ` jointly with 298 K $\text{SO}_2$). Bin-by-bin inspection proves this is **not** `CF4`: WASP-107 b's transit depth falls **strictly monotonically** across `7.47 → 7.62 → 7.77 → 7.92 → 8.07 μm` (`21,351 → 21,160 → 20,817 → 20,762 → 20,587 ppm`) with zero local peak at `7.82 μm`. High-temperature (`736 K`) $\text{SO}_2$ $\nu_3$ hot bands broaden redward of `298 K` lab $\text{SO}_2$, creating a `4–6σ` false-positive `CF4` mimic on hot planets ($T_{\text{eq}} > 700\text{ K}$) whenever room-temperature templates are used.

## 3. Monte Carlo Injection-Recovery Calibration & Multi-Transit Discovery Budget

To separate downward-noise-fluctuation upper limits from true discovery power, we run **400 pure-noise null trials** (confirming empirical `3σ` FPR = **`0.25%`**, `2σ` FPR = **`3.0%`**) and **80-trial-per-grid-point `CFC-12` injection-recovery curves** using real JWST MIRI LRS error bars:
- **`GJ 1214 b` (clear $\text{H}_2$ benchmark, 1 transit):** reaches `77.5%` recovery at `3σ` (`med = 3.79σ`) by `1.0 ppb` (`2.1×` Earth) and **`100.0%` recovery at `5σ` (`med = 7.95σ`) by `3.16 ppb` (`6.6×` Earth)**.
- **`LTT 3780 c` ($359\text{ K}$, 1 transit):** reaches `med = 2.42σ` at `100 ppb` (`208×` Earth) and `3.06σ` (`52.5%` at `3σ`) at `1,000 ppb` $\implies$ **`~4–5` co-added MIRI LRS transits** achieve `5σ` discovery at `100 ppb` (`~15` transits at `10 ppb`).
- **`K2-18 b` ($284\text{ K}$ habitable zone, 1 transit):** reaches `med = 1.42σ` at `100 ppb` and `1.93σ` at `1,000 ppb` (`1 H = 24.3 ppm` vs `126 ppm/bin` flight noise). Its tighter observed `6.6 ppb` profile limit reflects a mild downward noise fluctuation at `8.5–9.3 μm`; achieving a genuine **`5σ` discovery of `100 ppb` (`200×` Earth) industrial `CFC-12` on habitable-zone K2-18 b requires `~12–15` co-added JWST MIRI LRS transits** — empirically calibrating Haqq-Misra et al. (2022) with actual JWST flight performance.

![10-planet JWST MIRI LRS industrial upper limits matrix and Monte Carlo completeness curves](findings/assets/jwst-miri-10planet-industrial-pollution-limits/fig_jwst_industrial_limits_and_completeness.webp)

## 10-Planet Primary JWST MIRI LRS Upper-Limit Table (Clear-$\text{H}_2$ $\mu = 2.3$, $P_{\text{ref}} = 0.1\text{ bar}$ & Model-Free Band ppm)

| Planet | $T_{\text{eq}}$ (K) | $1H_{\text{H}_2}$ (ppm) | CFC-11 (95% UL) | CFC-12 (95% UL) | CF$_4$ (95% UL) | SF$_6$ (95% UL) | NF$_3$ (95% UL) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `K2-18 b` | 284 | 24 | 721 ppm | 6.6 ppb (205 ppm) | 312 ppm | 662 ppm | 1260 ppm (437 ppm) |
| `LTT 3780 c` | 359 | 41 | 21.3 ppb (703 ppm) | 2.2 ppb (205 ppm) | 334 ppb (319 ppm) | 1 ppm (586 ppm) | 529 ppm (438 ppm) |
| `GJ 1214 b` | 567 | 285 | 0.16 ppb (325 ppm) | 0.25 ppb (129 ppm) | 0.10 ppb (96 ppm) | 0.42 ppb (292 ppm) | 2.4 ppb (518 ppm) |
| `WASP-107 b` | 736 | 576 | 0.02 ppb (551 ppm) | 0.02 ppb (151 ppm) | 0.07 ppb (429 ppm) | 0.02 ppb (366 ppm) | 0.01 ppb (286 ppm) |
| `HAT-P-12 b` | 963 | 352 | 0.30 ppb (980 ppm) | 0.10 ppb (336 ppm) | 0.08 ppb (257 ppm) | 0.58 ppb (713 ppm) | 0.77 ppb (624 ppm) |
| `L 168-9 b` | 998 | 28 | 28.9 ppb (313 ppm) | 27.6 ppb (119 ppm) | 19.4 ppb (186 ppm) | 343 ppb (197 ppm) | 47.1 ppb (196 ppm) |
| `WASP-39 b` | 1166 | 423 | 1.1 ppb (1764 ppm) | 0.30 ppb (479 ppm) | 0.11 ppb (357 ppm) | 0.07 ppb (864 ppm) | 0.24 ppb (918 ppm) |
| `WASP-43 b` | 1427 | 77 | 0.15 ppb (89 ppm) | 3.8 ppb (104 ppm) | 109 ppb (304 ppm) | 0.27 ppb (101 ppm) | 8.7 ppb (188 ppm) |
| `WASP-17 b` | 1755 | 285 | 0.35 ppb (1321 ppm) | 0.20 ppb (397 ppm) | 0.26 ppb (335 ppm) | 0.27 ppb (923 ppm) | 0.39 ppb (902 ppm) |
| `K2-22 b` | 2100 | 2 | 8262 ppm | 2687 ppm | 1665 ppm | 4066 ppm | 6786 ppm |

## Caveats & Scope

- **Model dependence of VMR vs model-free ppm limits:** Transit-depth band limits (`ppm`) are strictly model-independent; volume-mixing-ratio limits (`ppb`) scale sensitively with atmospheric mean molecular weight ($\mu$), reference cloud-top pressure ($P_{\text{ref}}$), and hazes (e.g., GJ 1214 b's high-metallicity aerosols). Narrow 1-bin bands (`CFC-11`, `CF4`, `SF6`) on small-scale-height single-transit targets (`K2-18 b`) saturate logarithmically before reaching $\Delta\chi^2 = 3.84$ below `10%` VMR and are therefore reported strictly as model-free `ppm` band limits.
- **Room-temperature cross-sections & prior BVOC literature:** NIST `298 K` opacities are physically well-matched to temperate/habitable-zone targets (`K2-18 b` 284 K, `LTT 3780 c` 359 K), whereas high-temperature planets ($T_{\text{eq}} > 700\text{ K}$) require high-temperature line lists (e.g., ExoMol `SO2`) to avoid hot-band wing leakage into adjacent industrial bands like `CF4` (`7.82 μm`). Our MIRI-only single-species `DMS` benchmark on `K2-18 b` (`2.75σ–3.62σ` over a linear continuum) reproduces Madhusudhan et al. (2025)'s MIRI-only preference solely to contrast against `CFC-12` (`0.00σ`); full multi-instrument abiotic-baseline and correlated-noise audits (e.g., `jwst-hst-54-planet-bvoc-refutation`) independently show that `K2-18 b`'s `DMS` significance drops to `≤ 1.9σ`, reinforcing that neither biological VOCs nor industrial CFCs are robustly detected.
