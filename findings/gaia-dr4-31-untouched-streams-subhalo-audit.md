---
id: gaia-dr4-31-untouched-streams-subhalo-audit
name: "Gaia DR4 Subhalo-Perturbation Audit of 31 Untouched Cold Halo Streams"
short_description: "Zero-truncation Gaia DR4 audit of 31 untouched halo streams finds zero new subhalo hits and sets 95% CL rate bounds"
claim: >-
  A zero-truncation ESA Gaia DR4 audit of 34 cold Milky Way halo streams (2,045,427 stars across
  33,712 equal-area HEALPix-7 scanning-law cells; 3 published positive controls plus 31 previously
  unaudited streams with zero overlap against the 24 streams already audited on Skydex) blindly
  recovers 3/3 published perturbed streams — GD-1 (gap Z = -6.45 sigma, northern spur Z = 12.19 sigma),
  Indus (gap Z = -4.80 sigma, northern flank Z = 6.91 sigma matching Yang et al. 2026,
  arXiv:2603.09305), and AAU-ATLAS (northern spur Z = 5.18 sigma matching Tavangar et al. 2026,
  arXiv:2612.15636) — diagnoses and vetoes 10 naive 4-19 sigma false-positive traps via 3D physical
  orbit reprojection, HEALPix-7 scanning-law maps, 236-system baryonic masking, and shifted-PM nulls,
  and finds zero new >=3 sigma global dark-matter subhalo perturbations across all 31 untouched
  streams. Synthetic injection-recovery across 19 detected progenitor-free untouched streams
  (380.6 deg = 67.6 kpc interior length) yields 95% CL upper limits of < 0.048 deg^-1 (< 0.252 kpc^-1)
  for 2.5 deg, 85%-depleted gaps, < 0.025 deg^-1 (< 0.131 kpc^-1) for complete 3.5 deg gaps, and
  < 0.0088 deg^-1 (< 0.050 kpc^-1) for 40-star off-track spurs.
claim_type: null-result
kind: stellar-stream-perturbation-bounds
moving: false
hunt: tidal-stream-kinks

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-31-untouched-streams-subhalo-audit/figure.webp"
  figure_caption: >-
    Zero-truncation Gaia DR4 audit of 34 cold halo streams: (A) blind recovery of GD-1's gap
    (Z = -6.45 sigma) and northern spur (Z = 12.19 sigma) alongside Indus and AAU-ATLAS control
    summaries; (B) stream SNR versus peak naive trigger significance separating the 3/3 recovered
    controls from 10 hostile-vetoed traps and 3 sub-threshold bar-immune dips; (C) stacked normalized
    core density profiles and flat/elevated HEALPix-7 N_obs tracks for Gaia-6, C-22, and C-20; and
    (D) synthetic subhalo gap and off-track spur effective audited lengths and 95% CL rate bounds
    across the 19 detected untouched streams.

coords:
  ra_deg: 359.669
  dec_deg: 8.950
  epoch_mjd: 60000.0

identifiers:
  - "C-20"
  - "C-22"
  - "Gaia-7"
  - "Gaia-12"
  - "Indus"

uat:
  - "Stellar streams"
  - "Milky Way dark matter halo"
  - "Milky Way stellar halo"
  - "Cold dark matter"
  - "Tidal disruption"

summary_rows:
  - label: streams audited
    value: "34 streams · 31 untouched (2.05M Gaia DR4 stars)"
    dim: "Zero overlap with 24 streams previously audited on Skydex; 0 truncated queries"
  - label: blind controls
    value: "3/3 recovered (GD-1, Indus, AAU-ATLAS)"
    dim: "GD-1 spur 12.2σ · Indus gap -4.8σ & flank 6.9σ (Yang+26) · AAU-ATLAS spur 5.2σ"
  - label: hostile vetoes
    value: "10 naive 4–19σ traps eliminated"
    dim: "3D-orbit tilt, HEALPix-7 scan-law drop, GC/bar cores, field gradient, crossing stream"
  - label: 95% CL bounds
    value: "< 0.131 kpc⁻¹ (3.5° gaps) · < 0.050 kpc⁻¹ (40★ spurs)"
    dim: "Calibrated via 400-trial MC injections across 19 untouched streams (380.6° = 67.6 kpc)"

