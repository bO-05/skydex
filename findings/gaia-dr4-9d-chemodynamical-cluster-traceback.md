---
id: gaia-dr4-9d-chemodynamical-cluster-traceback
name: "HD 278427"
short_description: "9D Gaia DR4 orbit traceback and 7-element chemistry link a star 127.5 pc away back to open cluster NGC 752"
claim: "A 9D action-angle and 7-element Gaia DR4 ApChem traceback search (49,696 Northern stars; 0/10 conditional null false positives) identifies four escaped open-cluster chemical siblings tracing within <25 pc of their parent clusters in the past (0 in +300 Myr future nulls), led by Gaia DR4 125384736914984704—currently 127.5 pc from NGC 752 (3.6x beyond published Gaia EDR3 tidal tails) yet rewinding to 19.2 pc at -47.0 Myr (22.2 pc in an alternative potential) with a 7-element match of chi2_7 = 0.12—alongside four 150 pc 6D+[M/H] expanding associations (0 +t expanding nulls) and a blind OB runaway control."
claim_type: new discovery
kind: dissolved-cluster-siblings-9d-traceback
uat:
  - "Open star clusters"
  - "Tidal tails"
  - "Stellar kinematics"
  - "Chemical abundances"
moving: false
hunt: gaia-stellar-common-origins

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-9d-chemodynamical-cluster-traceback/figure.webp"
  figure_caption: "Top-left: 3D Galactic-potential separation vs time (-220 to +100 Myr) for four 9D-tagged escaped siblings of NGC 752 and Melotte 25 (Hyades), showing sharp past convergence and zero +t null convergence. Top-right: 7-element Gaia DR4 ApChem fingerprint of NGC 752 core giants versus escaped sibling 125384736914984704 (chi2_7 = 0.12) and matched field giants. Bottom-left: 150 pc 6D+[M/H] expanding associations (contraction ratio vs radial expansion SNR; 0 +t expanding nulls). Bottom-right: Zero-background null validation across all four search regimes."

coords:
  ra_deg: 48.27567
  dec_deg: 33.15083
  epoch_mjd: 57936.375

identifiers:
  - "HD 278427"
  - "Gaia DR4 125384736914984704"
  - "Gaia DR4 398125914810267904"
  - "Gaia DR4 469486109244322176"
  - "Gaia DR4 488210684884782976"

batch_count: 4

summary_rows:
  - label: lead escaped sibling
    value: "127.5 → 19.2 pc (−47 Myr)"
    dim: "NGC 752 · Gaia DR4 125384736914984704 · χ²₇ = 0.12"
  - label: Hyades 9D siblings
    value: "3 traced <25 pc (0 null)"
    dim: "31.7–98.5 pc → 9.4–21.8 pc @ −17 to −163 Myr"
  - label: 150 pc expanding
    value: "4 groups (0 +t null)"
    dim: "Hyades +16.1σ, CWNU 1066 corona 4.1×, Tuc-Hor +3.4σ"
  - label: blind controls
    value: "0 / 10 cond. 9D nulls"
    dim: "NGC 752 held-out p=0.000; HD 30112+43112 1.90 pc"

reproduce:
  command: "python3 findings/code/gaia-dr4-9d-chemodynamical-cluster-traceback/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-9d-chemodynamical-cluster-traceback/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/gaia-dr4-9d-chemodynamical-cluster-traceback/escaped_9d_siblings.csv
      label: Verified 9D+ traced-back escaped siblings of NGC 752 and Melotte 25
    - path: findings/code/gaia-dr4-9d-chemodynamical-cluster-traceback/expanding_associations_150pc.csv
      label: Local 150 pc 6D+[M/H] expanding associations with radial expansion SNR
    - path: findings/code/gaia-dr4-9d-chemodynamical-cluster-traceback/summary.json
      label: Footprints, null control counts, and lead candidate metrics
  repo: null
  data_inputs: "ESA Gaia DR4 gaia_source, ap_rvs, ap_chem, and ap_hot via ESA TAP; Hunt & Reffert (2024) cluster catalog (7,167 clusters) via CfA VizieR."

credit:
  observed_by: "ESA Gaia Mission (Data Release 4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 (gaia_source + ap_rvs + ap_chem + ap_hot)"
  usage_rules: "Public ESA Gaia archival data; cite ESA/Gaia/DPAC and Hunt & Reffert (2024)."

known_check:
  date: "2026-12-17"
  sources:
    - "SIMBAD / ADS (HD 278427: #parents=0, 3 general catalog bibcodes, 0 cluster/NGC 752 associations)"
    - "Hunt & Reffert (2024) 7,167-cluster catalog"
    - "Bhattacharya et al. (2021) NGC 752 Gaia EDR3 tidal tails (~35 pc extent)"
    - "Bhat et al. (2022) Collinder 69 runaways (HD 30112 + HD 43112)"
    - "Skydex internal catalog (0 prior submissions on gaia-stellar-common-origins)"
  result: "HD 30112 + HD 43112, Hyades, NGC 752, Stock 2, CWNU 1066, and Tuc-Hor are recovered strictly as blind positive controls; Gaia DR4 125384736914984704 extends NGC 752's chemically tagged escaping population to 127.5 pc (3.6x beyond Bhattacharya+2021's ~35 pc tail), alongside three 9D-locked Hyades escapers and CWNU 1066's 4.1x-contracting 35.3 pc corona."

