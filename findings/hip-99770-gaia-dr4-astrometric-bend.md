---
id: hip-99770-gaia-dr4-astrometric-bend
name: "HIP 99770 (29 Cygni)"
batch_count: null
short_description: "Curved ~1.1 mas 5-yr Gaia DR4 astrometric bend confirmed in both FoVs, exceeding known outer planet b"
claim: "HIP 99770 (29 Cygni, Gaia DR4 2060523518197844608) shows a real ~1.1 mas curved 5.19-year Gaia DR4 astrometric bend confirmed in both Gaia fields of view and too large for known outer imaged planet HIP 99770 b alone, while a smooth cubic still beats a closed inner orbit by 4.57 BIC."
claim_type: candidate
kind: astrometric-acceleration-candidate
known_host: true
moving: false

discoverer: "Project Aletheia (@0100001001101111)"
discovered_date: "2026-12-14"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null

coords:
  ra_deg: 303.633881116
  dec_deg: 36.806643282
  epoch_mjd: 57936.375

identifiers:
  - "HIP 99770"
  - "Gaia DR4 2060523518197844608"
  - "HD 192640"
  - "29 Cyg"
  - "HR 7736"
  - "V1644 Cyg"
  - "2MASS J20143203+3648225"

summary_rows:
  - label: Gaia DR4 bend
    value: "~1.1 mas over 5.19 yr"
    dim: "90 Gate-4 transits (41 FoV1, 49 FoV2); JerkColour sig = 24.41"
  - label: straight vs cubic
    value: "Delta BIC = 160.19"
    dim: "post-shared-calibration subtraction (143.2 raw; 0/10 quiet peers > 0)"
  - label: cubic vs inner orbit
    value: "Cubic wins by 4.57 BIC"
    dim: "+1.53 raw; NO closed orbit or confirmed inner planet claimed"
  - label: outer planet b check
    value: "Delta(-2 log L) = 1.14"
    dim: "known ~17 M_J planet b (~16-17 AU) far too weak; east term opposite"

