---
id: gaia-dr4-tess-cycles57-competing-model-slb-audit
name: "Competing-Model Gaia DR4 × TESS (S1–S104) Self-Lensing BH Audit, Impostor Benchmark & Clean 2027–2029 Ephemeris"
short_description: "5-model Gaia DR4 x TESS (S1-S104) SLB BH audit: 0/16 impostor FP, 6/6 BH inj., >21σ clean null & 307 2027-2029 windows"
claim: >-
  A 5-model competing physical pulse framework (symmetric Agol self-lensing H_SL_BH vs Kumar+1995
  heartbeat, FRED flare, instrumental ramp/centroid/gap artifact, and smooth baseline, paired with
  held-out even-to-odd cadence Delta-chi2 and same-star off-phase null calibration) achieves 4/4
  H_SL_BH wins on confirmed Kepler/TESS self-lensing white dwarf binaries (3/4 strict PASS:
  KIC 6233093 at 35.8 sigma, KIC 8145411 at 17.3 sigma, SLB6 at 19.5 sigma; SLB5 H_SL_BH winner at
  10.6 sigma), 6/6 (100%) recovery on synthetic 1,000-5,000 ppm Agol BH pulses injected into real
  TESS SPOC light curves, and 0/16 (0.0%) false positives across 16 real physical impostors
  (heartbeats, M-dwarf flares, TESS orbit-edge/gap artifacts, eccentric EBs, and spotted giants).
  Applied across 95 cleanly modeled Gaia DR4 edge-on dark/high-mass binaries with superior-conjunction
  overlap in TESS Sectors 1-104 (59 in Cycles 5-7 S65-S104, 19 fresh S93-S104, 14 ultra-fresh
  S99-S104, 1 Kepler, 86 untouched by all four prior Skydex submissions), the search yields 0
  confirmed self-lensing black holes after Stage 2 Gaia sibling-orbit and off-phase referee vetting
  eliminates all 4 Stage 1 H_SL_BH finalists (1 inner P=3.62 d SB2 triple, 3 luminous B/A pulsators).
  The Stage 2 audit also exposes a systematic selection bias in raw Gaia nss_masses N_eff estimates
  (5/7 nominal >= 6 sigma exclusions are T_eff > 20,000 K B stars with artificially small nss_masses
  radii, while Gaia-BHOI-064 hosts an inner P=11.62 d SB1 sibling), leaving a clean dark >21 sigma
  exclusion on TIC 239120161 (N_eff,clean = 0.512) and 307 strictly untouched 2027-2029 windows
  across 27 verified single-orbit dark candidates.
claim_type: null-result
kind: self-lensing-black-hole-null-and-ephemeris
uat:
  - "Stellar mass black holes"
  - "Gravitational lensing"
  - "Binary stars"
  - "Compact objects"
moving: false
hunt: self-lensing-bh-tess

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-tess-cycles57-competing-model-slb-audit/figure.webp"
  figure_caption: "A: Real folded Kepler/TESS light curves and H_SL_BH Agol fits for confirmed self-lensing controls KIC 6233093 (35.8 sigma), KIC 8145411 (17.3 sigma), and SLB6/TIC 382044802 (19.5 sigma, 40 TESS cycles). B: Competing-model separation (Delta-BIC Null-SL vs minimum competitor Delta-BIC across HB, flare, and artifact) showing 6/6 synthetic BH injections and 3/4 strict confirmed SLBs (4/4 winners) separated from 0/16 real physical impostors and 4 Stage 2-scrubbed survey finalists. C: Predicted h_SL vs empirical TESS 6-sigma pulse floor across 95 conjunction-covered Gaia DR4 targets (59 in S65-S104), separating the >21 sigma CLEAN_DARK exclusion on TIC 239120161 from Gaia-BHOI-064 (inner 11.62 d SB1 triple) and 5 hot B-star R1-inflated exclusions. D: Strictly untouched 2027-2029 CLEAN_DARK observability map (27 targets, 307 predicted windows)."

