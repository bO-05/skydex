---
id: gaia-dr4-extragalactic-halo-bds
name: LP 994-82 (Gaia DR4 4854056078118801280)
batch_count: 5
short_description: "AI-discovered (unreviewed): 5 extragalactic halo brown-dwarf candidates (36–77 M_Jup), incl. an extreme usdM host"
subtitle: "AI-assisted discovery (not yet peer-reviewed) · 4 new accreted-halo/GSE/usdM brown-dwarf candidates + 32.6-yr true-mass/retrograde confirmation of G 178-27 b (SB9 #1696)"
claim: >-
  AI-assisted archival search and forensic vetting (not yet independently peer-reviewed) in ESA Gaia DR4
  epoch astrometry identifies 5 substellar brown-dwarf companion candidates (35.6–77.1 M_Jup; not <13 M_Jup
  planets) orbiting stars with accreted-halo/Gaia–Sausage–Enceladus (GSE) or pure-retrograde Milky Way
  kinematics: 4 previously unreported candidates — led by GSE-core radial plunger LP 994-82
  (Gaia DR4 4854056078118801280 = TIC 159894569; V_phi = -2.7 km/s, v_Toomre = 400 km/s, Andrae+23 [M/H] = -1.19, P = 733.5 +/- 11.6 d,
  M_2 = 35.6 +/- 3.2 M_Jup, Delta ln Z_SS = +58.2) plus three nearby metal-poor M subdwarfs including
  extreme ultra-subdwarf usdM Gaia DR4 3571734390068950144 (2MASS H-K = -0.082, ESA k1_a0 p_dark = 0.976,
  P = 450.3 +/- 1.7 d, M_2 = 71.1–76.0 M_Jup, 96.9–99.98% below metal-poor H-burning limits) — together
  with a 32.63-yr (147.5-orbit) joint RV+Gaia DR4 true-mass and retrograde confirmation of prior SB1
  G 178-27 b (Gaia DR4 1481594740223134464 = SB9 #1696, Latham et al. 1992, 2002; V_phi = -124.7 km/s,
  L_z = -1,019 kpc km/s, [M/H] = -1.32 to -1.76, P = 80.801 +/- 0.008 d, M_2 = 59.1 +/- 4.0 M_Jup).
  All 5 pass raw-CCD Gaussian & Student-t NUTS convergence (Rhat <= 1.005, 0 divergences), 28-temperature
  Stepping-Stone evidence (Delta ln Z_SS = +46.1 to +119.3), 0/1,000 permutation FAP, 4/4 quarterly
  jackknife, 0/0 multipeak/blended transits, zero post-orbit 3*psi LSF skewness (Delta chi2 <= 3.59),
  mid-mission flyby clearance, and 9-survey archival verification (DESI DR1, GALAH DR4, SDSS DR18,
  LAMOST DR10, GALEX UV, CatWISE2020, PS1 DR2, ZTF DR24, TESS).
claim_type: "new discovery (4 candidates) + true-mass/retrograde confirmation (1 prior SB1)"
kind: extragalactic-halo-brown-dwarf-companions
moving: false
hunt: extragalactic-origin-host-planets
discoverer: "Joel Kronander (@JoelKronander)"
discovered_date: "2026-12-15"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
    - dss2
    - legacy
    - unwise
  scale_label: '20" (~7,640 AU at 382 pc)'
  figure: findings/assets/gaia-dr4-extragalactic-halo-bds/figure.webp
  figure_caption: >-
    AI-assisted (not yet peer-reviewed) four-panel summary of all 5 extragalactic halo brown-dwarf
    candidates. (A) 2MASS AAA (H-Ks) vs (J-H) color-color diagram vs the solar-metallicity dwarf locus,
    highlighting the collision-induced H2 absorption signature (H-K = -0.082) of extreme ultra-subdwarf
    usdM Gaia DR4 3571734390068950144 alongside Legacy Survey DR10 multi-epoch rainbow proper-motion
    fields for the three halo M subdwarfs. (B) Converged Rust NUTS true companion mass posteriors
    compared against solar (~75 M_Jup) and metal-poor Chabrier–Baraffe H-burning limits (~87 M_Jup at
    [M/H] = -1.5; ~92 M_Jup at [M/H] = -2.0). (C) 28-temperature Stepping-Stone Bayesian evidence
    (Delta ln Z_SS = +46.1 to +119.3) and post-orbit odd 3*psi LSF skewness (Delta chi2 = 0.27–3.59,
    consistent with dark companions). (D) 2027–2030 follow-up actionability map showing predicted
    primary RV semi-amplitudes (K1 = 1.0–5.4 km/s) vs apastron sky separations (up to 10.3–13.0 mas).
coords:
  ra_deg: 48.416370
  dec_deg: -39.124122
  epoch_mjd: null
