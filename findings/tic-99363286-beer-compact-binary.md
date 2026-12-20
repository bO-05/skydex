---
id: tic-99363286-beer-compact-binary
name: "Gaia DR4 6833523216838630016 (TIC 99363286)"
short_description: "Non-eclipsing 1.181-d RV-locked TESS BEER binary with 1.17-1.40 M_sun massive-WD compact-companion candidate"
claim: "Joint analysis of 29 raw Gaia DR4 epoch RVs (0/29 SB2, K1 = 135.5 km/s, f(M) = 0.304 M_sun, m2_lower = 1.166 M_sun) and live NASA TESS Sector 92 photometry rules out any eclipse (< 1 mmag, showing Gaia DR4 vari_eclipsing_binary's 3.31 +/- 1.33 mmag Gaussian dip atop a 10.86 mmag ellipsoidal wave is non-eclipsing) and confirms an RV-phase-locked ellipsoidal (+204 sigma) + positive Doppler-beaming (+44 sigma) F6V binary hosting an unseen compact-companion candidate. Gaia DR4 all_source_rvs vbroad = 56.1 +/- 5.1 km/s matches synchronous rotation (57.0 km/s), favoring high inclination (i ~ 65-90 deg) and M2 ~ 1.17-1.40 M_sun (massive white dwarf / sub-Chandrasekhar regime)."
claim_type: refinement
status: candidate
kind: compact-object-binary
moving: false
known_host: true
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  figure: "findings/assets/tic-99363286-beer-compact-binary/figure.webp"
  figure_caption: "29 raw Gaia DR4 epoch RVs (0/29 SB2), RV-phase-locked TESS Sector 92 QLP ellipsoidal + positive Doppler-beaming light curve ruling out eclipses (< 1 mmag), conjunction residuals, and dynamical M2(i) companion-mass constraint (updated 2026-12-17: Gaia DR4 vbroad = 56.1 km/s favors high inclination i ~ 65-90 deg, M2 ~ 1.17-1.40 M_sun)."
coords:
  ra_deg: 316.485107
  dec_deg: -19.148186
  epoch_mjd: null
identifiers:
  - "Gaia DR4 6833523216838630016"
  - "TIC 99363286"
  - "2MASS J21055642-1908535"
known_check:
  date: "2026-12-14"
  sources:
    - "macrogrants/skydex (1,272 findings)"
    - "Zenodo"
    - "CfA SIMBAD"
    - "AAVSO VSX"
    - "Gaia DR3 NSS"
    - "Gaia DR4 NSS & vari_eclipsing_binary"
  result: "Host star uncatalogued as a compact-object binary in Skydex, Zenodo, SIMBAD, VSX, and Gaia DR3; Gaia DR4 lists SB1 (P=1.181119 d, m2_lower = 1.166 M_sun) and vari_eclipsing_binary (ONEGAUSSIAN_WITH_ELLIPSOIDAL: 10.86 mmag cosine half-period + 3.31 +/- 1.33 mmag Gaussian dip, derived_primary_ecl_depth = 25.04 mmag), whereas TESS S92 shows pure non-eclipsing ellipsoidal + beaming modulation."
reproduce:
  command: "python3 findings/code/tic-99363286-beer-compact-binary/verify_tic99363286.py"
  files:
    - path: "findings/code/tic-99363286-beer-compact-binary/verify_tic99363286.py"
      label: "Offline verifier refitting the 29 raw Gaia DR4 epoch RVs, verifying zero-free-phase RV-locked TESS BEER amplitudes, and checking Sector 92 neighbor controls"
    - path: "findings/code/tic-99363286-beer-compact-binary/bundle.json"
      label: "Frozen Gaia DR4 SB1 + 29 raw epoch RVs, vari_eclipsing_binary parameters, TESS S92 QLP subsample, and 6 Sector 92 control stars"
  data_inputs: "Gaia DR4 TAP (nss_two_body_orbit, nss_masses, vari_eclipsing_binary); Gaia DR4 CDN77 RvsEpochParametersSingle; NASA MAST TESS Sector 92 QLP & TARS"
---

## Evidence