identifiers:
  - "TIC 239120161"
  - "Gaia DR4 893284551107484032"
  - "Gaia-BHOI-064"
  - "TIC 248579332"
  - "Gaia DR4 2641405849113242496"
  - "SLB6 (TIC 382044802)"
  - "KIC 6233093"
  - "KIC 8145411"

summary_rows:
  - label: 5-model benchmark
    value: "6/6 BH · 0/16 FP"
    dim: "4/4 real SLBs H_SL winner (3/4 strict); 0% FP on HB/flare/artifact/EB"
  - label: TESS S1–S104 sweep
    value: "95 modeled (59 C5–7)"
    dim: "19 fresh S93–S104, 14 S99–S104, 86 untouched by 4 prior entries"
  - label: Stage 2 clean null
    value: "0 BH · N_eff = 0.512"
    dim: "TIC 239120161 >21σ CLEAN_DARK excl.; Gaia-BHOI-064 inner 11.6d SB1"
  - label: 2027–2029 catalog
    value: "27 clean targets"
    dim: "307 untouched CLEAN_DARK windows (0% overlap, 0 SB2/triples)"

reproduce:
  command: "python3 findings/code/gaia-dr4-tess-cycles57-competing-model-slb-audit/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-tess-cycles57-competing-model-slb-audit/reproduce.py
      label: Pure-stdlib offline verification script
    - path: findings/code/gaia-dr4-tess-cycles57-competing-model-slb-audit/benchmark_results.json
      label: 26-case MAST Kepler/TESS positive-control, BH-injection, and real-impostor benchmark
    - path: findings/code/gaia-dr4-tess-cycles57-competing-model-slb-audit/survey_audit.csv
      label: Full 95-target competing-model and Stage 2 sibling-table survey audit
    - path: findings/code/gaia-dr4-tess-cycles57-competing-model-slb-audit/ephemeris_2027_2029.csv
      label: 27 strictly untouched CLEAN_DARK targets and 307 predicted 2027-2029 windows
    - path: findings/code/gaia-dr4-tess-cycles57-competing-model-slb-audit/summary.json
      label: Aggregated benchmark, survey, and Stage 2 N_eff summary statistics
  repo: null
  data_inputs: "ESA Gaia DR4 (bh_two_body_orbit, nss_two_body_orbit, nss_two_body_orbit_supp, nss_masses, ap_xp, all_source_rvs, gaia_source), MAST TIC v8.2, MAST TESS SPOC/TESS-SPOC/QLP (Sectors 1-104, strictly excluding KSPSAP_FLUX), and MAST Kepler long-cadence PDCSAP"

credit:
  observed_by: "ESA Gaia Mission (DPAC, DR4); NASA TESS (SPOC, TESS-SPOC, MIT QLP); NASA Kepler"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted competing-model fitting and archive auditing; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and Stage 2 sibling-table audit; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + TESS (S1–S104) + Kepler"
  release: "ESA Gaia DR4 public TAP tables; MAST TESS Sectors 1–104 SPOC/TESS-SPOC/QLP; Kepler Q1–Q17"
  usage_rules: "All public archival data; cite ESA Gaia DR4, NASA TESS, and NASA Kepler."

known_check:
  date: "2026-12-18"
  sources:
    - "Skydex gaia-bh4-self-lensing-times"
    - "Skydex cross-dataset-self-lensing-bh-null"
    - "Skydex gaia-dr4-tess-self-lensing-bh-null (Sectors 1-92)"
    - "Skydex gaia-dr4-tess-whole-sky-self-lensing-bh-null"
    - "Kawahara et al. (2018, 2026); Masuda et al. (2019); Gaia DR4 nss_two_body_orbit & ap_xp"
  result: "86/95 modeled targets and 27/27 clean 2027-2029 ephemeris targets have 0% overlap with all four prior Skydex submissions; extends TESS coverage into Sectors 93-104 (19 fresh S93+, 14 S99+) and introduces a 26-case competing-model impostor benchmark plus full Stage 2 Gaia sibling-table referee vetting."

