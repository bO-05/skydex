---
id: desi-dr1-faint-shs-spectral-null-limits
name: "DESI DR1 Faint Optical Semi-Relativistic HVS Null & CV Alias Veto (16 ≤ r₀ ≤ 20)"
short_description: "Five-model DESI DR1 faint search (1,577 spectra, 16–20 mag) breaks pipeline walls, vetoes CV aliases, 0 SHSs"
claim: "A five-model B+R spectral fit with withheld Z-arm validation across 1,577 real three-arm DESI DR1 optical spectra (16 <= r0 <= 20, where 77.7% of stars have Gaia parallax SNR < 5 and Redrock STAR templates hard-clip at |v| <= 588 km/s while MWS-RVS clips at |v| <= 1,500 km/s) achieves 99.4% leave-one-template-out injection recovery across v in [-8,000, -1,500] km/s (vs 0% for Redrock STAR), uncovers and eliminates a symmetric +/-2,000 km/s Cataclysmic Variable emission-line double-lobe alias across four SIMBAD CVs, and yields 0 genuine semi-relativistic hypervelocity stars across 374 whole-DR1 pipeline-wall/misclassification targets and 1,203 zero-prefilter spectra in 10 complete HEALPix tiles (8.393 deg^2), setting calibrated 95% CL limits Sigma_95 < 3.10 deg^-2 (16 <= r0 <= 19) and < 4.13 deg^-2 (16 <= r0 <= 20)."
claim_type: null-result
kind: semi-relativistic-hvs-null-limit
uat:
  - "Hypervelocity stars"
  - "Supermassive black holes"
  - "Radial velocity"
  - "Sky surveys"
moving: false
hunt: semi-relativistic-hvs

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

viewer: figure

images:
  figure: "findings/assets/desi-dr1-faint-shs-spectral-null-limits/figure.webp"
  figure_caption: "(A) Leave-one-template-out injection recovery across v = -1,500 to -8,000 km/s in real DESI DR1 noise (100% at r0 = 16-19, 97.5% at r0 = 19-20, 85.0% at S/N_r = 6) vs DESI Redrock STAR (0%, clipped at |v| <= 588 km/s) and MWS-RVS (-1,500 km/s wall). (B) Calibrated B+R Delta-BIC vs withheld Z-arm asymmetry separating LOTO injections from 374 Tier-1 pipeline-wall spectra, 22 physical impostors, and all 5 v1 CV/QSO impostors (0/1,577 real survivors including 1,203 zero-prefilter blind spectra). (C) Withheld Z-arm velocity scan showing the symmetric +/-2,000 km/s Paschen emission double-lobe alias in real CV V* VW CrB vs the single asymmetric blueshift peak of an injected -2,500 km/s SHS. (D) Calibrated 95% CL surface-density upper limits compared with prior Gaia DR4 and Euclid DR1 submissions and Guillochon & Loeb (2015, 2026)."

identifiers:
  - "V* VW CrB (DESI 39632946608472326)"
  - "ASASSN -19qy (DESI 39627885471864667)"
  - "RX J1853.1+5945 (DESI 39633384896465296)"
  - "SDSS J113347.81+121255.2 (DESI 39628081584933090)"

summary_rows:
  - label: spectra audited
    value: "1,577 real 3-arm"
    dim: "374 DR1 walls + 1,203 zero-prefilter blind"
  - label: LOTO recovery
    value: "99.4% (159/160)"
    dim: "r₀ = 16–20 vs Redrock STAR 0% (|v| ≤ 588)"
  - label: real survivors
    value: "0 SHSs"
    dim: "0/22 impostors; 5/5 v1 CV/QSO aliases vetoed"
  - label: 95% CL limit
    value: "< 3.10 deg⁻²"
    dim: "r₀ = 16–19 (< 4.13 deg⁻² for 16–20; 78.5% 0-plx)"

reproduce:
  command: "python3 findings/code/desi-dr1-faint-shs-spectral-null-limits/reproduce.py"
  files:
    - path: findings/code/desi-dr1-faint-shs-spectral-null-limits/reproduce.py
      label: Pure-stdlib offline verification script
    - path: findings/code/desi-dr1-faint-shs-spectral-null-limits/benchmark_and_limits.json
      label: Frozen DESI DR1 census, benchmark grids, LS DR9 targeting fractions, and 95% CL limits
    - path: findings/code/desi-dr1-faint-shs-spectral-null-limits/tier1_top_audits.csv
      label: Forensic audit table of the 5 crushed v1 CV/QSO impostors and top Tier-1 outliers
  repo: null
  data_inputs: "DESI DR1 public catalogs (desi_dr1.zpix, desi_dr1.mws, desi_dr1.photometry) and three-arm optical spectra (3600-9824 A) via NOIRLab Data Lab & SPARCL; Legacy Surveys DR9 Tractor (ls_dr9.tractor); SIMBAD TAP; ESA Gaia DR4."

