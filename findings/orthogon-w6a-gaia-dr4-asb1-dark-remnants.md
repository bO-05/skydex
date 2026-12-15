---
id: orthogon-w6a-gaia-dr4-asb1-dark-remnants
name: Three Unpublished All-Sky Gaia DR4 AstroSpectroSB1 Dark Compact-Remnant Binary Candidates (1.34-1.85 M_sun)
short_description: Three unpublished astrometric-spectroscopic dark compact-remnant binary candidates (1.34-1.85 solar masses)
claim: An exhaustive pre-registered sweep of 151,926 clean Gaia DR4 AstroSpectroSB1 orbits outside the ESA Euclid DR1 footprint (835,229.0 raw star-years), validated by blind positive control recovery of 5/5 published AstroSpectroSB1 BH/NS controls, 3/3 Orbital controls, and 7/7 negative controls, blindly recovers all 5 official gaiadr4.bh_two_body_orbit black holes and isolates 3 genuinely unpublished Two-Lock wide eccentric subgiant dark compact-remnant binary candidates (G = 12.11-13.00, P = 1348-2215 d, e = 0.286-0.569, M_2,dyn = 1.34-1.85 M_sun, a_0/a_1 = 0.917-1.032) exceeding the dust-corrected Shahaf Class-III triple ceiling at +6.2 to +8.2 sigma (0/100,000 correlated 14x14 Cholesky MC draws below; p_global,cum <= 1.13e-04), locked independently by gaiadr4.rvs_two_body_orbit (2/3; 3rd P=2215 d with 33 good RVS obs), 34-36 full-band unsaturated SPHEREx DR1 0.75-5.0 um frames, SkyMapper DR4 photometry, ZTF DR24 quiescence, and zero prior-art hits across SIMBAD, VizieR, arXiv, OpenAlex,
  Crossref, Skydex, Zenodo, and Figshare.
claim_type: archival candidate
kind: dark-compact-remnant-astrometric-binary
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-13'
reported_to: not yet
viewer: data-plot
images:
  cutout: findings/assets/orthogon-w6a-gaia-dr4-asb1-dark-remnants/w6a_dark_remnants_plate.webp
  cutout_label: 'Three unpublished all-sky Gaia DR4 AstroSpectroSB1 wide eccentric subgiant dark compact-remnant binaries: Galactic footprint vs 5 recovered DR4 BHs, Shahaf AMRF Class-III plane with per-star dust-corrected A_III_obs floors, Period-Eccentricity-Mass plane (1.34-1.85 M_sun), and full-band 0.35-5.0 um unsaturated photospheric SEDs'
  crosshair: false
coords:
  ra_deg: 274.183812
  dec_deg: 17.912729
  epoch_mjd: null
identifiers:
- Gaia DR4 4523288483311597056
- Gaia DR4 4248854126236360448
- Gaia DR4 6557083934663290752
summary_rows:
- label: Super-Chandra Heavy NS
  value: 1.85 & 1.63 Msun
  dim: 4523288483311597056 (P=1348d, e=0.31, 51 RVS tr) & 4248854126236360448 (P=2215d, e=0.57, SM u-g); 0/100k < A_III
- label: High-|b| Wide Remnant
  value: 1.34 +/- 0.11 Msun
  dim: 6557083934663290752 (b=-67.8 deg, P=1900d, e=0.29, 52 RVS tr, a0/a1=1.032, 34 SPHEREx fr, SM u-g)
- label: Parent survey
  value: 151,926 DR4 ASB1 orbits
  dim: All-sky complement outside Euclid DR1 (835,229.0 raw star-yr); 5/5 DR4 BHs recovered, 1,519/1,519 vetted
- label: Trials-corrected p
  value: p_global,cum <= 1.13e-04
  dim: Across 151,926 all-sky orbits & 341,558 cumulative multi-survey stars; live offset-sky null 0/36
