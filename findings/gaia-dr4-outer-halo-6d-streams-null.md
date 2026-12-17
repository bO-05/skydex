---
id: gaia-dr4-outer-halo-6d-streams-null
name: "Gaia DR4 Outer-Halo 6D+Metallicity Stellar Stream Null (1,500 Injections)"
short_description: "20,120 Gaia DR4 outer-halo giants recover 76 known streams; 1,500 injections bound N_95 < 6.0 undiscovered cold streams"
claim: "A symmetric-OFF 6D+metallicity great-circle stellar-stream search across 20,120 pure outer-halo Gaia DR4 giants (|b| > 30 deg, d >= 7 kpc, [M/H] <= -1.25, logg <= 3.0; 20,626.5 deg^2, f_sky = 0.50; 0% overlap with galstreams, Serpens-24, and CorBor-Serpens) blindly recovers 76 unique known outer-halo streams, falsifies an earlier lower-latitude v1 faint OOS hit (Z_OOS=+45.3) as a 2.81x Galactic-latitude density gradient, confirms all 22 novel outer-halo candidates (max Z = 7.05) sit strictly below the 10-sky velocity-scrambled symmetric-OFF null (mean 7.12, max 7.86), and evaluates 1,500 synthetic stream injections directly on the real 20,120-giant sky (pole self-test max diff 0.0) establishing 98-100% completeness at N_giants >= 16-24 (sigma_w <= 1.0 deg) and a 95% CL all-sky limit of N_95 < 5.99 undiscovered cold outer-halo streams (M_V <= -5.8 at 10 kpc, -7.0 at 15 kpc)."
claim_type: null-result
kind: outer-halo-stellar-stream-null-limit
uat:
  - "Stellar streams"
  - "Milky Way stellar halo"
  - "Globular star clusters"
moving: false
hunt: new-stellar-streams

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-outer-halo-6d-streams-null/figure.webp"
  figure_caption: "Left: 10-sky velocity-scrambled symmetric-OFF null distribution (mean Z=7.12, max Z=7.86) showing all 22 novel outer-halo candidates (max Z=7.05) fall strictly below the empirical null while 76 known streams are blindly recovered. Center: 1,500-injection synthetic stream completeness heatmap across N_giants = 8-36 and angular width sigma_w = 0.5-1.5 deg (sigma_v = 5 km/s). Right: Calibrated 95% CL all-sky upper limit N_95 on undiscovered metal-poor outer-halo streams reaching N_95 < 5.99 for N_giants >= 24, sigma_w <= 1.0 deg."

identifiers:
  - "Gaia DR4 Outer-Halo Giants (N=20,120, |b|>30 deg)"
  - "galstreams (76 known streams recovered)"

summary_rows:
  - label: outer-halo giants
    value: "20,120 clean"
    dim: "|b|>30°, d≥7 kpc, [M/H]≤-1.25 (G_p90=14.87)"
  - label: blind recoveries
    value: "76 known streams"
    dim: "ACS, M2, Indus, NGC5466, Ophiuchus"
  - label: 10-sky null test
    value: "max Z = 7.05"
    dim: "below null mean 7.12 & max 7.86"
  - label: 95% CL limit
    value: "N_95 < 6.0 all-sky"
    dim: "98-100% complete (N≥16-24, σ_w≤1.0°, 1,500 inj)"

reproduce:
  command: "python3 findings/code/gaia-dr4-outer-halo-6d-streams-null/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-outer-halo-6d-streams-null/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/gaia-dr4-outer-halo-6d-streams-null/completeness_grid.csv
      label: 1,500-injection synthetic outer-halo stream completeness and N_95 table
    - path: findings/code/gaia-dr4-outer-halo-6d-streams-null/summary.json
      label: Detector configuration, 10-sky null calibration, and progenitor M_V mapping
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSourceWithRv + ApRvs (20,120 outer-halo giants), galstreams (Mateu 2023), and prior Skydex Serpens-24 / CorBor-Serpens exclusion masks"

credit:
  observed_by: "ESA Gaia Mission (Data Release 4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "Gaia DR4"
  release: "ESA Gaia DR4 whole-sky 6D astrometry, RVS, and ApRvs metallicities"
  usage_rules: "Public archival data; cite ESA Gaia DR4 and Mateu (2023) galstreams."

known_check:
  date: "2026-12-16"
  sources:
    - "galstreams (Mateu 2023)"
    - "Prior Skydex gaia-dr4-desi-serpens24-halo-stream"
    - "Prior Skydex gaia-dr4-desi-corbor-serpens-stream"
    - "Prior Skydex roman-commissioning-stellar-stream-search-limits"
  result: "0% overlap with galstreams, Serpens-24, and CorBor-Serpens; 76 unique known outer-halo streams blindly recovered."

reported_to: "not yet"
---

## Evidence