reproduce:
  command: "python3 findings/code/gaia-dr4-31-untouched-streams-subhalo-audit/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-31-untouched-streams-subhalo-audit/reproduce.py
      label: Pure-stdlib verification script recomputing census totals, Poisson Z-scores, look-elsewhere p-values, and 95% CL bounds
    - path: findings/code/gaia-dr4-31-untouched-streams-subhalo-audit/results.json
      label: Machine-readable 34-stream zero-truncation census, 3 controls, 10 hostile vetoes, 3 sub-threshold dips, and per-stream injection completeness
  repo: null
  data_inputs: >-
    ESA Gaia DR4 TAP (gaiadr4.gaia_source, G < 20.6, RUWE < 1.4, recursive HEALPix-6 fetch with
    48,000-row truncation guard plus HEALPix-7 completeness maps); Mateu (2023) galstreams and
    Ibata et al. (2024) tracks; Baumgardt Milky Way globular clusters (165) and Pace LVDB dwarfs
    (71); IRSA SFD98/SandF dust extinction (refPixelValueSandF).

credit:
  observed_by: "ESA Gaia (DPAC, DR4); IRSA SFD98/SandF"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4; IRSA SFD98/SandF"
  release: "Gaia DR4; galstreams / Ibata+24; Baumgardt GCs; Pace LVDB"
  usage_rules: "All public archival data; no proprietary observations used."

known_check:
  date: "2026-12-17"
  sources:
    - "Prior Skydex tidal-stream-kinks submissions (24 audited streams excluded except GD-1 and AAU-ATLAS controls; plus contemporaneous Gaia-6 submission gaia-dr4-gaia6-stream-gap-m3 on 2026-12-17)"
    - "Mateu (2023) galstreams catalog (220 tracks, 150 unique streams) and Ibata et al. (2024) STREAMFINDER atlas"
    - "Bonaca et al. (2019) GD-1; Tavangar et al. (2026, arXiv:2612.15636) AAU-ATLAS; Yang et al. (2026, arXiv:2603.09305) Indus"
    - "Baumgardt Milky Way globular clusters (165) and Pace Local Volume Database dwarfs (71)"
  result: >-
    All 31 target streams were unaudited on Skydex when this sweep ran on 2026-12-17; Gaia-6 was
    independently submitted contemporaneously (gaia-dr4-gaia6-stream-gap-m3, Gaia DR4 x DESI DR1) at
    the same phi1 = [-3.9, -1.4] dip that our Gaia DR4-only 31-stream look-elsewhere threshold places
    in our sub-threshold watchlist (z_smooth = -3.3, p_global,19 = 0.466). Indus density variations
    match Yang et al. (2026, arXiv:2603.09305) and are reported strictly as a third blind control.
    No new >=3 sigma global dark-matter subhalo perturbation survives across the 31-stream Gaia DR4 audit.

reported_to: "not yet"
---

## Plain-language summary

Invisible dark-matter subhalos flying through the Milky Way's cold stellar streams can punch gaps and pull stars into off-track spurs, providing a direct test of dark matter's small-scale structure. Auditing 31 previously unsearched cold halo streams across 2.05 million Gaia DR4 stars without query truncation, we blindly recover all three known perturbed control streams, eliminate 10 false-positive traps, and find zero new subhalo hits—setting calibrated 95% confidence upper limits across 67.6 kiloparsecs of stream length.

## Introduction

Detecting dark-matter subhalo flybys in thin halo streams tests cold versus warm/fuzzy dark matter (Bonaca et al. 2019; Tavangar et al. 2026; Yang et al. 2026). Because prior Skydex audits covered 24 streams and naive Gaia queries suffer silent TAP truncation and scanning-law artifacts, a truncation-free census of the remaining cold halo streams with calibrated completeness is needed.

## Methods

