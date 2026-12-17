---
id: gaia-dr4-smash-milky-way-satellites-null
name: "192.1M Gaia DR4 + SMASH/NSC Milky Way Satellite Null (1,500 Halo Injections)"
short_description: "192.1M Gaia DR4 + SMASH/NSC sweep recovers 1,488 known systems; 1,500 Halo injections bound Σ_95 < 1.40×10⁻⁴ deg⁻²"
claim: "A 4D position + proper-motion satellite and compact-cluster search across 192,063,884 clean Gaia DR4 stars (58.47M Halo |b|>25 deg covering 22,058.1 deg^2 effective unmasked area plus 133.60M Outer Disk |b|<=10 deg) and 62,735 deep SMASH/NSC stars (0% overlap with Skydex-Pup1 and Roman COSMOS/EDFS limits) blindly recovers 1,488 unique known Gaia clusters/dwarfs and 3 SMASH LMC clusters, refutes every raw novel peak (sole Halo peak = galaxy cluster XCLASS 1033; 4 SMASH peaks = DECam tile edges; SMASH_C3 = DECam ndet/prob exposure step, flat Gaia z=+1.30, featureless DSS2), calibrates 8 known-masked PM-shuffled Halo nulls (collapsing max TS from unmasked NGC 288 5,320.5 to 121.18 wide / 60.30 tight), and evaluates 1,500 real-background Halo Plummer injections establishing 97% completeness and a 95% CL upper limit of Sigma_95 < 1.40e-4 deg^-2 (N_95 < 3.09) for compact N_Gaia >= 60, r_h = 1.5' satellites."
claim_type: null-result
kind: milky-way-satellite-calibrated-null
uat:
  - "Dwarf galaxies"
  - "Milky Way dark matter halo"
  - "Star clusters"
  - "Local Group"
moving: false
hunt: milky-way-satellites

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-smash-milky-way-satellites-null/figure.webp"
  figure_caption: "Left: Unmasked PM-shuffled Halo null (NGC 288 spike TS=5,320.5) versus 8 known-masked Halo null skies (max TS=121.18 at 4.8' and 60.30 at 2.7'), sole raw halo peak XCLASS 1033 (TS=95.0), and known halo recoveries. Center: 1,500-trial synthetic Plummer completeness heatmap across N_Gaia = 10-60 and r_h = 1.5'-5.0' on real Gaia DR4 Halo background (22,058.1 deg^2). Right: Calibrated 95% CL surface-density upper limits reaching Sigma_95 < 1.40e-4 deg^-2 at N_Gaia=60, r_h=1.5'."

identifiers:
  - "XCLASS 1033 (vetoed ClG)"
  - "Gaia DR4 Halo |b| > 25 deg (22,058.1 deg^2)"
  - "SMASH DR2 & NSC DR2"

summary_rows:
  - label: Gaia DR4 scanned
    value: "192.06M stars"
    dim: "58.47M Halo + 133.60M Outer Disk"
  - label: blind recoveries
    value: "1,488 + 3 known"
    dim: "Gaia clusters/dwarfs + SMASH LMC"
  - label: masked halo null
    value: "max TS = 121.2"
    dim: "8 skies (4.8'), 60.3 (2.7')"
  - label: 95% CL Halo limit
    value: "< 1.40×10⁻⁴ deg⁻²"
    dim: "97% complete (N_Gaia=60, r_h=1.5', 1,500 inj)"

reproduce:
  command: "python3 findings/code/gaia-dr4-smash-milky-way-satellites-null/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-smash-milky-way-satellites-null/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/gaia-dr4-smash-milky-way-satellites-null/completeness_grid.csv
      label: 1,500-injection Halo synthetic Plummer completeness and Sigma_95 table
    - path: findings/code/gaia-dr4-smash-milky-way-satellites-null/summary.json
      label: Masked 8-sky null calibration, blind recoveries, and (M_V, d) mapping
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSource (58.47M Halo + 133.60M Outer Disk), SMASH DR2, NSC DR2, Hunt & Reffert (2024), Harris/Baumgardt, Pace LVDB (7,710 reference systems), SIMBAD, and DSS2"

credit:
  observed_by: "ESA Gaia Mission (DR4), NOIRLab DECam (SMASH DR2 / NSC DR2), and DSS2"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + SMASH DR2 + NSC DR2"
  release: "ESA Gaia DR4 whole-sky release, SMASH DR2, and NSC DR2"
  usage_rules: "Public archival data; cite ESA Gaia DR4 and NOIRLab SMASH/NSC."

known_check:
  date: "2026-12-16"
  sources:
    - "Hunt & Reffert (2024)"
    - "Harris (2010) & Baumgardt globular clusters"
    - "Pace LVDB (2024)"
    - "Bica et al. (2008) & SIMBAD"
    - "Prior Skydex gaia-dr4-low-lat-skydex-pup1-and-rrl-null & roman-cosmos-edfs-resolved-clump-search-limits"
  result: "0% overlap with Skydex-Pup1 (b=-10.50 deg, outside both bands) and Roman COSMOS/EDFS; 1,488 known Gaia systems and 3 known SMASH LMC clusters blindly recovered."

reported_to: "not yet"
---

## Evidence