viewer_data:
  plot:
    mode: scatter
    title: "HIP 99770: Observed Gaia DR4 Straight-Line AL Residual vs Cubic Bend Prediction"
    x_label: "Cubic Model Along-Scan Bend Prediction (mas)"
    y_label: "Observed 5-Param Straight-Line AL Residual (mas)"
    series:
      - label: "Gaia DR4 FoV 1 - Preceding (N=41, r=0.915)"
        color: "#0284c7"
        style: points
        points:
          - [0.8274, 0.7236, 0.1093]
          - [0.8316, 0.8844, 0.0995]
          - [0.5214, 0.3063, 0.1028]
          - [0.0283, 0.0333, 0.1479]
          - [-0.4616, -0.3902, 0.1483]
          - [-0.3299, -0.1626, 0.0895]
          - [-0.2912, -0.5112, 0.171]
          - [-0.2288, 0.0898, 0.1238]
          - [-0.0041, 0.1044, 0.059]
          - [0.3834, 0.5085, 0.1593]
          - [0.3013, 0.159, 0.1958]
          - [0.2802, 0.4733, 0.1255]
          - [-0.2474, -0.5189, 0.1501]
          - [0.4458, 0.3913, 0.1148]
          - [-0.0325, -0.0522, 0.1842]
          - [-0.5719, -0.623, 0.0719]
          - [-0.5709, -0.4691, 0.085]
          - [-0.4911, -0.6882, 0.0799]
          - [0.487, 0.7147, 0.1369]
          - [0.4804, 0.3334, 0.17]
          - [0.0797, 0.1768, 0.1101]
          - [0.2121, 0.0872, 0.17]
          - [-0.5154, -0.3036, 0.1151]
          - [-0.3055, -0.5707, 0.0874]
          - [-0.2953, -0.0897, 0.1512]
          - [0.3087, 0.0118, 0.2065]
          - [0.1278, -0.0794, 0.1243]
          - [0.2291, 0.414, 0.0754]
          - [0.2981, 0.3534, 0.1238]
          - [0.2961, 0.0328, 0.1476]
          - [-0.0489, -0.0313, 0.1401]
          - [-0.0534, 0.1974, 0.1022]
          - [-0.2907, -0.7872, 0.2349]
          - [0.245, 0.342, 0.1395]
          - [-0.124, -0.1452, 0.113]
          - [-0.1317, -0.1434, 0.113]
          - [-0.5723, -0.8329, 0.2056]
          - [-0.5847, -0.5412, 0.092]
          - [-0.1185, -0.1721, 0.2012]
          - [-0.8119, -0.7601, 0.091]
          - [0.6354, 0.7637, 0.1361]
      - label: "Gaia DR4 FoV 2 - Following (N=49, r=0.932)"
        color: "#f59e0b"
        style: points
        points:
          - [0.8274, 0.736, 0.132]
          - [-0.5765, -0.438, 0.1455]
          - [1.0799, 0.7998, 0.1424]
          - [0.8261, 0.8274, 0.244]
          - [0.8338, 1.1011, 0.1615]
          - [0.5178, 0.5779, 0.0987]
          - [0.8173, 0.9239, 0.1206]
          - [-0.4468, -0.4889, 0.1407]
          - [-0.4615, -0.8909, 0.2588]
          - [-0.3297, -0.0024, 0.2204]
          - [-0.2896, -0.1753, 0.1321]
          - [-0.1722, -0.0669, 0.1446]
          - [-0.2314, 0.0677, 0.1543]
          - [-0.2277, -0.3861, 0.1139]
          - [0.2549, 0.7833, 0.1735]
          - [-0.0035, 0.2257, 0.1657]
          - [0.3026, 0.5138, 0.12]
          - [0.2821, 0.6382, 0.1288]
          - [0.5405, 0.6781, 0.1179]
          - [-0.2462, -0.1633, 0.2128]
          - [0.4463, 0.8677, 0.1255]
          - [-0.0267, 0.2345, 0.1265]
          - [-0.5716, -0.7512, 0.1496]
          - [-0.5705, -0.659, 0.1704]
          - [-0.4914, -0.2317, 0.1168]
          - [-0.3856, -0.376, 0.1619]
          - [-0.0265, 0.0755, 0.1076]
          - [0.4878, 0.6084, 0.1359]
          - [0.4824, 0.4976, 0.1441]
          - [0.6042, 0.5855, 0.1329]
          - [-0.2928, -0.1512, 0.1445]
          - [0.2181, 0.3943, 0.17]
          - [-0.5165, -0.5419, 0.3209]
          - [-0.3069, -0.1205, 0.1336]
          - [-0.2944, -0.343, 0.1207]
          - [0.3084, 0.4755, 0.1805]
          - [0.1301, 0.381, 0.117]
          - [0.2293, 0.2357, 0.1133]
          - [0.0886, 0.2622, 0.1288]
          - [-0.0502, 0.3603, 0.1836]
          - [-0.0548, -0.007, 0.1307]
          - [-0.2909, -0.1897, 0.2381]
          - [-0.4493, -0.1831, 0.139]
          - [-0.1339, 0.0898, 0.1694]
          - [-0.5725, -0.5244, 0.1622]
          - [-0.5722, -0.2299, 0.1546]
          - [-0.5858, -0.4687, 0.2243]
          - [-0.1175, -0.0294, 0.2128]
          - [0.6329, 0.5849, 0.1442]
      - label: "1:1 Cubic Bend Track (y = x)"
        color: "#94a3b8"
        style: line
        points:
          - [-0.85, -0.85]
          - [1.10, 1.10]

reproduce:
  command: "python3 findings/code/hip-99770-gaia-dr4-astrometric-bend/reproduce_bend.py"
  files:
    - path: findings/code/hip-99770-gaia-dr4-astrometric-bend/reproduce_bend.py
      label: Gaia DR4 straight vs acceleration vs cubic & split-FoV reproduction script
    - path: findings/code/hip-99770-gaia-dr4-astrometric-bend/hip99770_dr4_transits.json
      label: 90 clean Gate-4 Gaia DR4 epoch astrometry transits (24 KB)
  repo: null
  data_inputs: "ESA Gaia DR4 DataLink EPOCH_ASTROMETRY and EPOCH_PARAMETERS_RVS_SINGLE for Gaia DR4 2060523518197844608 (DATAMODEL_STANDARD, VOTable BINARY2); gaiadr4.nss_acceleration_astro_supp; Hipparcos-Gaia Catalog of Accelerations (Brandt 2021, J/ApJS/254/42)."