viewer_data:
  export_pill: "3 All-Sky DR4 ASB1 Dark Remnants \xB7 1.34-1.85 Msun \xB7 RVS+SPHEREx"
  plot:
    mode: scatter
    title: 'Full-Band 0.35-5.0 um SEDs: All 3 Unpublished Dark Compact-Remnant Subgiants (34-36 SPHEREx DR1 Fr.)'
    x_label: Wavelength (um)
    y_label: Flux Density F_nu (mJy)
    x_log: true
    invert_y: false
    legend_pos: top-right
    series:
    - label: Gaia DR4 4523288483311597056 (K0IV + 1.85 Msun, super-Chandra)
      color: '#38bdf8'
      style: line+points
      points:
      - - 0.504
        - 12.9316
      - - 0.622
        - 20.3924
      - - 0.773
        - 31.6352
      - - 0.93
        - 37.0408
      - - 1.235
        - 48.0052
      - - 1.375
        - 45.6065
      - - 1.662
        - 50.015
      - - 2.03
        - 36.1569
      - - 2.159
        - 36.9428
      - - 2.775
        - 22.5324
      - - 3.353
        - 18.4806
      - - 3.45
        - 13.2898
      - - 4.12
        - 11.6104
      - - 4.603
        - 9.4929
      - - 4.72
        - 7.7012
    - label: Gaia DR4 4248854126236360448 (K0IV + 1.63 Msun, super-Chandra)
      color: '#f472b6'
      style: line+points
      points:
      - - 0.349
        - 2.1148
      - - 0.384
        - 2.8901
      - - 0.504
        - 14.8454
      - - 0.51
        - 16.0837
      - - 0.617
        - 25.1435
      - - 0.622
        - 21.7905
      - - 0.773
        - 30.9678
      - - 0.779
        - 33.106
      - - 0.916
        - 37.857
      - - 0.93
        - 33.203
      - - 1.235
        - 43.741
      - - 1.375
        - 41.7342
      - - 1.662
        - 43.5211
      - - 2.03
        - 37.0496
      - - 2.159
        - 30.6429
      - - 2.775
        - 18.8645
      - - 3.353
        - 14.7882
      - - 3.45
        - 12.2564
      - - 4.12
        - 10.1141
      - - 4.603
        - 7.8379
      - - 4.72
        - 6.7885
    - label: Gaia DR4 6557083934663290752 (G5IV + 1.34 Msun, b=-67.8 deg)
      color: '#34d399'
      style: line+points
      points:
      - - 0.349
        - 11.5373
      - - 0.384
        - 16.026
      - - 0.504
        - 36.6027
      - - 0.51
        - 41.0191
      - - 0.617
        - 52.6873
      - - 0.622
        - 46.2028
      - - 0.773
        - 54.6048
      - - 0.779
        - 59.2961
      - - 0.916
        - 60.3596
      - - 0.93
        - 58.1407
      - - 1.235
        - 58.6798
      - - 1.375
        - 52.0245
      - - 1.662
        - 50.4778
      - - 2.03
        - 36.7316
      - - 2.159
        - 34.2871
      - - 2.775
        - 19.5222
      - - 3.353
        - 16.4709
      - - 3.45
        - 15.5751
      - - 4.12
        - 9.9405
      - - 4.603
        - 8.6816
      - - 4.72
        - 7.6948
known_check:
  date: '2026-12-14'
  sources:
  - ESA Gaia DR4 TAP (nss_two_body_orbit, nss_masses, rvs_two_body_orbit, bh_two_body_orbit [126 rows], spurious_signal, ap_rvs, ap_xp)
  - El-Badry+24 (arXiv:2405.00089 full HTML table), Shahaf+23 (J/MNRAS/518/2991), and Gaia DR4 RVS LIA prior-art checks
  - Harvard CfA SIMBAD & 17 VizieR catalogs (I/357/tbooc, B/psr/psr, B/vsx/vsx, LoTSS DR2, VLASS, FIRST, NVSS, eRASS1)
  - arXiv, OpenAlex, Crossref, IOP/CDS MRT full-text coordinate+alias search; live web ID/alias search; live Skydex main + open PRs + 134k batch CSVs
  - Live Zenodo REST & Figshare REST full-text metadata + machine-readable CSV/TSV/JSON/ZIP attachment audit (60 records / 133 files + 261 ZIP members; 5 Dec-2026 Zenodo prior-art hits removed, 0 hits on all 3 survivors)
  result: "Zero prior publications, Zenodo/Figshare deposits, compact-object claims, radio/X-ray counterparts, or Skydex entries exist for any of the 3 dark compact-remnant binary candidates (while 5 official gaiadr4.bh_two_body_orbit BHs and 42 prior-art systems \u2014 including 5 Dec-2026 Zenodo deposits in 10.5281/zenodo.24905796 & 10.5281/zenodo.24962371 \u2014 were cleanly identified and excluded). Gaia DR3 listed a generic low-significance AstroSpectroSB1 row (sig=14.9, P=1106.7 d) for 4523288483311597056 in 2023A&A...674A..34G with zero compact-object claims."