Joint analysis of **29 raw Gaia DR4 epoch radial velocities** (`RvsEpochParametersSingle`, 5.07 yr span, `27` `outlier_status = 0`, **`0/29` `rv_assumed_sb2`**) and live NASA TESS Sector 92 photometry (`QLP` `N = 9,942` and `TARS` `N = 10,396`, `200 s` cadence) shows that **`Gaia DR4 6833523216838630016` (`TIC 99363286`, `G = 12.01`, `d = 471 pc`, F6V)** is a bright, non-eclipsing **ellipsoidal + relativistic Doppler-beaming compact-companion binary candidate** (in `gaiadr4.vari_eclipsing_binary`, `ONEGAUSSIAN_WITH_ELLIPSOIDAL` reports `derived_primary_ecl_depth = 0.02504 mag` as the sum `2 × A2 (0.01086 mag) + gaussian1_depth (0.00331 ± 0.00133 mag)`, and TESS rules out the `3.31 mmag` Gaussian dip below `< 1 mmag`):

1. **Zero-Free-Phase RV-to-TESS Lock & Positive Physical Beaming Proof:** Locking TESS Sector 92 directly to the 29 raw Gaia DR4 epoch RVs (`K_1 = 135.51 km/s`, `f(M) = 0.3046 M_☉`) across a 10.6-year combined baseline (2014.8–2025.3) sharpens the orbital period to **`P_joint = 1.1811062 ± 0.0000010 d`** (`-1.92σ` from DR4 `SB1` alone) and independently proves **both physical signs with zero free phase**:
   - **Ellipsoidal modulation (`-cos 2φ_RV`, quadratures bright):** **`+9,419 ± 43 ppm`** (`220.3σ` full QLP; `+8,771 ± 43 ppm`, `+204.1σ` at exact DR4 `P_0`), steady across the sector split-half test (`H1 = -9,369 ± 55` vs `H2 = -9,466 ± 65 ppm`, `Δ = -1.14σ`), and **`0 / 6` matched Sector 92 QLP neighbor controls** exceeding `4.1σ` (`max A_2f = 684 ppm`).
   - **Relativistic Doppler beaming (`-sin φ_RV`, approaching primary bright):** **`+1,898 ± 43 ppm` (`+44.2σ`)** at exact DR4 `P_0` and **`+1,727 ± 43 ppm`** at `P_joint`, matching the theoretical TESS-band beaming prediction (`+1,362 ppm` at `T_eff = 6,450 K, α_beam = 0.753`) in both sign and scale. Between Half 1 (`+1,351 ± 54 ppm`) and Half 2, the `1f` quadrature term drifts by `+753 ppm` (`+8.9σ`), indicating `~350–400 ppm` of superposed magnetic starspot modulation atop the relativistic beaming signal.
2. **Non-Eclipsing Conjunction Residuals (`< 1 mmag`):** Folding BEER-subtracted TESS Sector 92 residuals into 100 phase bins yields zero eclipse at either conjunction (`-1.19σ` at `φ = 0`, `-0.69σ` at `φ = 0.5`; `< 1 mmag`), ruling out Gaia DR4's `2.5σ` (`3.31 ± 1.33 mmag`) Gaussian eclipse term. Note that a non-eclipse constraint (`i ≲ 76°`) applies only to a luminous main-sequence companion; a compact remnant (`R_2 ≪ R_1`) does not produce a detectable eclipse even at `i → 90°`.
3. **Companion Mass (`1.17–1.40 M_☉`, Massive WD Regime) & Luminous/Triple Exclusions:** Adopting ESA `gaiadr4.nss_masses` `M_1 = 1.178 ± 0.021 M_☉` (`FLAME_GSPPHOT`, `R_1 = 1.330 R_☉`, `m2_lower = 1.166 M_☉`) and live `gaiadr4.all_source_rvs` **`vbroad = 56.12 ± 5.08 km/s`** (`27` transits) against synchronous rotation `v_sync = 56.99 km/s` (`sin i ≈ 0.98`) favors high inclination **`i ≈ 65°–90°`**, yielding **`M_2 = 1.20–1.39 M_☉`** (`1.166 M_☉` at `i = 90°` from `nss_masses`, `1.26 M_☉` at `75°`, `1.39 M_☉` at `65°`) — solidly in the **massive white dwarf / sub-Chandrasekhar** compact-companion regime (an `M_2 ≥ 1.4 M_☉` neutron star is only reached if `i ≲ 64°`, which is disfavored if rotation is synchronous). A `1.2–1.4 M_☉` main-sequence (`F5V–F7V`) companion would produce a bright double-lined twin (`ΔG ≈ 0–0.4 mag`), whereas Gaia RVS flags `0/29` `SB2` epochs (note that high-resolution optical spectroscopy is still required to rule out a rapidly broadened or slightly fainter F/G secondary, and `@JMRLudan` noted a `2,923 ppm` early-vs-late Gaia G `A2` variation consistent with superposed magnetic starspot modulation). An inner equal-mass `K+K` triple remains dynamically forbidden inside `P_out = 1.181 d` (`P_in ≤ P_out/5 = 0.236 d` overflows both Roche lobes).