- **Blind positive-control recovery (`1,488` Gaia + `3` SMASH):** Across `58,466,184` Halo (`|b| > 25 deg`, `G <= 20.5`) and `133,597,700` Outer Disk (`|b| <= 10 deg, 60 < l < 300 deg`, `G <= 20.0`) Gaia DR4 stars, our 4D half-cell shifted Cash Poisson detector (`4.8'` wide & `2.7'` tight kernels) blindly recovered `1,488` unique known globular clusters, open clusters, and Milky Way dwarf galaxies (`98` Halo + `1,390` Outer Disk) plus `3` known SMASH LMC clusters (`BSDL 1127`, `BSDL 1225`, `[BH88] 052150-700015`).
- **Known-masked 8-sky Halo PM-shuffled null:** Masking all `7,710` known clusters, dwarfs, and Local Group galaxies (`15,463,955` stars masked -> `43,002,229` clean background stars across `22,058.1 deg^2` effective unmasked Halo area) before shuffling proper motions collapsed the unmasked `NGC 288` spike (`TS = 5,320.51`) down to a clean empirical null floor: `max TS = 121.18` (`mean = 96.56 +/- 12.79`) at `4.8'` and `max TS = 60.30` (`mean = 49.22 +/- 8.01`) at `2.7'`.
- **Forensic refutation of all raw novel peaks:** The sole raw Gaia Halo peak (`TS = 95.0`, below calibrated `TS_thresh = 121.68`) is known galaxy cluster **`XCLASS 1033`** (`ClG`, sep `1.86'`). In `SMASH DR2`, `4/5` raw peaks sit on DECam chip gaps (`0`-star background quadrants), and `SMASH_C3` (`TS = 122.7`) is a DECam exposure-overlap step (`ndet = 10` vs `8`, `prob = 0.938` vs sentinel `99.99`, `2x` N-S count step), flat in independent Gaia DR4 (`z = +1.30`, identical LMC bar PM) and featureless in DSS2 imaging.

## Measured

1,500 synthetic Plummer-profile satellites (`100` random sky trials per cell, realistic coherent PM `sigma_pm = 0.1-0.3 mas/yr`) injected directly into the real masked `43.00M`-star Gaia DR4 Halo (`22,058.1 deg^2`, evaluated at calibrated `TS_thresh = 121.68 / 60.80`):

| `N_Gaia` (`G <= 20.5`) | `r_h` | Completeness (`C`) | 95% CL `Sigma_95` (`deg^-2`) | `N_95` (`22,058 deg^2`) | Approx. `M_V` (`20` / `40` kpc) |
|---:|---:|---:|---:|---:|---:|
| `15` | `1.5'` | `3.0% +/- 1.7%` | `4.53e-3` | `99.9` | `-2.7` / `-4.0` |
| `25` | `1.5'` | `23.0% +/- 4.2%` | `5.91e-4` | `13.0` | `-3.2` / `-4.6` |
| `40` | `1.5'` | `76.0% +/- 4.3%` | `1.79e-4` | `3.94` | `-3.7` / `-5.1` |
| `60` | `1.5'` | **`97.0% +/- 1.7%`** | **`1.40e-4`** | **`3.09`** | `-4.2` / `-5.5` |
| `60` | `3.0'` | `21.0% +/- 4.1%` | `6.47e-4` | `14.3` | `-4.2` / `-5.5` |

## Inferred

Across `22,058.1 deg^2` of unmasked Galactic Halo (`|b| > 25 deg`), undiscovered compact satellites/clusters with `N_Gaia >= 60` (`G <= 20.5`, `r_h = 1.5'`, corresponding roughly to `M_V <= -4.2` at `20 kpc` or `M_V <= -5.5` at `40 kpc`) are bounded at **`Sigma_95 < 1.40 x 10^-4 deg^-2`** (`< 3.09` systems in the Halo footprint, 95% CL). Completeness drops sharply for extended (`r_h >= 3'-5'`) or sparse (`N_Gaia <= 15`) ultra-faint dwarfs where Gaia's `G <= 20.5` depth admits too few RGB/MSTO members.

## Confidence

High for the Halo bounded null: `1,488` blind recoveries, 8 known-masked PM-shuffled null skies, 1,500 real-background Plummer injections, and multi-survey/cutout refutation of every raw peak. Note that synthetic injection completeness was run on the `|b| > 25 deg` Halo (`22,058.1 deg^2`), while the `133.60M`-star Outer Disk (`1,390` known clusters recovered, `0` novel) and `62,735`-star SMASH/NSC tracks serve as empirical blind-recovery censuses.

## Left out

Galaxy cluster `XCLASS 1033` and the 5 refuted SMASH DECam tile-edge/exposure-step artifacts were vetoed and excluded as Milky Way satellite candidates.

## Open questions

- Deeper (`g, r ~ 24-26`) wide-field optical surveys (Rubin LSST, Euclid, Roman) paired with Gaia DR4/DR5 proper motions are required to reach `r_h >= 3'-5'` ultra-faint dwarfs (`M_V > -3.5` beyond `30 kpc`) that fall below Gaia's `G = 20.5` completeness cliff.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/gaia-dr4-smash-milky-way-satellites-null/reproduce.py
```

Attached files:
- `findings/code/gaia-dr4-smash-milky-way-satellites-null/reproduce.py` — Pure-stdlib verification script
- `findings/code/gaia-dr4-smash-milky-way-satellites-null/completeness_grid.csv` — 1,500-injection Halo synthetic Plummer completeness and Sigma_95 table
- `findings/code/gaia-dr4-smash-milky-way-satellites-null/summary.json` — Masked 8-sky null calibration, blind recoveries, and (M_V, d) mapping

**Data inputs:** ESA Gaia DR4 GaiaSource (58.47M Halo + 133.60M Outer Disk), SMASH DR2, NSC DR2, Hunt & Reffert (2024), Harris/Baumgardt, Pace LVDB (7,710 reference systems), SIMBAD, and DSS2.

## Corrections

- `2026-12-16`: Initial submission.