reported_to: "not yet"
---

## Evidence

Prior Gaia DR4 × TESS self-lensing black hole searches used single-template boxcar or inverted-top-hat matched filters and stopped at TESS Sector 92–98. We build a five-model competing physical pulse engine directly on live MAST Kepler and TESS light curves (`PDCSAP_FLUX` for SPOC/TESS-SPOC/Kepler; `SAP_FLUX` for QLP, strictly excluding `KSPSAP_FLUX`): symmetric finite-source Agol (2003) magnification (`H_SL_BH`, around predicted superior conjunction `T_sup` at `J2017.5 = BTJD 936.875`, `nu + omega = 90 deg`), Kumar et al. (1995) tidal heartbeat (`H_heartbeat`), fast-rise exponential-decay flare (`H_flare`), step/ramp + linearly detrended `SAP_BKG`/`MOM_CENTR1/2`/gap/`QUALITY` artifact (`H_artifact`), and local quadratic baseline (`H_null`). Every target is scored with held-out even-to-odd cadence predictive `Δχ²` and same-star out-of-conjunction null calibration (`z_emp`).

- **26-case MAST benchmark (`benchmark_results.json`):**
  - **Confirmed self-lensing WD binaries (`4/4` `H_SL_BH` #1 BIC winner; `3/4` strict `PASS_SL_BH`):** `KIC 6233093` (`+1,090.6 ± 30.5 ppm`, `35.8σ`, odd `Δχ² = +683.1`), `KIC 8145411` (`+775.6 ± 44.9 ppm`, `17.3σ`, odd `Δχ² = +127.3`), `SLB6 / TIC 382044802` (`+303.5 ± 15.5 ppm`, `19.5σ`, 40 TESS cycles, odd `Δχ² = +215.0`), and `SLB5 / TIC 272090787` (`+564.7 ± 53.3 ppm`, `10.6σ`, 11 cycles, `H_SL_BH` winner with `ΔBIC_art = +0.4` inside its `14,000 ppm` spot wave).
  - **Synthetic Agol BH pulses (`1,000–5,000 ppm`, `4–24 h` in real TESS SPOC `TIC 25065471`):** `6/6` (`100%`) strict `PASS_SL_BH` (`7.6–71.1σ`, `z_emp = 6.6–61.7`, `0` false vetoes).
  - **16 real physical impostors (`4` heartbeats, `4` M-dwarf flares, `4` TESS orbit-edge/gap artifacts, `4` eccentric EBs / RS CVn giants):** `0/16` (`0.0%` false-positive rate).

## Measured

- **Gaia DR4 × TESS (`S1–S104`) + Kepler sweep (`survey_audit.csv`):** From `265` viable edge-on dark/high-mass Gaia DR4 orbits (`21` `bh_two_body_orbit`, `12` `nss_two_body_orbit_supp`, `232` `G <= 13.5` `nss_two_body_orbit`; `265/265` TIC matched, `255` TESS LC matched through `S104`, `1` Kepler), `101` overlapped conjunction and **`95` passed cadence/quality cuts** (`86/95` untouched by all four prior Skydex entries; `59` in Cycles 5–7 `S65–S104`, `19` fresh `S93–S104`, `14` `S99–S104`, `1` Kepler).
- **Competing-model taxonomy & Stage 2 referee audit (`0` surviving BHs):** `32 H_heartbeat`, `30 H_null`, `17 H_artifact`, `8 H_flare`, `4 H_artifact(veto)`, and `4 H_SL_BH` (`3` passing Stage 1). Stage 2 Gaia sibling-orbit (`nss_two_body_orbit`) + `ap_xp` + `z_emp` vetting eliminates all `4` finalists: `DR4 1667513669624332032` (`TIC 166065064`, inner `P = 3.62 d` `SB2` triple, `z_emp = 3.31`), `DR4 5863456642029611904` (`TIC 440187690`, B3V/Be pulsator, `17,411 K`, `vbroad = 304 km/s`), `DR4 3028064613566257152` (`TIC 385563431`, B4V SPB pulsator, `16,465 K`), and `DR4 5792630436597296384` (`TIC 403409431`, A-star, `z_emp = 1.72`).
- **`6σ` exclusions & `N_eff` bias:** Of `7` targets nominally reaching `h_SL >= 6σ` (`N_eff,raw = 0.725`), `5/7` are hot B stars (`T_eff > 20,000 K`, `M_1 > M_2`) with artificially small `nss_masses` radii (`0.73–1.88 R_sun`) inflating `h_SL ∝ R_1^{-2}`. The clean solar-type exclusion is **`TIC 239120161` (`DR4 893284551107484032`, `CLEAN_DARK`, `G = 8.09`, `P = 17.16 d`, `M_2 = 1.93 M_sun`, `P_lens = 0.512`, `S44–46/71`)**: `+45.2 ± 28.8 ppm` vs `h_SL = 623.1 ppm` (**`> 21σ` exclusion**). **`Gaia-BHOI-064` (`TIC 248579332`, `S42 + S92`)** is null (`0.0 ± 275 ppm` vs `10,055 ppm`) and hosts an inner `P = 11.62 d` `SB1` sibling orbit (hierarchical triple candidate).
- **Clean 2027–2029 ephemeris (`ephemeris_2027_2029.csv`):** `27` strictly untouched `CLEAN_DARK` targets (`307` windows, `0%` overlap with prior entries, `0` SB2/triples), led by `TIC 453552554`, `TIC 202765999`, `TIC 317300169`, `TIC 363477914`, and `TIC 458815842`.

## Inferred

Scrubbing the five `R_1`-inflated B stars and `Gaia-BHOI-064`'s inner `SB1` triple reduces `6σ` expectancy from `N_eff,raw = 0.725` to **`N_eff,clean = 0.512`** (`0.568` including `Gaia-BHOI-064`, Poisson `P(0) = 0.599`). Naive `nss_masses`-only BH self-lensing surveys without `ap_xp` and sibling-orbit checks overestimate both candidate purity and `N_eff`.

## Confidence

High: empirically anchored by `4/4` real SLB model wins, `6/6` synthetic BH recoveries, `0/16` real impostor false positives, and direct Gaia DR4 sibling-table auditing.

## Left out

`Gaia-BH4` (`DR4 6081751760764752640`) was omitted from the untouched 2027–2029 catalog because its times were published in `gaia-bh4-self-lensing-times`. Six of `101` conjunction-overlapping targets failed baseline cadence cuts, and `10/12` viable `nss_two_body_orbit_supp` orbits had no TESS conjunction overlap.

## Open questions

Targeted TESS Cycles 8–9, Roman, and ground-based photometry of the `307` untouched `CLEAN_DARK` 2027–2029 windows, plus RV monitoring of `Gaia-BHOI-064` to separate its `11.62 d` inner `SB1` from the `123.99 d` outer orbit.

## Reproduce

```bash
python3 findings/code/gaia-dr4-tess-cycles57-competing-model-slb-audit/reproduce.py
```

Attached files (`findings/code/gaia-dr4-tess-cycles57-competing-model-slb-audit/`): `reproduce.py`, `benchmark_results.json`, `survey_audit.csv`, `ephemeris_2027_2029.csv`, and `summary.json`.

**Data inputs:** ESA Gaia DR4 (`bh_two_body_orbit`, `nss_two_body_orbit`, `nss_two_body_orbit_supp`, `nss_masses`, `ap_xp`, `all_source_rvs`, `gaia_source`), MAST TIC v8.2, MAST TESS (`S1–S104`, excluding `KSPSAP_FLUX`), and Kepler Q1–Q17.