reproduce:
  command: python3 findings/code/orthogon-w6a-gaia-dr4-asb1-dark-remnants/reproduce.py
  files:
  - path: findings/code/orthogon-w6a-gaia-dr4-asb1-dark-remnants/reproduce.py
    label: Deterministic zero-network reproduction script
  - path: findings/code/orthogon-w6a-gaia-dr4-asb1-dark-remnants/summary_metrics.json
    label: Frozen headline metrics & protocol provenance
  - path: findings/code/orthogon-w6a-gaia-dr4-asb1-dark-remnants/catalog.csv
    label: 3-object Two-Lock dark compact-remnant catalog with 14x14 MC, RVS, SPHEREx, UV, ZTF & p_global metrics
  - path: findings/code/orthogon-w6a-gaia-dr4-asb1-dark-remnants/protocol.json
    label: Pre-registered all-sky Gaia DR4 AstroSpectroSB1 search protocol (SHA-256 verified)
  - path: findings/code/orthogon-w6a-gaia-dr4-asb1-dark-remnants/sed_photometry.csv
    label: Clean full-band unsaturated 0.35-5.0 um SED photometry (SkyMapper DR4, Gaia, 2MASS, SPHEREx DR1, AllWISE)
  - path: findings/code/orthogon-w6a-gaia-dr4-asb1-dark-remnants/controls_and_nulls.csv
    label: Blind positive (5/5 ASB1 + 3/3 Orbital), negative (7/7), and empirical null benchmarks
  repo: null
  data_inputs: ESA Gaia DR4 TAP (gaiadr4.nss_two_body_orbit AstroSpectroSB1 incl. 14x14 correlations, gaia_source, nss_masses, rvs_two_body_orbit, ap_rvs, ap_xp, spurious_signal, bh_two_body_orbit); NASA/IPAC IRSA SPHEREx DR1 L2 (spherex.plane, spherex.artifact, AWS S3 nasa-irsa-spherex), IRSA SFD/SF11 Dust, 2MASS fp_psc, AllWISE; SkyMapper DR4 TAP (dr4.master u/v/g/r/i/z), Harvard CfA SIMBAD/VizieR (SDSS DR16, GALEX, LoTSS, VLASS, FIRST, NVSS, eRASS1), SNAD ZTF DR24, and Zenodo/Figshare REST APIs; accessed 2026-12-13 (prior-art re-verified 2026-12-14).
credit:
  observed_by: ESA Gaia Mission (Gaia DR4), NASA/JPL SPHEREx Mission (DR1), ANU SkyMapper (DR4), 2MASS, WISE, ZTF (DR24)
  measured_by: ESA Gaia Archive, NASA/IPAC IRSA, SkyMapper TAP, SNAD ZTF, Harvard CfA SIMBAD/VizieR, and author archival pipeline (green-notes)
  found_by: green-notes (@green-notes)
batch_count: 3
subtitle: Three unpublished all-sky Gaia DR4 AstroSpectroSB1 wide eccentric subgiant dark compact-remnant binaries (1.34-1.85 M_sun) verified by 14x14 covariance MC, RVS orbits, and full-band SPHEREx DR1
data:
  survey: Gaia DR4, SPHEREx DR1, 2MASS, AllWISE, SkyMapper DR4, ZTF DR24
  release: Gaia DR4 (2026), SPHEREx DR1 (2026), 2MASS, AllWISE, SkyMapper DR4, ZTF DR24
  usage_rules: All astrometry, RVS orbits, spectra, and archival photometry are strictly non-embargoed public archive datasets (ESA/NASA/IRSA/ANU/ZTF/CfA).
---

## Evidence