reported_to: "not yet"
---

## Plain-language summary

Stars born together in open clusters drift apart as the Milky Way's gravity shears them along different orbits, making scattered siblings hard to recognize by position alone. Combining Gaia DR4's 3D velocities, Galactic-potential orbit rewinding, and seven individual chemical abundances, we trace a red giant currently 127.5 parsecs from the 1.4-billion-year-old cluster NGC 752 directly back to the cluster 47 million years ago, alongside three escaped Hyades siblings and a dissolving halo around CWNU 1066.

## Introduction

Recovering dispersed members of dissolving star clusters tests how open clusters lose mass and whether multi-element chemical tagging can break kinematic degeneracies once differential Galactic rotation stretches birth groups over hundreds of parsecs. Prior Gaia EDR3 astrometric searches traced tidal tails around NGC 752 only to ~35 pc (Bhattacharya et al. 2021).

## Methods

We integrated Gaia DR4 6D orbits backward and forward in a three-component axisymmetric Milky Way potential (`v_c(8.178 kpc) = 228.6 km/s`, `|ΔE/E| < 6×10⁻⁸` over 500 Myr, cross-checked in a heavier-halo potential) across three clean footprints (`ruwe < 1.25–1.3`, SB2-excluded): (i) `49,696` Northern `ApChem` stars (`d ≤ 2 kpc`, `ϖ/σ_ϖ ≥ 25`, `σ_RV < 0.6 km/s`) clustered in 9D action-angle + `[M/H], [α/Fe], [Mg/Fe]` space and audited on four held-out elements (`Fe, Si, Ca, Ti`); (ii) `105,551` local stars (`d ≤ 150 pc`) traced over `±60 Myr`; and (iii) `957` color-guarded luminous OB stars (`M_G < 1.5`, `BP−RP < 0.45`, `Teff ≥ 13,500 K`) traced over `±15 Myr`. Every regime was calibrated against exact time-reversed (`+t`) trajectories and 10-trial `(L_z, J_z, Teff, log g)`-conditional chemical+phase shuffles, removing the smooth Galactic radial metallicity gradient.

## Results

The 9D conditional null yields `0 / 10` false positives while blindly recovering NGC 752 (`N = 13`, held-out 4-element `p = 0.000`), Stock 2 (`N = 6`, `p = 0.027`), and Melotte 25 / Hyades (`N = 6`). Tracing 7-element chemically matched action-tube stars (`25–500 pc`) backward over `-300 Myr` yields `4` siblings passing within `< 25 pc` of their parent cluster versus `0` in `+300 Myr` future nulls:

| Gaia DR4 Source ID | Parent | `d_now` (pc) | `d_min` (pc) @ `t_min` (Myr) | Alt-Pot `d_min` (pc) | `+t` Null (pc) | `χ²₇` / `[M/H]` |
|---|---|---:|---|---:|---:|---|
| **`125384736914984704`** | NGC 752 | `127.5` | **`19.2` @ `−47.0`** | `22.2` (`−50`) | `127.5` | `0.12` / `−0.092` |
| **`398125914810267904`** | Hyades | `41.6` | **`9.4` @ `−72.0`** | `6.5` (`−277`) | `41.0` | `0.13` / `+0.121` |
| **`469486109244322176`** | Hyades | `31.7` | **`9.5` @ `−17.0`** | `11.9` (`−18`) | `29.2` | `0.08` / `+0.186` |
| **`488210684884782976`** | Hyades | `98.5` | **`21.8` @ `−163.0`** | `83.3` (`−170`) | `91.3` | `0.83` / `+0.126` |

In the `150 pc` 6D+`[M/H]` sweep, four associations show `≥ 3σ` radial expansion (`0` in `+60 Myr` nulls), including a `35.3 pc`, `4.10×`-contracting dissolving corona around `CWNU 1066` (`+4.77σ`, `r_min = 8.6 pc @ −46 Myr`, `[M/H] = +0.012 ± 0.052`). The luminous-OB traceback blindly recovers the known Collinder 69 runaway pair `HD 30112 + HD 43112` (`1.90 pc @ −1.12 Myr`, `97.5%` MC `< 10 pc`, `0` `+t` nulls).

## Discussion

Unfiltered `ap_hot` (`ESP-HS`) selections suffer `59.8%` (`1,422 / 2,379`) contamination by reddened F/G dwarfs (`M_G ≥ 1.5`), which fabricated four spurious runaway pairs before color/luminosity vetting; those pairs are excluded. Similarly, traceback beyond `~150 Myr` (e.g., `488210684884782976` and Stock 2 candidate `283128990093806720`) is sensitive to the Galactic halo potential and non-axisymmetric bar/spiral perturbations, whereas `125384736914984704` (`−47 Myr`) and `469486109244322176` (`−17 Myr`) are potential-invariant. High-resolution optical spectroscopy (`R > 30,000`) of bright K0 giant `HD 278427` (`Gaia DR4 125384736914984704`, `V = 9.76`) measuring neutron-capture (`Ba, La, Eu`) and light-element (`Na, Al`) abundances against NGC 752 core giants will decisively confirm or refute its cluster birth origin.