credit:
  observed_by: "DESI Collaboration (DESI DR1), Legacy Surveys (DR9), and ESA Gaia Mission"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "DESI DR1 + Legacy Surveys DR9"
  release: "DESI Data Release 1 (public) & Legacy Surveys DR9"
  usage_rules: "Public archival data; cite DESI DR1 (NOIRLab Data Lab / SPARCL) and Legacy Surveys DR9."

known_check:
  date: "2026-12-18"
  sources:
    - "Prior Skydex gaia-dr4-allsky-semi-relativistic-hvs-null"
    - "Prior Skydex euclid-sdssv-gaia-dr4-shs-null-limits"
    - "SIMBAD TAP"
    - "DESI DR1 (zpix, mws, SPARCL)"
  result: "Extends prior Gaia DR4 (parallax/bright RVS) and Euclid/SDSS-V limits into the faint optical zero-parallax DESI DR1 regime (16 <= r0 <= 20, R ~ 2,000-5,500); all 5 v1 outliers confirmed as known SIMBAD CVs (4) or a z = 2.16 QSO (1)."

reported_to: "not yet"
---

## Evidence

- **DESI DR1 Pipeline Blind Spots:** Across all `4,123,262` primary `main` Redrock `STAR` spectra (`desi_dr1.zpix`), radial velocities hard-clip at `z ∈ [-0.00196, +0.00196]` (`|v| ≤ 587.6 km/s`). Across `4,082,666` clean three-arm `desi_dr1.mws` spectra (`14,730.44 deg²`), MWS-RVS hard-clips at `|v| ≤ 1,500 km/s` (`73,151` piled at `-1,450..-1,500 km/s`; `544,357` classified as non-`STAR` by Redrock). A `2%` uniform photometry draw (`N = 75,735`) shows `77.7%` of faint `PSF` stars (`16 ≤ r₀ ≤ 20`, ~`3.18M` spectra) have Gaia `parallax_over_error < 5` and are invisible to parallax-selected Gaia searches.
- **Five-Model Fit & Withheld `Z`-Arm Validation:** Continuum-normalized `3600–9824 Å` spectra are fit strictly on `B + R` (`3650–7500 Å`) against five competing models—`H_SHS_star` (`v ∈ [-10,000, -1,000] km/s`, 8 empirical DESI A/F/G/K templates), `H_normal_star` (`|v| ≤ 950 km/s`), Stark-broadened DA/DB `H_WD_pec`, `H_QSO_BAL` (including `z = 0` Cataclysmic Variable broad Balmer+He I emission), and `H_artifact` (flat + 5-window jackknife)—then validated out-of-sample on the withheld `Z` arm (`7710–9295 Å`, Ca II triplet + Paschen series) requiring `|v_Z - v_BR| ≤ 350 km/s` and mirror anti-symmetry `Δχ²_Z(v_BR) - Δχ²_Z(-v_BR) ≥ 8`.
- **Empirical Benchmarks:** On `8` real high-`|v|` DESI halo stars (`v_MWS ∈ [-559, -553] km/s`), blind fits achieve `RMS = 6.37 km/s` with `0/8` false SHS promotions. On `22` real impostors (`6` WD, `6` QSO/BAL, `4` ELG, `6` ZWARN), false positives are **`0/22` (`0.0%`)**. Across `200` leave-one-template-out relativistic injections into real DESI noise (`v = -1,500` to `-8,000 km/s`), recovery is **`120/120` (`100.0%`)** at `r₀ = 16–19`, **`39/40` (`97.5%`)** at `r₀ = 19–20` (**`159/160 = 99.4%`**, `v_RMS = 15.4 km/s`), and **`34/40` (`85.0%`)** at `S/N_r = 6`, versus **`0/160` (`0.0%`)** for Redrock `STAR`.
- **CV Double-Lobe Alias & Null Search:** Before adding `z = 0` CV emission and `Z`-arm mirror anti-symmetry, `5/374` Tier-1 spectra survived (`0/1,203` Tier-2): four SIMBAD Cataclysmic Variables (`V* VW CrB`, `ASASSN -19qy`, `RX J1853.1+5945`, `Gaia DR3 990420562264605312`) whose broad rest-frame Balmer+Paschen emission mimics `-2,290..-2,760 km/s` A-star absorption with symmetric `±1,700..2,000 km/s` `Z`-arm lobes, plus one `z = 2.16` QSO (`SDSS J113347.81+121255.2`). With the full five-model veto, **`0/374` Tier-1** whole-DR1 wall/misclassification targets and **`0/1,203` Tier-2** zero-prefilter spectra across `10` complete `nside=64` tiles (`8.393 deg²`, `78.5%` zero-parallax) survive.

