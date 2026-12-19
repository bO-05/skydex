---
id: gaia-dr4-bh-impostor-triples
name: 339 Gaia DR4 Candidate Compact Hierarchical Triples
batch_count: 339
short_description: 339 Gaia DR4 candidate triples, 1,769-star masked TESS survey, 7 priority triples, and dynamical mass of HD 213036
subtitle: 339 catalog triples · 1,769-star masked TESS survey (40 candidates, 7 priority) · HD 213036 (5.40 M☉) · Zenodo v2.0.0 10.5281/zenodo.25327250
claim: I report Zenodo v2.0.0 (10.5281/zenodo.25327250, Concept DOI 10.5281/zenodo.25047081, superseding v1.0.0 10.5281/zenodo.25047082), pairing my 339-system all-sky Gaia DR4 + NASA TESS catalog of candidate compact hierarchical triples (potential compact-object orbit-search contaminants, not 339 confirmed black-hole impostors) with a masked 1,769-star TESS survey, 7 priority candidates, and a model-independent light-travel-time (LTTE) dynamical mass of 5.40 M☉ (conditional 95% range 4.23–6.89 M☉) for the bright flagship system HD 213036 (HIP 110854 / TIC 197662904 / Gaia DR4 2001333543090468736). In the 339-system catalog (catalog.csv), 68 have unrounded Gaia DR4 M₂ ≥ 3 M☉ (69 at 3-decimal CSV rounding), 44 retain M₂,lower ≥ 3 M☉, 63/68 (64/69) are non-dark, 53/68 (54/69) carry Gaia's primary-mass flag M, 0/339 appear in bh_two_body_orbit, and TESS confirms 47 systems (42 CONFIRMED_DUAL_EB) alongside 18 ETV/LTTE detections including TIC 72449166 (χ² from 507.61 to 0.02). In the masked 1,769-star TESS survey outside Gaia DR4 vari_eclipsing_binary, I identify 40 additional eclipse candidates (including 9 with prior external EB entries and 1 neighbour-period blend, TIC 276202955), finding a 2.99× edge-on enrichment (27/694 vs. 13/999, p = 0.00089; 2.88×, p = 0.00144 excluding the blend; 3.60×, p = 1.2 × 10⁻⁸ across all 1,769 stars) while showing that a sharp 3 M☉ break is unreplicated (inter-mass-bin p = 0.715). Seven priority candidates reproduce in Gaia epoch photometry and halve LTTE timing scatter with zero automated TESS blend warnings and zero prior VSX/TESS-EB/Gaia-DR3-EB entries, led by HD 213036 (P_in = 2.352305 d, P_out = 2059.1 d, e = 0.726, LTTE 522 → 71 s), whose outer orbit matches an independent archival OHP SOPHIE radial velocity to 0.20 km/s; gravitational binding and discovery priority remain provisional pending high-resolution spectroscopy.
claim_type: new discovery
status: candidate
kind: compact-hierarchical-triple-candidates
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-10'
viewer: data-plot
images:
  cutout: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- HD 213036
- HIP 110854
- TIC 197662904
- Gaia DR4 2001333543090468736
- ZTF J035822.03+570300.1
- TIC 72449166
- Gaia DR4 469618600393556096
- HD 8560
- TIC 352838624
- Gaia DR4 531656619844910720
- TIC 420295471
- Gaia DR4 524042192591198592
- TIC 183775808
- TIC 307257111
- TIC 81251877
- TIC 397974570
- TIC 339299510
- TIC 19556149
summary_rows:
- label: catalog & survey
  value: 339 catalog · 1,769 masked TESS
  dim: 68 unrounded (69 CSV) M₂ ≥ 3 M☉; 40 additional masked eclipse candidates; 7 priority
- label: edge-on excess
  value: 2.99× masked (p = 0.00089)
  dim: Full 1,769-star TESS 3.60× (p = 1.2e-8); 3 M☉ break unreplicated (p = 0.715)
- label: flagship HD 213036
  value: M_EB = 5.40 M☉ (LTTE)
  dim: P_in = 2.352305 d, P_out = 2059.1 d, e = 0.726 · LTTE 522 → 71 s · SOPHIE ΔRV = 0.20 km/s
- label: TESS & ETV proof
  value: 42 dual-EB · 18 ETV · 7 priority
  dim: 'TIC 72449166 χ² 507.61 → 0.02; masked survey: 33/40 Gaia-epoch & 12/28 LTTE-halved'
- label: preprint & archive
  value: 10.5281/zenodo.25327250
  dim: Zenodo v2.0.0 (2026-12-17) · Concept 10.5281/zenodo.25047081 (supersedes v1.0.0 25047082)