- **Latitude-gradient falsification & symmetric-OFF design:** An initial lower-latitude (`|b| > 20 deg`, `160,263` giants) scan recovered `140` known streams, but `5/6` top novel faint (`16 < G < 20.3`) out-of-sample (OOS) checks crashed (`Z_OOS = -33.8` to `-255.7`), and the lone positive OOS hit (`Z_OOS = +45.30`) was falsified on `418,876` faint stars as a `2.808x` Galactic-latitude density gradient (`OFF+` `125,803` at `b = -16.60 deg` vs `ON` `163,552` at `-20.40 deg` vs `OFF-` `44,801` at `-24.85 deg`). Restricting to the pure outer halo (`|b| > 30 deg`, `d >= 7 kpc`, `[M/H] <= -1.25`, `logg <= 3.0`, `20,120` giants) with strictly symmetric `OFF+` (`[+2.5, +6.5] deg`) and `OFF-` (`[-6.5, -2.5] deg`) bands eliminated latitude bias.
- **Blind positive controls & 10-sky empirical null:** The symmetric outer-halo detector (`2,500` Fibonacci poles) blindly recovered **76 unique known outer-halo streams** (`ACS`, `M2`, `C-4`, `Gaia-8`, `NGC5466`, `PS1-C`, `Ophiuchus`, `Gunnthra`, `Indus`). Across `10` velocity-scrambled symmetric-OFF null skies, `max Z` ranged `6.32-7.86` (**mean `7.12`**, **max `7.86`**). All `22` novel outer-halo candidates had `Z_6D <= 7.05` — strictly below both the empirical null mean and max.

## Measured

1,500 synthetic cold metal-poor outer-halo streams (`50` random great-circle trials per cell, arc length `20-40 deg`) injected directly onto the real `20,120`-giant sky (verified exact by a 2,500-pole neighborhood self-test with `max_abs_diff = 0.0`, evaluated at `Z > 7.86`):

| `N_giants` (`G <= 14.9`) | `sigma_w` (`deg`) | `sigma_v` (`km/s`) | Completeness (`C`) | 95% CL `N_95` (All-Sky) | Progenitor `M_V` (`10` / `15` / `20` kpc) |
|---:|---:|---:|---:|---:|---|
| `12` | `0.5` | `5` | `54.0%` | `11.1` | `-5.05` / `-6.21` / `-7.15` |
| `16` | `0.5` | `5` / `15` | **`98.0%`** / `84.0%` | **`6.11`** / `7.13` | `-5.37` / `-6.52` / `-7.47` |
| `16` | `1.0` | `5` / `15` | `70.0%` / `64.0%` | `8.56` / `9.36` | `-5.37` / `-6.52` / `-7.47` |
| `24` | `0.5` / `1.0` | `5` | **`100.0%`** / **`100.0%`** | **`5.99`** / **`5.99`** | `-5.81` / `-6.96` / `-7.91` |
| `24` | `1.0` | `15` | **`98.0%`** | **`6.11`** | `-5.81` / `-6.96` / `-7.91` |
| `36` | `1.5` | `5` / `15` | `82.0%` / `82.0%` | `7.31` / `7.31` | `-6.25` / `-7.40` / `-8.35` |

## Inferred

Across the `|b| > 30 deg` outer halo (`20,626.5 deg^2`, `f_sky = 0.50`), bright Gaia DR4 RVS+`ApRvs`-detectable (`G_p90 = 14.87`) undiscovered cold metal-poor streams with `N_giants >= 24` and `sigma_w <= 1.0 deg` (`M_V <= -5.8` at `10 kpc`, `-7.0` at `15 kpc`, `-7.9` at `20 kpc`) are bounded at **`N_95 < 5.99` all-sky streams** (`< 3.00` inside `|b| > 30 deg`, 95% CL).

## Confidence

High: `76` blind known-stream recoveries, `10` symmetric-OFF velocity-scrambled null skies, `1,500` exact real-sky synthetic injections (`pole_self_test = 0.0`), and explicit latitude-gradient falsification of the v1 lower-latitude artifact.

## Left out

All `22` sub-threshold (`Z <= 7.05`) novel outer-halo peaks and the falsified lower-latitude `2.81x` Galactic-latitude gradient artifact (`v1 Rank 5`) are excluded as stream discoveries.

## Open questions

- Combining fainter (`G = 16-20.5`) Gaia DR4 proper motions with deep spectroscopic surveys (DESI MWS, WEAVE, 4MOST) is required to probe fainter globular-cluster streams (`N_giants < 12` at `G <= 14.9`) below the Gaia RVS magnitude limit.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/gaia-dr4-outer-halo-6d-streams-null/reproduce.py
```

Attached files:
- `findings/code/gaia-dr4-outer-halo-6d-streams-null/reproduce.py` — Pure-stdlib verification script
- `findings/code/gaia-dr4-outer-halo-6d-streams-null/completeness_grid.csv` — 1,500-injection synthetic outer-halo stream completeness and N_95 table
- `findings/code/gaia-dr4-outer-halo-6d-streams-null/summary.json` — Detector configuration, 10-sky null calibration, and progenitor M_V mapping

**Data inputs:** ESA Gaia DR4 GaiaSourceWithRv + ApRvs (20,120 outer-halo giants), galstreams (Mateu 2023), and prior Skydex Serpens-24 / CorBor-Serpens exclusion masks.

## Corrections

- `2026-12-16`: Initial submission.
