---
id: trappist-1-gaia-dr4-joint-outer-planet-limits
name: "TRAPPIST-1 (Gaia DR4 2635476908753563008)"
short_description: "Joint Gaia DR4 astrometry, CAPSCam, TTV & RV model rules out Saturn-mass outer planets around TRAPPIST-1 out to 8 yr"
claim: "Joint modeling of TRAPPIST-1's 80 Gaia DR4 epoch-astrometry transits (710 AL CCDs, 2014.8–2019.9) with 15 CAPSCam epochs (2011–2016), 444 Agol et al. (2021) seven-planet transit times, and L'Heureux et al. (2026) NIRPS radial velocities reveals no outer planetary companion, refutes the mild ~2σ DR4 acceleration via empirical control-star calibration and FoV splitting, and excludes coplanar companions down to 0.125 M_Jup (39.8 M⊕; 0.109 M_Jup / 34.8 M⊕ isotropic) at 2.68 yr (0.865 AU) — below Saturn mass out to ~8 yr (~1.8 AU) and 9.6×–33× tighter than Boss et al. (2017) across 1–5 yr."
claim_type: null-result
kind: exoplanet-system-astrometry
moving: false
hunt: gaia-dr4-known-exoplanet-astrometry

discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-15"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 45
  survey: ps1
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: null
  figure: "findings/assets/trappist-1-gaia-dr4-joint-outer-planet-limits/figure.webp"
  figure_caption: "A: Gaia DR4 along-scan residuals across 80 AGIS transits (2014.8–2019.9) before (hollow) and after (filled) ultra-red colour_factor_al correction (Δχ² = 26.4 formal / 13.2 jitter-calibrated), colored by FoV 0 vs FoV 1 (RMS = 0.146 mas, σ_jit = 0.100 mas). B: Blind 4-dof circular orbit periodogram (P = 20–5,000 d) for TRAPPIST-1 (max Δχ² = 9.34 at 67.6 d) vs 25 matched region-421 Golden Sample ultra-red M dwarfs (median max Δχ² = 12.9, 95% FAP = 17.4; 21/25 = 84% of controls exceed TRAPPIST-1). C: Multi-probe 95% CL outer-planet mass upper limits (M_Jup and M⊕ vs period and semi-major axis) comparing our phase-coherent 3D Gaia DR4 + CAPSCam + TTV likelihood (coplanar & isotropic), Agol+2021 TTV Roemer alone, L'Heureux+2026 NIRPS RV (90%), and Boss+2017 CAPSCam (5σ), alongside the 7 known planets b–h. D: 2D acceleration audit after perspective-acceleration subtraction showing TRAPPIST-1 vs the 25 ultra-red controls and the FoV 0 / FoV 1 sign reversal in a_δ."

coords:
  ra_deg: 346.626911
  dec_deg: -5.043728
  epoch_mjd: null

identifiers:
  - "TRAPPIST-1"
  - "2MASS J23062928-0502285"
  - "Gaia DR4 2635476908753563008"
  - "Gaia DR3 2635476908753563008"
  - "Gaia DR2 2635476908753563008"
  - "TIC 278892590"

summary_rows:
  - label: Gaia DR4 data
    value: "80 transits · 710 AL CCDs"
    dim: "2014.83–2019.86 (5.03 yr) · RUWE 1.025"
  - label: Distance (DR4)
    value: "12.467 ± 0.005 pc"
    dim: "ϖ = 80.209 ± 0.032 mas (12.459 pc bias-corr.)"
  - label: Deepest 95% limit
    value: "0.125 M_Jup (39.8 M⊕)"
    dim: "coplanar @ 2.68 yr (0.109 M_Jup / 34.8 M⊕ iso.)"
  - label: Saturn-mass reach
    value: "< 0.30 M_Jup to ~8.1 yr"
    dim: "a ≤ 1.81 AU (9.6×–33× tighter than Boss+2017)"
  - label: Null / controls
    value: "max Δχ² = 9.34 (84% FAP)"
    dim: "21/25 region-421 ultra-red M dwarfs exceed peak"
  - label: 2D accel. audit
    value: "Δχ² = 4.71 (p = 0.095)"
    dim: "3/25 controls higher; FoV 0/1 flip sign in a_δ"