identifiers:
  - LP 994-82
  - Gaia DR4 4854056078118801280
  - TIC 159894569
  - Gaia DR4 2382775086190671744
  - TIC 47555923
  - Gaia DR4 6598797447316094336
  - TIC 62481662
  - Gaia DR4 3571734390068950144
  - TIC 289930663
  - G 178-27
  - Gaia DR4 1481594740223134464
  - TIC 27490143
  - TYC 3036-805-1
  - SB9 1696
summary_rows:
  - label: review status
    value: "AI-assisted discovery (not yet peer-reviewed)"
    dim: "Autonomous exoagent-toolkit search & vetting; requires independent human/spectroscopic review"
  - label: lead candidate
    value: "35.6 ± 3.2 M_Jup, P = 733.5 ± 11.6 d"
    dim: "LP 994-82 / DR4 4854056078118801280 (GSE Core: V_phi = -2.7 km/s, v_Toomre = 400 km/s, Andrae+23 [M/H] = -1.19)"
  - label: batch scope
    value: "5 halo BD candidates (4 new + 1 SB1 mass/origin)"
    dim: "35.6–77.1 M_Jup (96.9–100% below metal-poor HBLs); includes extreme usdM DR4 3571734390068950144"
  - label: raw-CCD proof
    value: "Delta ln Z_SS = +46.1 to +119.3"
    dim: "3,395 AL CCDs, 0/0 multipeak/blended, 0/1,000 FAP, 4/4 jackknife, 3*psi LSF Delta chi2 <= 3.59"
  - label: archival audit
    value: "9 surveys cleared (5/5)"
    dim: "TESS (64k pts, 0 dips/flares), ZTF DR24 (602 ep, flat), GALEX UV (0 FUV), CatWISE, DESI/SDSS/GALAH/LAMOST"
  - label: follow-up K1
    value: "0.99–5.40 km/s (2–3 RV epochs)"
    dim: "2027–2028 ephemerides; DR4 23827 (13.0 mas) & DR4 65987 (10.3 mas) wide for ELT/VLTI-GRAVITY+"