Excluding all 24 previously audited streams (retaining `GD-1`, `AAU-ATLAS`, and `Indus` strictly as blind positive controls), we fetched `2,045,427` Gaia DR4 stars (`G < 20.6`, `0.20 <= BP-RP <= 1.80`, `RUWE < 1.4`, `parallax < 0.85`) along `31` untouched `galstreams` tracks using recursive HEALPix-6 bisection (`48,000`-row guard, `0` truncated queries) paired with `33,712` equal-area HEALPix-7 scanning-law completeness cells. After masking `236` Baumgardt globular clusters and Pace LVDB dwarfs and applying distance-shifted halo CMD corridors, three automated detectors searched interior gaps (`1.5°–3.5°`), North/South off-track spurs (`0.45°–1.45°`), and spatial/PM step kinks, calibrated with `1,000–10,000` Monte Carlo look-elsewhere trials, 3D leapfrog orbit reprojection, IRSA `E(B-V)` dust, shifted-PM nulls, and `400`-trial synthetic subhalo injections per cell.

## Results

All `3/3` published controls were blindly recovered: `GD-1` (`SNR = 65.4`, gap `Z = -6.45σ`, northern spur `Z = 12.19σ`, kink `Δχ² = 99.2`), `Indus` (`SNR = 11.7`, gap `Z = -4.80σ`, northern flank `Z = 6.91σ`, CMD KS `p = 0.991`, matching Yang et al. 2026 `arXiv:2603.09305`), and `AAU-ATLAS` (northern spur `Z = 5.18σ`, PM kink `Δχ² = 108.2`, matching Tavangar et al. 2026 `arXiv:2612.15636`). Across the `31` untouched streams, `10` naive `4–19σ` triggers were eliminated by hostile vetting, leaving **`0` new `>= 3σ` global subhalo perturbations**. Synthetic injections across `19` robustly detected progenitor-free untouched streams (`380.6° = 67.6 kpc`) yield tight 95% CL upper limits:

| Perturbation Class | Effective Audited Length `L_eff` | 95% CL Upper Limit (per deg) | 95% CL Upper Limit (per kpc) |
|---|---:|---:|---:|
| Gap (`2.5°`, `85%`-depleted) | `61.9°` (`11.9 kpc`) | `< 0.0484 deg⁻¹` | `< 0.252 kpc⁻¹` |
| Gap (`3.5°`, `100%`-depleted) | `119.8°` (`22.9 kpc`) | `< 0.0250 deg⁻¹` | `< 0.131 kpc⁻¹` |
| Off-track spur (`40` stars) | `341.7°` (`60.0 kpc`) | `< 0.0088 deg⁻¹` | `< 0.050 kpc⁻¹` |
| Off-track spur (`60` stars) | `463.8°` (`83.0 kpc`) | `< 0.0065 deg⁻¹` | `< 0.036 kpc⁻¹` |

## Discussion

Hostile vetting exposed five recurring false-positive classes across the 10 rejected traps: `ibata2024` track tilt (`Gaia-7`, `Gaia-12`), HEALPix-7 scanning-law drops and Galactic-bar crossings (`Gaia-10`/`300S`, `r_peri = 2.41 kpc`), residual progenitor halos (`NGC 6397`, `Ophiuchus`), low-latitude field gradients (`C-7`, shifted-PM `nS/nN = 1.46`; `SGP-S`), and crossing streams/end tapers (`C-24` × `Orphan-Chenab`, `Tucana III`, `Yangtze`). Three clean bar-immune streams (`C-20`, `Gaia-6`, `C-22`; `r_peri = 8.8–27.1 kpc`, purity `85–89%`) show mild local dips (`p_10k = 0.027–0.056`) consistent with 19-stream Gaia DR4-only Poisson shot noise (`p_global,19 >= 0.41`); notably, our `Gaia-6` dip (`phi1 = [-3.9, -1.4]`, `z_smooth = -3.3`) matches the exact location of contemporaneous Gaia DR4 × DESI DR1 submission `gaia-dr4-gaia6-stream-gap-m3` (`2026-12-17`), illustrating how spectroscopic membership lifts sub-threshold Gaia-only dips (`p_global,19 = 0.466`) above single-stream noise. Deeper Rubin/LSST photometry and DESI DR2 spectroscopy along `C-20` and `C-22` will similarly push gap sensitivity below `50%` depletion.
