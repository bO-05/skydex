---
id: gaia-dr4-galah-accreted-halo-substellar-benchmark
name: "LP 731-27 & 7 New Accreted-Halo Substellar Candidates + 74,597-Star GALAH Splash Benchmark"
batch_count: 8
short_description: "74,597-star GALAH Splash benchmark + 8 FoV1↔FoV2-vetted accreted-halo substellar candidates (min 18–59 M_Jup)"
subtitle: "68.0% Toomre Splash FPR -> 0.0% GSE+[Fe/H]<-1.0 · LP 731-27 (50.5 M_Jup, 17σ RVS twin veto) + 7 GSE/Helmi subdwarfs · 0/10 halo nulls"
claim: >-
  A dual competing-model framework applied to GALAH DR4 (N = 74,597 clean stars) and raw Gaia DR4
  epoch astrometry and radial velocities establishes that pure Toomre kinematic halo cuts
  (v_LSR > 180 km/s) suffer a 68.0% in-situ Milky Way "Splash" false-positive rate (42.8% even for
  retrograde L_z < 0 without [Fe/H]), collapsing to 0.0% (0/253) for GSE+[Fe/H] < -1.0 and 2.7%
  (3/111) for Helmi Stream+[Fe/H] < -1.0 (5-fold held-out cross-domain ROC-AUC = 0.744 from 6D
  actions to chemistry and 0.809 reverse). Applying this benchmark exposes four kinematically hot
  planet/candidate hosts (TOI-2680.01, EPIC 201541160.01, Gaia-ASOI-05450, Gaia-TROI-00811) as
  high-[Al/Fe] (+0.23 to +0.41) in-situ Splash stars, and identifies eight previously unclaimed
  accreted-halo substellar companion candidates (18.3–58.5 M_Jup; Gaia-Sausage/Enceladus and Helmi
  Stream subdwarfs, ΔM_G = +0.29 to +1.10 mag below the Gaia DR4 solar main sequence) that pass
  independent raw 1D-AL FoV1 ↔ FoV2 held-out Keplerian cross-prediction (Δχ²_OOS = +54 to +62,115
  fixed; +23 to +62,060 blind FoV refit; beating scan-angle systematics by +56 to +59,658) against
  0/10 false positives across real GALAH-confirmed accreted-halo single-star null controls (-82.1 to
  -4.1). For lead benchmark LP 731-27 (Gaia DR4 3563562579132112000; G = 10.91, 50.5 ± 0.8 M_Jup,
  P = 1,920.5 d, Δχ²_OOS = +62,115), 49/49 clean raw Gaia DR4 RVS epochs (0/49 SB2) yield
  |K_1| = 0.35 ± 0.26 km/s (95% < 0.86 km/s, M_2 < 0.076 M_sun), matching the substellar prediction
  (0.56 km/s) while excluding an equal-mass luminous stellar twin (4.76 km/s) at 17.0σ and a
  0.5 M_1 M-dwarf companion (3.09 km/s) at 10.6σ.
claim_type: new discovery
kind: accreted-halo-substellar-companions
uat:
  - "Milky Way stellar halo"
  - "Galactic archaeology"
  - "Astrometric exoplanet detection"
  - "Substellar companion stars"
  - "Brown dwarfs"
  - "Subdwarf stars"
  - "Chemical abundances"
moving: false
hunt: extragalactic-origin-host-planets
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"
viewer: figure
coords:
  ra_deg: 163.949604
  dec_deg: -15.177789
  epoch_mjd: null
identifiers:
  - "LP 731-27"
  - "Gaia DR4 3563562579132112000"
  - "TIC 305602428"
  - "2MASS J10554819-1510354"
  - "Gaia DR4 4974572585567198592"
  - "TIC 156001741"
  - "Gaia DR4 2253676787411125248"
  - "TIC 230381281"
  - "Gaia DR4 6616064384077367040"
  - "TIC 229036555"
  - "Gaia-ASOI-00857"
  - "Gaia DR4 2498107568112192768"
  - "TIC 382379352"
  - "Gaia-ASOI-03124"
  - "Gaia DR4 2959965330101469312"
  - "TIC 146558995"
  - "Gaia DR4 3580134830703197952"
  - "TIC 380199236"
  - "Gaia DR4 1874932792992560768"
  - "TIC 279451194"
  - "Gaia-ASOI-02804"