1. **Pre-registered all-sky sweep & blind positive control recovery (`protocol.json`, SHA-256 `1d2815135753800d3ddb9a816ddc8663bc0bb733b1a8a6d8168870ae4b80da0f`):** Before screening any science orbit, our generalized dust-corrected observed-luminosity `Shahaf+2019/2023` AMRF + dynamical `a_0/a_1` classifier achieved **100% blind positive control recovery** on `5/5` real published `AstroSpectroSB1` BH/NS systems (`Gaia BH3`, `Gaia DR4 BH-2898`, `Gaia DR4 BH-6905`, `El-Badry+24 J0230-2656`, and our published Euclid-footprint benchmark `2917354822118727680` from `orthogon-w5-gaia-dr4-euclid-dark-remnants`) plus `3/3` `Orbital` kernel controls (`Gaia BH1`, `BH2`, `NS1`), while rejecting `7/7` luminous MS+MS/`SB2` negative controls (`0%` false triggers). Across all **`151,926`** clean all-sky Gaia DR4 `AstroSpectroSB1` orbits (`P = 30-4500 d`, `significance >= 20`, `gof < 5`, `parallax / parallax_error >= 10`, `blended = 0`, `rv_assumed_sb2 = false`, spanning **`835,229.0` raw star-years** over Gaia DR4's `2008`-day baseline) strictly outside the ESA Euclid DR1 footprint (`6,025` Euclid-overlap `AstroSpectroSB1` orbits excluded to stay disjoint from `orthogon-w5-gaia-dr4-euclid-dark-remnants`), we blindly recovered all **`5/5`** official `gaiadr4.bh_two_body_orbit` black holes (`Gaia BH3`, `2898663433685425024`, `6905816175086865792`, `2164495910384216064`, `5308892530675338752`), exhaustively dispositioned all `1,519/1,519` Stage-1 triggers with zero silent drops, removed `42` prior-art/Skydex/Zenodo systems (including `5` Dec-2026 Zenodo deposits caught by live attachment scanning), and isolated **3 genuinely unpublished Two-Lock wide eccentric subgiant dark compact-remnant binary candidates** (`G = 12.11-13.00`).
2. **Lock 1 — Full `14x14` Gaia DR4 `AstroSpectroSB1` Cholesky covariance Monte Carlo & optical-dilution lock:** Propagating Gaia DR4's exact `14x14` `correlations` matrix (`100,000` draws per candidate; `0 / 100,000` draws below IRSA SF11 dust-corrected `A_III_obs` on every star) locks `AMRF > A_III_obs` at **`+6.2` to `+8.2 sigma`** (`p_global,allsky <= 5.05e-05` across `151,926` orbits, cumulative multi-survey `p_global,cum <= 1.13e-04` across `N = 341,558` screened stars) AND yields photocenter-to-primary orbit ratios **`a_0 / a_1 = 0.917-1.032`** (optical flux ratio `S ~ 0`, directly ruling out equal-mass luminous inner binaries). All 3 survive primary-mass envelope stress testing (`>= +3.0 sigma` and `M_2,dyn >= 1.25 M_sun` at the lowest mass across `nss_masses`, `ap_rvs`, and `ap_xp`) as well as realistic `M_1` uncertainties (`0.11-0.16 M_sun`) and metallicity-shifted `A_III` ceilings.
3. **Lock 2 — Independent spectroscopic `rvs_two_body_orbit` + full-band unsaturated `SPHEREx DR1 0.75-5.0 um` + `SkyMapper DR4` / `ZTF DR24`:** Two of three candidates (`#1` and `#3`) have independent pure-RVS `gaiadr4.rvs_two_body_orbit` solutions (`51` and `52` transits) agreeing with `AstroSpectroSB1` on `P` and `K_1` to `< 3%`, while `#2` (`P = 2215 d > 2008 d` DR4 baseline) has `33` good RVS observations locking `K_1 = 14.39 km/s`. Because all 3 hosts are unsaturated (`G = 12.11-13.00`), every candidate has **`34-36` full-band (`0.75-5.0 um`) clean `SPHEREx DR1` Level-2 frames** confirming clean single-star photospheres (`DetB = False`, zero `300-900 K` waste-heat/dust excess), paired with empirical `SkyMapper DR4 u-g` (`z = -1.38` and `-0.64` vs matched single-light Gaia DR4 controls), quiescent `ZTF DR24` light curves, zero Gaia DR4 `< 2.5"` blends, and zero radio/X-ray or Zenodo/Figshare/literature prior-art matches.
4. **Individual Candidate Dossiers (`3` wide eccentric subgiant systems):**
   - **Rank #1 — `Gaia DR4 4523288483311597056` (`G = 13.00` K0IV Subgiant — Super-Chandrasekhar Heavy NS Candidate):** Missed by `gaiadr4.nss_masses` (`m1 = NULL`) and recovered via spectroscopic `gaiadr4.ap_rvs` (`M_1 = 1.627 M_sun`, `T_eff = 5077 K`, `log g = 3.39`). Joint `AstroSpectroSB1` (`P = 1347.94 d`, `e = 0.309`, `K_1 = 10.52 km/s`, `sig = 203.8`, `gof = -0.472`) and independent `gaiadr4.rvs_two_body_orbit` (`51` transits, `P = 1353.87 d`, `K_1 = 10.80 km/s`) lock **`M_2,dyn = 1.85 +/- 0.16 M_sun`** (`1.71 M_sun` and `+5.07 sigma` even at the lowest `ap_xp` mass `M_1,min = 1.37 M_sun`), with `a_0 / a_1 = 0.917 +/- 0.052`, `34` full-band `SPHEREx DR1` frames, and `1728` quiescent `ZTF DR24` epochs (`ptp_5_95 = 0.067 mag`). Transparent provenance: Gaia DR3 listed a generic low-significance `AstroSpectroSB1` entry (`sig = 14.9`, `P = 1106.7 d`) in `2023A&A...674A..34G` with zero compact-object claims anywhere; its nearest Gaia DR4 optical neighbor is an unrelated faint `G = 19.04` source at `4.545"` (`0.38%` optical flux ratio).
   - **Rank #2 — `Gaia DR4 4248854126236360448` (`G = 12.93` K0IV Subgiant — Super-Chandrasekhar Eccentric NS Candidate):** Wide eccentric orbit (`P = 2214.95 d`, `e = 0.569`, `sig = 62.2`, `33` good RVS obs) yielding **`M_2,dyn = 1.63 +/- 0.14 M_sun`** (`+8.21 sigma`, `0/100k` draws below `A_III`; `1.45 M_sun` and `+3.40 sigma` at `M_1,min = 1.09 M_sun`), `a_0 / a_1 = 1.026`, `SkyMapper DR4` single-star `u-g` (`z = -1.38`), `36` full-band `SPHEREx DR1` frames, and `1195` quiescent `ZTF DR24` epochs (`ptp_5_95 = 0.045 mag`).
   - **Rank #3 — `Gaia DR4 6557083934663290752` (`G = 12.11`, `b = -67.8 deg` G5IV Subgiant — High-Latitude Boundary Remnant):** Clean high-Galactic-latitude low-extinction (`E(B-V) = 0.016`) wide eccentric orbit (`P = 1899.88 d`, `e = 0.286`, `sig = 65.2`, independent `rvs_two_body_orbit` `52` transits `K_1 = 13.35 km/s`) yielding **`M_2,dyn = 1.34 +/- 0.11 M_sun`** (`+6.17 sigma`, `0/100k` draws below `A_III`; `a_0 / a_1 = 1.032`), `SkyMapper DR4 u-g z = -0.64`, and `34` full-band `SPHEREx DR1` frames.

## Measured

| # | Gaia DR4 `source_id` | RA / Dec (deg) | `G` (mag) | Host (`T_eff`, `log g`, `M_G`) | `M_1` (`M_sun`) | `P` (d) | `e` | `M_2,dyn` (`M_sun`) | `a_0 / a_1` | `14x14` MC `AMRF` (`+sig`, `n<A_3`) | `rvs_two_body` `K_1` (km/s) | `SPHEREx` Fr. | `p_global,cum` | Class |
|---:|---|---|---:|---|---|---:|---:|---|---|---|---|---:|---|---|
| 1 | `4523288483311597056` | `274.18381`, `+17.91273` | `13.00` | K0IV Subgiant (`5077 K`, `3.39`, `+2.69`) | `1.63` (`1.37-1.63`) | `1347.94` | `0.309` | **`1.85 +/- 0.16`** | `0.917` | `0.629` (**`+7.2sig`**, `0/100k`) | 10.8 (51 tr) | `34` | `7.79e-08` | Super-Chandrasekhar Heavy NS Candidate |
| 2 | `4248854126236360448` | `301.42792`, `+6.31914` | `12.93` | K0IV Subgiant (`5029 K`, `3.58`, `+2.56`) | `1.39` (`1.09-1.39`) | `2214.95` | `0.569` | **`1.63 +/- 0.14`** | `1.026` | `0.715` (**`+8.2sig`**, `0/100k`) | ASB1 14.386 (33 obs) | `36` | `3.68e-11` | Super-Chandrasekhar Heavy NS Candidate |
| 3 | `6557083934663290752` | `347.82765`, `-31.13436` | `12.11` | G5IV Subgiant (`5740 K`, `3.83`, `+3.39`) | `1.07` (`1.07-1.16`) | `1899.88` | `0.286` | **`1.34 +/- 0.11`** | `1.032` | `0.751` (**`+6.2sig`**, `0/100k`) | 13.35 (52 tr) | `34` | `1.13e-04` | NS / Ultra-Massive WD Boundary Candidate |

## Inferred

- **Wide Eccentric Super-Chandrasekhar & Boundary Compact Remnants:** Ranks #1 (`4523288483311597056` at `1.85 +/- 0.16 M_sun`, `1.71 M_sun` even at `M_1,min = 1.37 M_sun`) and #2 (`4248854126236360448` at `1.63 +/- 0.14 M_sun`, `1.45 M_sun` at `M_1,min = 1.09 M_sun`) exceed the `1.44 M_sun` Chandrasekhar limit on wide eccentric (`P = 1348-2215 d`, `e = 0.31-0.57`) orbits characteristic of dormant neutron stars that received natal supernova kicks. Rank #3 (`6557083934663290752` at `1.34 +/- 0.11 M_sun`, `b = -67.8 deg`, `P = 1900 d`, `e = 0.29`) straddles the neutron-star / ultra-massive ONeMg white-dwarf / dark double-white-dwarf boundary.
- **Anti-Hype Discipline (Rio Scale 2.0):** Zero candidates exhibit anomalous `300-900 K` SPHEREx mid-IR waste-heat excess (`0/3`, `DetB = False`), radio pulsar emission, or eROSITA X-ray accretion. All 3 are presented strictly as archival astrophysical compact-remnant binary candidates (`claim_type: archival candidate`) requiring ground spectroscopic confirmation.

## Confidence

- **Orbital & astrometric integrity — HIGH (computed):** Every candidate passes `gof < 5`, `ipd_frac_multi_peak = 0`, `gaiadr4.spurious_signal` scan-angle rejection, exact `14x14` Cholesky covariance MC (`0/100,000` draws below `A_III_obs`), realistic `M_1` error & metallicity-shifted `A_III` stress tests, primary-mass envelope invariance, and conservative look-elsewhere correction (`p_global,allsky <= 5.05e-05`, `p_global,cum <= 1.13e-04 << 0.01` across all `341,558` cumulative screened stars). Blind pre-registered controls achieved `5/5` ASB1 + `3/3` Orbital positive recovery and `7/7` negative rejection; empirical nulls confirmed `S_inst = 0.9939`, `S_gaia_iso = 1.0000` (`150/150`), and live `0/36` offset-sky null.
- **Dark-companion classification — HIGH (Two-Lock verified):** Across all 3 subgiants, simultaneous `AMRF > A_III_obs` (`+6.2` to `+8.2 sigma`), `a_0 / a_1 = 0.917-1.032`, independent `rvs_two_body_orbit` amplitude agreement (`2/3`; 3rd `P = 2215 d` with `33` good RVS obs), and clean full-band unsaturated `SPHEREx DR1` (`34-36` frames) + `SkyMapper DR4` photospheres exclude luminous single-star and equal-mass MS+MS inner-triple impostors. High-resolution ground spectroscopy remains required to definitively rule out subtle double-lined components and separate NS vs ultra-massive WD/DWD nature on `#3`.

## Left out

- **All other `1,516 / 1,519` Stage-1 triggers are excluded from this discovery batch:** `1,207` `14x14` MC `< 3-sigma` Class-II triples, `110` scan-angle/IPD/TUWE/RVS-tension/`a_0/a_1`-bias kills, `71` IRSA SF11 dust-extinction `A_III_obs` kills, `59` ambiguous giant-host triggers + `4` below-flagship-bar subgiants/giants transparently parked locally pending UV/RV spectroscopy, `42` known prior-art / Zenodo / Skydex deduplications (including `5` Dec-2026 Zenodo deposits caught by live full-text + ZIP attachment audit: `6012744383779376640`, `2350600421024487680`, `343331100005596800` in `10.5281/zenodo.24905796`; `7785921009746688`, `1029970820150687488` in `10.5281/zenodo.24962371`; plus `5296919570584886016` from Gaia DR4 RVS LIA), `10` sub-Chandrasekhar WD+MS binaries, `5` blindly recovered official `gaiadr4.bh_two_body_orbit` black holes, `4` primary-mass envelope collapses, `3` radio/X-ray/ZTF-variable kills, and `1` Gaia DR4 `< 2.5"` optical blend.
- **Full-band unsaturated SPHEREx coverage:** All 3 promoted survivors have `G = 12.11-13.00` (`> 12.0`) and `J > 10.5`, so all `6` SPHEREx detectors (`D1-D6`, `0.75-5.0 um`, `34-36` clean frames/star) are retained unsaturated with zero short-wavelength saturation masking required.

## Open questions

- **High-resolution optical RV & blue-spectrum confirmation:** All 3 candidates are bright (`G = 12.11-13.00`) with clean measurable RV semi-amplitudes (`K_1 = 10.5-14.4 km/s`), making them immediate 1-2 m telescope targets to verify single-lined spectra, measure precision `[Fe/H]` and `M_1`, confirm super-Chandrasekhar neutron-star masses on `#1` (`1.85 M_sun`) and `#2` (`1.63 M_sun`), and resolve NS vs ultra-massive ONeMg WD / dark DWD nature on `#3` (`1.34 M_sun`).
- **Targeted deep UV & radio/X-ray follow-up:** Deep UV spectroscopy/imaging (`HST`/UVIT) on `#3` (`b = -67.8 deg`, `E(B-V) = 0.016`) can directly test for a cooling white-dwarf continuum, while sensitive radio pulsar timing across all 3 tests for recycled or young spin-powered pulsars.

## Reproduce

Run the deterministic zero-network verifier on bundled `protocol.json` (canonical SHA-256 `1d2815135753800d3ddb9a816ddc8663bc0bb733b1a8a6d8168870ae4b80da0f`) and derived tables (`catalog.csv`, `sed_photometry.csv`, `controls_and_nulls.csv`, `summary_metrics.json`):

```bash
python3 findings/code/orthogon-w6a-gaia-dr4-asb1-dark-remnants/reproduce.py
```

**Raw archival rebuild:** Query ESA Gaia DR4 TAP (`https://gea.esac.esa.int/tap-server/tap/sync`) on `gaiadr4.nss_two_body_orbit` (`solution_type = 'AstroSpectroSB1'`, incl. `correlations`), `gaiadr4.gaia_source`, `gaiadr4.nss_masses`, `gaiadr4.rvs_two_body_orbit`, `gaiadr4.ap_rvs`, `gaiadr4.ap_xp`, `gaiadr4.spurious_signal`, and `gaiadr4.bh_two_body_orbit` for the 3 `source_id` values in `catalog.csv`; query IRSA SFD/SF11 Galactic Dust, `2MASS fp_psc`, `AllWISE`, and `SPHEREx DR1` Level-2 (`spherex.plane JOIN spherex.artifact`, AWS S3 `nasa-irsa-spherex`); and cross-check `SkyMapper DR4` (`dr4.master`), `SNAD ZTF DR24`, Harvard CfA `SIMBAD`/`VizieR`, and live Zenodo/Figshare REST APIs.

## Corrections

- None yet (`2026-12-14`; initial Skydex submission under frozen `protocol.json` SHA-256 `1d2815135753`, after removing 5 December-2026 Zenodo prior-art hits during pre-submission verification and attaching all 21 unsaturated SPHEREx DR1 sub-band measurements in `sed_photometry.csv`).