reproduce:
  command: python3 findings/code/gaia-dr4-extragalactic-halo-bds/verify_offline.py
  files:
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/verify_offline.py
      label: Zero-network raw-CCD Thiele-Innes, 3*psi LSF skewness, and 4-quarter jackknife verifier
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/catalog.csv
      label: Master catalog of all 5 extragalactic halo brown-dwarf candidates (kinematics, orbits, archival audit)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/archival_survey_audit.json
      label: Complete 9-survey archival verification and literature-clearance ledger
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_4854056078118801280_epoch_astrometry.csv
      label: Gaia DR4 4854056078118801280 raw ESA DataLink EPOCH_ASTROMETRY (839 clean AL CCDs)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_2382775086190671744_epoch_astrometry.csv
      label: Gaia DR4 2382775086190671744 raw ESA DataLink EPOCH_ASTROMETRY (508 clean AL CCDs)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_6598797447316094336_epoch_astrometry.csv
      label: Gaia DR4 6598797447316094336 raw ESA DataLink EPOCH_ASTROMETRY (535 clean AL CCDs)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_3571734390068950144_epoch_astrometry.csv
      label: Gaia DR4 3571734390068950144 raw ESA DataLink EPOCH_ASTROMETRY (546 clean AL CCDs)
    - path: findings/code/gaia-dr4-extragalactic-halo-bds/gaia_dr4_1481594740223134464_epoch_astrometry.csv
      label: G 178-27 (Gaia DR4 1481594740223134464) raw ESA DataLink EPOCH_ASTROMETRY (967 clean AL CCDs)
  repo: "https://github.com/JoelKronander/exoagent-toolkit"
  data_inputs: >-
    ESA Gaia DR4 TAP (gaiadr4.gaia_source, nss_two_body_orbit, nss_masses, ap_rvs, ap_xp,
    nss_orbital_alternative_validation_criteria_k1_a0) and DataLink (EPOCH_ASTROMETRY, EPOCH_PHOTOMETRY),
    Andrae+23 external.xgboost_table1, 2MASS, CatWISE2020 (IRSA TAP), DESI Legacy Survey DR10,
    Pan-STARRS1 DR2, GALEX GR6/7 (MAST), ZTF DR24 (IRSA TAP), TESS SPOC/TESS-SPOC (MAST),
    DESI DR1 (NOIRLab TAP), GALAH DR4 (Data Central TAP), SDSS DR18 (SkyServer), LAMOST DR10,
    Tycho-2, and Latham et al. (1992, 2002; SB9 #1696) CfA Digital Speedometer RVs.
credit:
  observed_by: "ESA Gaia mission (DR4); NASA TESS, GALEX, WISE/NEOWISE; 2MASS; DESI Legacy Survey DR10; ZTF; Pan-STARRS1; LAMOST; CfA Digital Speedometer (Latham et al. 1992, 2002 for G 178-27 SB1 RVs)"
  measured_by: "ESA DPAC (Gaia DR4 astrometry/RVS/XP); AI-assisted re-fitting and multi-survey vetting via exoagent-toolkit (Joel Kronander)"
  found_by: "AI-assisted discovery (Antigravity agent + exoagent-toolkit), directed and submitted by Joel Kronander (@JoelKronander) — not yet scientifically peer-reviewed"
data:
  survey: "ESA Gaia DR4 + 2MASS, CatWISE2020, Legacy DR10, GALEX, TESS, ZTF DR24, PS1 DR2"
  release: "Gaia DR4 (December 2026) and public multi-survey archival releases"
  usage_rules: "All inputs are public, non-embargoed archival data releases (ESA Gaia DR4, NASA MAST/IRSA, NOIRLab, China-VO, CfA/SB9)."
known_check:
  date: "2026-12-15"
  sources:
    - "NASA Exoplanet Archive (pscomppars, all-sky)"
    - "Skydex repository (macrogrants/skydex commit da93cc8b, 1,164+ entries, full identifier grep)"
    - "arXiv API (Gaia DR4 IDs, TIC IDs, G 178-27)"
    - "OpenAlex API (Gaia DR4 IDs, TIC IDs, G 178-27)"
    - "SB9 (9th Catalogue of Spectroscopic Binary Orbits)"
    - "DESI DR1 (NOIRLab TAP, all-sky within DESI footprint)"
    - "GALAH DR4 (Data Central TAP, southern sky; live [Fe/H]=-1.84 control verified)"
    - "SDSS DR18 (SkyServer SpecObjAll + apogeeStar, northern/APOGEE footprint; live controls verified)"
    - "LAMOST DR10 (China-VO conesearch, Dec > -12 deg)"
  result: >-
    0 prior exoplanet, brown-dwarf, or substellar-companion claims across NASA Exoplanet Archive,
    Skydex, arXiv, OpenAlex, DESI DR1, GALAH DR4, and SDSS DR18 for Gaia DR4 4854056078118801280,
    2382775086190671744, 6598797447316094336, and 3571734390068950144. G 178-27 (Gaia DR4
    1481594740223134464) was previously discovered as a single-lined spectroscopic binary (SB9 #1696,
    Latham et al. 1992, 2002) with unknown inclination and true mass; this batch reports its 32.63-yr
    joint RV+astrometry true substellar mass (59.1 +/- 4.0 M_Jup) and pure-retrograde halo orbit.
reported_to: "not yet"
---

> **AI-Assisted Discovery & Review Disclosure:** This finding was identified, analyzed, and vetted using an AI-assisted archival pipeline built on [`exoagent-toolkit`](https://github.com/JoelKronander/exoagent-toolkit) (directed by `@JoelKronander`). **It has not yet undergone independent scientific or human peer review**, and all five objects should be treated as **candidates** pending independent human inspection and spectroscopic follow-up. All raw ESA Gaia DR4 `EPOCH_ASTROMETRY` CSV files and an offline verification script are attached so anyone can reproduce and scrutinize the astrometric signals directly.

> **Scope Note for Hunt `extragalactic-origin-host-planets`:** All five companions reported here are **substellar brown dwarfs (`35.6–77.1 M_Jup`)**, not planetary-mass (`< 13 M_Jup`) exoplanets. We submit them under this hunt because substellar companions orbiting confirmed retrograde, Gaia–Sausage–Enceladus (GSE), and ultra-metal-poor (`usdM`) accreted-halo stars directly probe ancient, low-metallicity companion formation and provide high-SNR astrometric/RV benchmarks alongside the hunt's planetary searches. Four are previously unreported candidates; the fifth (`G 178-27 b`) is a 32.63-yr true-mass and retrograde-origin confirmation of the prior single-lined spectroscopic binary `SB9 #1696` (Latham et al. 1992, 2002).

## Evidence

### 1. Independent Raw Per-CCD Gaia DR4 Astrometric Vetting & Bayesian Evidence
For all five targets we downloaded unmodified raw per-CCD along-scan centroids (`EPOCH_ASTROMETRY`, `DATA_STRUCTURE=DATAMODEL_STANDARD`) directly from ESA Gaia DR4 DataLink (**`3,395` clean AGIS-used AL CCDs total; `0` multipeak transits and `0` blended transits across all five stars**) and ran uniform verification in `exoagent-toolkit` (compiled Rust NUTS under both Gaussian and Student-$t$ likelihoods, 28-temperature Stepping-Stone & Thermodynamic Integration Bayesian evidence, `gaia_robust` Student-$t_3$ model comparisons, 1,000-shuffle permutation FAPs, 4-quarter temporal jackknives, and formal 43-rule `VettingEngine` audits):

| Target (Gaia DR4 ID) | Clean AL CCDs (`MP/Bl`) | Offline $\Delta\chi^2$ vs 5p (`vs 2ψ/3ψ`) | Rust NUTS ($\hat{R}$, div) | 28T $\Delta\ln Z_{\rm SS}$ ($\Delta\ln Z_{\rm TI}$) | 1,000-Shuffle FAP | 4-Quarter Jackknife | Post-Orbit $3\psi$ LSF $\Delta\chi^2$ (`amp`) | Mid-Mission Flyby (`2014.5–2020.5`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`4854056078118801280`** *(Lead, GSE)* | `839` (`0/0`) | `+448.9` (`+435.6`) | `1.0024`, `0` | `+58.15 ± 1.13` (`+67.4`) | `< 0.001` (`0/1000`) | `4/4` (`min +287.7`) | `3.59` (`0.013 mas`) | Clear (`0` nb in `30"`) |
| **`2382775086190671744`** *(Halo `sdM`)* | `508` (`0/0`) | `+3,014.2` (`+2,877.7`) | `1.0021`, `0` | `+81.78 ± 0.59` (`+81.83`) | `< 0.001` (`0/1000`) | `4/4` (`min +1,569.6`) | `0.67` (`0.054 mas`) | Clear (`b_min = 12.66"`) |
| **`6598797447316094336`** *(GSE `esdM`)* | `535` (`0/0`) | `+6,354.0` (`+5,312.8`) | `1.0020`, `0` | `+119.30 ± 0.70` (`+119.16`) | `< 0.001` (`0/1000`) | `4/4` (`min +3,489.9`) | `0.27` (`0.020 mas`) | Clear (`b_min = 8.84"`) |
| **`3571734390068950144`** *(Halo `usdM`)* | `546` (`0/0`) | `+1,142.6` (`+850.3`) | `1.0027`, `0` | `+75.02 ± 2.36` (`+75.11`) | `< 0.001` (`0/1000`) | `4/4` (`min +694.8`) | `0.38` (`0.085 mas`) | Clear (`b_min = 22.32"`) |
| **`1481594740223134464`** *(`G 178-27 b`)* | `967` (`0/0`) | `+274.0` (`+258.2`) | `1.0042`, `0` | `+46.1` *(32.6-yr joint)* | `< 0.001` (`0/1000`) | `4/4` (`min +179.3`) | `2.55` (`0.007 mas`) | Clear (`0` nb in `30"`) |

- **Gaussian vs Student-$t$ NUTS consistency:** All five systems converge cleanly ($\hat{R} \le 1.0053$, `0` divergences) under both Gaussian and heavy-tailed Student-$t$ likelihoods with indistinguishable periods and masses (e.g., `DR4 65987`: `490.17` vs `490.30 d`, `77.05` vs `77.45 M_Jup`; `DR4 23827`: `836.40` vs `836.34 d`, `58.77` vs `58.52 M_Jup`; `DR4 35717`: `450.32` vs `450.57 d`, `75.99` vs `76.17 M_Jup`).
- **Dark-companion vs luminous twin-binary / white-dwarf exclusion:**
  1. **Zero post-orbit $3\psi$ LSF skewness:** Partially resolved luminous binaries imprint odd $3\psi$ scan-angle LSF harmonics ($\Delta\chi^2_{3\psi} > 50$ in benchmark luminous binaries such as `HIP 54639`). All five targets return $\Delta\chi^2_{3\psi} = 0.27\text{–}3.59$ (`amp <= 0.085 mas`).
  2. **RVS / SB2 clearance on the two bright FGK hosts:** `DR4 4854056078118801280` has `52` Gaia RVS transits (`rv_assumed_sb2 = False`, `fraction_double_lined = 0.0`); `G 178-27` has `53` Gaia RVS transits (`rv_assumed_sb2 = False`, `fraction_double_lined = 0.0`) plus `31` CfA Digital Speedometer spectra (`SB9 #1696`, Latham+2002).
  3. **Photocenter ceiling against luminous companions for the three M subdwarfs:** Because a luminous secondary pulls the photocenter back toward the barycenter by $f_{\rm obs} = \frac{q}{1+q} - \frac{q^\alpha}{1+q^\alpha}$, a main-sequence luminous binary with $L \propto M^\alpha$ ($\alpha \approx 3.5\text{–}6.0$) has a strict global maximum $f_{\rm obs} \le 0.25\text{–}0.33$. Our three halo M subdwarfs require dark-companion mass ratios $q_{\rm dark} = 0.46\text{–}0.58 \implies f_{\rm obs} = 0.315\text{–}0.365$, sitting at or above the global luminous-binary ceiling — while a cool `0.6 M_sun` white dwarf would generate a `5–8x` larger astrometric wobble (`10–25 mas`) that is completely excluded.
  4. **25.9-yr Tycho-2 to Gaia DR4 proper-motion audit on `G 178-27` (`TYC 3036-805-1`):** Comparing Tycho-2's 1991.61 position to Gaia DR4 (2017.50) gives $\mu_{\rm TG} = (-183.49 \pm 1.51, -246.94 \pm 1.38)\,\mathrm{mas\,yr^{-1}}$ vs Gaia DR4 $(-184.57, -248.02)\,\mathrm{mas\,yr^{-1}}$ — an anomaly of `-0.71σ` in RA and `-0.78σ` in Dec ($\chi^2 = 1.12, p = 0.57$), ruling out a massive long-period tertiary stellar companion above ~1.5 km/s tangential kick.

### 2. Nine-Survey Archival Verification (Proper-Motion Propagated, Live-Control Verified)
Every archival service was verified with a live positive control and queried at each target's proper-motion-propagated epoch (critical given proper motions of `224–681 mas/yr`, shifting positions by up to `13"` between J2000 and J2021):

- **TESS (`MAST TIC v8.2` + `SPOC`/`TESS-SPOC` light curves):**
  - **`DR4 4854056078118801280` (`TIC 159894569`):** 8 sectors observed; `4` sectors (`S3, S4, S30, S31`, `35,320` cadences including 2-min SPOC) analyzed — `1-hr MAD = 1,221–1,547 ppm`, **`0` dips or flares `> 5σ`**.
  - **`DR4 6598797447316094336` (`TIC 62481662`):** 5 sectors observed; `S28` 2-min SPOC (`12,291` pts) + 10-min TESS-SPOC (`2,458` pts) analyzed — `1-hr MAD = 6,510–7,195 ppm`, **`0` dips or flares `> 5σ`**.
  - **`G 178-27 b` (`TIC 27490143`):** 4 sectors observed; `3` sectors (`S16, S23, S50`, `16,876` pts) analyzed — `1-hr MAD = 300–383 ppm`, **`0` dips or flares `> 5σ`**. Both predicted orbital conjunctions of the 32.63-yr `P = 80.801 d` orbit fell directly inside TESS (`BJD 2458948.14` in `S23`, `2459675.35` in `S50`, and superior conjunction `2458751.26` in `S16`) and are flat to `< 50 ppm` median, ruling out eclipsing stellar companions and matching our non-transiting $i = 82.8^\circ$ solution.
  - **`DR4 2382775086190671744` (`TIC 47555923`)** & **`DR4 3571734390068950144` (`TIC 289930663`)**: 4 TESS sectors each (`T = 16.0, 16.1`), no extracted SPOC/QLP light curves; monitored instead by ZTF DR24.
- **ZTF DR24 (`IRSA TAP ztf_objects_dr24` at J2021.0):**
  - **`DR4 3571734390068950144` (`usdM`):** `368` multi-band epochs (`162 zr`, `145 zg`, `61 zi`): `zr MAD = 13.1 mmag`, `χ²_ν = 0.961`, **`0` >3σ dips or flares**.
  - **`DR4 2382775086190671744` (`sdM`):** `234` multi-band epochs (`124 zr`, `90 zg`, `20 zi`): `zr MAD = 22.9–25.4 mmag`, `χ²_ν = 0.94–1.00`, **`0` >3σ dips or flares**.
  - `DR4 48540` & `DR4 65987` are south of ZTF's `-31°` boundary; `G 178-27` (`G = 11.07`) is saturated in ZTF.
- **GALEX GR6/7 UV (`MAST Mast.Galex.Catalog` + CAOM tile overlap at J2006.5):**
  - `DR4 4854056078118801280`: `AIS` `0.63"` match `NUV = 18.33 ± 0.04` (`NUV - G = +4.68`, normal metal-poor photosphere), **`FUV` non-detection**.
  - `DR4 6598797447316094336` (`AIS+MIS`, `218 s` direct CAOM overlap), `DR4 2382775086190671744` (`AIS+MIS`), and `DR4 3571734390068950144` (`AIS`, `111 s` direct CAOM overlap): **`0` FUV and `0` NUV target detections**, ruling out hot/warm white dwarf companions ($T_{\rm eff} \gtrsim 7,500\text{–}9,000\text{ K}$) and flare-active chromospheres.
  - `G 178-27`: `0` overlapping GALEX CAOM tiles (outside GALEX footprint).
- **DESI DR1, GALAH DR4, SDSS DR18, LAMOST DR10, CatWISE2020, Pan-STARRS1 DR2, Legacy Survey DR10:**
  - `0` matches across DESI DR1 (`zpix` + `mws`), GALAH DR4 (`mainstartable`), and SDSS DR18 stellar spectra (`SpecObjAll` + `apogeeStar`; the `16.8"` `SpecObjAll` source near `G 178-27` is an unrelated `z = 0.0812` eBOSS galaxy).
  - **LAMOST DR10:** `1` low-SNR spectrum of `G 178-27` (`obsid = 321611094`, `2015-02-22`, `MJD = 57075`, `subclass = F4`, `snrg = 3.36, snri = 4.91`, `RV = -209.4 ± 7.1 km/s`, `teff/feh` null); other 4 stars are south of LAMOST (`Dec < -12°`).
  - **CatWISE2020:** `5/5` clean detections with `ab_flags = '00'` and photospheric `W1 - W2` colors (`-0.025` to `+0.233`), ruling out warm dust/IR excess.
  - **Pan-STARRS1 DR2 & Legacy DR10:** Visual inspection of Legacy DR10 cutouts for all three M subdwarfs shows clean high-proper-motion rainbow trails across empty fields (`0` visual blends); PS1 DR2 confirms `DR4 3571734390068950144` is an unresolved point source (`iPSF - iKron = -0.085`, `g-r = +1.365, r-i = +0.676`).

## Measured

| Target (`TIC ID`) | RA, Dec (J2017.5) [deg] | $\varpi$ [mas] | $\mu_{\alpha^*}, \mu_\delta$ [mas/yr] | $G$ / $BP-RP$ [mag] | Gaia DR4 RV [km/s] | 2MASS `AAA` ($J-H$, $H-K_s$, $J-K_s$) | CatWISE `W1-W2` | Gaia `EpochPhot` MAD |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`4854056078118801280`** (`TIC 159894569`) | `48.416370, -39.124122` | `2.6166 ± 0.0097` | `-5.04, -223.98` | `13.648 / 0.871` | `+38.91 ± 1.73` (`52` tr) | `+0.367, +0.042, +0.409` | `-0.020` | `1.92 mmag` (`98` ep) |
| **`2382775086190671744`** (`TIC 47555923`) | `344.627389, -26.021005` | `11.1817 ± 0.1008` | `+52.42, -678.56` | `17.427 / 3.216` | — *(RV-less)* | `+0.516, +0.398, +0.914` | `+0.233` | `6.87 mmag` (`59` ep) |
| **`6598797447316094336`** (`TIC 62481662`) | `336.456060, -35.137787` | `10.5918 ± 0.0414` | `+572.99, -342.95` | `16.171 / 2.095` | `-156.51 ± 5.06` (`33` tr) | `+0.467, +0.232, +0.699` | `+0.170` | `3.99 mmag` (`65` ep) |
| **`3571734390068950144`** (`TIC 289930663`) | `176.132342, -15.624121` | `6.1168 ± 0.0642` | `-201.84, -216.77` | `17.104 / 1.969` | — *(RV-less)* | **`+0.511, -0.082, +0.429`** | `+0.103` | `5.07 mmag` (`76` ep) |
| **`1481594740223134464`** (`G 178-27`, `TIC 27490143`) | `217.117061, +37.987813` | `4.3766 ± 0.0084` | `-184.57, -248.02` | `11.075 / 0.649` | `-179.25 ± 0.22` (`53` tr) | `+0.250, +0.029, +0.279` | `-0.025` | `1.13 mmag` (`122` ep) |

## Inferred

### 1. Galactic Kinematics, Metallicity, & Primary Mass Calibration
Galactic velocities use bias-corrected Gaia DR4 parallaxes (`plx - tentative_parallax_bias`), $(U_\odot, V_\odot, W_\odot) = (11.1, 12.24, 7.25)\,\mathrm{km\,s^{-1}}$, $V_{\rm LSR} = 232.8\,\mathrm{km\,s^{-1}}$, and $R_\odot = 8.2\,\mathrm{kpc}$. For the two RV-less M subdwarfs, `v_Toomre` is the **strict mathematical lower bound across all possible radial velocities (`-500` to `+500 km/s`)**.

| Target | Dist [pc] | $V_\phi$ [km/s] / $L_z$ [kpc km/s] | $v_{\rm Toomre}$ [km/s] | Metallicity Indicators (`DR4 GSP-Phot [Fe/H]`, `Andrae+23`, `DR4 RVS`, `2MASS`) | Primary $M_1$: NSS vs Baraffe+97(`-1.5`/`-2.0`) | ESA `k1_a0` `p_dark` |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: |
| **`4854056078118801280`** | `382.2` | **`-2.7` / `-22.3`** (`v_R=-328`, GSE) | **`399.7`** | `Andrae+23: -1.19`; `RVS ANN: -1.42` (`gspspec: -1.64 [-2.45,-0.74]`, low-SNR flag); `DR4 feh_xp: -0.86`; `DR3 mh: -1.07` | `0.693` $M_\odot$ *(Mann19 sol `0.715`)* | — |
| **`2382775086190671744`** | `89.4` | **`-28.3` / `-231.5`** *(at RV=0)* | **`>= 278.6`** *(min)* | `2MASS sdM` (`J-K=0.914`); `DR4 feh_xp: -0.41` *(affected by `ag_gspphot=0.68` dust degeneracy; spectrum needed)* | `0.1220` vs `0.1209` / `0.1131` $M_\odot$ | **`0.724`** (`strict`) |
| **`6598797447316094336`** | `94.4` | **`+29.0` / `+236.0`** (`v_R=+247`, GSE) | **`319.9`** | `DR4 feh_xp: -1.21`; `DR3 mh: -1.28`; `Andrae+23: -0.80`; **`2MASS esdM`** (`J-K=0.699`) | `0.1286` vs `0.1293` / `0.1221` $M_\odot$ | `0.106` *(solar-CMD prior)* |
| **`3571734390068950144`** | `163.5` | `+85.8` / `+702.1` *(at RV=0, `v_Z=-144`)* | **`>= 211.3`** *(min)* | `DR4 feh_xp: -1.47`; `DR3 mh: -1.36`; **`2MASS usdM H-K=-0.082`** ($H_2$ CIA `[Fe/H] <= -1.8`); `PS1/ZTF usdM` | `0.1315` vs `0.1264` / `0.1190` $M_\odot$ | **`0.976`** (`strict`) |
| **`1481594740223134464`** (`G 178-27 b`) | `228.5` | **`-124.7` / `-1,018.6`** *(pure retro)* | **`364.3`** | `DR4 RVS: -1.32 [-1.46,-1.23]`, `[\alpha/Fe]=+0.32`, `ANN: -1.76`; `Andrae+23: -1.74`; Latham+02 `[m/H]=-1.5` | `0.788` $M_\odot$ (`ap_rvs`) | — |

### 2. Orbital Solutions, Companion Masses, & 2027–2028 Follow-Up Ephemerides
Companion masses assume dark companions ($F_2/F_1 \approx 0$) and Gaia DR4 `nss_masses` primaries (validated to `0.5%–3.9%` against independent 2MASS $M_K$ Baraffe et al. 1997 `[M/H] = -1.5` isochrones for the three M subdwarfs). Metal-poor hydrogen-burning limits follow Chabrier & Baraffe (1997, 2000): $\sim 75\,M_{\rm Jup}$ (solar), $\sim 87\,M_{\rm Jup}$ (`[M/H] = -1.5`), and $\sim 92\,M_{\rm Jup}$ (`[M/H] = -2.0`).

| Target | Period $P$ [d] | $e$ | $i$ [deg] | $a_0$ [mas] | $M_2$ (NSS $M_1$) [$M_{\rm Jup}$] | $M_2$ (B97 `-2.0` $M_1$) | $P(M_2 < \mathrm{HBL})$ (`-1.5` / `-2.0`) | Pred. $K_1$ [m/s] | Next $T_p$ / Apastron (UTC) | $\rho_{\rm apo}$ [mas] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`4854056078118801280`** | `733.45 ± 11.60` | `0.319` | `109.2` | `0.173` | **`35.6 ± 3.2`** *(`±2.84` fixed $M_1$)* | — | **`100%` / `100%`** (`100% < 75`) | `988` | `2028-10-25` / `2027-10-24` | `4.94` |
| **`2382775086190671744`** | `836.40 ± 5.17` | `0.192` | `121.3` | `3.407` | **`58.8 ± 4.5`** | `55.9 ± 4.2` | **`100%` / `100%`** (`99.98% < 80` even at sol $M_1$) | `3,486` | `2027-07-30` / `2028-09-20` | **`13.03`** |
| **`6598797447316094336`** | `490.17 ± 1.05` | `0.363` | `119.3` | `2.761` | **`77.1 ± 5.3`** | `74.4 ± 5.1` | **`97.7%` / `100.0%`** (`70.6% < 80`) | **`5,397`** | `2028-01-23` / `2027-05-23` | **`10.31`** |
| **`3571734390068950144`** | `450.32 ± 1.73` | `0.125` | `46.2` | `1.504` | **`76.0 ± 6.0`** | `71.1 ± 5.6` | **`96.9%` / `99.98%`** (`75.0% < 80`) | `4,228` | `2027-07-06` / `2028-02-16` | `4.66` |
| **`1481594740223134464`** (`G 178-27 b`) | `80.801 ± 0.008` | `0.403` | `82.8` | `0.097` | **`59.1 ± 4.0`** *(`±3.81` fixed $M_1$)* | — | **`100%` / `100%`** (`100% < 75`) | `3,373` | `2027-01-13` / `2027-02-22` | `2.12` |

- **Note on ESA `k1_a0 p_dark`:** `DR4 3571734390068950144` (`p_dark = 0.976`) and `DR4 2382775086190671744` (`p_dark = 0.724`) are strongly dark-favored in ESA's `k1_a0` validation table (`strict_sample = true`). `DR4 6598797447316094336` has `p_dark = 0.106` under ESA's solar-CMD prior because its companion (`77.1 M_Jup`) sits near the solar H-burning limit (`75 M_Jup`) and is `esdM`-shifted on the HRD; spectroscopic RV + `[Fe/H]` follow-up is needed to distinguish a metal-poor brown dwarf (`< 87–92 M_Jup`) from a very-low-mass metal-poor M-dwarf companion.

## Confidence

- **Orbital reality (computed):** Overwhelmingly high in Gaia DR4 astrometry ($\Delta\ln Z_{\rm SS} = +46.1$ to $+119.3$, offline $\Delta\chi^2 = +274$ to $+6,354$, `0/1,000` permutation FAP, `4/4` jackknife survival, `0/0` multipeak/blended transits, and zero $3\psi$ LSF skewness).
- **Substellar mass & extragalactic origin (computed + caveats):**
  - `G 178-27 b` (`59.1 M_Jup`, `V_phi = -125 km/s`, RVS `[M/H] = -1.32` / Andrae+23 `-1.74`) and `DR4 4854056078118801280` (`35.6 M_Jup`, `V_phi = -2.7 km/s`, `v_Toomre = 400 km/s`, Andrae+23 `-1.19`) are `100%` substellar even under solar HBLs.
  - `DR4 2382775086190671744` (`58.8 M_Jup`, `min v_Toomre = 279 km/s`) is `99.98% < 80 M_Jup` even at solar $M_1$, but lacks a spectroscopic metallicity measurement.
  - `DR4 3571734390068950144` (`usdM`, `H-K = -0.082`, `k1_a0 p_dark = 0.976`) and `DR4 6598797447316094336` (`esdM`, `GSE Core`) are `96.9%–100%` substellar under metal-poor Chabrier–Baraffe HBLs (`87–92 M_Jup`), but sit near the solar HBL (`71–77 M_Jup`) so their exact substellar classification depends on confirming `[Fe/H] <= -1.5`.
- **Review status (judgment call):** **AI-assisted discovery, not yet scientifically reviewed.** Independent human astronomer verification and spectroscopic confirmation are required before treating any of the four new targets as confirmed discoveries.

## Left out

- **Gaia CCDs dropped:** Non-AGIS CCDs (`used_by_agis_al = false`) and rows with missing `parallax_factor_al` are excluded per standard Gaia DR4 astrometric practice; `0` transits were dropped for `multipeak` or `blended` flags because all 5 targets have `0/0`.
- **LAMOST DR10 low-SNR spectrum on `G 178-27`:** The single LAMOST DR10 epoch (`obsid = 321611094`, `snrg = 3.36`, `RV = -209.4 ± 7.1 km/s`, `-4.6σ` from the `-177.0 km/s` orbital prediction at phase `0.246`) was excluded from the orbital fit because `SNR < 5` LAMOST low-resolution spectra carry large systematic template offsets (`teff/feh` did not converge).
- **Survey footprint gaps:** `DR4 48540` and `DR4 65987` lie south of ZTF (`Dec < -31°`), PS1 (`Dec < -30°`), SDSS, and LAMOST (`Dec < -12°`); `G 178-27` lies outside GALEX CAOM tile coverage and above ZTF's saturation limit (`G = 11.07`).
- **Separate candidates excluded from this batch:** Other accreted-halo transit candidates audited in the same campaign (e.g., `EPIC 201231940.01`, which failed transit-shape `Rule T3` as a grazing V-shape with an `+8.8σ` single-subdwarf parallax tension, and `EPIC 211407755.01`, refuted as an off-target `4.8"` neighbor BEB in K2 TPF difference images) are intentionally excluded from this brown-dwarf batch.

## Open questions

1. **Spectroscopic RV & chemical-abundance confirmation (`[Fe/H]`, `[\alpha/Fe]`):** Because all five systems have large predicted RV semi-amplitudes (`K1 = 0.99–5.40 km/s`) and near-IR brightness (`Ks = 9.9–14.4`), just **2–3 epochs** of medium- or high-resolution spectroscopy (e.g., Keck/HIRES or NIRSPEC, VLT/ESPRESSO, X-Shooter, or CRIRES+, Magellan/MIKE or MagE, MAROON-X) can simultaneously: (a) confirm the predicted Keplerian RV phase and amplitude, (b) verify systemic RV and 6D Galactic orbits for the two RV-less M subdwarfs (`DR4 23827`, `DR4 35717`), (c) measure true spectroscopic `[Fe/H]` and `[\alpha/Fe]` (critical for `DR4 23827` where DR4 `GSP-Phot` suffers dust degeneracy, and for pinning down the exact metal-poor HBL on `DR4 65987` and `DR4 35717`), and (d) confirm single-lined (`SB1`) dark companions.
2. **Direct astrometric / interferometric resolution:** `DR4 2382775086190671744` ($\rho_{\rm apo} = 13.0\text{ mas}$, $K_s = 13.30$) and `DR4 6598797447316094336` ($\rho_{\rm apo} = 10.3\text{ mas}$ at May 2027 apastron, $K_s = 13.10$) reach wide enough sky separations to assess feasibility for future VLTI/GRAVITY+ Wide or ELT/MICADO–HARMONI direct contrast limits.
3. **Independent human peer review:** Independent review of the Gaia DR4 orbital fits, primary-mass assumptions, and accreted-halo classifications is explicitly welcomed.

## Reproduce

Run the zero-network raw-CCD verification script (requires only Python 3.9+ and `numpy`; reads the 5 unmodified ESA Gaia DR4 DataLink CSV files and `catalog.csv` directly in this folder):

```bash
python3 findings/code/gaia-dr4-extragalactic-halo-bds/verify_offline.py
```

Full Bayesian NUTS, 28-temperature Stepping-Stone/TI evidence, `gaia_robust`, and 43-rule `VettingEngine` runs were executed with [`exoagent-toolkit`](https://github.com/JoelKronander/exoagent-toolkit) using the public archives listed under `reproduce.data_inputs`.

## Corrections

- 2026-12-15: Initial AI-assisted submission (not yet peer-reviewed).