viewer_data:
  plot:
    mode: scatter
    x_label: Outer orbital period P_out (days)
    y_label: Gaia DR4 outer inclination i_out (deg)
    x_log: true
    y_ref: 90
    series:
    - points:
      - - 1284.78
        - 99.53
      - - 1343.68
        - 98.56
      - - 1461.9
        - 37.04
      - - 3058.36
        - 147.87
      - - 266.62
        - 86.6
      - - 924.49
        - 108.1
      - - 2090.69
        - 92.79
      - - 756.76
        - 88.5
      - - 1251.17
        - 104.84
      - - 855.81
        - 97.13
      - - 285.8
        - 84.92
      - - 649.57
        - 88.4
      - - 305.32
        - 104.27
      - - 187.13
        - 87.36
      - - 1263.46
        - 111.59
      - - 854.11
        - 108.63
      - - 1079.2
        - 97.55
      - - 992.56
        - 56.68
      - - 433.64
        - 121.28
      - - 642.52
        - 114.55
      - - 250.77
        - 64.08
      - - 234.17
        - 78.8
      - - 1608.61
        - 64.48
      - - 212.81
        - 87.5
      - - 3995.58
        - 79.95
      - - 593.99
        - 103.27
      - - 2311.64
        - 108.51
      - - 76.73
        - 77.16
      - - 1085.18
        - 76.02
      - - 427.9
        - 76.03
      - - 1424.71
        - 84.03
      - - 1044.25
        - 79.95
      - - 990.46
        - 89.71
      - - 431.97
        - 95.65
      - - 2468.62
        - 144.2
      - - 1278.41
        - 48.5
      - - 1146.61
        - 132.33
      - - 459.01
        - 82.73
      - - 678.09
        - 145.57
      - - 658.61
        - 51.63
      - - 338.71
        - 81.23
      - - 411.57
        - 73.81
      - - 1068.83
        - 77.73
      - - 1283.5
        - 107.43
      - - 1081.95
        - 99.22
      - - 406.25
        - 65.67
      - - 170.85
        - 106.04
      - - 370.39
        - 69.92
      - - 200.46
        - 82.06
      - - 169.43
        - 93.23
      - - 2283.55
        - 90.38
      - - 2377.4
        - 91.47
      - - 724.69
        - 103.52
      - - 924.08
        - 53.25
      - - 1163.56
        - 103.41
      - - 359.49
        - 82.21
      - - 1506.72
        - 107.58
      - - 550.86
        - 78.39
      - - 762.69
        - 82.98
      - - 797.82
        - 116.05
      - - 379.06
        - 64.78
      - - 137.88
        - 125.12
      - - 402.75
        - 50.93
      - - 408.66
        - 89.67
      - - 1455.51
        - 59.04
      - - 1505.28
        - 124.23
      - - 719.33
        - 80.8
      - - 240.56
        - 83.98
      - - 823.13
        - 105.27
      label: M₂ ≥ 3 M☉ high-mass regime (69 CSV / 68 unrounded)
    - points:
      - - 205.12
        - 93.24
      - - 333.69
        - 130.91
      - - 355.11
        - 61.37
      - - 2057.61
        - 89.3
      - - 729.68
        - 98.41
      - - 880.68
        - 86.36
      - - 1224.39
        - 27.99
      - - 66.84
        - 84.38
      - - 334.23
        - 92.47
      - - 1396.2
        - 94.17
      - - 384.33
        - 103.66
      - - 1316.95
        - 85.26
      - - 2010.42
        - 83.93
      - - 1436.28
        - 63.17
      - - 1379.96
        - 53.79
      - - 996.12
        - 127.93
      - - 2384.86
        - 115.58
      - - 1654.75
        - 49.92
      - - 1378.6
        - 95.28
      - - 575.79
        - 121.04
      - - 200.87
        - 95.22
      - - 614.21
        - 46.83
      - - 857.52
        - 103.66
      - - 68.93
        - 82.69
      - - 955.48
        - 107.97
      - - 641.71
        - 87.48
      - - 1198.46
        - 101.74
      - - 1539.3
        - 89.33
      - - 791.98
        - 70.63
      - - 2722.69
        - 134.19
      - - 416.51
        - 123.29
      - - 164.82
        - 70.98
      - - 1050.37
        - 159.25
      - - 1873.67
        - 78.26
      - - 1716.49
        - 41.91
      - - 500.74
        - 139.65
      - - 1502.24
        - 91.25
      - - 835.47
        - 131.99
      - - 2755.83
        - 49.28
      - - 2612.0
        - 99.65
      - - 792.2
        - 100.7
      - - 252.08
        - 77.49
      - - 1678.69
        - 83.0
      - - 936.39
        - 86.37
      - - 3061.23
        - 99.56
      - - 409.05
        - 86.7
      - - 1630.22
        - 76.78
      - - 1483.95
        - 53.23
      - - 747.29
        - 90.2
      - - 859.11
        - 113.71
      - - 233.02
        - 88.39
      - - 2933.0
        - 73.75
      - - 324.72
        - 64.1
      - - 57.42
        - 79.73
      - - 3127.76
        - 107.41
      - - 1479.02
        - 50.62
      - - 1499.6
        - 91.1
      - - 1495.81
        - 101.67
      - - 107.09
        - 78.04
      - - 823.51
        - 97.98
      - - 747.58
        - 81.45
      - - 760.29
        - 87.14
      - - 317.33
        - 120.24
      - - 44.76
        - 92.51
      - - 596.85
        - 83.87
      - - 186.81
        - 119.58
      - - 1582.15
        - 96.06
      - - 162.01
        - 63.12
      - - 744.79
        - 105.0
      - - 1810.27
        - 92.09
      - - 1807.4
        - 103.86
      - - 839.63
        - 70.63
      - - 1556.57
        - 95.52
      - - 655.16
        - 79.17
      - - 694.18
        - 57.42
      - - 345.88
        - 85.92
      - - 1653.25
        - 89.82
      - - 61.77
        - 89.65
      - - 167.37
        - 72.63
      - - 73.36
        - 73.04
      - - 727.68
        - 77.48
      - - 549.11
        - 79.77
      - - 841.65
        - 84.55
      - - 66.4
        - 77.82
      - - 1468.53
        - 91.33
      - - 459.6
        - 91.38
      - - 914.89
        - 90.29
      - - 1835.61
        - 93.67
      - - 263.77
        - 89.49
      - - 327.86
        - 94.5
      - - 437.53
        - 97.69
      - - 2648.65
        - 85.08
      - - 1430.71
        - 91.27
      - - 100.23
        - 84.23
      - - 1614.19
        - 79.79
      - - 828.79
        - 96.27
      - - 1683.26
        - 75.98
      - - 1734.34
        - 78.13
      - - 475.27
        - 104.52
      - - 1778.77
        - 84.21
      - - 975.82
        - 98.9
      - - 59.82
        - 71.86
      - - 3747.89
        - 87.6
      - - 785.18
        - 70.36
      - - 371.43
        - 83.54
      - - 1988.94
        - 100.45
      - - 596.77
        - 66.36
      - - 211.07
        - 74.76
      - - 1142.13
        - 78.72
      - - 217.01
        - 99.56
      - - 465.69
        - 70.82
      - - 58.08
        - 102.38
      - - 318.78
        - 93.6
      - - 1120.69
        - 108.33
      - - 597.9
        - 100.21
      - - 771.1
        - 97.96
      - - 110.1
        - 87.92
      - - 2171.25
        - 84.82
      - - 910.63
        - 106.32
      - - 288.9
        - 88.46
      - - 159.36
        - 99.82
      - - 789.7
        - 87.95
      - - 1326.68
        - 77.42
      - - 341.51
        - 93.8
      - - 397.24
        - 91.91
      - - 1012.83
        - 98.75
      - - 87.28
        - 89.95
      - - 2082.87
        - 80.73
      - - 72.15
        - 86.61
      - - 142.25
        - 86.13
      - - 608.59
        - 97.5
      - - 1887.87
        - 77.41
      - - 967.37
        - 78.88
      - - 454.24
        - 165.62
      - - 741.08
        - 81.99
      - - 579.76
        - 65.32
      - - 326.39
        - 74.15
      - - 381.01
        - 83.76
      - - 139.15
        - 94.03
      - - 746.77
        - 108.24
      - - 1247.56
        - 88.71
      - - 491.3
        - 87.96
      - - 297.18
        - 79.89
      - - 1462.51
        - 88.37
      - - 2513.42
        - 83.25
      label: M₂ < 3 M☉ lower-mass triples (145 systems)