credit:
  observed_by: "ESA Gaia Mission (Gaia DR4 Epoch Astrometry & NSS Supplementary Tables)"
  measured_by: "Project Aletheia (with independent zero-shared-code Codex hostile audit)"
  found_by: "Project Aletheia (@0100001001101111)"

data:
  survey: "ESA Gaia Data Release 4 (DR4)"
  release: "Gaia DR4 Epoch Astrometry (EPOCH_ASTROMETRY, EPOCH_PARAMETERS_RVS_SINGLE) & gaiadr4.nss_acceleration_astro_supp"
  usage_rules: "Public ESA Gaia Archive data (CC BY-SA 3.0 IGO / ESA Gaia data policy)."

known_check:
  date: "2026-12-14"
  sources: ["ESA Gaia DR4 NSS (main & supp)", "SIMBAD", "Hipparcos-Gaia HGCA (Brandt 2021)", "arXiv (DR4 exoplanet/binary papers)", "Zenodo (25122768)", "SkyDex"]
  result: "Host star (29 Cyg, lambda Bootis pulsator), debris disk, imaged outer companion HIP 99770 b, and Gaia DR4 supplementary JerkColour acceleration entry (sig = 24.41) are public; no prior published closed inner companion c orbit was located in indexed sources, and no confirmed inner planet is claimed here."

reported_to: "not yet"
---

## Evidence

Across **615 Gaia-DR4-matched confirmed exoplanet hosts within 50 pc**, ESA Gaia DR4 orbital pipelines already solved **249** hosts. In a pre-frozen search (`13/14 = 92.9%` recovery on ESA-solved benchmarks, `15/15 = 100%` synthetic planted orbit recovery, `0/40 = 0%` impostor false alerts) of **78** astrometrically flagged unsolved hosts via ESA DataLink, **`HIP 99770`** (`29 Cygni`, `Gaia DR4 2060523518197844608`) surfaced as a strong curved astrometric anomaly, then underwent a full independent zero-shared-code Codex hostile audit using fresh ESA DataLink downloads:

- **Genuine `~1.1 mas` curved bend over `5.19 yr` (`1,896.1 d`) in both Gaia fields of view:** Across `90` clean Gate-4 transits (`789` accepted AL CCD observations, `0` multipeak/blended transits), unweighted AL RMS drops from `0.466 mas` (straight line) to `0.190 mas` (cubic), with raw straight-to-cubic `Delta BIC = 143.2`. Both fields of view recover the bend independently: **Preceding FoV** (`41` visits, straight-to-cubic `Delta BIC = 63.73`, `alpha_2500 = 1.079 mas`) and **Following FoV** (`49` visits, `Delta BIC = 68.86`, `alpha_2500 = 1.134 mas`). Dropping the first year (`Delta BIC = 74.99`), last year (`81.59`), splitting `AF1-4` vs `AF5-9` (`1.115` vs `1.173 mas`), or dropping any individual CCD row (`Delta BIC = 109-134`) all preserve the signal.
- **Survives shared Gate-4 bright-star calibration subtraction:** Against `10` quiet magnitude- and color-matched Gate-4 peers (`G = 4.8-5.0`, `RUWE < 1.4`, all showing a common negative FoV offset `-0.49` to `-0.81` similar to HIP 99770's `-0.56`), **0/10** peers show a positive straight-to-cubic `Delta BIC` (range `-14.8` to `-2.3`; post-nuisance `-16.4` to `-5.0`). Pooling shared calibration regressors (FoV, color, across-scan angle/speed, row, scan harmonics, OBMT bins and FoV interactions) trained exclusively on the `10` peers leaves HIP 99770 with **post-calibration straight-to-cubic `Delta BIC = 160.19`** (`alpha_2500 = 1.064 mas`).
- **Known outer imaged planet `HIP 99770 b` is far too weak to explain the bend:** ESA `gaiadr4.nss_acceleration_astro_supp` lists `HIP 99770` under `JerkColour` (`significance = 24.41`) with acceleration `(-0.3477, -0.3533) mas/yr^2` (norm `0.4957 mas/yr^2`) and jerk `(+0.4325, -0.3890) mas/yr^3` (norm `0.5817 mas/yr^3`). An approximate image-constrained fit to the eight Winterhalder et al. (2025) Table 2 positions of `HIP 99770 b` (`15.79 AU`, `e = 0.31`, `17.07 M_J`) predicts at `2017.5` (`r = 19.73 AU`) acceleration `(+0.0149, -0.0367) mas/yr^2` and jerk `(+0.0034, -0.0003) mas/yr^3`, improving the straight-line Gaia DR4 fit by only **`Delta(-2 log L) = 1.14`** with the East component pointing in the opposite direction.
- **Why NO closed orbit or confirmed inner planet is claimed:** On identical `90` transits with profiled common transit jitter and color term, the **smooth cubic (`BIC = -160.485`) beats the best searched closed ellipse (`P = 2,587 d`, `e = 0.245`, `alpha = 1.000 mas`, `BIC = -158.959`) by `+1.526 BIC` raw and by `+4.57 BIC` after shared-calibration subtraction** (where the free ellipse shifts to `P = 2,193 d`, `alpha = 0.828 mas`). Split-FoV and holdout re-optimizations run to opposite search bounds (`2,000 d` vs `5,000 d`), so repetition is NOT established over the `5.19 yr` baseline.

## Measured

- **Host star:** `HIP 99770` (`29 Cygni`, `HD 192640`, `Gaia DR4 2060523518197844608`), `G = 4.9098`, `BP-RP = 0.2305`, supplementary parallax `24.5225 mas` (`~40.8 pc`), single-source `RUWE = 1.2888`, supplementary `JerkColour` `RUWE = 0.9768`, `TUWE = 1.1134`, `significance = 24.41`, `jitter = 0.2488 mas` (`729` ESA-selected AL points vs `789` raw AGIS-accepted AL points across `90` Gate-4 transits; `5` of `95` raw transits unused by AGIS).
- **Competing astrometric models on the 90 Gate-4 transits (independent audit, raw with color term):**
  - Straight line (6 params): `-2 log L = -44.323`, `BIC = -17.325`, added jitter `0.451 mas`
  - Constant acceleration (8 params): `-2 log L = -143.923`, `BIC = -107.925`, added jitter `0.229 mas`
  - Smooth cubic (10 params): `-2 log L = -205.483`, **`BIC = -160.485`**, added jitter `0.129 mas`, coefficients `(-0.3482, -0.3557) mas/yr^2` and `(+0.4245, -0.4067) mas/yr^3`
  - Best searched Keplerian ellipse (`P = 2,587 d`, `e = 0.245`, `alpha = 1.000 mas`, `i = 152.7 deg`): `-2 log L = -217.457`, `BIC = -158.959` (**`+1.526` BIC worse than cubic raw; `+4.57` BIC worse post-shared-calibration**).
- **All-sky Gate-4 context (`G = 4.7-5.1`):** `36/891` (`4.04%`) have supplementary `JerkColour >= 15` (and `0` in either orbit table); `10/891` (`1.12%`) fall in `alpha = 0.5-1.5 mas` under free §4 orbits, and `0/891` have orbit BIC better than cubic in that band. Among those `10`, HIP 99770 has the largest changing-acceleration gain over constant acceleration (`Delta BIC = 52.56` vs `9.05` runner-up).
- **Gaia DR4 RVS velocities (`47` valid epochs):** Median `-17.161 km/s`, range `-20.355` to `-15.206 km/s`, SD `0.926 km/s`, median error `0.416 km/s` (pulsating lambda Bootis star, Gaia line broadening `81.10 +/- 0.25 km/s`). Neither orbital node sign is rejected (`Delta(-2 log L) = +0.68` and `-0.27`).
- **Historical proper-motion tension (stress test):** Joint fits coupling the 90 DR4 transits with Brandt HGCA long-mean (`68.236 +/- 0.012, 69.671 +/- 0.012 mas/yr`), Hipparcos (`69.454 +/- 0.382, 69.194 +/- 0.379 mas/yr`), and eight relative imaging epochs of planet `b` raise the DR4 weighted residual sum from `~89` to `118.3` at fixed `M_b = 17 M_J`, or pull `M_b` up to `31.9 M_J` when free. In addition, Gaia DR2 Dec proper motion (`70.446 +/- 0.315 mas/yr`) disagrees with the DR4-window refit (`69.175 mas/yr`) by `~1.22 mas/yr` even without an orbit assumption.

## Inferred

- **What this lends credence to:** Additional motion of the photocenter of `HIP 99770` beyond the known outer planet `HIP 99770 b` — or a scan-pattern-specific bright-star Gate-4 bias unique to this star — merits dedicated follow-up measurement.
- **What it does NOT prove yet:** **No closed orbit, period, companion mass, shared orbital plane, second companion, instrumental origin, or discovery priority is established.** The `~1.1 mas` scale is a curved `5.19 yr` arc, not a confirmed planet.

## Confidence

- **Existence of the curved `~1.1 mas` Gaia DR4 astrometric bend in both FoVs:** High (independently verified from fresh ESA DataLink downloads, surviving `10`-peer shared Gate-4 calibration subtraction, split-FoV, CCD-row drop, and end-year holdout tests).
- **Inadequacy of known outer planet `HIP 99770 b` alone:** High under image-constrained orbital phase (`Delta(-2 log L) = 1.14`, opposite East acceleration sign).
- **Physical interpretation (inner companion vs scan-specific Gate-4 systematics):** Open / **candidate only** (`NEEDS_BRIGHT_STAR_CONTROL_OR_OBSERVATION`; smooth cubic beats closed orbit by `4.57` BIC post-calibration, and historical HGCA/DR2 proper motions introduce tension in a simple two-planet fit).

## Left out

- Earlier preliminary fixed-period template numbers (`P = 2,500 d`, `e = 0.021`, `a_0 = 1.08 mas`, `i = 147 deg`, `~19.7 M_J`) are conditional on that fixed period and are NOT promoted as a closed orbital solution.
- Raw ESA VOTables (`~115 KB` astrometry + `15.8 KB` RVS) and the `36` all-sky comparison VOTables are excluded from git; exact ESA TAP / DataLink queries and the `90`-transit summary table (`24 KB`) are included under `findings/code/hip-99770-gaia-dr4-astrometric-bend/`.

## Open questions

1. **Full scan-level joint fit:** Fit the raw Hipparcos Intermediate Astrometric Data jointly with Gaia DR4 epoch astrometry, all relative imaging of `HIP 99770 b`, consistent RV templates/zero points (resolving the Gaia DR3 `-20.52 km/s` vs DR4 `-17.16 km/s` primary-RV offset), and cross-release covariances.
2. **Future astrometric epoch baseline (Gaia DR5 / ground astrometry):** Measure whether the photocenter acceleration bends back along a closed orbital track or diverges from the cubic extrapolation.
3. **Multi-position interferometric search (`VLTI/GRAVITY`):** Because archival `CHARIS` (`139-228 mas`), `NIRC2` (`300 mas`), and `JWST` (`~300 mas`) masks do not exclude a faint companion at `50-180 mas` — and unconstrained orbits point to opposite position angles in mid-2027 (`~100 mas` at PA `78 deg` vs `~109 mas` at PA `255 deg`) — a multi-position search covering `50-180 mas` with planted-source recovery is required.

## Reproduce

- Run `python3 findings/code/hip-99770-gaia-dr4-astrometric-bend/reproduce_bend.py` from the repository root (`numpy` required) to reproduce the 5-parameter straight-line, 7-parameter acceleration, 9-parameter cubic, and Preceding/Following FoV split fits directly on the `90` clean Gate-4 transits.
- To fetch fresh raw epoch files from ESA DataLink: `https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+2060523518197844608&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&DATA_STRUCTURE=RAW&FORMAT=votable` (audited VOTable SHA-256 `23314ba71e14952c57648a3dc08f5276dae21137aa02367604bd5f995f467fc9`).

## Corrections

- `2026-12-14`: Initial SkyDex candidate submission reflecting full independent Codex hostile-audit scope limits (smooth cubic beats closed inner orbit by `4.57` BIC post-calibration; no inner planet claimed).