viewer_data:
  plot:
    mode: scatter
    title: "TRAPPIST-1 Outer-Planet Mass Upper Limits (M_Jup vs Period)"
    x_label: "Orbital Period (yr)"
    y_label: "95% CL Mass Upper Limit (M_Jup)"
    x_log: true
    y_log: true
    series:
      - label: "Gaia DR4 + CAPSCam + TTV 95% CL (coplanar)"
        color: "#1d4ed8"
        style: line
        points:
          - [0.0548, 1.8588]
          - [0.0785, 1.6565]
          - [0.1127, 1.8806]
          - [0.1616, 1.2603]
          - [0.2615, 0.7071]
          - [0.3326, 0.775]
          - [0.5381, 0.6898]
          - [0.7118, 0.5339]
          - [0.7871, 0.3544]
          - [0.8875, 0.348]
          - [0.9628, 0.6903]
          - [1.0, 1.7066]
          - [1.0381, 1.0025]
          - [1.1385, 0.3164]
          - [1.2138, 0.2637]
          - [1.3142, 0.2756]
          - [1.6096, 0.298]
          - [2.0, 0.1799]
          - [2.0521, 0.1708]
          - [2.6831, 0.1251]
          - [3.0, 0.1351]
          - [3.0762, 0.1397]
          - [4.0, 0.1618]
          - [5.0, 0.1659]
          - [6.3749, 0.2015]
          - [8.1276, 0.2897]
          - [10.0, 0.4269]
          - [13.2112, 0.7212]
          - [15.5335, 0.9677]
          - [20.0, 1.5147]
          - [27.3785, 2.6425]
      - label: "Gaia DR4 + CAPSCam + TTV 95% CL (isotropic)"
        color: "#0891b2"
        style: line
        points:
          - [0.0548, 1.5595]
          - [0.0785, 1.3612]
          - [0.1127, 1.5581]
          - [0.1616, 1.1459]
          - [0.2615, 0.6381]
          - [0.3326, 0.5775]
          - [0.5381, 0.6093]
          - [0.7118, 0.4706]
          - [0.7871, 0.3092]
          - [0.8875, 0.3488]
          - [0.9628, 0.4626]
          - [1.0, 0.7053]
          - [1.0381, 0.4292]
          - [1.1385, 0.2973]
          - [1.2138, 0.2454]
          - [1.3142, 0.2274]
          - [1.6096, 0.2585]
          - [2.0, 0.1701]
          - [2.0521, 0.1602]
          - [2.6831, 0.1095]
          - [3.0, 0.1169]
          - [3.0762, 0.1206]
          - [4.0, 0.1426]
          - [5.0, 0.1457]
          - [6.3749, 0.1699]
          - [8.1276, 0.2186]
          - [10.0, 0.2836]
          - [13.2112, 0.4184]
          - [15.5335, 0.5311]
          - [20.0, 0.7786]
          - [27.3785, 1.2436]
      - label: "L'Heureux+2026 NIRPS RV 90% limit"
        color: "#d97706"
        style: line
        points:
          - [0.0548, 0.0536]
          - [0.0785, 0.0604]
          - [0.1127, 0.0681]
          - [0.1616, 0.0768]
          - [0.2615, 0.0902]
          - [0.3326, 0.0977]
          - [0.5381, 0.1147]
          - [0.7118, 0.126]
          - [0.7871, 0.1302]
          - [0.8875, 0.1356]
          - [0.9628, 0.1393]
          - [1.0, 0.1411]
          - [1.0381, 0.1428]
          - [1.1385, 0.1473]
          - [1.2138, 0.1505]
          - [1.3142, 0.1545]
          - [1.6096, 0.1653]
          - [2.0, 0.1777]
          - [2.0521, 0.1792]
          - [2.6831, 0.196]
      - label: "Boss+2017 CAPSCam 5-sigma limit"
        color: "#be123c"
        style: line
        points:
          - [0.0548, 32.1878]
          - [0.0785, 25.306]
          - [0.1127, 19.8956]
          - [0.1616, 15.6419]
          - [0.2615, 11.3501]
          - [0.3326, 9.6684]
          - [0.5381, 7.0156]
          - [0.7118, 5.8219]
          - [0.7871, 5.4444]
          - [0.8875, 5.0257]
          - [0.9628, 4.7602]
          - [1.0, 4.6414]
          - [1.0381, 4.5271]
          - [1.1385, 4.2569]
          - [1.2138, 4.079]
          - [1.3142, 3.8686]
          - [1.6096, 3.3795]
          - [2.0, 2.9239]
          - [2.0521, 2.8742]
          - [2.6831, 2.4038]
          - [3.0, 2.2314]
          - [3.0762, 2.1944]
          - [4.0, 1.8419]
          - [5.0, 1.5873]