images:
  figure: "findings/assets/gaia-dr4-galah-accreted-halo-substellar-benchmark/figure.webp"
  figure_caption: >-
    Dual competing-model vetting across GALAH DR4 and raw Gaia DR4 epoch data. (A) [Al/Fe] vs.
    [Mg/Mn] for 21,943 clean high-SNR kinematically hot GALAH DR4 stars separating low-[Al/Fe]
    accreted halo from high-[Al/Fe] in-situ Splash, exposing four kinematically hot planet/candidate
    hosts (red diamonds) as Splash stars and summarizing empirical Splash false-positive rates across
    74,597 stars. (B) Gaia DR4 color-magnitude diagram relative to the empirical local solar
    main-sequence ridge (N = 800): all eight unclaimed accreted-halo candidates sit cleanly in the
    metal-poor subdwarf locus (ΔM_G = +0.29 to +1.10 mag), while demoted disk/Splash impostor
    Gaia-ASOI-03698 ([M/H]_xp = +0.34, ΔM_G = -0.47 mag) sits above the ridge. (C) Held-out
    out-of-sample Δχ²_OOS between Gaia's independent FoV1 and FoV2 telescopes (blind Keplerian refit
    and fixed-period vs. 5-parameter null) for all eight survivors (+23 to +62,060 blind) versus 10
    real GALAH-confirmed accreted-halo single-star null controls (-82.1 to -4.1; 0/10 false
    positives). (D) Phase-folded raw Gaia DR4 RVS radial velocities of LP 731-27 (49/49 clean epochs,
    0/49 SB2), confirming |K_1| = 0.35 ± 0.26 km/s (M_2 < 0.076 M_sun at 95% CL) and ruling out an
    equal-mass luminous twin at 17.0σ.
summary_rows:
  - label: Splash benchmark
    value: "68.0% -> 0.0% FPR (N = 74,597 GALAH)"
    dim: "Toomre v>180: 68.0% Splash; GSE+[Fe/H]<-1.0: 0.0% (0/253); Helmi+[Fe/H]<-1.0: 2.7% (3/111); AUC 0.744/0.809"
  - label: lead benchmark
    value: "LP 731-27: 50.5 ± 0.8 M_Jup, P = 1,920.5 d"
    dim: "G = 10.91, [M/H]_spec = -0.69 (clean); FoV1↔FoV2 Δχ²_OOS = +62,115; 49 RVS epochs exclude twin at 17.0σ (M_2 < 0.076 M_sun)"
  - label: new halo batch
    value: "7 additional GSE & Helmi subdwarfs (18–59 M_Jup)"
    dim: "ΔM_G = +0.33 to +1.10 mag; all 8 isolated (0 blended/multipeak transits); blind FoV1↔FoV2 Δχ²_OOS = +23 to +1,356"
  - label: null calibration
    value: "0/10 real accreted-halo single-star FPs"
    dim: "GALAH-confirmed GSE single stars on raw Gaia DR4 EpochAstrometryGoldenSample give Δχ²_OOS = -82.1 to -4.1"
  - label: Splash refutations
    value: "4 GALAH hosts + Gaia-ASOI-03698 demoted"
    dim: "TOI-2680.01, EPIC 201541160.01, Gaia-ASOI-05450, Gaia-TROI-00811 have [Al/Fe] = +0.23 to +0.41 (in-situ Splash)"
reproduce:
  command: "python3 findings/code/gaia-dr4-galah-accreted-halo-substellar-benchmark/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-galah-accreted-halo-substellar-benchmark/reproduce.py"
      label: "Offline pure-stdlib verifier re-solving LP 731-27 raw FoV1↔FoV2 1D-AL & RVS fits and asserting all metrics"
    - path: "findings/code/gaia-dr4-galah-accreted-halo-substellar-benchmark/data/candidates_summary.csv"
      label: "Full astrometric, 6D orbital, CMD, FoV1↔FoV2, RV, and crowding table (8 survivors + 3 demoted/left out)"
    - path: "findings/code/gaia-dr4-galah-accreted-halo-substellar-benchmark/data/null_controls.csv"
      label: "10 real GALAH-confirmed accreted-halo single-star null controls on raw Gaia DR4 EpochAstrometryGoldenSample"
    - path: "findings/code/gaia-dr4-galah-accreted-halo-substellar-benchmark/data/lp731_27_raw_epochs.json"
      label: "Raw Gaia DR4 1D-AL transits (76 AGIS-used, FoV1=36/FoV2=40) and 49 RVS epochs of LP 731-27"
    - path: "findings/code/gaia-dr4-galah-accreted-halo-substellar-benchmark/data/galah_benchmark_summary.json"
      label: "74,597-star GALAH DR4 Splash FPR table, held-out ROC-AUCs, 4 Splash impostors, and solar MS ridge"
  data_inputs: >-
    ESA Gaia DR4 TAP & CDN77 Parquet (gaia_source, all_source_astrometry, nss_two_body_orbit,
    nss_masses, gaia_exoplanet_candidates, ap_rvs, ap_xp, EpochAstrometryGoldenSample,
    RvsEpochParametersSingle, RvsEpochParametersDouble); GALAH DR4 (mainstartable +
    vacdynamicstable via Data Central TAP); NASA Exoplanet Archive (pscomppars, cumulative, k2pandc);
    ExoFOP-TESS (TOIs, CTOIs); 2MASS; AllWISE; TIC v8.2.
