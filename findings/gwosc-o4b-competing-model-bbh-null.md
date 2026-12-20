---
id: gwosc-o4b-competing-model-bbh-null
name: "Competing-Model Blind LIGO O4b (GWTC-5.0) BBH Search & Missed-Merger Rate Limits"
claim_type: null-result
status: candidate
kind: gravitational-wave-search-null
hunt: public-igwn-missed-bbh-mergers
short_description: "81-hour LIGO O4b competing-model search blindly recovers 6/6 GWTC-5.0 BBHs (0/72 glitch FP) with zero missed mergers"
claim: "A blind five-model competing-hypothesis search across 81.07 h of untouched public LIGO O4b H1+L1 strain (GPS 1410756608–1411178496) recovers 6/6 (100%) confident H1+L1 GWTC-5.0 binary black hole mergers at FAR < 0.22 yr^-1 with 0/72 (0.0%) false positives on real LIGO glitches and finds zero uncataloged BBH mergers, bounding missed mergers to R_missed,95 < 10.9–45.3 Gpc^-3 yr^-1 for M_tot = 35–130 M_sun."
discovered_date: "2026-12-18"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
uat:
  - "Gravitational wave sources"
  - "Gravitational wave astronomy"
  - "Stellar mass black holes"
  - "Compact binary stars"
reported_to: "not yet"
viewer: figure
images:
  figure: findings/assets/gwosc-o4b-competing-model-bbh-null/figure.webp
  figure_caption: "(a) Held-out H1→L1 waveform alignment (η=94%, Δt=-3.42 ms) and Morlet Q-transform chirp of GW240920_124024. (b) Five-model separation of 6 recovered GWTC-5.0 BBHs vs 72 real O4b glitches and 492 non-GWTC coincidences (0/72 FP). (c) 500-slide empirical background (4.62 yr) vs zero-lag triggers. (d) 360 real-strain IMRPhenomD injection efficiency curves and 95% missed-merger rate bounds."
label:
  observing_run: "LIGO O4b (GWTC-5.0)"
  window_utc: "2024-09-19 to 2024-09-24"
  live_exposure: "81.07 h (3.38 d) H1+L1"
  positive_benchmark: "6/6 (100%) GWTC-5.0 H1+L1 BBHs"
  glitch_benchmark: "0/72 (0.0%) real-glitch FP"
  missed_mergers: "0 (FAR <= 1 yr^-1)"
  best_rate_limit: "R_missed,95 < 10.9 Gpc^-3 yr^-1 (100 M_sun)"
credit:
  observed_by: "LIGO Scientific, Virgo, and KAGRA Collaborations (GWOSC O4b_4KHZ_R1 public strain release)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"
data:
  archive: "Gravitational Wave Open Science Center (GWOSC)"
  release: "O4b_4KHZ_R1 (doi:10.7935/8emv-ag54), GPS 1410756608–1411178496 (2024-09-19T04:49:50Z to 2024-09-24T02:01:18Z)"
  detectors: "LIGO Hanford (H1), LIGO Livingston (L1), Virgo (V1 vetting)"
  usage_rules: "Public GWOSC open gravitational-wave strain data (CC-BY-4.0); derived summary tables and figures only."
known_check:
  date: "2026-12-18"
  sources:
    - "GWTC-5.0 catalog (GWOSC Event Portal)"
    - "GWOSC allevents database across GPS 1410756608–1411178496"
    - "4-OGC and IAS public BBH candidate catalogs"
    - "Prior Skydex Hunt entries (gwosc-o4c-multiday-coherent-bbh-null, gwosc-o4c-gwtc6-bbh-completeness-null — disjoint O4c run)"
  result: "Zero overlap with prior O4c Skydex entries; all 6 recovered H_BBH detections match known confident H1+L1 GWTC-5.0 BBH mergers; zero uncataloged BBH candidates remain."
