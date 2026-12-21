---
id: gaia-dr4-toi1130-d-and-hj-population-models
name: "TOI-1130 d"
short_description: "3D orbit of outer giant TOI-1130 d (3.5 M_J, 967 d) and 330-host Gaia DR4 hot-Jupiter completeness"
claim: "A real-population-calibrated four-model Gaia DR4 along-scan (1D-AL) search across 330 unclaimed non-NSS hot-Jupiter hosts (100% complete to d <= 320 pc, G <= 13.5; 0/28 real-impostor benchmark false positives across 15 visual binaries and 13 clean single hosts, recovering 10/18 confirmed outer giants) solves the 3D orbit of TOI-1130 d (Gaia DR4 6715688452614516736, d = 58.58 pc, G = 10.92), a planetary companion missed by all official Gaia DR4 NSS tables. Astrometry alone (57 transits, 500 AGIS CCDs, 0 multipeak, 0 blended) detects a 953 d orbit (Delta chi^2_AL = +114.3, 500-trial permutation FAP <= 0.002, FoV1<->FoV2 out-of-sample predFoV = +120.6, cosFoV = +0.86) that blindly improves 69 independent HARPS+PFS radial velocities (Korth et al. 2023) by Delta chi^2_RV = +451.6 with zero free outer-planet RV parameters. The joint Gaia DR4 1D-AL + 69-RV fit yields a globally unique (Delta chi^2 >= +65 across P = 400-4500 d) orbit with P = 967 +32/-25 d (2.65 +0.09/-0.07 yr; MAP 968.0 d, matching Gaia DR4 spurious_signal 982.9 d to 1.5%), e = 0.18 +0.09/-0.12, a_0 = 133.8 +10.5/-13.1 uas, i = 100.4 +6.3/-6.4 deg (minimum mutual inclination |i_d - i_c| = 13.0 deg with the transiting 2:1 resonant inner pair TOI-1130 b+c), a = 1.73 +0.04/-0.03 AU, and M_d = 3.52 +0.29/-0.30 M_Jup (MAP 3.42 M_Jup), beating a free linear RV trend by Delta chi^2_RV = +6.13 by matching the independent 2.5 sigma negative RV curvature and predicting a ~140 m/s RV turnaround from -117 +37/-28 m/s at 2027.0 to +23 +14/-25 m/s at 2028.0. Across 206 clean screened non-NSS hosts (98,880 real-epoch injection-recovery solves), residual non-NSS outer-giant occurrence over P = 1.5-5.0 yr is bounded at < 5.2% (5 M_J), < 2.8% (8 M_J), and < 1.9% (13 M_J) at 95% CL, isolating the remaining Gaia DR4 NSS blind spot to 2-5 M_J companions at P ~ 1.5-4 yr."
claim_type: new discovery
kind: hot-jupiter-outer-giant-companions
uat:
  - "Hot Jupiters"
  - "Space astrometry"
  - "Exoplanet dynamics"
  - "Exoplanet migration"
  - "Radial velocity"
moving: false
hunt: hot-jupiter-outer-giant-companions
reported_to: "not yet"

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-toi1130-d-and-hj-population-models/figure.webp"
  figure_caption: "A: Real-population 46-star benchmark (18 known outer giants, 15 luminous visual binaries, 13 clean single hot Jupiters; 0/28 dark false positives) and 330-host non-NSS screen in (FoV1<->FoV2 out-of-sample predFoV Delta chi^2, calibrated Delta BIC) space, isolating TOI-1130 d as the sole Tier-1 dark discovery while vetoing 28 luminous/scan-angle impostors. B: TOI-1130 d 57-transit Gaia DR4 1D-AL observed vs. joint 3D model signal split by independent FoV1 (N=27) and FoV2 (N=30) telescopes (top; Delta chi^2_AL = +109.3, raw 500-CCD Delta chi^2_CCD = +236.9) and global joint profile Delta chi^2(P) across 400-4500 d showing a unique minimum at 968 d (Delta chi^2 >= +65 over all other periods; bottom). C: Independent Korth et al. (2023) 69 HARPS+PFS RVs (inner planets b+c removed; inset shows 2019.8 curvature beat Delta chi^2_RV = +6.13 over a straight line) and falsifiable 2026-2028 turnaround forecast (-117 +37/-28 m/s at 2027.0 rebounding to +23 m/s at 2028.0). D: Real-epoch Gaia DR4 1D-AL injection-recovery completeness C(P, M_c) across 206 clean screened non-NSS hot-Jupiter hosts (parentheses: d <= 200 pc subset), with TOI-1130 d marked in the (2.65 yr, 3.5 M_J) cell."