credit:
  observed_by: "ESA Gaia (DR4); AAT/HERMES (GALAH DR4); 2MASS; WISE; NASA TESS & Kepler/K2"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted archival analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"
data:
  survey: "ESA Gaia DR4 + GALAH DR4 + 2MASS / AllWISE / TIC v8.2"
  release: "Gaia DR4 (Dec 2026) and GALAH DR4 public archival releases"
  usage_rules: "All inputs are public, non-embargoed archival data releases."
known_check:
  date: "2026-12-18"
  sources:
    - "All 7 prior SkyDex extragalactic-origin-host-planets entries (44 Gaia IDs & 80 designations excluded)"
    - "NASA Exoplanet Archive (6,488 confirmed planets, 9,564 KOIs, 1,806 K2)"
    - "ExoFOP-TESS (8,183 TOIs, 5,139 CTOIs)"
    - "arXiv and web literature search across Gaia DR4, LP, TIC, and 2MASS identifiers"
  result: >-
    Zero overlap with all 7 prior SkyDex submissions and zero prior substellar companion claims in
    arXiv or exoplanet catalogs for any of the eight reported targets. All eight are substellar
    brown-dwarf / planet-boundary candidates (18.3–58.5 M_Jup), not confirmed <13 M_Jup planets.
reported_to: "not yet"
---

## Summary

Identifying planets or substellar companions around stars born outside the Milky Way requires defeating two independent false-positive channels simultaneously: **in-situ heated Milky Way disk ("Splash") stars** mimicking halo kinematics on the host-origin axis, and **scan-angle systematics or equal-mass luminous stellar twins** mimicking low-mass photocentre wobbles on the companion axis. We construct a dual competing-model benchmark combining **74,597 clean GALAH DR4 chemodynamical stars** with **raw Gaia DR4 1D along-scan (`EpochAstrometryGoldenSample`) and radial-velocity (`RvsEpochParametersSingle` / `Double`) epoch time series**.

1. **Axis 1 (Origin — Real-Population GALAH DR4 Splash Calibration):** Across `21,943` clean kinematically hot GALAH DR4 stars, a pure Toomre cut (`v_LSR > 180 km/s`) suffers a **68.0% in-situ Splash false-positive rate** (`42.8%` even for retrograde `L_z < 0` without `[Fe/H]`), whereas combining action boxes with metallicity (`GSE + [Fe/H] < -1.0` or `Helmi + [Fe/H] < -1.0`) collapses Splash contamination to **0.0% (0/253)** and **2.7% (3/111)**. Applying this model exposes four kinematically hot planet/candidate hosts (`TOI-2680.01`, `EPIC 201541160.01`, `Gaia-ASOI-05450`, `Gaia-TROI-00811`) as high-`[Al/Fe]` (`+0.23` to `+0.41`) in-situ Splash stars.
2. **Axis 2 (Companion — Independent `FoV1 ↔ FoV2` & Raw RVS Vetting):** Excluding all 44 Gaia IDs and 80 host names from the seven prior SkyDex submissions, we isolate **eight new accreted-halo substellar companion candidates** (`18.3–58.5 M_Jup`, all sitting `+0.29` to `+1.10 mag` below the empirical Gaia DR4 solar main sequence, with `0` blended or multipeak transits and `0/N` SB2 epochs). Every candidate strongly passes held-out cross-prediction between Gaia's two independent telescopes (`FoV1 ↔ FoV2`, `(transit_id >> 15) & 1`), achieving `Δχ²_OOS = +54` to `+62,115` fixed (`+23` to `+62,060` under blind independent-FoV orbit refits) versus **0/10 false positives** across real GALAH-confirmed accreted-halo single-star null controls (`Δχ²_OOS = -82.1` to `-4.1`).
3. **Lead Benchmark (`LP 731-27`, `Gaia DR4 3563562579132112000`):** At `G = 10.91` (`d = 88.2 pc`, clean `flags_gspspec = 0000000000000`, `[M/H] = -0.686`, `[α/Fe] = +0.250`, `L_z = +470.5`, `e = 0.749`), its `50.5 ± 0.8 M_Jup` (`P = 1,920.5 d`) astrometric orbit collapses out-of-sample `FoV1 ↔ FoV2` RMSE by 24× (`0.909 → 0.038 mas`, `Δχ²_OOS = +62,115`), while **49/49 raw Gaia DR4 RVS epochs** (`0/49` SB2) independently constrain `|K_1| = 0.35 ± 0.26 km/s` (`M_2 < 0.076 M_sun` at 95% CL), ruling out an equal-mass luminous stellar twin (`4.76 km/s`) at **17.0σ**.

