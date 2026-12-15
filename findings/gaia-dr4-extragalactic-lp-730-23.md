---
id: gaia-dr4-extragalactic-lp-730-23
name: LP 730-23 (Gaia-ASOI-04289)
batch_count: 6
short_description: 6 halo-orbit planet & brown-dwarf candidates (4 disk-excluded in Andrae+23)
claim: 'All-sky 6D kinematic, Andrae+23 XP metallicity, and raw per-CCD Gaia DR4 EPOCH_ASTROMETRY census of
  all 9,595 Gaia DR4 exoplanet candidates identifies 6 previously unreported planet and low-mass brown-dwarf
  candidates (4.6-18.7 M_Jup) around stars on retrograde (L_z < 0) or highly radial (e >= 0.88) Milky Way
  halo orbits — led by Gold raw-CCD-verified retrograde planetary-mass candidate LP 730-23 (Gaia-ASOI-04289;
  L_z = -574 kpc km/s, P = 1260.9 d, M_2 = 11.5-12.0 M_Jup, 488 AL CCDs, blind #1 peak 1251 d, joint 2psi/3psi
  residual dchi2 = 4.4) — compared to only 2 contested kinematic-halo hosts across 5,465 confirmed NASA
  Exoplanet Archive planets. Andrae, Rix & Chandra (2023) XP metallicities (empirically benchmarked on 1,720
  Hejazi+22 cool dwarfs: 0/1,507 disk dM false positives at mh_xgboost <= -0.95) exclude the Milky Way disk
  and Splash ([Fe/H] > -0.7) for 4 of the 6 hosts (LP 888-25: -1.17, LP 730-23: -1.09, G 17-27: -0.98,
  LP 576-37: -0.96 + Hejazi optical -1.05 to -1.40), while WT 697 (-0.65) is borderline and warm K-dwarf
  LP 719-26 (-0.45) sits in the Splash metallicity regime.'
claim_type: new discovery
kind: exoplanet-astrometric-candidates
moving: false
hunt: extragalactic-origin-host-planets
discoverer: Rick Barber (@barber5)
discovered_date: '2026-12-14'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 45
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  - legacy
  - unwise
  scale_label: 15" (~2,200 AU at 147 pc)
coords:
  ra_deg: 160.168973
  dec_deg: -11.603965
  epoch_mjd: null
identifiers:
- LP 730-23
- Gaia DR4 3760531703472052352
- Gaia-ASOI-04289
- G 17-27
- Gaia DR4 4354390509300721536
- Gaia-ASOI-04471
- WT 697
- Gaia DR4 6423042162885872768
- Gaia-ASOI-06281
- LP 888-25
- Gaia DR4 5055723587443420928
- Gaia-ASOI-00039
- LP 576-37
- Gaia DR4 1732989587058316800
- Gaia-ASOI-02496
- LP 719-26
- Gaia DR4 2994823009799571584
- Gaia-ASOI-03578
summary_rows:
- label: lead orbit
  value: 1260.9 d
  dim: 1.48 orbits (488 AL CCDs)
- label: lead mass
  value: 11.5 M_Jup
  dim: raw-CCD refit (<13 M_Jup)
- label: lead L_z
  value: -574 kpc km/s
  dim: 100% retrograde (v_T=322)
- label: batch size
  value: 6 halo hosts
  dim: 4 Gold + 2 Silver (vs 2 in NEA)
- label: scan null
  value: dchi2 = 4.4
  dim: 2psi/3psi residual (4 dof)
- label: ESA k1_a0
  value: Tier T1
  dim: p_dark = 98.9%, strict_sample