coords:
  ra_deg: 286.376013
  dec_deg: -41.437655
  epoch_mjd: 57936.375

identifiers:
  - "TOI-1130"
  - "TOI-1130 d"
  - "TIC 254113311"
  - "Gaia DR4 6715688452614516736"

summary_rows:
  - label: "Target / Companion"
    value: "TOI-1130 d (Gaia DR4 6715688452614516736; d = 58.58 pc, G = 10.92, K7V)"
  - label: "Joint 3D Orbit (P, a, e)"
    value: "P = 967 +32/-25 d (2.65 yr; MAP 968.0 d), a = 1.73 +0.04/-0.03 AU, e = 0.18 +0.09/-0.12"
  - label: "True Mass & Geometry"
    value: "M_d = 3.52 +0.29/-0.30 M_Jup (MAP 3.42 M_J), a_0 = 133.8 +10.5/-13.1 uas, i = 100.4 +6.3/-6.4 deg (|i_d - i_c| = 13.0 deg)"
  - label: "Gaia DR4 1D-AL & RV Evidence"
    value: "57 transits (500 CCDs): Delta chi^2_AL = +109.3, Delta chi^2_CCD = +236.9, predFoV = +120.6, blind RV Delta chi^2 = +451.6, beats linear RV by +6.13"
  - label: "Benchmark & Population Bounds"
    value: "0/28 benchmark FP (10/18 pos.); 330 non-NSS screened (206 clean); 95% non-NSS UL (1.5-5 yr): <5.2% (5 M_J), <2.8% (8 M_J), <1.9% (13 M_J)"
  - label: "Falsifiable Follow-up"
    value: "2-3 HARPS/PFS/ESPRESSO RVs in 2027.0 (-117 +37/-28 m/s vs 2019.8) and 2028.0 (+23 +14/-25 m/s)"

reproduce:
  command: "python3 findings/code/gaia-dr4-toi1130-d-and-hj-population-models/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-toi1130-d-and-hj-population-models/reproduce.py"
      label: "Pure-stdlib offline verification of benchmark, TOI-1130 d joint 1D-AL+RV orbit, jackknife, and completeness bounds"
    - path: "findings/code/gaia-dr4-toi1130-d-and-hj-population-models/benchmark_46_systems.csv"
      label: "46-system real-population benchmark (18 known outer giants, 15 luminous binaries, 13 clean single HJs)"
    - path: "findings/code/gaia-dr4-toi1130-d-and-hj-population-models/toi1130_gaia_dr4_transits.csv"
      label: "57 Gaia DR4 1D-AL transits for TOI-1130 (FoV1/FoV2, scan angles, parallax factors, residuals)"
    - path: "findings/code/gaia-dr4-toi1130-d-and-hj-population-models/toi1130_harps_pfs_rvs.csv"
      label: "69 independent HARPS+PFS radial velocities (Korth et al. 2023) used for blind and joint verification"
    - path: "findings/code/gaia-dr4-toi1130-d-and-hj-population-models/population_completeness.json"
      label: "98,880 real-epoch injection-recovery completeness grid across 206 clean non-NSS hosts"
    - path: "findings/code/gaia-dr4-toi1130-d-and-hj-population-models/summary.json"
      label: "Canonical frozen fit parameters, uncertainties, vetoes, and 2026-2028 RV forecast"
  data_inputs: "ESA Gaia DR4 EpochAstrometryGoldenSample, RvsEpochParametersSingle, spurious_signal & NSS tables; NASA Exoplanet Archive; Korth et al. (2023) HARPS+PFS RVs; 2MASS/AllWISE"

credit:
  observed_by: "ESA Gaia (DR4), ESO HARPS, Magellan PFS, NASA TESS, 2MASS, and WISE"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4, NASA Exoplanet Archive, and published HARPS/PFS RVs"
  release: "Gaia DR4 (Dec 2026) & NEA (Dec 2026)"
  usage_rules: "Public archival data releases"