reproduce:
  command: "python3 findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/analyze_trappist1_joint.py"
  files:
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/analyze_trappist1_joint.py"
      label: "Master offline joint astrometry + TTV + RV modeling, control-star calibration, and Bayesian upper-limit pipeline"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/fetch_gaia_dr4_data.py"
      label: "Live ESA Gaia DR4 CDN77 HTTP-Range Parquet fetcher for TRAPPIST-1 and 25 matched region-421 ultra-red M-dwarf controls"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/make_figure.py"
      label: "Script regenerating the 4-panel publication WebP figure"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/trappist1_gaia_dr4_transits.csv"
      label: "80 AGIS-used Gaia DR4 transit-level astrometric measurements for TRAPPIST-1"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/trappist1_gaia_dr4_ccds.csv"
      label: "710 AGIS-used Gaia DR4 CCD-level AL measurements for exact AGIS reproduction"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/trappist1_capscam_boss2017.csv"
      label: "15 CAPSCam 2D astrometric epochs (2011–2016) transcribed verbatim from Boss et al. (2017) Table 1"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/trappist1_ttv_agol2021.csv"
      label: "447 seven-planet observed and N-body transit times (2015–2019) from Agol et al. (2021)"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/controls_region421_meta.csv"
      label: "Gaia DR4 catalog metadata for the 25 matched region-421 Golden Sample ultra-red M-dwarf controls"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/controls_region421_transits.csv"
      label: "1,840 transit-level Gaia DR4 astrometric measurements for the 25 control stars"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/mass_limits_grid.csv"
      label: "Exact 95% and 99.7% CL mass upper limits across 98 trial periods (20–10,000 d) for all probes and orbital priors"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/periodogram_grid.csv"
      label: "Blind 450-period circular Δχ² periodogram for TRAPPIST-1 and 25 control-star percentiles"
    - path: "findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/results_summary.json"
      label: "Machine-readable summary of all fitted parameters, split diagnostics, control statistics, and benchmark limits"
  repo: null
  data_inputs: "ESA Gaia DR4 public CDN77 Parquet archive (GaiaSource_421_001_001.parquet, EpochAstrometryGoldenSample_421_001_001..011.parquet, RvsEpochParametersSingle_421_001_001.parquet, EpochPhotometry_421_001_003.parquet, ApXp_421_001_001.parquet); ESA Gaia DR2/DR3 TAP; 2MASS II/246; Boss et al. (2017, AJ 154, 103) Table 1; Agol et al. (2021, PSJ 2, 1) Table of 447 transit times; L'Heureux et al. (2026, arXiv:2609.03006) NIRPS RV detection limits; Howell et al. (2016, ApJL 829, L2) Gemini-South 883 nm speckle imaging."

credit:
  observed_by: "ESA Gaia mission (DPAC, DR4); Carnegie Astrometric Planet Search / du Pont 2.5-m CAPSCam (Boss et al. 2017); Spitzer, K2, HST, TRAPPIST, SPECULOOS, and ground transit teams (Agol et al. 2021); CFHT/SPIRou & ESO 3.6-m/NIRPS GTO teams (L'Heureux et al. 2026); Gemini-South/DSSI (Howell et al. 2016)."
  measured_by: "Joshua Wolk (@WoshuaJolk)"
  found_by: "Joshua Wolk (@WoshuaJolk)"

data:
  survey: "ESA Gaia DR4 + CAPSCam + Spitzer/K2/HST/ground TTVs + SPIRou/NIRPS + Gemini-South DSSI"
  release: "Gaia DR4 (Dec 2026); published archival tables (2016–2026)"
  usage_rules: "Public ESA Gaia DR4 open-access archive and published peer-reviewed/arXiv tables."

known_check:
  date: "2026-12-15"
  sources:
    - "ESA Gaia DR4 gaiadr4.nss_two_body_orbit, gaiadr4.nss_acceleration_astro, gaiadr4.gaia_exoplanet_candidates (0 rows for 2635476908753563008)"
    - "OpenAlex API search for 'TRAPPIST-1 \"Gaia DR4\"' and '2635476908753563008' (0 works)"
    - "arXiv API search for 'all:\"TRAPPIST-1\" AND all:\"Gaia DR4\"' (0 entries)"
    - "SIMBAD, NASA Exoplanet Archive, Boss et al. (2017, AJ 154, 103), Agol et al. (2021, PSJ 2, 1), Howell et al. (2016, ApJL 829, L2), L'Heureux et al. (2026, arXiv:2609.03006)"
  result: "TRAPPIST-1's 7 inner transiting planets (b–h) and pre-DR4 outer-planet limits from CAPSCam (Boss+2017), TTVs (Agol+2021), speckle imaging (Howell+2016), and SPIRou/NIRPS RVs (L'Heureux+2026) are published. No prior Gaia DR4 epoch-astrometry or joint DR4+CAPSCam+TTV+RV outer-planet analysis of TRAPPIST-1 exists in Gaia DR4 NSS tables, OpenAlex, or arXiv as of 2026-12-15."

reported_to: "not yet"
---

![TRAPPIST-1 Gaia DR4 Joint Astrometry, TTV & RV Outer-Planet Analysis](assets/trappist-1-gaia-dr4-joint-outer-planet-limits/figure.webp)

## Evidence

Directly addressing the `gaia-dr4-known-exoplanet-astrometry` hunt's request to jointly model TRAPPIST-1's new Gaia DR4 astrometric time series with all published dynamical, astrometric, spectroscopic, and imaging constraints, we find **no statistically significant astrometric, barycentric light-travel-time, or secular proper-motion evidence for an outer giant planet ("TRAPPIST-1 i")**, and we establish the tightest multi-probe mass upper limits on wide-orbit companions around TRAPPIST-1 to date:

1. **Exact AGIS 6-parameter reproduction (`< 0.06 μas`):** Fitting the raw 710 AGIS-used along-scan (AL) CCD measurements across 80 transits (`J2014.830`–`J2019.861`, span `5.030 yr`) with `agis_source_excess_noise = 0.15523 mas` reproduces `GaiaSource` to `< 0.06 μas`: $\varpi = 80.20940 \pm 0.03246$ mas (catalog `80.20946 ± 0.03246`), $\mu_{\alpha*} = 930.88056 \pm 0.01849$ mas yr⁻¹ (catalog `930.88052`), and $\mu_\delta = -478.99266 \pm 0.01324$ mas yr⁻¹ (catalog `-478.99272`). TRAPPIST-1 is absent from `nss_two_body_orbit`, `nss_acceleration_astro`, and `gaia_exoplanet_candidates`, with `RUWE = 1.025`, `blended = 0`, `ipd_frac_multi_peak = 0`, and `astrometric_excess_noise = 0.0676 mas` — a **7.0× drop** from Gaia DR3 (`0.473 mas`) and **10.6× drop** from Gaia DR2 (`0.720 mas`).
2. **Ultra-red chromaticity (`colour_factor_al`) is essential and empirically verified:** Because TRAPPIST-1 is an extreme ultra-red M8V dwarf (`BP - RP = 4.915`, $T_{\rm eff} = 2566\text{ K}$), omitting `colour_factor_al` from the transit-level fit leaves a spurious $\Delta\chi^2 = 26.41$ formal ($\Delta\chi^2 = 13.25$ jitter-calibrated) chromatic signal ($b_{\rm cf} = -0.0351 \pm 0.0097\,\mu\text{m}^{-1}$), reducing the 80-transit AL residual RMS from `0.1541 mas` to `0.1458 mas`. Across **25 matched Golden Sample ultra-red M-dwarf control stars** in the same HEALPix sky region (`region=421`, `BP - RP = 3.03–3.95`, `G = 14.81–15.96`, `RUWE < 1.2`, all `astrometric_params = 95`), every single control exhibits strong transit-level chromaticity ($\Delta\chi^2_{\rm cf,raw}$ up to `76.6`, median $b_{\rm cf} = +0.0355\,\mu\text{m}^{-1}$). Notably, all 25 M4–M6 controls have $\text{pseudocolour} - \nu_{\rm eff} < 0$ (median `-0.0265`), whereas TRAPPIST-1 sits past Gaia's ultra-red $\nu_{\rm eff}$ clamp (`1.1546` vs `pseudocolour = 1.1648`, $\Delta\nu = +0.0102$), explaining its opposite-sign chromatic slope.
3. **Empirical null verification against 25 same-region ultra-red controls:** After subtracting exact 3D perspective acceleration ($a_{\alpha*,\rm persp} = +0.00812$, $a_{\delta,\rm persp} = -0.00418\text{ mas yr}^{-2}$ for $v_r = -53.15 \pm 1.0\text{ km s}^{-1}$, since AGIS fixed `rv_used_in_astrometry = 0.0`) and fitting profile-likelihood transit jitter ($\sigma_{\rm jit} = 0.1002\text{ mas}$, median effective error `0.1424 mas`, closely matching the 25-control median $\sigma_{\rm jit} = 0.0785\text{ mas}$, IQR `0.063–0.089 mas`):
   - **Blind circular periodogram (`450` periods, `20–5,000 d`):** TRAPPIST-1's maximum 4-dof improvement is $\max\Delta\chi^2 = 9.34$ at $P = 67.6\text{ d}$ — **below the median of the 25 single ultra-red controls** (median `12.87`, 90th percentile `16.96`, 95th percentile `17.39`, max `19.17`; **21/25 = 84%** of controls exceed TRAPPIST-1).
   - **Resolution of the mild `~2σ` 2D acceleration:** Fitting 2D acceleration yields $a_{\alpha*} = +0.0729 \pm 0.0343\text{ mas yr}^{-2}$ (`+2.12σ`) and $a_\delta = +0.0318 \pm 0.0275\text{ mas yr}^{-2}$ (`+1.16σ`), with jitter-calibrated $\Delta\chi^2_{\rm acc} = 4.71$ for 2 dof ($p = 0.0951$). **3/25 (12%)** of single ultra-red controls exceed $\Delta\chi^2_{\rm acc} = 4.71$ (control 90th percentile `4.72`, max `6.92`). Crucially, splitting by Gaia Field of View breaks the signal: **FoV 0 (Preceding, `N=41`)** gives $a = (+0.006 \pm 0.046, +0.070 \pm 0.036)\text{ mas yr}^{-2}$ while **FoV 1 (Following, `N=39`)** gives $a = (+0.102 \pm 0.055, -0.044 \pm 0.047)\text{ mas yr}^{-2}$ — a sign reversal in $a_\delta$ (`1.9σ` FoV discrepancy) and null $a_{\alpha*}$ in FoV 0. Adding jerk (`10p`) yields $\Delta\chi^2 = 0.40$; scan-angle $2\psi/3\psi$ harmonics (`4 dof`) yield $\Delta\chi^2 = 3.47$; early-half (`J2014.8–2017.5`, `N=23`) and late-half (`J2017.5–2019.9`, `N=57`) accelerations are each $< 1\sigma$ ($\Delta\chi^2 = 0.68$ and `0.95`).
   - **Independent multi-epoch & 7-planet TTV Roemer checks:** Parallax-corrected **2MASS (`J1998.714`) to Gaia DR4 (`J2017.500`, `18.79 yr` ICRS baseline)** yields $\mu = (935.76 \pm 6.92, -470.02 \pm 6.92)\text{ mas yr}^{-1}$, consistent with DR4 (`930.88, -478.99`). **Boss et al. (2017) CAPSCam (`2011.6–2016.8`)** residuals have opposite-sign, $< 1.3\sigma$ quadratic curvature ($a = (-0.28 \pm 0.28, -0.40 \pm 0.30)\text{ mas yr}^{-2}$). Across **444 inlier transits (`2015.7–2019.8`)** from Agol et al. (2021) (marginally overlapping Gaia DR4), the common barycentric Roemer light-travel-time quadratic acceleration across all 7 planets is $-2.52 \pm 2.93\text{ s yr}^{-2}$ ($\Delta\chi^2 = 0.74$, $a_{\rm LOS} = -24.0 \pm 27.9\text{ m s}^{-1}\text{ yr}^{-1}$), consistent with zero.