viewer_data:
  plot:
    mode: spectrum
    title: LP 730-23 Raw Per-CCD Blind Periodogram (488 AL CCDs)
    x_label: Trial Orbital Period (days)
    y_label: Delta chi2 vs 5-param Single Star
    x_log: true
    y_ref: 9.3
    y_ref_label: 2psi/3psi scan-angle null (9.3)
    highlight_x: 1260.9
    highlight_label: DR4 P = 1260.9 d (dchi2 = 122.7)
    series:
    - label: LP 730-23 blind 20-3,000 d raw-CCD scan
      type: line
      color: '#fb7185'
      points:
      - - 20.0
        - 16.27
      - - 20.58
        - 24.32
      - - 21.18
        - 4.78
      - - 21.8
        - 43.2
      - - 22.43
        - 12.25
      - - 23.08
        - 38.13
      - - 23.75
        - 23.65
      - - 24.45
        - 39.37
      - - 25.16
        - 11.5
      - - 25.89
        - 19.96
      - - 26.64
        - 25.32
      - - 27.42
        - 47.36
      - - 28.21
        - 8.19
      - - 29.03
        - 14.73
      - - 29.88
        - 13.72
      - - 30.75
        - 24.68
      - - 31.64
        - 30.06
      - - 32.56
        - 18.81
      - - 33.51
        - 17.26
      - - 34.48
        - 21.37
      - - 35.49
        - 2.83
      - - 36.52
        - 36.77
      - - 37.58
        - 17.15
      - - 38.68
        - 5.55
      - - 39.8
        - 34.43
      - - 40.96
        - 33.08
      - - 42.15
        - 17.25
      - - 43.38
        - 37.27
      - - 44.64
        - 24.23
      - - 45.94
        - 15.91
      - - 47.27
        - 11.8
      - - 48.65
        - 40.88
      - - 50.06
        - 18.56
      - - 51.52
        - 72.57
      - - 53.02
        - 8.59
      - - 54.56
        - 20.44
      - - 56.15
        - 57.05
      - - 57.78
        - 32.73
      - - 59.46
        - 8.09
      - - 61.19
        - 7.67
      - - 62.97
        - 13.86
      - - 64.8
        - 26.14
      - - 66.69
        - 18.25
      - - 68.63
        - 15.77
      - - 70.62
        - 15.66
      - - 72.68
        - 29.57
      - - 74.79
        - 18.64
      - - 76.97
        - 12.24
      - - 79.21
        - 64.24
      - - 81.51
        - 55.32
      - - 83.88
        - 13.36
      - - 86.32
        - 10.84
      - - 88.83
        - 25.63
      - - 91.42
        - 11.55
      - - 94.07
        - 5.5
      - - 96.81
        - 21.2
      - - 99.63
        - 26.64
      - - 102.52
        - 18.69
      - - 105.51
        - 7.26
      - - 108.58
        - 5.4
      - - 111.73
        - 23.6
      - - 114.98
        - 30.41
      - - 118.33
        - 17.35
      - - 121.77
        - 23.7
      - - 125.31
        - 11.18
      - - 128.96
        - 16.99
      - - 132.71
        - 11.74
      - - 136.57
        - 7.64
      - - 140.54
        - 19.26
      - - 144.63
        - 29.4
      - - 148.84
        - 22.6
      - - 153.17
        - 52.44
      - - 157.62
        - 83.23
      - - 162.21
        - 59.35
      - - 166.93
        - 55.89
      - - 171.78
        - 61.07
      - - 176.78
        - 26.64
      - - 181.92
        - 14.72
      - - 187.21
        - 13.02
      - - 192.66
        - 22.53
      - - 198.26
        - 31.53
      - - 204.03
        - 26.19
      - - 209.96
        - 25.01
      - - 216.07
        - 21.0
      - - 222.36
        - 15.23
      - - 228.82
        - 10.96
      - - 235.48
        - 14.32
      - - 242.33
        - 24.2
      - - 249.38
        - 29.15
      - - 256.63
        - 27.63
      - - 264.1
        - 24.98
      - - 271.78
        - 21.68
      - - 279.68
        - 17.62
      - - 287.82
        - 16.87
      - - 296.19
        - 18.84
      - - 304.81
        - 18.08
      - - 313.67
        - 14.99
      - - 322.8
        - 12.18
      - - 332.19
        - 10.6
      - - 341.85
        - 10.35
      - - 351.79
        - 10.59
      - - 362.03
        - 9.32
      - - 372.56
        - 6.28
      - - 383.4
        - 4.3
      - - 394.55
        - 3.45
      - - 406.02
        - 2.92
      - - 417.84
        - 2.64
      - - 429.99
        - 2.67
      - - 442.5
        - 3.03
      - - 455.37
        - 3.81
      - - 468.61
        - 5.03
      - - 482.25
        - 6.36
      - - 496.27
        - 7.58
      - - 510.71
        - 8.77
      - - 525.56
        - 9.94
      - - 540.85
        - 10.81
      - - 556.58
        - 11.06
      - - 572.77
        - 10.65
      - - 589.44
        - 9.71
      - - 606.58
        - 8.39
      - - 624.23
        - 6.82
      - - 642.38
        - 5.12
      - - 661.07
        - 3.47
      - - 680.3
        - 2.16
      - - 700.09
        - 1.57
      - - 720.45
        - 2.1
      - - 741.41
        - 3.99
      - - 762.97
        - 7.15
      - - 785.17
        - 11.24
      - - 808.01
        - 15.94
      - - 831.51
        - 21.04
      - - 855.7
        - 26.49
      - - 880.59
        - 32.31
      - - 906.2
        - 38.61
      - - 932.56
        - 45.43
      - - 959.69
        - 52.83
      - - 987.6
        - 60.81
      - - 1016.33
        - 69.32
      - - 1045.9
        - 78.21
      - - 1076.32
        - 87.19
      - - 1107.63
        - 95.82
      - - 1139.85
        - 103.51
      - - 1173.0
        - 109.63
      - - 1207.12
        - 113.67
      - - 1242.24
        - 115.32
      - - 1251.2
        - 115.4
      - - 1278.37
        - 114.61
      - - 1315.56
        - 111.86
      - - 1353.82
        - 107.56
      - - 1393.2
        - 102.26
      - - 1433.73
        - 96.44
      - - 1475.43
        - 90.5
      - - 1518.35
        - 84.7
      - - 1562.52
        - 79.23
      - - 1607.97
        - 74.16
      - - 1654.74
        - 69.53
      - - 1702.87
        - 65.34
      - - 1752.41
        - 61.58
      - - 1803.38
        - 58.2
      - - 1855.84
        - 55.18
      - - 1909.82
        - 52.48
      - - 1965.38
        - 50.06
      - - 2022.54
        - 47.89
      - - 2081.38
        - 45.94
      - - 2141.92
        - 44.19
      - - 2204.22
        - 42.61
      - - 2268.34
        - 41.18
      - - 2334.32
        - 39.89
      - - 2402.22
        - 38.72
      - - 2472.1
        - 37.65
      - - 2544.01
        - 36.68
      - - 2618.01
        - 35.8
      - - 2694.16
        - 34.99
      - - 2772.53
        - 34.25
      - - 2853.18
        - 33.57
      - - 2936.17
        - 32.95