known_check:
  date: "2026-12-18"
  sources:
    - "All official Gaia DR4 NSS, exoplanet, and RV-constrained tables (77 hot-Jupiter hosts excluded)"
    - "Prior Skydex hot-jupiter-outer-giant-companions submissions (38 audited hosts excluded) and Skydex llms.txt"
    - "arXiv API search for TOI-1130, TIC 254113311, and Gaia DR4 6715688452614516736 (7 papers; Korth+23 & Borsato+24 report only an unsolved linear RV drift)"
  result: "Zero prior Gaia DR4 astrometric or joint 3D orbital solutions for TOI-1130 d in official DR4 tables, Skydex, or arXiv."
---

## Summary

We present a real-population-calibrated four-model Gaia DR4 along-scan (1D-AL) search for dark outer giant companions around **330 unclaimed non-NSS hot-Jupiter hosts** (100% volume-complete to `d <= 320 pc, G <= 13.5`), strictly excluding all official Gaia DR4 astrometric/orbital/RV-constrained NSS systems and all 38 hosts from prior Skydex hot-Jupiter submissions (`gaia-dr4-hot-jupiter-outer-giant-companions`, `gaia-dr4-toi1408-d-3d-orbit`). Calibrated directly on real Gaia DR4 `EpochAstrometryGoldenSample` transits of **46 benchmark hosts** (18 confirmed outer giants, 15 luminous visual binaries, 13 clean flat-RV single hot Jupiters), our pipeline dynamically detects **10/18** confirmed outer giants (**6/18** passing all strict single-star cleanliness flags, as 4 known positives also host wide stellar companions or scan harmonics) while achieving **0/28 (0.0%) real-impostor false positives**.

Across the 330 screened non-NSS hosts, the pipeline vetoes **28 luminous/scan-angle impostors** and identifies **one flagship Tier-1 dark planetary discovery missed by all official Gaia DR4 NSS tables: TOI-1130 d** (`Gaia DR4 6715688452614516736`, `d = 58.58 pc`, `G = 10.92`, K7V). TOI-1130 is a JWST-observed system (Barat et al. 2026) hosting a transiting inner mini-Neptune (`TOI-1130 b`, `4.07 d`) and hot/warm Jupiter (`TOI-1130 c`, `8.35 d`) in a 2:1 mean-motion resonance (MMR), where Korth et al. (2023) and Borsato et al. (2024) measured an unsolved `+0.486 m/s/d` linear RV drift over a 68-day HARPS+PFS baseline. Combining Gaia DR4 1D-AL epoch astrometry with all 69 published HARPS+PFS RVs solves the globally unique 3D orbit of **TOI-1130 d**: `P = 967 +32/-25 d` (`2.65 yr`), `a = 1.73 +0.04/-0.03 AU`, `e = 0.18 +0.09/-0.12`, `i = 100.4 +6.3/-6.4 deg`, and `M_d = 3.52 +0.29/-0.30 M_Jup`. Near-coplanarity (`|i_d - i_c| = 13.0 deg`) and low eccentricity directly explain how the inner 2:1 resonant pair survived alongside a `3.5 M_J` outer giant, favoring quiet disk-driven migration over violent Kozai-Lidov scattering. Finally, `98,880` real-epoch injection-recovery solves across our `206` clean screened non-NSS hosts bound the residual non-NSS outer-giant occurrence over `P = 1.5-5.0 yr` to `< 5.2%` (`5 M_J`), `< 2.8%` (`8 M_J`), and `< 1.9%` (`13 M_J`) at 95% CL, demonstrating that Gaia DR4 NSS tables already capture nearly all massive (`>= 8 M_J`) outer companions while leaving a quantifiable `2-5 M_J`, `1.5-4 yr` blind spot exemplified by TOI-1130 d.

## Sample Construction, Prior-Art Audit, and Four-Model Benchmark

