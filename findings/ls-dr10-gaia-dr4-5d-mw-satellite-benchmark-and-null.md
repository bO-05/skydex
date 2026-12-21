---
id: ls-dr10-gaia-dr4-5d-mw-satellite-benchmark-and-null
name: "Deep LS-DR10.1 (r <= 23.8) x Gaia DR4 5D Competing-Model Milky Way Satellite Benchmark & Calibrated Null (152.1 deg²)"
short_description: "LS-DR10.1 (r<=23.8) x Gaia DR4 5D competing-model MW satellite benchmark (8/8 UFDs, 0/16 impostors) & 152 deg² null"
claim: "A five-model competing-hypothesis Milky Way satellite search combining deep DECam LS-DR10.1 (r <= 23.8, 2.51M clean PSF stars across 152.13 deg² of high-latitude |b| > 54 deg sky) with held-out z-band stellar-locus validation and live ESA Gaia DR4 proper motions blindly recovers 9/9 known embedded faint dwarfs/clusters (8/8 benchmarked down to DELVE 5 at M_V = +0.4 and Leo VI at 111 kpc) while rejecting 16/16 real physical impostors (6/6 z = 0.30-0.51 redMaPPer galaxy clusters classified H_bg_cluster, 5/5 bright-star halos, 5/5 random fields). All 7 raw novel H_MW_sat peaks are forensically refuted (ESO 154-G023 and NGC 3414 GC halo via SGA bit 12 + grz cutouts; 234.03,+26.89 as a DECam r-band depth step peaking higher at Z = 6.91 in the +0.55 mag off-isochrone control; remaining 4 below the color-shuffled null ceiling Z_max = 6.58). Across 640 real-sky synthetic MIST UFD injections at the calibrated 0-FP gate, completeness reaches 100% (Sigma_95 < 0.0197 deg^-2) for M_V <= -3.5 out to 120 kpc (r_h = 25-60 pc) and 95% for M_V = -2.5 at 80 kpc / M_V = -1.5 at 50 kpc (r_h = 25 pc), extending ~3 mag fainter than Gaia-only G <= 20.5 sweeps."
claim_type: null-result
status: candidate
kind: milky-way-satellite-calibrated-null
uat:
  - "Dwarf galaxies"
  - "Milky Way dark matter halo"
  - "Star clusters"
  - "Local Group"
moving: false
hunt: milky-way-satellites

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

viewer: figure

images:
  figure: "findings/assets/ls-dr10-gaia-dr4-5d-mw-satellite-benchmark-and-null/figure.webp"
  figure_caption: "A: Real-population 5-model separation (TS_gr vs TS_bg_cluster) recovering 8/8 known faint MW UFDs/clusters while vetoing 16/16 real impostors (6/6 z=0.30-0.51 redMaPPer galaxy clusters). B: Held-out z-band stellar-locus excess (TS_z) vs live ESA Gaia DR4 proper-motion coherence (TS_pm). C: 152.13 deg^2 empirical null ceiling (real SGA-masked sky vs 3 color-shuffled skies and +0.55 mag off-isochrone M-dwarf control refuting the 234.03,+26.89 depth step). D: 640 real-sky MIST UFD injection completeness across M_V = -4.5 to -1.5 and d = 25-120 kpc (r_h = 25 pc, with 60 pc in parentheses)."

identifiers:
  - "LS-DR10.1 8-sweep high-|b| footprint (152.13 deg^2)"
  - "ESO 154-G023 (SGA bit-12 veto)"
  - "NGC 3414 GC halo (SGA bit-12 veto)"
  - "RMJ-230, RMJ-527, RMJ-6601, RMJ-5998, RMJ-4181, RMJ-1090 (redMaPPer ClG controls)"

summary_rows:
  - label: Deep optical sky
    value: "152.13 deg² (r ≤ 23.8)"
    dim: "2.51M clean LS-DR10.1 PSF stars (8 sweeps, |b| > 54°)"
  - label: Real benchmark
    value: "8/8 UFDs · 0/16 impostors"
    dim: "Down to DELVE 5 (M_V=+0.4) & Leo VI (111 kpc); 6/6 ClGs vetoed"
  - label: Empirical null
    value: "max Z = 6.18 vs 6.58 null"
    dim: "9/9 known blind; 0 novel peaks pass SGA + off-isochrone gate"
  - label: 95% CL limit
    value: "< 0.0197 deg⁻² (C = 100%)"
    dim: "M_V ≤ -3.5 to 120 kpc; 95% at M_V=-2.5 (80 kpc), 640 injections"