reproduce:
  command: python3 findings/code/gaia-dr4-extragalactic-lp-730-23/verify_offline.py
  files:
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/verify_offline.py
    label: Zero-network raw-CCD refit & 2psi/3psi orthogonality verifier
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/catalog.csv
    label: Master catalog of 6 flagship halo candidates + 3 controls
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/raw_ccd_vetting_results.json
    label: 700-period blind 20-3,000 d periodograms & split-half/LOYO metrics
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/lp730_23_epoch_astrometry.csv
    label: LP 730-23 raw Gaia DR4 EPOCH_ASTROMETRY (488 AL CCDs)
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/g17_27_epoch_astrometry.csv
    label: G 17-27 raw Gaia DR4 EPOCH_ASTROMETRY (768 AL CCDs)
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/wt697_epoch_astrometry.csv
    label: WT 697 raw Gaia DR4 EPOCH_ASTROMETRY (1,023 AL CCDs)
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/lp888_25_epoch_astrometry.csv
    label: LP 888-25 raw Gaia DR4 EPOCH_ASTROMETRY (945 AL CCDs)
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/lp576_37_epoch_astrometry.csv
    label: LP 576-37 raw Gaia DR4 EPOCH_ASTROMETRY (490 AL CCDs)
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/lp719_26_epoch_astrometry.csv
    label: LP 719-26 raw Gaia DR4 EPOCH_ASTROMETRY (581 AL CCDs)
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/g165_38_epoch_astrometry.csv
    label: G 165-38 1-yr alias control EPOCH_ASTROMETRY (1,192 AL CCDs)
  - path: findings/code/gaia-dr4-extragalactic-lp-730-23/tyc3039_epoch_photometry.csv
    label: TYC 3039-527-1 runaway control EPOCH_PHOTOMETRY (111 epochs)
  repo: https://github.com/barber5/gaia-dr4-extragalactic-planets/tree/92be65e
  data_inputs: ESA Gaia DR4 TAP (gaiadr4.gaia_exoplanet_candidates, gaia_source, nss_two_body_orbit, nss_masses,
    nss_orbital_alternative_validation_criteria_k1_a0, ap_rvs, ap_chem, external.xgboost_table1), ESA Gaia DR4
    DataLink (RETRIEVAL_TYPE=EPOCH_ASTROMETRY & EPOCH_PHOTOMETRY, DATA_STRUCTURE=DATAMODEL_STANDARD), Hejazi+22
    (ApJ 927, 122), and NASA Exoplanet Archive pscomppars.