## Axis 1: GALAH DR4 Chemodynamical Splash Benchmark

From `174,659` GALAH DR4 `mainstartable ⋈ vacdynamicstable` stars, `N = 74,597` pass strict spectroscopic quality gates (`SNR_CCD3 >= 25`, `flag_sp = flag_fe_h = flag_al_fe = flag_mg_fe = flag_mn_fe = 0`). Fitting a 2-component Gaussian mixture in `([Al/Fe], [Mg/Mn], [Fe/H])` to the `21,943` kinematically hot stars (`v_LSR > 150 km/s` or `e > 0.5`) cleanly separates the low-`[Al/Fe]` accreted sequence (`[Al/Fe]_med = -0.022`, `[Mg/Mn]_med = +0.566` for retrograde `[Fe/H] < -1.0` anchors) from heated in-situ thick-disk Splash stars (`[Al/Fe]_med = +0.177`, `[Mg/Mn]_med = +0.355`).

| Kinematic / Chemodynamical Selection Cut | `N` (GALAH DR4) | Empirical Splash FPR | High-Conf Accreted |
| :--- | ---: | ---: | ---: |
| Toomre `v_LSR > 180 km/s` | 12,491 | **68.0%** | 23.1% |
| Toomre `v_LSR > 210 km/s` | 7,692 | **60.9%** | 30.2% |
| Toomre `v_LSR > 220 km/s` | 6,484 | **58.8%** | 32.1% |
| Retrograde (`L_z < 0`, no `[Fe/H]`) | 1,889 | **42.8%** | 49.0% |
| GSE box (`|L_z| < 500`, `√J_R > 30`) | 494 | **11.9%** | 79.4% |
| GSE box + `[Fe/H] < -0.7` | 394 | **5.1%** | 85.8% |
| Helmi box (`750 < L_z < 1700`, `J_z > 250`) + `[Fe/H] < -1.0` | 111 | **2.7%** | 84.7% |
| **GSE box + `[Fe/H] < -1.0`** | 253 | **0.0%** | **99.2%** |

In 5-fold held-out cross-domain prediction (`N = 15,083`, `3,634` accreted vs. `11,449` Splash), full 6D actions `(E, L_z, √J_R, √J_z, e, v_LSR)` predict withheld chemical origin with **`ROC-AUC = 0.7440`** (outperforming scalar `v_LSR` alone at `0.6924`), and chemistry alone predicts withheld 6D halo orbits with **`ROC-AUC = 0.8094`**. Cross-matching all six public planet/candidate catalogs (`NASA Exoplanet Archive`, `ExoFOP TOIs/CTOIs`, `Kepler`, `K2`, `Gaia DR4`) against GALAH DR4 (`192` matches) exposes four high-S/N dwarf hosts (`parallax_over_error = 225–841`, `M_G = 4.13–7.29`) that pass kinematic halo/eccentricity cuts yet sit unambiguously in the high-`[Al/Fe]` in-situ Splash cloud: **`TOI-2680.01`** (`e = 0.756`, `v_LSR = 229.2 km/s`, `[Fe/H] = -0.47`, `[Al/Fe] = +0.34`), **`EPIC 201541160.01`** (`e = 0.566`, `[Fe/H] = -0.92`, `[Al/Fe] = +0.41`), **`Gaia-ASOI-05450`** (`v_LSR = 181.9 km/s`, `[Fe/H] = -0.40`, `[Al/Fe] = +0.41`), and **`Gaia-TROI-00811` / `TOI-7824.01`** (`e = 0.492`, `[Fe/H] = +0.11`, `[Al/Fe] = +0.23`).