## Measured

### Gaia DR4 Catalog & Multi-Epoch Astrometry (`2635476908753563008`)

| Survey / Release | Ref. Epoch | Frame | $\varpi$ (mas) | $\mu_{\alpha*}$ (mas yr⁻¹) | $\mu_\delta$ (mas yr⁻¹) | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| **Gaia DR4** (this work) | J2017.5 | ICRS | **80.2095 ± 0.0325** | **930.8805 ± 0.0185** | **−478.9927 ± 0.0132** | 6p (`params=95`), `RUWE=1.025`, `excess_noise=0.068 mas`, `bias=-0.0528 mas` |
| Gaia DR3 | J2016.0 | ICRS | 80.2123 ± 0.0716 | 930.7875 ± 0.0868 | −479.0375 ± 0.0705 | 5p (`params=31`), `RUWE=1.051`, `excess_noise=0.473 mas` (34-mo subset of DR4) |
| Gaia DR2 | J2015.5 | ICRS | 80.4512 ± 0.1211 | 930.8785 ± 0.2466 | −479.4034 ± 0.1739 | `excess_noise=0.720 mas` (used by Ducrot+2020 / Agol+2021) |
| 2MASS → Gaia DR4 | 1998.7–2017.5 | ICRS | — | 935.76 ± 6.92 | −470.02 ± 6.92 | 18.79-yr parallax-corrected baseline (`2MASS JD 2451075.678`) |
| Boss+2017 (CAPSCam) | 2011.6–2016.8 | Rel. PM / Abs. $\varpi$ | 79.59 ± 0.78 | 922.64 | −462.88 | 15 epochs; PM uncorrected for reference-frame zero point (Boss+2017 §3) |
| Weinberger+2016 (CAPSCam) | 2011–2014 | Rel. PM / Abs. $\varpi$ | 80.09 ± 1.17 | 922.02 ± 0.61 | −461.88 ± 0.94 | First 11 CAPSCam epochs |
| Costa+2006 (CTIOPI) | ~2002.5 | Relative | 82.58 ± 2.58 | 922.1 ± 1.8 | −471.9 ± 1.8 | Ground trigonometric parallax |