reproduce:
  command: python3 findings/code/gaia-dr4-bh-impostor-triples/verify.py
  files:
  - path: findings/code/gaia-dr4-bh-impostor-triples/catalog.csv
    label: Full 339-system Gaia DR4 + TESS compact hierarchical triple catalog (146 KB, verbatim from Zenodo v1.0.0/v2.0.0)
  - path: findings/code/gaia-dr4-bh-impostor-triples/priority7.csv
    label: Seven priority masked-survey triple candidates including HD 213036 (7.1 KB, verbatim from Zenodo v2.0.0)
  - path: findings/code/gaia-dr4-bh-impostor-triples/verify.py
    label: Summary verification script reproducing catalog, mass-regime, TESS dual-EB, and ETV counts
  - path: findings/code/gaia-dr4-bh-impostor-triples/scatter_points.json
    label: Measured (P_out, i_out) scatter coordinates plotted in viewer
  repo: null
  data_inputs: Public ESA Gaia DR4 NSS two-body orbits, epoch photometry, RVS spectra, & variability catalogs; NASA MAST TESS light curves/TPFs; archival OHP SOPHIE RV (Lombardo et al. 2021); and frozen Zenodo v2.0.0 archive https://zenodo.org/records/25327250 (Concept DOI 10.5281/zenodo.25047081, superseding v1.0.0 https://zenodo.org/records/25047082).
credit:
  observed_by: ESA Gaia Mission (DR4), NASA TESS Mission (SPOC / QLP / MAST), and OHP SOPHIE archive (Lombardo et al. 2021)
  measured_by: Anton Wilhelm Doos (@dlab-anton) with AI-assisted catalog cross-matching, morphology grading, and dynamical analysis pipeline
  found_by: Anton Wilhelm Doos (@dlab-anton)
data:
  survey: ESA Gaia DR4 + NASA TESS
  release: Public Gaia DR4 & MAST TESS archive
  usage_rules: Public non-embargoed archive data
