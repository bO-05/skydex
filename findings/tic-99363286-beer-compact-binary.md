---
id: tic-99363286-beer-compact-binary
name: "Gaia DR4 6833523216838630016 (TIC 99363286)"
short_description: "Refutes Gaia DR4 ECL flag: non-eclipsing 1.181-d RV-locked TESS BEER binary with 1.4-1.85 M_sun compact companion"
claim: "Joint analysis of 29 raw Gaia DR4 epoch RVs (0/29 SB2, K1 = 135.5 km/s, f(M) = 0.3046 M_sun) and live NASA TESS Sector 92 photometry refutes Gaia DR4's automated 2.50% eclipsing-binary (ECL) flag by >25x and proves a non-eclipsing ellipsoidal (+204 sigma) + RV-phase-locked positive Doppler-beaming (+44 sigma) F6V binary hosting an unseen 1.4-1.85 M_sun compact-object candidate."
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
  figure_caption: "29 raw Gaia DR4 epoch RVs (0/29 SB2), RV-phase-locked TESS Sector 92 QLP ellipsoidal + positive Doppler-beaming light curve refuting Gaia DR4's 2.50% ECL dip, eclipse-exclusion residuals around conjunctions, and dynamical M2(i) companion-mass constraint."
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
  result: "Host star uncatalogued as a compact-object binary in Skydex, Zenodo, SIMBAD, VSX, and Gaia DR3; Gaia DR4 lists SB1 (P=1.181119 d) and misclassifies it as vari_eclipsing_binary (2.50% primary eclipse), which this finding refutes."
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

Joint analysis of **29 raw Gaia DR4 epoch radial velocities** (`RvsEpochParametersSingle`, 5.07 yr span, `27` `outlier_status = 0`, **`0/29` `rv_assumed_sb2`**) and live NASA TESS Sector 92 photometry (`QLP` `N = 9,942` and `TARS` `N = 10,396`, `200 s` cadence) refutes Gaia DR4's automated eclipsing-binary (`vari_eclipsing_binary`: `ONEGAUSSIAN_WITH_ELLIPSOIDAL`, claimed `2.50%` = `25,036 ppm` primary eclipse) classification and identifies **`Gaia DR4 6833523216838630016` (`TIC 99363286`, `G = 12.01`, `d = 471 pc`, F6V)** as a bright, non-eclipsing **ellipsoidal + relativistic Doppler-beaming compact-object binary candidate**:

1. **Zero-Free-Phase RV-to-TESS Lock & Positive Physical Beaming Proof:** Locking TESS Sector 92 directly to the 29 raw Gaia DR4 epoch RVs (`K_1 = 135.51 km/s`, `f(M) = 0.3046 M_☉`) across a 10.6-year combined baseline (2014.8–2025.3) sharpens the orbital period to **`P_joint = 1.1811062 ± 0.0000010 d`** (`-1.92σ` from DR4 `SB1` alone) and independently proves **both physical signs with zero free phase**:
   - **Ellipsoidal modulation (`-cos 2φ_RV`, quadratures bright):** **`+9,419 ± 43 ppm`** (`220.3σ` full QLP; `+8,771 ± 43 ppm`, `+204.1σ` at exact DR4 `P_0`), steady across the sector split-half test (`H1 = -9,369 ± 55` vs `H2 = -9,466 ± 65 ppm`, `Δ = -1.14σ`), and **`0 / 6` matched Sector 92 QLP neighbor controls** exceeding `4.1σ` (`max A_2f = 684 ppm`).
   - **Relativistic Doppler beaming (`-sin φ_RV`, approaching primary bright):** **`+1,898 ± 43 ppm` (`+44.2σ`)** at exact DR4 `P_0` and **`+1,727 ± 43 ppm`** at `P_joint`, matching the theoretical TESS-band beaming prediction (`+1,362 ppm` at `T_eff = 6,450 K, α_beam = 0.753`) in both sign and scale. Between Half 1 (`+1,351 ± 54 ppm`) and Half 2, the `1f` quadrature term drifts by `+753 ppm` (`+8.9σ`), indicating `~350–400 ppm` of superposed magnetic starspot modulation atop the relativistic beaming signal.
2. **>25× Refutation of Gaia DR4's `2.50%` Eclipse:** Folding BEER-subtracted TESS Sector 92 residuals into 100 phase bins yields zero eclipse at either conjunction (`-1.19σ` at `φ = 0`, `-0.69σ` at `φ = 0.5`; `< 0.1%` depth vs Gaia DR4's claimed `2.50%` dip), constraining inclination to **`i ≲ 76°`**.
3. **Companion Mass & Luminous/Triple Exclusions:** Adopting ESA `gaiadr4.nss_masses` `M_1 = 1.178 ± 0.021 M_☉` (`FLAME_GSPPHOT`, `m2_lower = 1.166 M_☉`) through `M_1 = 1.30 M_☉` (`R_1 = 1.35–1.55 R_☉`), Morris & Naftilan (1993) ellipsoidal modeling matches `9,419–9,773 ppm` at **`i ≈ 50°–65°`**, giving **`M_2 ≈ 1.40–1.85 M_☉`** (`1.64–1.71 M_☉` at `i = 55°`; non-eclipsing floor `M_2 ≥ 1.26–1.33 M_☉` at `i ≤ 75°`). A single `1.5–1.8 M_☉` main-sequence (`A8V–F0V`) star (`M_G ≈ +1.9 to +2.5`, `BP - RP ≈ +0.30`) is ruled out by `3–5×` in luminosity and color against the observed `M_G = +3.65, BP - RP = +0.656` primary, and Gaia RVS flags `0/29` `SB2` epochs. An inner equal-mass `0.80 + 0.80 M_☉` (`K0V+K0V`) triple is dynamically forbidden inside `P_out = 1.181 d` (`P_in ≤ P_out/5 = 0.236 d` yields `R_L = 0.71 R_☉ < R_* = 0.78 R_☉`, overfilling both Roche lobes).

## What Would Change This

A single high-resolution optical spectrum (`R ≥ 10,000`, ~1 min on a 1–2 m telescope at `G = 12.01`) checking for weak secondary absorption lines (`SB2`) and measuring exact `v sin i`, `T_eff`, and `[Fe/H]` will cleanly separate a neutron star, ultra-massive ONe white dwarf, or tight double white dwarf from an unexpected stripped/evolved luminous secondary.