## Axis 2: Eight New FoV1 ↔ FoV2-Verified Accreted-Halo Substellar Candidates

We screened the complete Gaia DR4 `gaia_exoplanet_candidates` (`9,681` rows) and `nss_masses` (`m_2 < 0.080 M_sun`, `4,435` rows) tables, excluded all 44 Gaia IDs and 80 host names from prior SkyDex entries (including `Gaia-TROI-00640 = TOI-7019`), audited `flags_gspspec` (discarding cool-dwarf `999...` extrapolation artifacts), calibrated each host's subdwarf offset `ΔM_G` against `800` local Gaia DR4 solar-neighborhood dwarfs, and streamed raw `EpochAstrometryGoldenSample`, `RvsEpochParametersSingle`, `RvsEpochParametersDouble`, and `AllSourceAstrometry` Parquet files from ESA CDN77.

For every candidate and for **10 real GALAH-confirmed accreted-halo single-star null controls** (`|L_z| < 500`, `e > 0.7`, `[Fe/H] < -1.0`, `[Al/Fe] < 0`, `RUWE < 1.08`, absent from NSS), we split AGIS-used transits strictly by telescope field of view (`fov = (transit_id >> 15) & 1`, verified on `34/34` `106.6 min` basic-angle pairs), fit competing 5-parameter null, scan-angle harmonic (`cos 2ψ, sin 2ψ, cos 3ψ, sin 3ψ`), fixed-period Keplerian, and **blind-FoV nonlinearly refitted Keplerian** models on one FoV, and score out-of-sample on the withheld FoV (summing both folds).

| Target (Gaia DR4 ID) | Tier / Stream | `G` | `ΔM_G` | `v_LSR` / `L_z` / `e_gal` | `m_2` (`M_Jup`) | `P` (d) | `Δχ²_OOS` (5p / scan / blind) | `RMSE_OOS` (mas) | Raw RVS / Twin Check |
| :--- | :--- | ---: | ---: | :--- | ---: | ---: | :--- | :--- | :--- |
| **LP 731-27** (`3563562579132112000`) | 1A: GSE boundary (`[M/H]=-0.69`) | 10.91 | +0.29 | 182 / +471 / 0.749 | **50.5** [49.7, 51.2] | 1,920.5 | **+62,115 / +59,658 / +62,060** | 0.909 → 0.038 | `49/49` clean, `0` SB2; **17.0σ twin veto** (`M_2<0.076 M_sun`) |
| **Gaia DR4 4974572585567198592** | 1B: Helmi (`[M/H]_xp=-1.02`, 100% MC) | 14.39 | +0.70 | 172 / +951 / 0.355 | **54.7** [51.4, 58.4] | 1,405.5 | **+670 / +604 / +657** | 0.149 → 0.067 | `0/77` SB2; isolated (`0` nbr `<15"`) |
| **Gaia DR4 2253676787411125248** | 1B: Radial GSE (`[M/H]_xp=-0.87`) | 13.62 | +0.62 | 247 / +169 / 0.926 | **58.5** [50.5, 65.8] | 2,114.1 | **+973 / +1,037 / +366** | 0.154 → 0.049 | `16` clean (`0/63` SB2), `K_1=-4.2±6.0` |
| **Gaia-ASOI-00857** (`6616064384077367040`) | 1B: Helmi (`J_z=675`, 100% MC) | 14.06 | +0.44 | 247 / +1,584 / 0.401 | **21.3** [21.3, 430] | 1,687.4 | **+1,393 / +1,078 / +1,356** | 0.242 → 0.081 | `18` clean (`0/38` SB2), `K_1=-6.4±4.4` (twin open) |
| **Gaia-ASOI-03124** (`2498107568112192768`) | 1B: GSE subdwarf (`[M/H]_xp=-0.87`) | 15.23 | +1.10 | 210 / +257 / 0.862 | **18.3** [18.3, 316] | 284.1 | **+54 / +56 / +23** | 0.136 → 0.104 | `0/25` SB2; isolated (`0` nbr `<15"`) |
| **Gaia DR4 2959965330101469312** | 1C: Zero-`L_z` Polar/GSE (`J_z=962`) | 15.18 | +0.43 | 318 / +10 / 0.989 | **54.2** [48.6, 60.3] | 1,755.4 | **+420 / +392 / +416** | 0.172 → 0.103 | `0/73` SB2; isolated (`0` nbr `<15"`) |
| **Gaia DR4 3580134830703197952** | 1C: Radial GSE (`√J_R=32.2`, 100% MC) | 14.32 | +0.33 | 309 / +123 / 0.957 | **41.9** [34.9, 49.1] | 1,712.7 | **+302 / +243 / +120** | 0.140 → 0.052 | `0/27` SB2; closest nbr `14.0"` (`ΔG=+5.7`) |
| **Gaia-ASOI-02804** (`1874932792992560768`) | 1C: Radial Halo (`√J_R=32.9`) | 15.61 | +0.42 | 301 / +537 / 0.860 | **25.2** [25.2, 427] | 1,127.4 | **+316 / +244 / +300** | 0.219 → 0.107 | `0/45` SB2; closest nbr `13.1"` (`ΔG=+5.3`) |
| *10 GALAH Halo Single Nulls* | *Real GSE single controls* | *11.9–13.4* | — | *`[Fe/H]<-1`, `[Al/Fe]<0`* | *Single* | *Blind* | ***-82.1 to -4.1 (0/10 FP)*** | *0.032–0.048 (worse)* | *0/10 false positives* |