## Measured

| Sample / Bin | DESI | LS DR9 PSF | `f_spec` | `C_inj` | `Ω_eff` (`deg²`) | SHS | `Σ_95` (`deg⁻²`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tier-1 Whole-DR1 Walls | `374` | — | — | `99.4%` | — | `0` | — |
| Tier-2 `r₀ = 16–17` | `243` | `2,001` | `0.121` | `1.000` | `1.019` | `0` | `< 2.94` |
| Tier-2 `r₀ = 17–18` | `313` | `2,787` | `0.112` | `1.000` | `0.943` | `0` | `< 3.18` |
| Tier-2 `r₀ = 18–19` | `427` | `3,736` | `0.114` | `1.000` | `0.959` | `0` | `< 3.12` |
| Tier-2 `r₀ = 19–20` | `220` | `5,329` | `0.041` | `0.975` | `0.338` | `0` | `< 8.87` |
| **MWS Main (`16–19`)** | **`983`** | **`8,524`** | **`0.115`** | **`1.000`** | **`0.968`** | **`0`** | **`< 3.10`** |
| **Full Faint (`16–20`)** | **`1,203`** | **`13,853`** | **`0.087`** | **`0.995`** | **`0.726`** | **`0`** | **`< 4.13`** |

## Inferred

- **Faint-Optical Areal & Volumetric Limits (`v ∈ [-10,000, -1,000] km/s`):** Combining exact Legacy Surveys DR9 PSF counts in the 10 blind tiles (`8.393 deg²`) with injection completeness gives Poisson 95% CL limits **`Σ_95 < 3.10 deg⁻²`** (`16 ≤ r₀ ≤ 19`) and **`< 4.13 deg⁻²`** (`16 ≤ r₀ ≤ 20`). Across `16 ≤ r₀ ≤ 20`, these map to `n_95 < 0.324 kpc⁻³` for A5V (`M_r = 1.5`, `7.9–50.1 kpc`, `V_eff = 9.24 kpc³`), `< 2.58 kpc⁻³` for F2V (`4.0–25.1 kpc`), and `< 20.5 kpc⁻³` for G2V (`2.0–12.6 kpc`), remaining consistent with Guillochon & Loeb (2015, 2026) (`~2 × 10⁻⁵ deg⁻²`).

## Confidence

- **High confidence** in the null result and injection calibration (`99.4%` LOTO recovery in real DESI noise, `6.37 km/s` real halo-star RV accuracy, SIMBAD verification of all five initial outliers). Limits apply strictly to absorption-line A/F/G/K stars (`v ∈ [-10,000, -1,000] km/s`) passing clean three-arm `S/N` cuts (`sn_b ≥ 3`, `sn_r, sn_z ≥ 5`).

## Left out

- Zero-prefilter evaluation covers `10` complete high-`|b|` tiles (`1,203` spectra, `8.393 deg²`) rather than all `17,551` DESI DR1 tiles (`14,730 deg²`). Tier-1 `ChA2` (`173`) and `ChB` (`91`) are `100%` exhaustive across clean DR1, whereas `ChA1`, `ChC`, and `ChD` sample top wall tails, so areal limits use Tier-2 exclusively.

## Open questions

- Scaling this five-model + CV-alias engine across all `~3.18M` faint `PSF` spectra in DESI DR1 (`14,730 deg²`) projects to `Σ_95 ~ 1.8 × 10⁻³ deg⁻²` (`~1,755×` deeper in area) with no new observations.
- Auditing whether `z = 0` CV emission double-lobe aliases contaminate wide-velocity searches in SDSS-V, LAMOST, WEAVE, and 4MOST.

## Reproduce

- Run `python3 findings/code/desi-dr1-faint-shs-spectral-null-limits/reproduce.py` (pure Python stdlib, offline) to recompute and assert all census counts, benchmarks, `f_spec`, `Ω_eff`, `Σ_95`, and `n_95` from `benchmark_and_limits.json` and `tier1_top_audits.csv`.

## Corrections

- 2026-12-18: First posted.