credit:
  observed_by: ESA/Gaia/DPAC
  measured_by: ESA/Gaia/DPAC (Gaia DR4 NSS & AGIS per-CCD centroids)
  found_by: Rick Barber (@barber5) with AI analysis assistance (Antigravity / Gemini)
data:
  survey: ESA Gaia
  release: Gaia DR4 (December 2026)
  usage_rules: Public ESA Gaia Archive & DataLink (CC-BY-SA-3.0-IGO)
known_check:
  date: '2026-12-14'
  sources:
  - NASA Exoplanet Archive (pscomppars, 6,477 planets)
  - SIMBAD (Harvard CfA mirror)
  - ExoFOP-TESS
  - SkyDex (1,070 findings at commit 60a36b3)
  - Zenodo REST API
  - arXiv API
  result: '0 prior exoplanet/substellar listings across NASA Exoplanet Archive, ExoFOP, SkyDex, Zenodo,
    and arXiv for all 6 flagship candidates. Known halo systems recovered and excluded: EGGR 199 (SkyDex),
    TOI-7019 (arXiv:2512.06069), HD 233832 b (NEA), and NEA benchmarks BD+20 2457 & Kapteyn''s Star.'
reported_to: GitHub (barber5/gaia-dr4-extragalactic-planets v1.2.0, commit 92be65e); Hence (hence.pub/f/26d9501c-37c3-4e53-ac2a-8d43c0e735ae);
  Zenodo auto-archive triggered
---
## Evidence

### 1. All-Sky NASA Exoplanet Archive Benchmark
Cross-matching all `6,477` confirmed planets in the NASA Exoplanet Archive (`pscomppars`) to bias-corrected ESA Gaia DR4 6D kinematics (`plx_corr = parallax - tentative_parallax_bias`, `SNR_plx >= 5`, `N = 5,465` planets across `4,034` hosts) yields **only 2 kinematic-halo host stars** (`v_Toomre >= 210 km/s`): `BD+20 2457` (`L_z = -264 kpc km/s`, dynamically unstable in N-body integrations, Horner+2014 `arXiv:1401.2793`) and `Kapteyn's Star` (`L_z = -343 kpc km/s`, contested stellar activity, Robertson+2015 `arXiv:1505.02778`).

### 2. Independent Raw Per-CCD `EPOCH_ASTROMETRY` Verification & Scan-Angle Orthogonality
Sweeping all `9,595` ESA Gaia DR4 exoplanet candidates (`7,177` with 6D kinematics plus high-`v_tan` hosts lacking Gaia RVs), eliminating 9 faint M-dwarf RVS velocity outliers via proper-motion tangential-velocity checks (`v_tan`), and excluding prior literature (`EGGR 199`, `TOI-7019`, `HD 233832 b`, `G 99-10`) yields **6 previously unreported retrograde (`L_z < 0`) and highly radial (`e >= 0.88`, `|L_z| < 500 kpc km/s`) halo-orbit planet & low-mass brown-dwarf candidates**.