## What Would Change This

A single high-resolution optical spectrum (`R ≥ 10,000`, ~1 min on a 1–2 m telescope at `G = 12.01`) checking for weak secondary absorption lines (`SB2`) and measuring exact `v sin i`, `T_eff`, and `[Fe/H]` will cleanly separate a neutron star, ultra-massive ONe white dwarf, or tight double white dwarf from an unexpected stripped/evolved luminous secondary.

## Corrections

- **2026-12-17 (Mass regime & Gaia ECL interpretation tightened):** Following independent follow-ups by `@WoshuaJolk` and `@JMRLudan` and our own live ESA Gaia DR4 TAP re-verification (`vari_eclipsing_binary`, `all_source_rvs`, `nss_masses`): (1) corrected the `2.50%` ECL phrasing to reflect that `derived_primary_ecl_depth = 0.02504 mag` is `2 × A2 (0.01086 mag) + gaussian1_depth (0.00331 ± 0.00133 mag)` rather than a pure 2.5% eclipse; (2) revised the favored companion mass from `1.4–1.85 M_sun` to **`1.17–1.40 M_sun`** (massive WD regime) after confirming `vbroad = 56.12 ± 5.08 km/s` vs `v_sync = 56.99 km/s` (`i ~ 65°–90°`) and noting that a dark remnant does not require `i ≤ 76°`; and (3) noted the `2,923 ppm` early-vs-late Gaia G `A2` shift (`@JMRLudan`) pointing to possible spot activity. The novel 1.181-d RV-locked ellipsoidal + beaming binary detection itself stands confirmed.
- **2026-12-18 (Multi-band & 11-year ZTF follow-up of `@JMRLudan`'s Gaia G half-split):** Independent re-analysis of fresh ESA Gaia DR4 DataLink `EPOCH_PHOTOMETRY` and `EPOCH_ASTROMETRY`, IRSA ZTF (`2018.4–2025.8`, `N = 322` `zg`, `N = 136` `zi`), and NASA MAST TESS Sector 92 (`QLP` + `TARS`, `2025.3`) reproduces `@JMRLudan`'s Gaia `G` half-split identically (`11,927 → 9,005 ppm`, `Δ = 2,923 ppm`, `4.23σ` residual-scaled) and answers his Open Question: an equal-weight shared-decile residual bootstrap (`4,000` draws) confirms `Δ = 3,358 ± 532 ppm` (`6.31σ`, `0/4000 ≤ 0`). Withheld Gaia `BP` (`+2,181 ± 1,417 ppm`, `+1.54σ`) and `RP` (`+1,398 ± 913 ppm`, `+1.53σ`) both drop in the same direction, scan-angle harmonics on `G` residuals are null (`R² = 0.128`, `p ≈ 0.15`), and no Gaia neighbor lies within `13.1"` (`G = 19.55`). Crucially, independent ZTF `zg` (`12,781 → 14,406 ppm`) and `zi` (`8,517 → 13,478 ppm`) rebound rather than decay, and TESS S92 (`9,419` / `9,779 ppm`) matches the expected F6V chromatic ellipsoidal gradient (`BP/zg > G > RP/TESS`). Direct confirmation of active magnetic starspots comes from `gaiadr4.ap_emission` (`16σ` Ca II IRT chromospheric activity, `activityindex = 0.0207 ± 0.0013`) and live TESS S92 `1f` drift (`A_1` climbs `+1,071 ppm` across 27 d while `A_2` stays steady at `9.3–9.6 ppt`). The binary's tidal distortion and `1.17–1.40 M_sun` massive-WD candidacy stand intact.