reproduce:
  command: "python3 findings/code/ls-dr10-gaia-dr4-5d-mw-satellite-benchmark-and-null/reproduce.py"
  files:
    - path: findings/code/ls-dr10-gaia-dr4-5d-mw-satellite-benchmark-and-null/reproduce.py
      label: Pure-stdlib offline verifier checking all 24 benchmark targets, null ceilings, and 640 injection limits
    - path: findings/code/ls-dr10-gaia-dr4-5d-mw-satellite-benchmark-and-null/benchmark_24_targets.csv
      label: Complete 5-model + held-out z-band + live Gaia DR4 PM table for 8 known UFDs and 16 real impostors
    - path: findings/code/ls-dr10-gaia-dr4-5d-mw-satellite-benchmark-and-null/injection_completeness.csv
      label: 640 real-sky synthetic MIST UFD injection completeness and 95% CL Sigma_95 grid (M_V, d, r_h)
    - path: findings/code/ls-dr10-gaia-dr4-5d-mw-satellite-benchmark-and-null/summary.json
      label: Machine-readable sweep areas, blind recoveries, empirical null ceilings, and refuted blind-peak forensics
  repo: null
  data_inputs: "DESI Legacy Imaging Surveys DR10.1 (NERSC 8 South sweeps, median PSF turnover r = 24.10); ESA Gaia DR4 TAP; Legacy Survey DECam grz cutouts; Pace LVDB; Hunt & Reffert (2024, 7,167 OCs); Vasiliev & Baumgardt (2021, 170 GCs); Rykoff et al. (2014) redMaPPer; NED."

credit:
  observed_by: "DESI Legacy Imaging Surveys (DECam / NOIRLab DR10.1); ESA Gaia Mission (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "DESI Legacy Imaging Surveys DR10.1 (DECam) + ESA Gaia DR4"
  release: "LS-DR10.1 South sweeps; ESA Gaia DR4"
  usage_rules: "Public archival data; cite DESI Legacy Imaging Surveys DR10 and ESA Gaia DR4."

known_check:
  date: "2026-12-18"
  sources:
    - "Pace Local Volume Database (dwarf_mw, gc_ambiguous, gc_harris, gc_dwarf_hosted, dwarf_local_field, dwarf_m31: 672 systems)"
    - "Hunt & Reffert (2024, J/A+A/686/A42: 7,167 open clusters via CfA VizieR)"
    - "Vasiliev & Baumgardt (2021, J/MNRAS/505/5978: 170 globular clusters via CfA VizieR)"
    - "Rykoff et al. (2014, J/ApJ/785/104 redMaPPer clusters), NED, and prior Skydex submissions (Skydex-Pup1, Roman COSMOS/EDFS, Gaia DR4+SMASH null)"
  result: "8,011 known systems masked; 0% overlap with Skydex-Pup1 (b=-10.5 deg) and Roman COSMOS/EDFS; extends ~3 mag deeper than the prior Gaia DR4 G<=20.5 Halo null into the M_V = -1.5 to -3.5, d = 25-120 kpc regime."

reported_to: "not yet"
---

## Evidence

Gaia-only Milky Way satellite sweeps (`G <= 20.5`) lose sensitivity to `M_V > -3.5` ultra-faint dwarfs (UFDs) beyond `~35 kpc`. Using **8 high-latitude (`|b| = 54°–83°`, median PSF turnover `r = 24.10`) DESI Legacy Survey DR10.1 DECam sweeps** (`152.13 deg²` effective area, `2,509,228` clean `r <= 23.8` PSF stars) paired with **live ESA Gaia DR4 proper motions** (`G <= 20.8`) and **raw DECam `grz` cutouts**, we fit **five competing physical models**: (`H_MW_sat`) `12 Gyr, [Fe/H] = -2.0` MIST isochrone + Plummer profile fit strictly on `(g, r)` PSF stars, validated out-of-sample on **withheld `(r-z)` stellar-locus colors** and **withheld live Gaia DR4 PM coherence**; (`H_bg_cluster`) resolved galaxies (`17.5 <= r <= 22.2`, `dchi2_ext > 30`, `shape_r > 0.30"`) + red off-locus `(r-z)`; (`H_open_cluster`) `[Fe/H] = 0.0` disk isochrone + disk PM/parallax; (`H_artifact`) bright-star/SGA `MASKBITS` and exposure steps; and (`H_null`) annular Poisson background.