- **New Gaia DR4 RVS & XP Astrophysics:** Gaia DR4 provides the first Gaia radial velocity for TRAPPIST-1 from 32 stacked RVS transits (`grvs_mag = 13.638 ± 0.065`, `rvs_spec_sig_to_noise = 8.51`): $v_r = -53.68 \pm 2.47\text{ km s}^{-1}$, in full agreement with high-resolution NIR spectroscopy (`-53.15 / -53.19 km s⁻¹` SPIRou/NIRPS, L'Heureux+2026; `-53.362 km s⁻¹` CARMENES, Reiners+2018; `-52.00 ± 0.13 km s⁻¹` APOGEE, Jönsson+2020). Individual RVS transit spectra have per-transit S/N ~0.7–1.6 and are too noisy for planetary RV constraints. Gaia DR4 `ApXp` gives `teff_espucd = 2557 ± 80 K` (`spectraltype_espels = UCD`, Hα emission probability `0.922`), closely matching Agol et al. (2021)'s $2566 \pm 26\text{ K}$.
- **Gaia DR4 Transit-Level Fit (`N = 80`, `2014.83–2019.86`):** Median formal AL error `0.1012 mas`; MLE transit jitter $\sigma_{\rm jit} = 0.1002\text{ mas}$; median effective error `0.1424 mas`; 6p $\chi^2 / \text{dof} = 81.65 / 74 = 1.103$; `RMS = 0.1458 mas`.
- **CAPSCam (`Boss+2017` Table 1, `N = 15`, `2011.62–2016.77`):** Empirical MLE jitter $\sigma_{\rm jit,RA} = 1.143\text{ mas}$, $\sigma_{\rm jit,Dec} = 1.467\text{ mas}$; combined astrometric baseline with Gaia DR4 is **`8.24 yr`** (`2011.62–2019.86`).
- **Agol et al. (2021) Seven-Planet TTV Residuals (`N = 444 / 447` inliers, `2015.71–2019.82`, `4.11 yr`):** After excluding 3 `> 4σ` flare/spot timing outliers, MLE timing jitter is `3.62 s` ($\chi^2/\text{dof} = 520.6/430 = 1.211$), constraining common barycentric Roemer acceleration to $-2.52 \pm 2.93\text{ s yr}^{-2}$.

## Inferred

### 1. Updated Distance, Stellar Luminosity, and Inner 7-Planet Reflex Signal
- **Trigonometric distance:** Gaia DR4 gives $d_{\rm raw} = 12.4674 \pm 0.0050\text{ pc}$ ($\varpi = 80.2095 \pm 0.0325\text{ mas}$) and bias-corrected $d_{\rm corr} = 12.4592\text{ pc}$ ($\varpi - \text{bias} = 80.2623\text{ mas}$), shrinking the distance uncertainty by **3.7× vs Gaia DR2**, **2.2× vs DR3**, and **24× vs CAPSCam**.
- **Impact on Agol et al. (2021) / Ducrot et al. (2020) stellar parameters:** Relative to Gaia DR2 (`12.4299 pc`, adopted by Ducrot+2020 & Agol+2021), $L_\star \propto d^2$ increases by only **`+0.47%` (bias-corrected) to `+0.60%` (raw)** — from $(5.53 \pm 0.19) \times 10^{-4}\,L_\odot$ to $(5.56 \pm 0.19) \times 10^{-4}\,L_\odot$, well inside the `3.4%` bolometric flux error bar. Agol et al. (2021)'s stellar mass ($0.0898 \pm 0.0023\,M_\odot$), radius ($0.1192 \pm 0.0013\,R_\odot$), and habitable-zone insolations remain fully intact.
- **Astrometric reflex of planets b–h:** Adopting Agol et al. (2021) masses ($0.326$–$1.374\,M_\oplus$) and $M_\star = 0.0898\,M_\odot$, the individual astrometric reflex semi-amplitudes are `0.0425` (b), `0.0554` (c), `0.0232` (d), `0.0544` (e), `0.1072` (f), `0.1660` (g), and `0.0545 μas` (h), with a coherent worst-case sum of **`0.5028 μas`** — **`283×` smaller** than Gaia DR4's `142.4 μas` per-transit precision.

### 2. Joint Outer-Planet Mass Upper Limits (`P = 20–10,000 d`, `a = 0.065–4.07 AU`)
We compute exact marginalized Bayesian 95% and 99.7% CL upper limits directly on the phase-coherent 3D likelihood ($\mathcal{L}_{\rm DR4} \times \mathcal{L}_{\rm CAPSCam} \times \mathcal{L}_{\rm TTV\,Roemer}$) over `1,200` orbital-geometry draws per period (analytically marginalizing all 6 DR4 astrometric/chromatic parameters, 6 CAPSCam local-frame parameters, and 14 per-planet TTV linear ephemerides; assuming $M_\star = 0.0898\,M_\odot$ and exact Kepler's third law), alongside L'Heureux et al. (2026)'s published NIRPS RV 90% detection limit ($K = 20\text{ m s}^{-1}$ for $P \le 980\text{ d}$):

| Period (yr) | $a$ (AU) | DR4 Alone (cop. 95%) | 3D Joint DR4+CAP+TTV (cop. 95%) | 3D Joint (iso. 95%) | 3D Joint (iso. ecc. 95%) | TTV Roemer Alone (cop. 95%) | NIRPS RV (L'H+26, 90%) | All-Probe Envelope (cop.) | Boss+2017 CAPSCam | Gain vs Boss+17 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.27 (100 d) | 0.189 | 0.721 $M_{\rm J}$ | 0.727 $M_{\rm J}$ | 0.673 $M_{\rm J}$ | 0.708 $M_{\rm J}$ | 6.39 $M_{\rm J}$ | **0.092 $M_{\rm J}$** | **0.092 $M_{\rm J}$** (29 $M_\oplus$) | 11.01 $M_{\rm J}$ | 120× |
| 0.55 (200 d) | 0.300 | 0.647 $M_{\rm J}$ | 0.690 $M_{\rm J}$ | 0.615 $M_{\rm J}$ | 0.633 $M_{\rm J}$ | 6.08 $M_{\rm J}$ | **0.115 $M_{\rm J}$** | **0.115 $M_{\rm J}$** (37 $M_\oplus$) | 6.93 $M_{\rm J}$ | 60× |
| 1.00 (365 d) | 0.448 | 1.130 $M_{\rm J}$ | 1.707 $M_{\rm J}$ | 0.705 $M_{\rm J}$ | 1.002 $M_{\rm J}$ | 5.43 $M_{\rm J}$ | **0.141 $M_{\rm J}$** | **0.141 $M_{\rm J}$** (45 $M_\oplus$) | 4.64 $M_{\rm J}$ | 32.9× |
| 2.00 (731 d) | 0.711 | 0.180 $M_{\rm J}$ | 0.180 $M_{\rm J}$ | 0.170 $M_{\rm J}$ | 0.178 $M_{\rm J}$ | 1.54 $M_{\rm J}$ | **0.178 $M_{\rm J}$** | **0.178 $M_{\rm J}$** (57 $M_\oplus$) | 2.92 $M_{\rm J}$ | 16.5× |
| **2.68 (980 d)** | **0.865** | 0.130 $M_{\rm J}$ | **0.125 $M_{\rm J}$** | **0.109 $M_{\rm J}$** | **0.120 $M_{\rm J}$** | 1.11 $M_{\rm J}$ | 0.196 $M_{\rm J}$ | **0.125 $M_{\rm J}$** (**39.8 $M_\oplus$**) | 2.40 $M_{\rm J}$ | **19.2×** |
| 3.00 (1096 d) | 0.931 | 0.135 $M_{\rm J}$ | **0.135 $M_{\rm J}$** | **0.117 $M_{\rm J}$** | **0.126 $M_{\rm J}$** | **1.06 $M_{\rm J}$** | — | **0.135 $M_{\rm J}$** (42.9 $M_\oplus$) | 2.23 $M_{\rm J}$ | 16.5× |
| 4.00 (1461 d) | 1.128 | 0.166 $M_{\rm J}$ | **0.162 $M_{\rm J}$** | **0.143 $M_{\rm J}$** | **0.139 $M_{\rm J}$** | 1.25 $M_{\rm J}$ | — | **0.162 $M_{\rm J}$** (51.4 $M_\oplus$) | 1.84 $M_{\rm J}$ | 11.4× |
| 5.00 (1826 d) | 1.309 | 0.168 $M_{\rm J}$ | **0.166 $M_{\rm J}$** | **0.146 $M_{\rm J}$** | **0.141 $M_{\rm J}$** | 1.64 $M_{\rm J}$ | — | **0.166 $M_{\rm J}$** (52.7 $M_\oplus$) | 1.59 $M_{\rm J}$ | 9.6× |
| 8.13 (2969 d) | 1.810 | 0.273 $M_{\rm J}$ | **0.290 $M_{\rm J}$** | **0.219 $M_{\rm J}$** | **0.289 $M_{\rm J}$** | 3.93 $M_{\rm J}$ | — | **0.290 $M_{\rm J}$** (92 $M_\oplus$) | — | — |
| 10.0 (3653 d) | 2.079 | 0.368 $M_{\rm J}$ | **0.427 $M_{\rm J}$** | **0.284 $M_{\rm J}$** | **0.444 $M_{\rm J}$** | 5.79 $M_{\rm J}$ | — | **0.427 $M_{\rm J}$** (136 $M_\oplus$) | — | — |
| 15.5 (5674 d) | 2.790 | 0.859 $M_{\rm J}$ | **0.968 $M_{\rm J}$** | **0.531 $M_{\rm J}$** | **0.996 $M_{\rm J}$** | 12.6 $M_{\rm J}$ | — | **0.968 $M_{\rm J}$** (308 $M_\oplus$) | — | — |
| 20.0 (7305 d) | 3.299 | 1.329 $M_{\rm J}$ | **1.515 $M_{\rm J}$** | **0.779 $M_{\rm J}$** | **1.356 $M_{\rm J}$** | 19.4 $M_{\rm J}$ | — | **1.515 $M_{\rm J}$** (481 $M_\oplus$) | — | — |

Key astrophysical insights from the joint combination:
- **Exact complementarity across period:** NIRPS RVs (L'Heureux et al. 2026) dominate inside `P < 2.0 yr` (`0.054–0.178 M_Jup`), completely sealing Gaia's `P = 1.0 yr` parallax blind spot. At `P = 2.0 yr` (`0.71 AU`), NIRPS (`0.178 M_Jup`) and Gaia DR4 (`0.180 M_Jup`) cross identically; beyond `2.0 yr`, **Gaia DR4 takes over**, diving into the sub-Saturn / super-Neptune regime (`0.125 M_Jup = 39.8 M⊕` coplanar, `0.109 M_Jup = 34.8 M⊕` isotropic at `2.68 yr`), excluding Saturn-mass planets (`0.30 M_Jup`) out to **`~8.1 yr (1.81 AU)`** and Jupiter-mass planets (`1.0 M_Jup`) out to **`~15.8 yr (2.8 AU)`**. Beyond `~0.34–15 AU`, Gemini-South 883 nm speckle imaging (Howell et al. 2016) independently rules out all stellar and L/early-to-mid-T brown dwarf companions ($\Delta m_{883} \approx 5.5\text{ mag}$).
- **Why isotropic astrometric limits are slightly tighter than coplanar (`i = 89.78°`):** TRAPPIST-1 lies only `0.63°` from the ecliptic plane (`ecl_lat = +0.629°`), giving Gaia an anisotropic scanning law (`scan_direction_strength_k2 = 0.589`). An edge-on coplanar orbit oscillates along a single sky axis $\Omega$, so draws aligned perpendicular to Gaia's dominant scan direction project weakly onto AL, whereas isotropic face-on orbits project onto all scan angles.
- **Independent 7-planet TTV Roemer constraint:** Even without astrometry or RVs, the 444 Agol et al. (2021) transit times independently rule out coplanar planets $> 1.06\,M_{\rm Jup}$ at `P = 3.0 yr` via coherent barycentric light-travel-time delay — tighter than Boss et al. (2017)'s CAPSCam astrometry (`2.23 M_Jup` at `3 yr`).

## Confidence

**High (computed & empirically calibrated).** All astrometric parameter uncertainties, periodogram false-alarm probabilities, and 2D acceleration significances are calibrated directly against profile-likelihood transit jitter ($\sigma_{\rm jit} = 0.1002\text{ mas}$) and an empirical sky-matched sample of 25 Golden Sample ultra-red M dwarfs in `region=421`. Mass upper limits are conservative: they use a uniform prior in $M_p \ge 0$, include empirical jitter in every dataset, preserve TRAPPIST-1's real (slightly positive) long-period curvature rather than injecting into zero-residual synthetic noise, and verify robustness across coplanar circular, isotropic circular, and Kipping (2013) Beta-eccentric priors. Note that the L'Heureux et al. (2026) NIRPS curve is quoted at their published 90% injection-recovery sensitivity ($K = 20\text{ m s}^{-1}$ for $P \le 980\text{ d}$), whereas all astrometric and TTV Roemer curves are exact 95% (and 99.7% in `mass_limits_grid.csv`) Bayesian credible upper limits.

## Left out

- **4 of 84 Gaia DR4 transit rows:** Dropped because AGIS flagged all CCDs as `used_by_agis_al = False` (matching `GaiaSource.astrometric_matched_transits = 80`, `astrometric_n_good_obs_al = 710`).
- **3 of 447 Agol et al. (2021) transit times:** Dropped as `> 4σ` flare/starspot outliers before Gaussian-plus-jitter Roemer calibration (consistent with Agol et al. 2021 §3's finding of heavy-tailed timing outliers).
- **Gaia DR4 single-transit RVS velocities (`44` rows, `32` non-null):** Excluded from orbital limits because per-transit RVS S/N is `0.7–1.6` (yielding single-transit scatter of hundreds of km s⁻¹); only the stacked 32-transit mean ($-53.68 \pm 2.47\text{ km s}^{-1}$) is physically informative.
- **SPIRou RVs (`55` nights, 2019–2021):** Following L'Heureux et al. (2026) §3.3, excluded from long-period companion limits because SPIRou's long-term persistence/instrumental GP absorbs multi-year Keplerian signals; only the systematics-free NIRPS sensitivity (`2022–2025`) is combined. Also excluded are the CDS per-night NIRPS RV table values (not yet mirrored on VizieR TAP at query time); we use L'Heureux et al. (2026)'s exact published $K = 20\text{ m s}^{-1}$ 90% sensitivity instead of reconstructing unverified timestamps.

## Open questions

1. **Ice-giant ("cold Neptune") regime (`10–40 M⊕` at `0.5–3 AU`):** Neither Gaia DR4 (`39.8 M⊕` coplanar floor at `2.7 yr`) nor NIRPS (`~17–62 M⊕` inside `2.7 yr`) can yet exclude a Neptune-mass (`17.1 M⊕`) or Uranus-mass (`14.5 M⊕`) outer ice giant beyond the protoplanetary snow line. **Gaia DR5** (10.5-yr baseline, $\sim 2.5\times$ longer lever arm and $\sim\sqrt{2}\times$ more transits) will push TRAPPIST-1's astrometric floor down to **`~15–20 M⊕` (1 Neptune mass)** at `3–8 yr` (`1–2 AU`) and resolve the `a_α*` FoV noise cleanly.
2. **JWST / Roman direct imaging & long-baseline NIRPS + MAROON-X RVs:** Combining the full per-night NIRPS + MAROON-X RV time series (once released on CDS/ESO Archive) phase-coherently with Gaia DR4 + DR5 will further tighten the `1–10 yr` transition region, while **JWST/MIRI** coronagraphy or **Roman CGI/WFI** astrometry can probe cold sub-Saturn/Neptune companions beyond `3–5 AU`.
3. **Ultra-red Gaia DR4 chromaticity calibration:** The sharp sign flip in `colour_factor_al` between M4–M6 dwarfs (`BP - RP = 3.0–3.95`, positive $b_{\rm cf}$) and TRAPPIST-1 (`BP - RP = 4.92`, negative $b_{\rm cf}$) merits systematic investigation across the full Gaia DR4 ultra-cool dwarf sample (`BP - RP > 4.0`).

## Reproduce

All calculations run offline in ~5 seconds from the committed CSV tables under `findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/`:

```bash
# 1. (Optional) Re-fetch raw Gaia DR4 data for TRAPPIST-1 & 25 region-421 controls from ESA CDN77:
python3 findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/fetch_gaia_dr4_data.py

# 2. Run full joint analysis, control-star calibration, and exact Bayesian upper limits:
python3 findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/analyze_trappist1_joint.py

# 3. Regenerate the 4-panel publication WebP figure:
python3 findings/code/trappist-1-gaia-dr4-joint-outer-planet-limits/make_figure.py
```

## Corrections

- 2026-12-15: Initial publication.