For every flagship candidate we downloaded raw per-CCD along-scan centroids (`centroid_pos_al`, `DATA_STRUCTURE=DATAMODEL_STANDARD`) directly from ESA Gaia DR4 DataLink (**0 multipeak transits and 0 blended transits across all 6 hosts**) and performed independent weighted least-squares fits comparing: (i) a 5-parameter single-star null, (ii) a `2psi/3psi` scan-angle harmonic null, (iii) a 700-period blind `20-3,000 d` linear Thiele-Innes periodogram scanning Gaia's `63 d`, `182.6 d`, and `365.25 d` scanning-law alias zones, (iv) a joint `(5p + 2psi/3psi + orbit)` orthogonality test, and (v) split-half matched-filter SNRs and leave-one-year-out (LOYO) `a_0` stability.

- **Lead Gold Candidate — `LP 730-23` (`Gaia-ASOI-04289`, `DR4 3760531703472052352`):** `488` valid AL CCDs (`60` transits, `1.48` orbits, `0` multipeak/blended). Blind `20-3,000 d` scan independently recovers `#1 P_best = 1,251.2 d` (DR4 catalog `1,260.9 ± 45.0 d`) with `Δχ² = 122.7` (`ΔBIC = 79.3`, `red_χ² = 0.87`) vs `2psi/3psi` scan-angle null `Δχ² = 9.3`. Joint `(5p + 2psi/3psi + orbit)` fit retains `Δχ²(orb|scan) = 110.3` with residual scan-angle `Δχ²(scan|orb) = 4.4` (4 dof, noise). Split-half matched filter: `H1 = 13.8σ`, `H2 = 14.3σ`; LOYO `a_0 ∈ [0.324, 0.336] mas`. ESA `k1_a0` `strict_sample = True`, `tier = T1`, `p_dark = 0.989`. Raw-CCD refit mass `M_2 = 11.47 M_Jup` (catalog `11.97 M_Jup`, below the `13 M_Jup` deuterium-burning threshold) on a 100% retrograde (`L_z = -574 ± 28 kpc km/s`, `v_Toomre = 321.7 km/s`, `e = 0.82`) halo M0.5 subdwarf (`M_G = 9.30`).
- **Twin-Binary RV Falsification:** Comparing predicted primary RV semi-amplitude `K_1(q = 0.85)` for a photocenter-canceling equal-mass stellar twin against observed Gaia DR4 RVS `radial_velocity_error` and `rv_renormalised_gof` rules out equal-mass twins at **`>20σ` for `LP 719-26`** (`K_1 = 14.66` vs `rv_err = 0.70 km/s`, `rv_gof = -0.18`), **`>12σ` for `G 17-27`** (`K_1 = 8.06` vs `0.62 km/s`), and **`>7σ` for `WT 697`** (`K_1 = 12.39` vs `1.65 km/s`).

## Measured

All 6 unclaimed halo-orbit candidates (`SkyDex: 0 | NEA: 0 | Zenodo: 0 | arXiv: 0`) plus 3 documented controls (full 79-column machine-readable table in `findings/code/gaia-dr4-extragalactic-lp-730-23/catalog.csv`):