All eight survivors have `blended_transits = 0`, `ipd_frac_multi_peak = 0`, `spurious_class = 0`, `sea_env_flag = 0`, and zero `RvsEpochParametersDouble` SB2 epochs. Proper-motion-propagated 2MASS (epoch 2000.0) for `LP 731-27` yields `2MASS J10554819-1510354` (`J = 9.580`, `H = 9.099`, `K_s = 8.980`, `Qflg = AAA`; AllWISE `W1 = 8.940`, `W2 = 8.991`), confirming zero infrared excess.

## Left Out & Limitations

Three screened candidates were explicitly excluded from the verified batch to enforce strict calibration:
- **`Gaia-ASOI-03698` (`Gaia DR4 3802735426511946496`, `G = 9.42`, `7.5 M_Jup` min):** A genuinely substellar companion (`Δχ²_OOS = +2,282`; `24` RVS epochs give `M_2 < 0.042 M_sun`, `40.6σ` twin exclusion), **demoted on Axis 1** because `[M/H]_xp = +0.34`, `ΔM_G = -0.47 mag`, and `v_LSR = 158.6 km/s` (`e = 0.464`) place it in the metal-rich Milky Way disk/Splash rather than an accreted halo population.
- **`Gaia-ASOI-07900` (`Gaia DR4 2198082215349388160`, `2.9 M_Jup` min):** Unclosed `OrbitalAlternativeAcceleration` with no orbital period (`m_2,upper = 369 M_Jup`), flagged `flags_gspspec = 999002`, and `ΔM_G = +0.19 mag`.
- **`Gaia DR4 6596004992724296704` (`G = 17.66`, `72.3 M_Jup`, `P = 654.2 d`):** Extreme `esdM` subdwarf (`ΔM_G = +2.37 mag`, `[M/H]_xp = -0.96`), held out because `G = 17.66` falls below `EpochAstrometryGoldenSample` (`0` Golden-Sample transits).

**Caveats and follow-up:** None of the eight reported candidates are confirmed `<13 M_Jup` planets; all occupy the brown-dwarf / substellar-boundary regime (`18.3–58.5 M_Jup`). While Gaia DR4 RVS already closes the equal-mass luminous-twin flux-ratio degeneracy for `LP 731-27` (`M_2 < 0.076 M_sun` at 95% CL, `17.0σ` twin exclusion), its `[M/H] = -0.686` and `√J_R = 21.0` sit near the GSE/Splash boundary and warrant high-resolution `[Al/Fe]` measurement. Conversely, the seven fainter Tier 1B/1C candidates (`G = 13.6–15.6`) have stronger metal-poor subdwarf/GSE/Helmi halo credentials (`ΔM_G = +0.33` to `+1.10 mag`), but Gaia RVS noise (`σ_RV ~ 9–12 km/s`) leaves the luminous-twin flux-ratio degeneracy open until 2–3 ground-based RV epochs (`σ_RV < 0.2 km/s`) confirm dark substellar reflex amplitudes (`K_1 ~ 0.4–1.5 km/s`) alongside high-resolution `[Fe/H]` and `[Al/Fe]`.