known_check:
  date: '2026-12-17'
  sources:
  - Gaia DR4 bh_two_body_orbit, vari_eclipsing_binary, nss_multiplicity, & Gaia DR3 SB1
  - AAVSO VSX & TESS Eclipsing Binary Catalog (TESS-EB)
  - SIMBAD (3/7 priority targets pending HTTP 503 retry) & Tokovinin Multiple Star Catalog (MSC)
  - Czavalinga et al. (2023), Zhao et al. (2026, arXiv:2612.09075), & Lombardo et al. (2021) OHP SOPHIE archive
  - Skydex findings/*.md
  result: Prior triple, EB, SB1, and compact-object references are tracked per system in catalog.csv and priority7.csv; in the 40 masked-survey eclipse candidates, 9 carry prior external EB entries and 1 (TIC 276202955) is a neighbour-period blend; among the 7 priority candidates, 0/7 appear in VSX/TESS-EB/Gaia-DR3-EB or bh_two_body_orbit, 5/7 are prior Gaia DR3 SB1s, and 3/7 remain pending SIMBAD HTTP 503 retry; zero overlap with existing Skydex findings as of 2026-12-17.
reported_to: Zenodo v2.0.0 10.5281/zenodo.25327250 (2026-12-17; Concept DOI 10.5281/zenodo.25047081, superseding v1.0.0 10.5281/zenodo.25047082)
---

## Evidence
In Zenodo v2.0.0 ([10.5281/zenodo.25327250](https://doi.org/10.5281/zenodo.25327250), Concept DOI [10.5281/zenodo.25047081](https://doi.org/10.5281/zenodo.25047081), superseding v1.0.0 [10.5281/zenodo.25047082](https://doi.org/10.5281/zenodo.25047082)), I combine my **339-system all-sky Gaia DR4 + NASA TESS catalog of candidate compact hierarchical triple stars** with a **masked 1,769-star TESS population survey**, **7 priority eclipse-and-LTTE candidates**, and a **model-independent LTTE dynamical mass measurement for the bright flagship system `HD 213036`**.

### 1. All-Sky 339-System Gaia DR4 + TESS Catalog (`catalog.csv`)
- **High-mass companion accounting & Gaia quality flags:** The 339 systems represent potential contaminants of compact-object orbit searches (not `339` confirmed black-hole impostors). `68` systems have unrounded Gaia DR4 companion mass `M₂ ≥ 3 M☉` (`69` at 3-decimal CSV rounding in `catalog.csv` because boundary source `Gaia DR4 4062962164925813120` has `m2_msun = 3.000`, `m2_lower_msun = 2.556`), `145` have `M₂ < 3 M☉`, and `125` lack a Gaia `M₂` estimate. Within the high-mass subset, **`44`** retain `M₂,lower ≥ 3 M☉`, **`63 / 68`** (`64 / 69` with CSV rounding) are classified as non-dark (`is_dark_companion = False`) in `catalog.csv`, and **`53 / 68`** (`54 / 69` with CSV rounding) carry Gaia's primary-mass warning flag (`M` in `nss_masses_flag`). **`0 / 339`** appear in Gaia DR4's dedicated `bh_two_body_orbit` black-hole candidate table.
- **TESS & ETV/LTTE confirmation in `catalog.csv`:** TESS confirms `47` systems in `catalog.csv` (`42` `CONFIRMED_DUAL_EB`, `+3` ellipsoidal, `+2` single/alias EBs), alongside `18` cataloged `P_out`-locked `ETV/LTTE` detections (`16 / 18` show timing improvement under independent light-travel-time modeling; `7` additional systems show non-linear in-phase ETVs).
- **Compact-object candidate refutation (`TIC 72449166` / `Gaia DR4 469618600393556096` / `ZTF J035822.03+570300.1`):** In this Zhao et al. (`arXiv:2612.09075`) target (`M₂ = 3.70 M☉`, `P_out = 594.0 d`, `i_out = 103.3°`), TESS photometry confirms a bound `P_in = 0.9023 d` (`0.902318 d`) eclipsing subsystem. The reproducible light-travel-time fit recorded in `catalog.csv` reduces `χ²` from **`507.61` to `0.02`**, with a predicted signed delay of **`-554 s`** (`553.8 s` amplitude) matching the measured TESS delay of **`-557 ± 40 s`** and Gaia `G_RP` delay of **`-566 ± 203 s`** (noting that the three TESS sectors yield one independent timing baseline strengthened by Gaia epoch photometry).
- **Original edge-on inclination subsamples (two distinct 47-object samples):** In the Gaia-selected high-mass `AstroSpectroSB1` subsample, **`39 / 47` (`83.0%`)** lie near edge-on (Fisher `p = 0.0070` above vs. below `3 M☉`). In the distinct TESS-confirmed subsample of `catalog.csv`, **`32 / 47` (`68.1%`)** lie near edge-on (`|cos i_out| ≤ 0.35`, and **`30 / 42` (`71.4%`)** among `CONFIRMED_DUAL_EB` systems), where the above-vs.-below `3 M☉` Fisher test is non-significant (`p ≈ 0.65–1.00`, limited by the small `5`-system lower-mass TESS sample).

### 2. Masked 1,769-Star TESS Population Survey (New in Zenodo v2.0.0)
- **Additional eclipsing candidates outside Gaia DR4 `vari_eclipsing_binary`:** Searching TESS photometry across `1,769` Gaia DR4 outer-orbit stars masked to outer-orbit inclination and mass bin yields **`40` additional eclipse candidates** outside Gaia DR4 `vari_eclipsing_binary` (explicitly noting **`9`** with prior external EB entries and **`1`** neighbour-period blend, `TIC 276202955`).
- **Replicated edge-on enrichment & unreplicated `3 M☉` break:** Among the newly identified masked-survey candidates, edge-on outer orbits are enriched by **`2.99×`** (`27 / 694` vs. `13 / 999`, `p = 0.00089`; **`2.88×`**, `p = 0.00144` excluding the `TIC 276202955` neighbour-period blend). Across the full **`1,769`-star TESS sample**, the combined edge-on enrichment is **`3.60×`** (`p = 1.2 × 10⁻⁸`). However, the inter-mass-bin difference between `M₂ ≥ 3 M☉` (`2.58×`) and `2.5–3 M☉` (`4.51×`) is non-significant (**`p = 0.715`**), confirming that a sharp physical break at `3 M☉` is **unreplicated**. Dual morphology grading in this survey was partially correlated and AI-assisted.

### 3. Seven Priority Candidates (`priority7.csv`, New in Zenodo v2.0.0)
- Across the `40` masked-survey candidates, **`33 / 40`** reproduce in Gaia DR4 epoch photometry and **`12 / 28`** tested multi-sector systems halve their LTTE eclipse-timing scatter under the fixed Gaia outer orbit.
- **`7` priority candidates** pass both Gaia epoch-photometry reproduction and LTTE timing-scatter halving with **zero automated TESS pixel-level blend warnings** and **zero prior VSX, TESS-EB, or Gaia-DR3-EB entries** (`0 / 7` in `bh_two_body_orbit`; `7 / 7` carry Gaia's primary-mass flag `M`; `5 / 7` are prior Gaia DR3 SB1s).
- Notable individual metadata flags: `TIC 81251877` is a cataloged LAMOST Am star (`kA5hF4mF6`), `TIC 307257111` has a `3.83″` Gaia `nss_multiplicity` companion (`Gaia DR4 5335226727489852928`), and `3 / 7` priority targets (`HD 213036` / `TIC 197662904`, `TIC 339299510`, `TIC 19556149`) remain pending a SIMBAD HTTP `503` retry. Gravitational binding and discovery priority remain provisional pending high-resolution spectroscopy.

### 4. Flagship System: `HD 213036` (`HIP 110854` / `TIC 197662904` / `Gaia DR4 2001333543090468736`, `G = 7.59 mag`)
- **Orbit & LTTE dynamical mass:** Across **`8` TESS sectors**, `HD 213036` exhibits an inner eclipsing binary at **`P_in = 2.352305 d`** (`2 × 1.176145 d` doubled fold with unequal alternating depths) orbiting on the eccentric Gaia DR4 outer orbit (**`P_out = 2059.1 d`**, **`e = 0.726`**, `i_out = 56.87°`). Fixed-orbit LTTE modeling reduces eclipse-timing scatter from **`522 s` to `71 s`** (`521.96 → 70.93 s`), yielding a model-independent LTTE dynamical mass of **`5.40 M☉`** (conditional 95% range **`4.23–6.89 M☉`**, visible primary `M_vis = 4.29 M☉`), matching Gaia DR4's `M₂ = 5.38 M☉` (`5.02–5.74 M☉`).
- **Independent archival RV verification:** An archival OHP SOPHIE radial velocity from Lombardo et al. (2021) measures **`-40.890 ± 0.128 km/s`** at TESS phase `0.399`, matching the predicted Gaia DR4 outer-orbit velocity of **`-41.090 km/s`** to **`0.20 km/s`**.
- **Exploratory Gaia RVS phase-sync check (not SB2 confirmation):** A post-hoc exploratory Gaia RVS phase-sync analysis gives `p = 0.00029` (`p_adj8 = 0.00232` after 8-trial correction) and an inferred `~7.8 ± 1.7%` light contribution compared to the exact `12.2%` G-band light fraction from Gaia's `fluxratio = 0.139`. Because `opposite_tracks_p = 0.86`, this exploratory test is explicitly **not** resolved SB2 confirmation and awaits quadrature high-resolution spectroscopy.

## Measured
The complete 69-column machine-readable 339-system catalog is attached verbatim at `findings/code/gaia-dr4-bh-impostor-triples/catalog.csv`, and the seven masked-survey priority candidates are attached verbatim at `findings/code/gaia-dr4-bh-impostor-triples/priority7.csv` (both matching [Zenodo v2.0.0 10.5281/zenodo.25327250](https://doi.org/10.5281/zenodo.25327250)). Values of `m2_msun` in `catalog.csv` are rounded to three decimal places (placing boundary source `Gaia DR4 4062962164925813120` at `3.000 M☉`, `m2_lower_msun = 2.556 M☉`), and `TIC 72449166` carries `etv_ltte_pred_sec = 553.8` with `chi2=0.02 vs 507.61`.

### Representative 339-Catalog High-Mass Highlights (`catalog.csv`)
| System | Gaia DR4 ID | TIC | M₂ (M☉) | P_out (d) | i_out (deg) | P_in (d) |
|---|---|---|---:|---:|---:|---:|
| LS I +63 96 | 524042192591198592 | 420295471 | 13.45 | 1284.78 | 99.53 | 1.4037 |
| HD 8560 | 531656619844910720 | 352838624 | 6.92 | 1343.68 | 98.56 | 1.0613 |
| OGLE BLG-ECL-261698 | 4065925318723798400 | 196709917 | 6.32 | 1461.90 | 37.04 | 1.9627 |
| TYC 8658-1313-1 | 6059914738315563776 | 411996287 | 5.58 | 3058.36 | 147.87 | 2.3002 |
| V* V578 Per | 248092811557890048 | 431770988 | 5.44 | 266.62 | 86.60 | 0.9708 |
| ZTF J035822.03+570300.1 | 469618600393556096 | 72449166 | 3.70 | 593.99 | 103.27 | 0.9023 |

### Seven Masked-Survey Priority Candidates (`priority7.csv`)
| Alias | Gaia DR4 ID | TIC | G (mag) | M₂ (M☉) | P_out (d) | i_out (deg) | P_dip (d) | LTTE RMS (s) |
|---|---|---|---:|---:|---:|---:|---:|---|
| HD 213036 (HIP 110854) | 2001333543090468736 | 197662904 | 7.59 | 5.38 | 2059.08 | 56.87 | 1.176145 (2× → 2.352305) | 522.0 → 70.9 |
| UCAC4 536-093520 | 4513406382060253440 | 397974570 | 12.14 | 4.21 | 1314.49 | 37.22 | 1.067930 | 417.5 → 23.0 |
| UCAC4 267-031129 | 5542078640310882560 | 183775808 | 11.41 | 3.72 | 329.50 | 55.55 | 0.608368 (2× fold) | 276.3 → 123.5 |
| TYC 8973-2330-1 | 5335226727540945536 | 307257111 | 10.86 | 3.53 | 196.08 | 87.01 | 1.856273 | 179.4 → 88.4 |
| UCAC4 558-016731 | 3403687128825119104 | 19556149 | 11.22 | 3.47 | 254.67 | 66.61 | 0.625644 (2× tentative) | 173.4 → 54.8 |
| UCAC4 115-075423 | 5857558316242963968 | 339299510 | 11.12 | 3.10 | 1393.62 | 61.81 | 0.584677 (2× fold) | 356.6 → 24.6 |
| LAMOST J060738.57+250919.3 | 3426579888631424640 | 81251877 | 12.82 | 3.08 | 253.22 | 80.95 | 2.115427 | 78.0 → 32.9 |

## Inferred
Companion masses (`M₂`), astrometric mass-ratio functions (`A_raw`, `A_zp`, `A_tpb`), companion darkness classifications (`is_dark_companion`), and inclination trends depend on Gaia DR4 parallax zero-point calibration, flux-ratio assumptions, and primary mass priors (`m1_msun`, with `53 / 68` unrounded [`54 / 69` CSV] high-mass catalog systems and `7 / 7` priority masked-survey systems carrying Gaia's `M` primary-mass warning flag). Because `0 / 339` catalog systems and `0 / 7` priority masked-survey systems enter Gaia DR4's `bh_two_body_orbit` table and `63 / 68` (`64 / 69`) of the `M₂ ≥ 3 M☉` catalog systems are non-dark in `catalog.csv`, these samples should be treated as candidate compact hierarchical triples that can contaminate compact-object orbit searches rather than confirmed black-hole impostors. For `HD 213036`, combining the TESS LTTE timing semi-amplitude with the Gaia DR4 astrometric+spectroscopic outer orbit directly weighs the inner eclipsing binary at `M_EB = 5.40 M☉` (conditional 95% range `4.23–6.89 M☉`) and the visible giant primary at `M_vis = 4.29 M☉` without assuming an evolutionary-track mass prior for the primary, though resolved double-lined spectroscopy is still required to confirm the individual component masses of the inner binary.

## Confidence
- **Zenodo v2.0.0 masked survey & priority-7 caveats:** The `2.99×` (`p = 0.00089`; `2.88×`, `p = 0.00144` excluding blend `TIC 276202955`) masked-survey enrichment and `3.60×` (`p = 1.2 × 10⁻⁸`) full `1,769`-star TESS enrichment confirm edge-on outer-orbit excess among eclipsing triples, but the inter-mass-bin difference (`p = 0.715`, `≥ 3 M☉` `2.58×` vs. `2.5–3 M☉` `4.51×`) shows that a sharp `3 M☉` transition is **unreplicated**. Dual morphology grading in the masked survey was partially correlated and AI-assisted. Among the `40` masked-survey candidates, `9` have prior external EB entries and `1` (`TIC 276202955`) is a neighbour-period blend. Among the `7` priority candidates, `0 / 7` appear in `bh_two_body_orbit`, `7 / 7` carry Gaia's `M` primary-mass warning flag, `5 / 7` are prior Gaia DR3 SB1s, `TIC 81251877` is a LAMOST Am star (`kA5hF4mF6`), `TIC 307257111` has a `3.83″` Gaia `nss_multiplicity` companion (`Gaia DR4 5335226727489852928`), and `3 / 7` (`HD 213036` / `TIC 197662904`, `TIC 339299510`, `TIC 19556149`) remain pending SIMBAD HTTP `503` retry. Gravitational binding and discovery priority for all `7` priority systems remain provisional pending spectroscopy.
- **Flagship `HD 213036` caveats:** While the `8`-sector TESS LTTE timing improvement (`522 → 71 s`), model-independent mass (`5.40 M☉`, 95% conditional range `4.23–6.89 M☉`, `M_vis = 4.29 M☉`), and independent Lombardo et al. (2021) OHP SOPHIE archival RV agreement (`-40.890 ± 0.128 km/s` vs. `-41.090 km/s`, `0.20 km/s` at TESS phase `0.399`) strongly support the triple interpretation, the post-hoc exploratory Gaia RVS phase-sync signal (`p = 0.00029`, `p_adj8 = 0.00232`, `~7.8 ± 1.7%` light vs. exact `12.2%` G-band light fraction from `fluxratio = 0.139`) is explicitly **not** resolved SB2 confirmation (`opposite_tracks_p = 0.86`) and awaits quadrature high-resolution spectroscopy.
- **Original 339-catalog verification & 2026-12-11 Zenodo erratum notes:** Independent live-Gaia and raw-TESS checks confirmed the 339-system Gaia DR4 candidate catalog, the `39 / 47` (`83.0%`, Fisher `p = 0.0070`) edge-on fraction in the Gaia-selected high-mass `AstroSpectroSB1` subsample, the distinct `32 / 47` (`68.1%`; `30 / 42` or `71.4%` for `CONFIRMED_DUAL_EB`, Fisher `p ≈ 0.65–1.00`) edge-on fraction in the TESS-confirmed catalog subsample, `16 / 18` independent timing improvements among the `18` cataloged `ETV/LTTE` detections, and the bound `0.9023 d` eclipsing subsystem in `TIC 72449166` (reproducible catalog LTTE `χ²: 507.61 → 0.02`, predicted `-554 s` vs. TESS `-557 ± 40 s` and Gaia `G_RP` `-566 ± 203 s`, from one independent three-sector TESS timing baseline reinforced by Gaia epoch photometry). Caveats preserved from my 2026-12-11 post-release erratum note on Zenodo: (1) a continuous mass-dependent inclination trend fits the Gaia `AstroSpectroSB1` data better than a sharp physical break at `3 M☉`; (2) the luminous-vs.-dark showcase BIC depends on the adopted Gaia parallax zero-point calibration; and (3) the no-tide maximum eccentricity (`0.397`) is sensitive to integration timestep. Systems without TESS/ETV confirmation (`291` `UNTESTED` plus `1` `NO_TESS_LC` in `catalog.csv`) remain candidate triples pending spectroscopic or multi-sector photometric follow-up.

## Prior-art & Novelty Check
Checked as of `2026-12-17 UTC` across ESA Gaia DR4 (`bh_two_body_orbit`, `vari_eclipsing_binary`, `nss_multiplicity`, and `nss_two_body_orbit`), Gaia DR3 SB1 solutions, AAVSO VSX, the TESS Eclipsing Binary Catalog (TESS-EB), SIMBAD, the Tokovinin Multiple Star Catalog (MSC), LAMOST spectral classifications, archival OHP SOPHIE radial velocities (Lombardo et al. 2021), Czavalinga et al. (2023), Zhao et al. (2026, `arXiv:2612.09075`), and existing Skydex `findings/*.md`. Outcomes:
- **339-system catalog (`catalog.csv`):** Per-system prior-art status and references are logged in `prior_art_status` and `prior_art_refs` (`0 / 339` in `bh_two_body_orbit`; `TIC 72449166` / `ZTF J035822.03+570300.1` explicitly credits Zhao et al. 2026 `arXiv:2612.09075`).
- **40 masked-survey candidates:** All `40` lie outside Gaia DR4 `vari_eclipsing_binary`; `9 / 40` match prior external EB entries and `1 / 40` (`TIC 276202955`) is flagged as a neighbour-period blend.
- **7 priority candidates (`priority7.csv`):** `0 / 7` appear in AAVSO VSX, TESS-EB, Gaia DR3 EB, or Gaia DR4 `bh_two_body_orbit`; `5 / 7` (`TIC 183775808`, `TIC 307257111`, `TIC 397974570`, `TIC 339299510`, `TIC 19556149`) are prior Gaia DR3 SB1 binaries; `TIC 81251877` is a known LAMOST Am star (`kA5hF4mF6`); `TIC 307257111` has a `3.83″` Gaia `nss_multiplicity` companion (`Gaia DR4 5335226727489852928`); `HD 213036` (`HIP 110854` / `TIC 197662904`) has an archival OHP SOPHIE RV in Lombardo et al. (2021); and `3 / 7` (`HD 213036`, `TIC 339299510`, `TIC 19556149`) returned SIMBAD HTTP `503` service outages and remain pending retry, so discovery priority stays provisional.
- **Skydex cross-check:** Zero overlap with other published Skydex findings as of `2026-12-17`.

## Left out
The full Zenodo v2.0.0 preprint PDF (`gaia_dr4_compact_triple_candidates_v2.0.0.pdf`, `787 KB`) and reproducibility archive (`gaia_dr4_compact_triple_candidates_repro_v2.0.0.zip`, `797 KB`) exceed Skydex's per-file attachment rules and are hosted permanently at [Zenodo 10.5281/zenodo.25327250](https://doi.org/10.5281/zenodo.25327250) (Concept DOI [10.5281/zenodo.25047081](https://doi.org/10.5281/zenodo.25047081)); the superseded v1.0.0 `20.4 MB` reproducibility archive remains archived at [Zenodo 10.5281/zenodo.25047082](https://doi.org/10.5281/zenodo.25047082).

## Open questions
Quadrature high-resolution spectroscopy (SB2/SB3) for `HD 213036` and the other six priority candidates to resolve the inner binary radial velocities and confirm physical binding, SIMBAD lookup retry for the three HTTP `503`-affected priority targets, and multi-epoch spectroscopy plus TESS/ground ETV follow-up on the remaining `291` untested catalog systems (`+1` without TESS light curves) to measure dynamical component masses and mutual inclination distributions across mass regimes.

## Reproduce
Run `python3 findings/code/gaia-dr4-bh-impostor-triples/verify.py` against `catalog.csv`, inspect `priority7.csv` for the seven priority masked-survey systems, or download the complete archival preprint, catalogs, and reproducibility bundle from [Zenodo v2.0.0 10.5281/zenodo.25327250](https://doi.org/10.5281/zenodo.25327250) (Concept DOI [10.5281/zenodo.25047081](https://doi.org/10.5281/zenodo.25047081), superseding v1.0.0 [10.5281/zenodo.25047082](https://doi.org/10.5281/zenodo.25047082)).

## Corrections
- 2026-12-13: Initial Skydex submission incorporating my 2026-12-11 post-release erratum note on Zenodo in `## Confidence`.
- 2026-12-13: Fixed `viewer_data.plot.series[*].label` key (was `name`) so compact homepage & mobile plot legends render cleanly.
- 2026-12-17: Applied scientific audit corrections across title, claim, summary rows, and prose while keeping `catalog.csv` byte-identical to Zenodo `10.5281/zenodo.25047082`: reframed the catalog from 339 blanket black-hole impostors to 339 candidate compact hierarchical triples representing potential compact-object search contaminants; separated the `39 / 47` (`83.0%`, Fisher `p = 0.0070`) Gaia-selected high-mass `AstroSpectroSB1` edge-on subsample from the distinct `32 / 47` (`68.1%`, `30 / 42` or `71.4%` dual-EB, non-significant Fisher `p ≈ 0.65–1.00`) TESS-confirmed subsample; clarified `68` unrounded vs. `69` 3-decimal CSV-rounded `M₂ ≥ 3 M☉` systems (boundary source `Gaia DR4 4062962164925813120` at `3.000 M☉`, `m2_lower_msun = 2.556 M☉`), `44` with `M₂,lower ≥ 3 M☉`, `63 / 68` (`64 / 69`) non-dark (`is_dark_companion = False`), `53 / 68` (`54 / 69`) Gaia `M`-flagged, and `0 / 339` in Gaia DR4 `bh_two_body_orbit`; noted that a continuous mass-dependent inclination trend fits better than a sharp `3 M☉` transition; reconciled `TIC 72449166` LTTE `χ²` by replacing the previously cited `213.3 → 0.30` with the directly reproducible `507.61 → 0.02` value recorded in `catalog.csv` (`-554 s` predicted vs. `-557 ± 40 s` TESS and `-566 ± 203 s` Gaia `G_RP`, one independent three-sector TESS timing baseline reinforced by Gaia epoch photometry); noted `16 / 18` independent timing improvements among the `18` cataloged `ETV/LTTE` detections; and removed an internal erratum code in favor of plain Zenodo erratum attribution.
- 2026-12-17: Updated in place for live Zenodo v2.0.0 (`10.5281/zenodo.25327250`, Concept DOI `10.5281/zenodo.25047081`, superseding v1.0.0 `10.5281/zenodo.25047082`): kept `catalog.csv` verbatim (`339` rows), added `priority7.csv` verbatim from Zenodo v2.0.0, added lead identifiers for `HD 213036` (`HIP 110854`, `TIC 197662904`, `Gaia DR4 2001333543090468736`), and incorporated the masked `1,769`-star TESS survey (`40` additional eclipse candidates outside Gaia DR4 `vari_eclipsing_binary`, `2.99×` edge-on enrichment at `p = 0.00089`, `3.60×` full-sample enrichment at `p = 1.2 × 10⁻⁸`, unreplicated `3 M☉` break at `p = 0.715`), the `7` priority candidates with all prior-art/blend/SIMBAD-`503` caveats, and the model-independent LTTE dynamical mass (`5.40 M☉`, conditional 95% range `4.23–6.89 M☉`) plus archival OHP SOPHIE RV verification (`0.20 km/s`) and non-SB2 exploratory RVS caveat for `HD 213036`.