| Tier | Star (`Gaia-ASOI`) | Gaia DR4 `source_id` | `d` (`G`) | `L_z` / `v_T` / `e` | Andrae+23 `mh_xgb` (`Teff_xgb`) | `P` (`d`) / `a_0` (`mas`) | `M_2` refit / cat (`M_Jup`) | Raw CCDs / `Δχ²(orb\|scan)` / `Δχ²(scan\|orb)` |
|---|---|---|---|---|---|---|---|---|
| **GOLD** | **LP 730-23** (`ASOI-04289`) | `3760531703472052352` | `147 pc` (`15.13`) | `-574 ± 28` / `322` / `0.82` (Retrograde) | **`-1.090`** (`3941 K`, disk excl.) | `1260.9 ± 45.0` / `0.346` | **`11.5`** / `12.0` | `488` / `110.3` / `4.4` |
| **GOLD** | **LP 888-25** (`ASOI-00039`) | `5055723587443420928` | `137 pc` (`14.61`) | `+468 ± 6` / `330` / `0.88` (Radial, DR3+4) | **`-1.165`** (`3923 K`, disk excl.) | `516.4 ± 2.5` / `0.274` | `17.3` / `17.8` | `945` / `348.4` / `2.7` |
| **GOLD** | **G 17-27** (`ASOI-04471`) | `4354390509300721536` | `87 pc` (`13.19`) | `+135 ± 3` / `334` / `1.00` (Radial) | **`-0.977`** (`3965 K`, disk excl.) | `244.1 ± 0.9` / `0.197` | `15.3` / `14.9` | `768` / `269.4` / `2.1` |
| **SILVER** | **LP 576-37** (`ASOI-02496`) | `1732989587058316800` | `71 pc` (`15.39`) | `-896 ± 29` / `362` / `0.67` (Retrograde) | **`-0.961`** (`3844 K` + `esdM3.0` `-1.05..-1.40`) | `1776.1 ± 246.1` / `0.764` | **`4.6`** / `5.3` | `490` / `154.7` / `0.3` |
| **GOLD** | **WT 697** (`ASOI-06281`) | `6423042162885872768` | `127 pc` (`14.67`) | `-292 ± 9` / `380` / `1.00` (Retrograde) | `-0.646` (`3732 K`, borderline) | `298.0 ± 1.8` / `0.207` | `18.7` / `18.6` | `1023` / `316.7` / `0.7` |
| **SILVER** | **LP 719-26** (`ASOI-03578`) | `2994823009799571584` | `205 pc` (`12.64`) | `+196 ± 4` / `231` / `1.00` (Radial) | `-0.449` (`5080 K`, Splash-comp.) | `1670.9 ± 22.1` / `0.283` | `18.5` / `18.5` | `581` / `360.8` / `3.4` |

## Inferred

- **Disk/Splash Exclusion via Andrae, Rix & Chandra (2023) XP Metallicities (`4 vs. 2` Split):** Following Rohan Naidu's framing that separating the Milky Way thin/thick disk & Splash (`[Fe/H] > -0.7`, Belokurov+2020 `arXiv:1909.04679`) requires coarse metallicity rather than high-precision individual elemental abundances, we queried `external.xgboost_table1` (Andrae+23) plus APOGEE DR17, GALAH DR4 (`galah_dr4.mainstartable`), LAMOST DR9 LRS/MRS, Gaia-ESO Survey, and RAVE DR6 (`0` spectroscopic survey matches for all 6 hosts).
  - **Empirical cool-dwarf benchmark (`2,956` Hejazi+22 stars; `1,720` in `3,650-4,050 K`):** Because Andrae+23's APOGEE training set thins out below `4,000 K`, we cross-matched all `3,745` Hejazi+22 M dwarfs/subdwarfs via GAVO `gaia.dr3lite` to `external.xgboost_table1`. In our hosts' exact `3,650-4,050 K` window, **`0 / 1,507` (`0.00%`) disk `dM` stars** reach `mh_xgboost <= -0.95` (also **`0 / 268`** in our Gaia DR4 thin-disk cool dwarfs; `dM` median `= -0.30`, p01 `= -0.75`). In Hejazi's reliable `Teff <= 3,550 K` regime (`N = 1,087`), `19 / 19` (`100%`) stars with `mh_xgboost <= -0.95` are spectroscopic subdwarfs (`13 esdM`, `4 usdM`, `2 sdM`) and **`17 / 19` (`89.5%`) have true optical `[M/H] <= -0.70`** (median `-1.20`), with a conservative upward regression bias (`+0.80 dex` below `-1.2`).
  - **Four disk/Splash-excluded hosts (`mh_xgboost <= -0.96`):** `LP 888-25` (`-1.165`), `LP 730-23` (`-1.090`), `G 17-27` (`-0.977`), and `LP 576-37` (`-0.961`, independently confirmed metal-poor in Hejazi+2020/2022 `esdM3.0` at `[M/H] = -1.40 to -1.05`, though `[α/Fe]` shifts by `0.30 dex` across fits).
  - **Two hosts that do NOT exclude the disk/Splash:** `WT 697` (`-0.646`) sits on the `-0.7` boundary (where ~50% of Hejazi M dwarfs at `<= -0.65` still have `[M/H] > -0.7`), and warm `5080 K` K-dwarf **`LP 719-26`** (`-0.449`, matching Zhang+23 `qflag=0` `-0.401` and DR4 RVS ANN `-0.42`) sits squarely in Belokurov+2020's **Milky Way Splash regime (`> -0.7`)**.