Starting from `801` unique confirmed hot-Jupiter hosts (`P_b <= 15 d`, `M_b in [0.25, 13] M_J`) in the NASA Exoplanet Archive, `792` cross-match cleanly to `gaiadr4.gaia_source` and 11 Gaia DR4 sibling tables (`nss_acceleration_astro`, `nss_two_body_orbit`, `nss_two_body_orbit_supp`, `nss_multiple_orbits`, `gaia_exoplanet_candidates`, `rv_combined_orbital_solutions`, `rv_constrained_single_systems`, `rv_constrained_multiple_systems`, `all_source_rvs`, `ap_xp`, `spurious_signal`). Exactly `77` hosts reside in official astrometric, orbital, or RV-constrained NSS tables; notably, `352` of `358` `gaia_exoplanet_candidates` hits are inner-planet `planetary transit` detections (`Gaia-TROI-*`) and are retained rather than mistakenly excluded. Removing the `77` official NSS hosts and all `38` hosts audited in prior Skydex submissions leaves `697` unclaimed non-NSS hosts. From this pool we fetched and analyzed real Gaia DR4 `EpochAstrometryGoldenSample` transits (aggregated per transit with empirical intra-transit CCD scatter scaling and a `25 uas` systematic floor) for **330 hosts**, achieving **100% completeness** for `d <= 320 pc, G <= 13.5` (`257/257`; `116/116` at `d <= 200 pc, G <= 13.0`) plus all hosts with `astrometric_gof_al >= 2.0`, `RUWE >= 1.08`, `TTV == 1`, or `astro_circ_freq_fap < -2.5`.

For every host we fit four competing models to the exact 1D-AL observation equation `w_AL(t, psi) = da* sin(psi) + dd cos(psi) + Pi_AL * plx + t * pmra * sin(psi) + t * pmdec * cos(psi)`:
1. **`M0` (5-parameter single star)**;
2. **`M1` (7-parameter constant sky acceleration)**;
3. **`M2` (12-parameter 3D Keplerian orbit)** searched over `P = 180-4500 d`;
4. **`M3` (9-parameter `2psi + 3psi` scan-angle systematic**, extended to `5psi` for all survivors) to test for unresolved luminous binaries and optical crowding.