- **Real-population benchmark (`8/8` UFDs, `0/16` impostors):** Across `8` embedded faint MW UFDs/clusters (`Coma Berenices`, `Leo VI`, `Horologium I`, `Boötes II`, `Leo Minor I`, `Eridanus III`, `DELVE 4`, `DELVE 5`; `M_V = -4.3` to `+0.4`, `d = 39–111 kpc`), **`8/8` (`100%`)** pass `H_MW_sat` (`TS_gr = 45.4–485.5`, held-out `TS_z = 16.1–339.5`, Gaia DR4 `TS_pm = 5.6–114.0`, off-isochrone `TS_offM <= 3.3`). Simultaneously, **`0/16`** real physical impostors pass: **`6/6`** `z = 0.30–0.51` `redMaPPer` galaxy clusters (`RMJ-230` to `RMJ-1090`) classify as `H_bg_cluster` (crushing `RMJ-230`'s `TS_gr = 39.5` fake PSF clump via `TS_bg = 181.8`), plus `5/5` bright-star halos and `5/5` random fields (`benchmark_24_targets.csv`).
- **Blind search (`152.13 deg²`) & forensic vetoes:** Blind scanning recovers **`9/9`** embedded known systems (`Z = 6.13–19.82`). Masking `8,011` known systems (`Pace LVDB`, `Hunt & Reffert 2024`, `Vasiliev & Baumgardt 2021`, `Skydex-Pup1`, `Eridanus VI`) leaves `7` raw novel `H_MW_sat` peaks, **all 7 refuted**: `(44.230, -54.555)` = resolved irregular galaxy **`ESO 154-G023`** (`76%` SGA bit 12); `(162.824, +27.975)` = **`NGC 3414`** GC halo (`17%` SGA bit 12); `(234.030, +26.885)` (`Z = 6.18`) = DECam `r`-band depth step (`TS_offM = 17.3`, peaks higher at `Z = 6.91` in the `+0.55 mag` off-isochrone scan, collapses `49.0 → 7.2` at `r <= 22.8`, purple `g+z` cutout); and 4 peaks (`Z = 4.52–4.85`) below the SGA-masked `3×` color-shuffled null ceiling (`max Z = 6.13–6.58`, `summary.json`).

## Measured

`640` synthetic `12 Gyr, [Fe/H] = -2.0` MIST Plummer UFDs injected into real LS-DR10.1 background tiles (`152.13 deg²`, calibrated 0-FP gate `winner == H_MW_sat`, `TS_gr >= 40`, `TS_z >= 12`; full 32-cell grid in `injection_completeness.csv`):

| `r_h` (pc) | `d` (kpc) | `M_V` | Completeness `C` | Med. `TS_gr` | 95% CL `Sigma_95` (`deg^-2`) |
|---:|---:|---:|---:|---:|---:|
| `25` | `50` | `-1.5` | `95%` (`19/20`) | `86.7` | `0.0207` |
| `25` | `80` | `-2.5` | `95%` (`19/20`) | `189.6` | `0.0207` |
| `25` | `120` | `-3.5` | `100%` (`20/20`) | `273.8` | `0.0197` |
| `25` | `120` | `-2.5` | `75%` (`15/20`) | `68.6` | `0.0263` |
| `60` | `80` | `-2.5` | `85%` (`17/20`) | `65.5` | `0.0232` |
| `60` | `120` | `-3.5` | `100%` (`20/20`) | `114.2` | `0.0197` |

*(Injection `TS_gr` matches real UFDs: e.g., `r_h=60 pc, 120 kpc, M_V=-3.5` gives `TS_gr=114.2` vs real `Leo VI` `117.7`.)*

## Inferred & Caveats

No uncatalogued Milky Way satellite survives across `152.13 deg²` of high-`|b|` LS-DR10.1 sky (`Sigma_95 < 0.0197 deg^-2` for `M_V <= -3.5` to `120 kpc`, `~3 mag` deeper than Gaia-only `G <= 20.5` sweeps). This pilot covers `~0.75%` of LS-DR10 South and loses sensitivity for very diffuse nearby dwarfs (`r_h > 6'`, `55%` at `r_h=60 pc, 25 kpc, M_V=-2.5`); scaling this validated 5-model + SGA/off-isochrone gate across full LS-DR10/DELVE/LSST (`~15,000 deg²`) will probe `Sigma_95 ~ 2e-4 deg^-2` at `M_V = -2.5, 80 kpc`.

## Reproduce

```bash
python3 findings/code/ls-dr10-gaia-dr4-5d-mw-satellite-benchmark-and-null/reproduce.py
```

## Corrections

- 2026-12-18: Initial release (verified offline).