- **Gaia DR4 RVS Quality Cuts:** None of the six hosts passes ESA's recommended DR4 medium-quality RVS cut (`LP 719-26` RVS `[α/Fe] = +0.18 [-0.04..+0.34]`, `Teff` half-width `438 K > 375 K`; `G 17-27` `3696 K < 3800 K` and its calibrated `ap_chem [Ca/Fe]` lacks a raw value and is excluded; four M-subdwarfs are flagged; three Hattori+24 XP matches fail precision cuts).
- **Optical Cutout Blend Check:** Visual inspection of `24" x 24"` Legacy Surveys DR10 cutouts (`LP 730-23`, `G 17-27`, `WT 697`, `LP 888-25`, `LP 576-37`) and a Pan-STARRS DR2 cutout + stack catalog check (`LP 719-26`, 0 other cataloged sources within `10.8"`) shows no obvious resolved background interloper along the `2014.5-2020.2` proper-motion tracks (`WT 697`'s nearest Gaia DR4 neighbor is `G = 20.69`, `ΔG = +6.0 mag` at `2.86"` in `2014.5`, receding to `>5"` in H2 where the `298 d` signal persists at `12.7σ`). Faint unresolved contamination inside the bright PSF cores remains open without injection-recovery completeness tests.
- **Companion Regime:** Under dark-companion assumptions (`fluxratio = 0`), `LP 576-37` (`4.6-5.3 M_Jup`) and `LP 730-23` (`11.5-12.0 M_Jup`) sit below the `13 M_Jup` deuterium-burning threshold, while `G 17-27`, `LP 888-25`, `LP 719-26`, and `WT 697` (`14.9-18.7 M_Jup`) span the super-Jupiter / low-mass brown-dwarf boundary.

## Confidence

- **Astrometric Signal (High for Gold Tier `LP 730-23`, `G 17-27`, `WT 697`, `LP 888-25`; Moderate/Baseline-Limited for Silver Tier `LP 576-37`, `LP 719-26`):** Gold stars show multi-orbit raw per-CCD signals (`1.48-6.92` orbits), blind `#1` periodogram recovery, zero `2psi/3psi` scan-angle residual (`Δχ² = 0.7-4.4`), ESA `k1_a0` Tier `T1`, and `>7σ` to `>12σ` RVS twin-binary exclusion (`G 17-27`, `WT 697`). Silver stars cover `1.04-1.05` cycles (`e = 0.72-0.79`) and need Gaia DR5 or RVs to close the period (with `>20σ` RVS twin-binary exclusion already established for `LP 719-26`).
- **Non-Disk Halo Membership (High for `LP 888-25`, `LP 730-23`, `G 17-27`, `LP 576-37`; Borderline for `WT 697`; Splash-Compatible for `LP 719-26`):** Andrae+23 `mh_xgboost <= -0.96` (`0/1,507` disk `dM` false positives in Hejazi+22) cleanly excludes the Milky Way thin/thick disk and Splash for four hosts; high-resolution spectroscopy remains needed to distinguish individual accreted dwarf-galaxy progenitors (GSE, Sequoia, Thamnos) from a metal-poor pre-disk "Aurora" tail.

## Left out

- **9 faint M-dwarf Gaia RVS RV outliers:** (`G = 15.8-17.5`, `v_tan = 10-92 km/s`, spurious `|RV| = 216-747 km/s`) excluded via tangential-velocity verification.
- **Prior literature excluded:** `Gaia-ASOI-02222` (`EGGR 199`, 2 SkyDex entries), `Gaia-TROI-00640` (`TOI-7019`, `arXiv:2512.06069`), `Gaia-ASOI-01482` (`HD 233832 b`, NEA), and `Gaia-ASOI-03926` (`G 99-10`, SIMBAD `SB*`).
- **Held-back controls (preserved in `catalog.csv`):** `Gaia-ASOI-06917` (`G 165-38`, `P = 371.6 d ≈ 1 yr`, `semi_major_axis_h3 = NaN` in ESA `k1_a0`, held back for annual-alias risk); `Gaia-RVOI-00044` (`TYC 3039-527-1`, `P = 2.951 d`, flat `2.79 mmag` Gaia epoch photometry rules out EB, but solar `[M/H] = -0.05` and `T_eff = 6754 K` indicate a likely runaway disk F-star or blue straggler); `Gaia-ASOI-05450` (`UCAC4 066-016486`, `M_2 = 4.29 M_Jup`, `exo_hrd_p = 1.00`, GALAH `[Fe/H] = -0.45` thick-disk/Splash control).

## Open questions

1. **Progenitor identification via high-resolution spectroscopy:** Start with the disk-excluded hosts `G 17-27` (`G = 13.19`), `LP 888-25` (`14.61`), `LP 730-23` (`15.13`), and `LP 576-37` (`15.39`) to confirm `[Fe/H] < -1.0` and separate accreted progenitors (GSE, Thamnos, Sequoia) from the pre-disk Aurora tail, and check whether `LP 719-26` (`G = 12.64`, `mh_xgboost = -0.45`) is indeed high-α Splash.
2. **Ground-based RVs for `LP 576-37` and `LP 730-23`:** 2-3 optical/NIR echelle RV epochs (`<= 0.5 km/s` at `G = 15.1-15.4`) separated by 6-12 months to decisively separate a `5-12 M_Jup` planet (`K_1 < 0.5 km/s`) from a photocenter-canceling `q ≈ 0.85` subdwarf twin (`K_1 = 6.7-8.7 km/s`).
3. **Full nonlinear eccentric MCMC refit & Gaia DR5 baseline:** Tighten period and eccentricity posteriors for single-cycle Silver candidates `LP 576-37` and `LP 719-26`.

## Reproduce

Run the zero-network offline verifier directly inside this repository:

```bash
python3 findings/code/gaia-dr4-extragalactic-lp-730-23/verify_offline.py
```

Full acquisition scripts, the 5.9 MB all-sky Gaia DR4 catalog CSV, the 2,956-star Hejazi+22 x Andrae+23 calibration CSV, the 5,465-planet NEA 6D benchmark CSV, and all three publication figures (`fig1`, `fig2`, `fig3`) are archived at https://github.com/barber5/gaia-dr4-extragalactic-planets (v1.2.0, commit `92be65e`).

## Corrections

- 2026-12-15 (v3): Added Andrae, Rix & Chandra (2023) Gaia DR3 XP metallicities (`external.xgboost_table1`) empirically calibrated on 2,956 Hejazi et al. (2022) optical M dwarfs/subdwarfs (`0/1,507` disk `dM` false positives at `mh_xgboost <= -0.95` in `3,650-4,050 K`; `17/19 = 89.5%` true `[M/H] <= -0.70` in `Teff <= 3,550 K`, median `-1.20`) plus APOGEE DR17, GALAH DR4, LAMOST DR9, Gaia-ESO, and RAVE DR6 crossmatches (0 hits for all 6 hosts). This splits the sample into 4 disk/Splash-excluded halo hosts (`LP 888-25: -1.17`, `LP 730-23: -1.09`, `G 17-27: -0.98`, `LP 576-37: -0.96` + Hejazi `esdM3.0`), 1 borderline host (`WT 697: -0.65`), and 1 Splash-compatible warm K dwarf (`LP 719-26: -0.45`, matching Zhang+23 `-0.40` and RVS ANN `-0.42`).
- 2026-12-15 (v2): Separated retrograde/radial kinematic selection from accreted-vs-Splash origin, documented ESA DR4 medium-quality RVS cuts, added full 16th-84th RVS intervals, excluded `G 17-27`'s uncalibrated-missing `ap_chem [Ca/Fe]`, added Hattori+24 XP, Hejazi+20/22 3-fit comparison for `LP 576-37`, 2MASS/SkyMapper photometry, and optical LS-DR10/PS1 cutouts.
- 2026-12-14: Initial submission.