reproduce:
  command: "python3 findings/code/gwosc-o4b-competing-model-bbh-null/reproduce.py"
  files:
    - path: findings/code/gwosc-o4b-competing-model-bbh-null/reproduce.py
      label: "Pure-stdlib verification of benchmarks, 500-slide FAR, Planck18 <VT>, and R_missed,95"
    - path: findings/code/gwosc-o4b-competing-model-bbh-null/summary.json
      label: "Complete O4b campaign, 500-slide background, Virgo vetting, and injection summary"
    - path: findings/code/gwosc-o4b-competing-model-bbh-null/gwtc5_positive_benchmark.csv
      label: "Blind 5-model recovery table for all 9 in-lock GWTC-5.0 triggers"
    - path: findings/code/gwosc-o4b-competing-model-bbh-null/glitch_impostor_benchmark.csv
      label: "Real LIGO O4b physical glitch and time-slide impostor benchmark (N=72)"
    - path: findings/code/gwosc-o4b-competing-model-bbh-null/injection_vt_limits.csv
      label: "360 real-strain IMRPhenomD injection efficiencies across 6 mass bins and 36 shells"
  repo: null
  data_inputs: "GWOSC O4b_4KHZ_R1 public HDF5 strain (doi:10.7935/8emv-ag54) for H1, L1, and V1 over GPS 1410756608–1411178496 (91 coincident 4096 s chunks passing DATA + CBC_CAT1 + CBC_CAT2 + NO_CBC_HW_INJ)."
---

## Evidence

We searched **81.07 hours (3.378 live days)** of untouched public LIGO O4b strain data (`O4b_4KHZ_R1`, GPS `1410756608–1411178496`, 2024-09-19 to 2024-09-24; 91 contiguous `H1+L1` science chunks) using a 244-template spinning `IMRPhenomD` matched filter (`20–512 Hz`, `M_c = 7.5–62 M_sun`, `q in {1.0, 0.55, 0.30}`, `chi_eff in {-0.4, 0, +0.4}`) paired with an explicit five-model competing-hypothesis discriminator: coherent binary black hole (`H_BBH`), broadband sine-Gaussian blip (`H_blip`), low-frequency scattered-light arch (`H_scattered_light`), incoherent coincidence (`H_incoherent_coinc`), and non-stationary noise (`H_noise`). Every candidate also faced a strict held-out cross-detector predictive lock—fitting template parameters on `H1` alone and predicting `L1` (and vice versa) within `|dt| <= 10.05 ms` without refitting—plus `p=12` equal-SNR Allen `chi^2_r` vetoing.

This blind search recovers **6/6 (100%)** confident mass-measured `H1+L1` GWTC-5.0 BBH mergers in the window at `FAR < 0.22 yr^-1`, produces **0/72 (0.0%)** false positives on real O4b physical glitches and time-slide impostors, and detects **zero** uncataloged BBH mergers (`0/492` non-GWTC zero-lag cutouts classified as `H_BBH`).

## Measured

- **Positive blind benchmark (`GWTC-5.0`):** All 6 confident `H1+L1` mergers (`GW240920_124024`, `GW240919_061559`, `GW240920_073424`, `GW240923_204006`, `GW240924_000316`, `GW240922_142106`) were blindly recovered as `H_BBH` with `rho_net_rw = 9.55–33.30`, `chi^2_r = 0.74–1.80`, held-out cross-detector retention `eta = 0.73–1.18`, `Delta ln B(H_BBH/H_blip) = +15.2 to +258.8`, and `FAR < 0.22 yr^-1` (`0` louder background triggers in `4.624 yr` of 500 unphysical time-slides).
- **Real-glitch impostor benchmark:** Across 72 real O4b single-detector glitches (up to `rho_raw = 2083`, `chi^2_r = 1.7e5`) and loudest time-slide coincidences, 35 were classified as `H_blip`, 36 as `H_scattered_light`, 1 as `H_incoherent_coinc`, and **0/72** as `H_BBH`.
- **Non-GWTC zero-lag search & Virgo check:** Across 492 non-GWTC coincidences (`max rho_net_rw = 7.87` at GPS `1410883993.845`, `H_noise`, `FAR = 491 yr^-1`, V1 offline), zero survived as `H_BBH`. The next two triggers (`1411000317.815`, `FAR = 677 yr^-1`; `1411064439.539`, `FAR = 3928 yr^-1`) showed Virgo matched-filter SNRs `1.15` and `2.34` consistent with noise.