Each dynamical detection is further validated by **FoV1 <-> FoV2 out-of-sample cross-validation** using `transit_id` bit 15 (which alternates between Gaia's two independent telescopes separated by `106.5 deg` / `1.775 hr`, verified on `20/20` consecutive transit pairs on `HAT-P-13`). Calibrated against **46 real benchmark systems** (`benchmark_46_systems.csv`), our Tier-1 dark-companion gate (`Delta BIC_cal >= 10`, `F >= 6`, `predFoV >= 15`, `cosFoV >= 0.75`, `survSys >= 15`, plus `sy_snum == 1`, `blended == 0`, `ipd_frac_multi_peak < 5`, `ipd_gof_harmonic_amplitude < 1.5`, `C* <= 0.08`, `SB2 == 0`, `astro_scanangle_sig35 <= 5.0`, `M_2 <= 80 M_J`) dynamically recovers **10/18** confirmed outer giants (**6/18** passing every strict single-star cleanliness flag) and **0/28 (0.0%) false positives** (`0/13` clean single HJs, max `Delta BIC_cal = +0.2`, max `predFoV = +8.8`; `0/15` luminous visual binaries):

| Population / Benchmark Pool | N | Dynamical (`Delta BIC>=10, predFoV>=15`) | Strict Tier-1 Dark Pass | Notes |
|---|---:|---:|---:|---|
| Benchmark: confirmed HJ + outer giant | 18 | **10** | **6** | `Delta BIC_cal = +10.1` to `+495.6`, `predFoV = +24.1` to `+590.9` (4 of 10 have wide binary/scan flags: `WASP-8`, `ups And`, `HD 187123`, `HD 68988`) |
| Benchmark: luminous visual/hierarchical binary | 15 | 5 | **0** | 100% vetoed by `sy_snum`, `blended`, `ipd_mp`, `ipd_ha`, `scan35`, or `M_2 > 80 M_J` |
| Benchmark: clean flat-RV single HJ | 13 | 0 | **0** | Max `Delta BIC_cal = +0.2`, max `predFoV = +8.8` |
| Unclaimed non-NSS screen (`d <= 320 pc` complete) | 330 | 29 | **1** | **TOI-1130 d** sole Tier-1 dark discovery (`28` luminous/scan impostors vetoed; `WASP-38` marginal `Delta BIC = -8.1` null) |

Prior-art checks confirm zero Gaia DR4 3D orbital claims for `TOI-1130 d` (`TIC 254113311` / `Gaia DR4 6715688452614516736`) on Skydex (`llms.txt`) or arXiv (only 7 papers mention TOI-1130: Huang et al. 2020; Korth et al. 2023; Borsato et al. 2024; Barat et al. 2026; plus 3 theory/survey papers; none solve the outer orbit).

## Discovery and Cross-Modality Confirmation of TOI-1130 d

### Why Gaia DR4 NSS Missed TOI-1130 d
In `gaiadr4.gaia_source`, TOI-1130 has modest excess scatter (`RUWE = 1.184`, `astrometric_gof_al = 5.64`, `astrometric_excess_noise = 77 uas`, `ipd_frac_multi_peak = 0`, `ipd_gof_harmonic_amplitude = 0.275`, `57` matched transits) and is absent from `nss_acceleration_astro`, `nss_two_body_orbit`, `nss_two_body_orbit_supp`, `nss_multiple_orbits`, and astrometric `gaia_exoplanet_candidates` (it appears only as a `planetary transit` candidate for the inner planet). Because `P = 968 d` completes `~2.1` full orbital cycles inside Gaia DR4's 5.5-yr window, a constant sky acceleration averages out while the `~130 uas` semi-major axis sits just below the `nss_two_body_orbit` release threshold. Tellingly, `gaiadr4.spurious_signal` independently flags `1 / astro_circ_freq = 982.9 d` (`log10 FAP = -4.61`, `astro_scanangle_sig35 = 3.13`)—the **only** unclaimed non-NSS hot-Jupiter host in the entire sky with `log10 FAP < -2.5` and `P_circ > 200 d` (all 34 other `log10 FAP < -2.5` hosts cluster at Gaia scan-precession harmonics `11-183 d` with `scan35 = 4.5-42.9`).

### Astrometry-Only Detection and Blind Out-of-Fit RV Confirmation
Across `57` Gaia DR4 transits (`27` FoV1, `30` FoV2; `500` raw AGIS-used CCDs, `0` multipeak, `0` blended), the astrometry-only 3D Keplerian fit gives `P = 952.6 d`, `a_0 = 121.0 uas`, `M_d = 3.22 M_J`, reducing the 5-parameter `chi^2_AL` from `149.26` to `34.96` (`Delta chi^2_AL = +114.3`, `Delta BIC_cal = +82.4`). Five independent diagnostics confirm the signal is real and not instrumental:
- **500-trial scan-angle-preserving permutation test:** `0/500` null exceedances (`max null Delta chi^2 = 67.0`, `FAP <= 0.002`).
- **Independent FoV1 <-> FoV2 cross-validation:** `predFoV = +120.6`, `cosFoV = +0.86`; chronological first-half <-> second-half prediction `predT = +31.2`.
- **Scan-angle systematic survival (`2psi + 3psi + 5psi`):** `surv235 = +83.2` (rules out optical crowding or unresolved luminous binaries).
- **Raw CCD consistency & leave-one-transit-out jackknife:** Evaluating the joint orbit on all `500` raw AGIS CCDs improves `chi^2_CCD` from `1087.1` (`RMS = 140.3 uas`) to `850.2` (`RMS = 124.7 uas`, `Delta chi^2_CCD = +236.9`); dropping any single transit leaves `min Delta chi^2_AL = 98.44` (median `107.90`, full `109.29`).
- **Blind cross-modality RV test:** Evaluating the astrometry-only 3D orbit directly on all `69` independent HARPS (`49`) + PFS (`20`) RVs from Korth et al. (2023; `BTJD 1738.53-1806.52`, `2019.69-2019.88`, fitting only the inner `b+c` orbits and instrument offsets) improves `chi^2_RV` by **`Delta chi^2_RV = +451.6`** (`792.4 -> 340.8`) with **zero free outer-planet RV parameters**.

### Joint 3D Orbital Solution, Vetting, and 2026-2028 Forecast
Simultaneously fitting the `57` Gaia DR4 1D-AL transits and `69` HARPS+PFS RVs (with `1.5 m/s` RV jitter in quadrature and `200`-draw parametric bootstrap uncertainties using conservative `1.21x` RV error scaling) yields a **globally unique** solution across `P = 400-4500 d` (`Delta chi^2 >= +65.0` at all periods outside `900-1050 d`). Critically, the joint 3D orbit achieves `chi^2_RV = 88.17`—**beating a free linear RV trend (`chi^2_RV = 94.30`) by `Delta chi^2_RV = +6.13`** because it naturally reproduces an independent `2.5 sigma` negative RV curvature (`d^2v/dt^2 = -0.00459 +/- 0.00183 m/s/d^2`, `Delta chi^2_quad = +6.26`) present inside the 68-day HARPS+PFS dataset alongside the `+0.4855 +/- 0.0184 m/s/d` slope (`+0.486 m/s/d` in Borsato et al. 2024):

| Parameter | Joint MAP | Bootstrap Posterior (16-50-84%) | Notes |
|---|---:|---:|---|
| Orbital period `P` (d / yr) | `968.0` / `2.650` | **`967 +32 / -25` d** (`2.65 +0.09/-0.07` yr) | Unique by `Delta chi^2 >= +65`; `spurious_signal` = `982.9 d` |
| Eccentricity `e` | `0.163` | **`0.18 +0.09 / -0.12`** | Low-to-moderate eccentricity |
| Photocenter semi-major axis `a_0` (uas) | `129.8` | **`133.8 +10.5 / -13.1`** | `~10 sigma` astrometric amplitude (`M_* = 0.745 M_sun`) |
| Inclination `i` (deg) | `100.5` | **`100.4 +6.3 / -6.4`** | Near-coplanar with `TOI-1130 b+c` (`i_c = 87.43 deg`, `|i_d - i_c| = 13.0 deg`) |
| Longitude of ascending node `Omega` (deg) | `168.5` | **`168.4 +6.7 / -6.9`** | Pinned jointly by 1D-AL + RV sign |
| Argument of periastron `omega_*` (deg) | `230.4` | **`229 +25 / -25`** | Stellar reflex orbit |
| Semi-major axis `a` (AU) | `1.736` | **`1.73 +0.04 / -0.03`** | `q_d / a_c = 19.9` (`R_H = 0.197 AU`), deeply Hill stable |
| True companion mass `M_d` (`M_Jup`) | `3.42` | **`3.52 +0.29 / -0.30`** | Planetary regime (`11.5 sigma` mass detection) |
| Reflex RV semi-amplitude `K_1` (m/s) | `85.1` | **`87.0 +8.9 / -8.7`** | Matches `+0.486 m/s/d` slope & `-0.0046 m/s/d^2` curvature |
| `chi^2_AL` (`57` transits) / `chi^2_RV` (`69` RVs) | `39.97` / `88.17` | `red. chi^2_AL = 0.89` | `Delta chi^2_AL = +109.3`; beats linear RV by `+6.13` |

**Luminous-companion & background vetoes:** (i) Gaia DR4 lists only one neighbor within `10"` (`6715688452613057664` at `3.85"`, `G = 18.05`, `Delta G = +7.13`), which is an unrelated distant background star (`plx = 0.27 mas`, `pm = (-2.06, -1.12) mas/yr` vs TOI-1130 `plx = 17.07 mas`, `pm = (+12.69, -27.40) mas/yr`); (ii) `19` valid raw Gaia DR4 `RvsEpochParametersSingle` epochs (`2015.17-2019.79`, `0/19` SB2) show a flat linear drift of `+52.2 +/- 120.4 m/s/yr`, ruling out `> 1 km/s` stellar/brown-dwarf companions; (iii) 2MASS+AllWISE photometry (`V = 11.60`, `G = 10.92`, `Ks = 8.35`, `W1 = 8.27`, `W2 = 8.34`, `W1 - W2 = -0.073`) shows a clean K7V photosphere with zero infrared excess; and (iv) the predicted Roemer light-travel-time half-amplitude is `3.73 s`, consistent with being subdominant to the `~150 min` 2:1 MMR TTVs of `TOI-1130 b+c`.

**Falsifiable 2026-2028 observational test:** Relative to the `2019.8` HARPS/PFS outer-companion RV zero point, the joint bootstrap posterior predicts an RV trough of **`-117 +37 / -28 m/s`** around **`2027.0`** (`-68 +45/-50 m/s` at `2026.5`), followed by a sharp **`~140 m/s` turnaround** rising to **`+23 +14 / -25 m/s`** by **`2028.0`**. Just `2-3` precision RV epochs with HARPS, PFS, or ESPRESSO across `2026.8-2028.0` will decisively test the orbit.

## Vetoed Non-NSS Impostors and Population Completeness

Across the 330 screened unclaimed non-NSS hosts, **28** systems crossed the raw dynamical threshold (`Delta BIC_cal >= 10`, `predFoV >= 15`) and were cleanly rejected as luminous/stellar/scan-angle impostors—including scan-angle harmonic variables killed by the `2psi + 3psi + 5psi` test (`WASP-131`, `TOI-5350`, `HATS-24`, `WASP-108`, `TOI-1855`), `0.7"-1.0"` Gaia DR4 visual binaries (`WASP-93`, `HAT-P-28`, `TOI-3321`), and stellar-mass binary `HAT-P-33` (`265 M_J`, `scan35 = 10.2`). One clean host (`WASP-38`, `d = 136.6 pc`) reached marginal sub-threshold `predFoV = +14.9` (`Delta BIC_cal = -8.1`) and is retained as a null.

To quantify what remains hidden in the `206` clean dark-eligible screened non-NSS hosts (`173` within `d <= 320 pc`, `73` within `d <= 200 pc`), we injected `10` isotropic 3D Keplerian orbits (`e ~ U[0, 0.4]`) per star at each cell of a `6 x 8` `(M_c, P)` grid (`98,880` total solves) using each star's **actual** Gaia DR4 transit timestamps, scan angles, parallax factors, FoV1/FoV2 tags, and calibrated transit errors, evaluated through the exact Tier-1 detection gate:

| True Mass `M_c` (`M_J`) | `P = 1.5-5.0 yr` Mean Completeness (All 206 Clean) | `d <= 200 pc` Mean Completeness (73 Clean) | Effective Stars `N_eff` (All 206) | Non-NSS Detections | Residual Non-NSS 95% CL Upper Limit |
|---:|---:|---:|---:|---:|---:|
| `2.0` | `7.7%` | `21.3%` | `15.9` | `0` | `< 18.8%` |
| `3.5` | `17.0%` | `42.0%` | `35.0` | **`1` (`TOI-1130 d`)** | **`< 13.6%`** (point est. `2.9%`) |
| `5.0` | `28.1%` | `60.5%` | `57.9` | `0` | **`< 5.2%`** |
| `8.0` | `51.3%` | `85.2%` | `105.8` | `0` | **`< 2.8%`** |
| `13.0` | `77.1%` | `96.8%` | `158.7` | `0` | **`< 1.9%`** |

Together with the `20` official Gaia DR4 astrometric/orbital/RV-NSS hosts already present within `d <= 200 pc, G <= 13.0` (`N = 138` total HJ hosts), these completeness limits show that official Gaia DR4 NSS tables already capture nearly the entire massive (`>= 8 M_J`, `1.5-5 yr`) outer-companion population around nearby hot Jupiters, while leaving a distinct `2-5 M_J`, `1.5-4 yr` discovery window where joint 1D-AL + RV modeling unlocks systems like TOI-1130 d.

## Reproduction

All benchmark results (`benchmark_46_systems.csv`), TOI-1130 Gaia DR4 1D-AL transits (`toi1130_gaia_dr4_transits.csv`), Korth et al. (2023) HARPS+PFS RVs (`toi1130_harps_pfs_rvs.csv`), population completeness grid (`population_completeness.json`), and canonical summary (`summary.json`) are bundled under `findings/code/gaia-dr4-toi1130-d-and-hj-population-models/`. Running `python3 findings/code/gaia-dr4-toi1130-d-and-hj-population-models/reproduce.py` (pure Python standard library, offline, zero external dependencies) recomputes and asserts every reported statistic, jackknife bound, blind RV prediction, and 95% completeness limit (`EXIT 0`).

## References

- Barat, S., et al. (2026), arXiv:2605.02036 (JWST atmosphere of TOI-1130 b)
- Borsato, L., et al. (2024), A&A / arXiv:2407.06097 (CHEOPS photodynamical analysis and `+0.486 m/s/d` RV trend of TOI-1130)
- ESA Gaia Collaboration (2026), Gaia Data Release 4 (`gaiadr4.gaia_source`, `EpochAstrometryGoldenSample`, `RvsEpochParametersSingle`, `spurious_signal`, NSS tables)
- Huang, C. X., et al. (2020), ApJL 892, L7 / arXiv:2003.10852 (Discovery of TOI-1130 b and c)
- Korth, J., et al. (2023), A&A 675, A115 / arXiv:2305.15565 (49 HARPS + 20 PFS RVs and photodynamical 2:1 MMR solution of TOI-1130)