| Source `M_tot` (`M_sun`) | Surveyed `<VT>` (`Gpc^3 yr`) | 95% Upper Limit `R_missed,95` (`Gpc^-3 yr^-1`) |
| ---: | ---: | ---: |
| 20 | 0.0105 | < 285.9 |
| 35 | 0.0661 | < 45.3 |
| 55 | 0.0711 | < 42.1 |
| 75 | 0.1839 | < 16.3 |
| 100 | 0.2747 | < 10.9 |
| 130 | 0.2384 | < 12.6 |

## Inferred

Injecting 360 isotropic spinning `IMRPhenomD` waveforms directly into 12 clean real O4b chunks (6 mass bins × 6 distance shells × 10 draws) and integrating over Planck18 flat `LambdaCDM` (`H_0 = 67.4 km s^-1 Mpc^-1`, `Omega_m = 0.315`) at the empirical `FAR <= 1 yr^-1` threshold (`rho_net_rw >= 9.00`) yields `95%` Poisson missed-merger rate bounds (`2.99573 / <VT>`) of **< 10.9–45.3 Gpc^-3 yr^-1** across `M_tot = 35–130 M_sun` and **< 285.9 Gpc^-3 yr^-1** at `20 M_sun`, confirming high completeness of GWTC-5.0 in this O4b stretch.

## Confidence

High for aligned-spin BBH mergers with `M_tot = 35–130 M_sun` in `H1+L1` coincidence (`FAR <= 1 yr^-1`). Sensitivity, glitch rejection, and background normalization are calibrated end-to-end on real O4b strain rather than analytic PSD approximations, with 6/6 real GWTC-5.0 recoveries and 0/72 real-glitch false positives.

## Left out

- **Non-`H1+L1` time:** `GW240921_201835` (`Mc_src = 15.62 M_sun`, GPS `1410985133.8`) occurred while `H1` was out of `CBC_CAT2` science lock (`L1+V1` event) and therefore lies outside our `H1+L1` coincident footprint.
- **Marginal catalog triggers:** Three low-significance `GWTC-5.0` triggers without published source chirp masses (`GW240919_215453`, `FAR = 5.1 yr^-1`; `GW240923_000715`, `FAR = 1.6 yr^-1`; `GW240923_110846`, `FAR = 8.5 yr^-1`) fell inside our chunks and were classified as `H_incoherent_coinc` (`eta < 0.63`), consistent with their catalog FARs above `1 yr^-1`.
- **Waveform physics:** Strongly precessing, eccentric, or high-mass-ratio (`q < 0.25`) binaries and sub-`7.5 M_sun` chirp-mass systems (`BNS/NSBH`) were not covered by the aligned-spin `IMRPhenomD` bank.

## Open questions

Extending this five-model framework across the full ~7-month O4b dataset, adding `L1+V1` and `H1+V1` double-coincident segments, and incorporating higher-multipole / eccentric waveform families would push `R_missed,95` below `1 Gpc^-3 yr^-1` and test whether missed BBHs cluster in misaligned-spin or eccentric corners of parameter space.

## Reproduce

Run `python3 findings/code/gwosc-o4b-competing-model-bbh-null/reproduce.py` (Python 3 standard library only) to independently verify all benchmark counts, the 500-slide background FAR floor, Planck18 `<VT>` integrals, and 95% rate upper limits from the attached CSV and JSON tables. Raw strain inputs are publicly downloadable from GWOSC (`O4b_4KHZ_R1`, `doi:10.7935/8emv-ag54`, GPS `1410756608–1411178496`).

## Corrections

None yet.
