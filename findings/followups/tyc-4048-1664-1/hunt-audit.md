---
parent: tyc-4048-1664-1
id: hunt-audit
title: "Hunt audit: independent raw CDN fit confirms 3D ellipsoidal binary; dark NS/BH nature remains unproven"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: "2026-12-14"
summary: "Independent refits of raw Gaia DR4 CDN RVs, 105 astrometric transits, and 124 G/BP/RP epochs fully reproduce the P = 194.46 d, i = 78 deg, f(M) = 0.401 Msun, AMRF = 0.654 ellipsoidal giant binary; however, an ordinary F-dwarf or K+K binary fits equally well."
evidence:
  - label: Prior art
    value: "0 entries in Gaia DR3/DR4 NSS, RVS-orbit, BH, VCC, or EB tables; SIMBAD lists [NBM54] 30 as LP* (97-98 d half-period); DR4 vari_classifier_result assigns prob_lpv = 0.908-0.979 vs prob_ell = 9.5e-5"
  - label: Independent raw RV fit (n = 49)
    value: "P = 194.466 d, K1 = 27.10 km/s, e = 0.0124, RMS = 0.524 km/s, f(M) = 0.4009 Msun (matches claim to <0.2%)"
  - label: Independent raw astrometry (n = 105)
    value: "5-param RMS 0.2173 -> 9-param 0.0521 mas (4.17x drop), a0 = 0.4261 mas, i = 78.3 deg, RV conj alignment +2.2 deg, plx_ZP = 0.8949 mas, a0/a1(ZP) = 0.963, AMRF = 0.654"
  - label: Independent raw G/BP/RP photometry
    value: "G p2p = 0.352 mag (A2 = 0.1478, R^2 = 0.953, phase +4.4 deg), BP A2 = 0.1978, RP A2 = 0.1313 (A2_BP/A2_RP = 1.51), deeper minimum at phi = 0"
  - label: Hunt-fit verdict
    value: "VERIFIED BINARY / OPEN COMPACT CANDIDATE (Tier B for ellipsoidal-compact-companions hunt): high-rigor novel 3D ellipsoidal discovery, but optical/astrometric darkness cannot exclude an ordinary F-dwarf or K+K inner binary"
---

## Findings

### Prior art & catalog audit
- Live queries to ESA Gaia DR4 TAP, SIMBAD TAP, and IRSA confirm the parent entry's prior-art check: `TYC 4048-1664-1` (`Gaia DR4 464692204190930688`, `[NBM54] 30`) has `0` entries in `gaiadr4.nss_two_body_orbit`, `rvs_two_body_orbit`, `bh_two_body_orbit`, `nss_acceleration_astro`, `nss_non_linear_spectro`, `vari_compact_companion`, `vari_eclipsing_binary`, and `gaiadr3.nss_two_body_orbit`.
- SIMBAD lists `[NBM54] 30` only as a single `LP*` (M1) with `mesVar` half-periods `98 d` (`2004AJ....128.2965W`) and `97.39 d` (`2022yCat.1358....0G`), and `gaiadr4.vari_classifier_result` assigns `prob_lpv = 0.908-0.979` vs `prob_ell = 9.5e-5`. While `gaiadr4.vari_long_period_variable` and `spurious_signal` separately tabulated `P_phot = 97.71 d`, `P_rv = 194.31 d` (`A_rv = 27.03 km/s`), and `P_ast = 194.80 d`, no catalog or publication solved the 3D binary orbit or identified it as an ellipsoidal binary.

### Independent raw Gaia DR4 CDN verification
We independently streamed and refitted all three raw Gaia DR4 CDN Parquet products (`region=03032`) without relying on the submission's `results.json`:

- **Raw `RvsEpochParametersSingle` (`n = 49` valid transits):** Independent Keplerian fit yields `P = 194.4658 d`, `gamma = -37.558 km/s`, `K1 = 27.098 km/s`, `e = 0.0124`, `RMS = 0.524 km/s`, and **`f(M) = 0.4009 Msun`** (matching the parent's `P = 194.456 d`, `K1 = 27.08 km/s`, `RMS = 0.523 km/s`, `f(M) = 0.4000 Msun`). Gaia `all_source_rvs` confirms clean single-lined spectra (`rv_mean_ccf_max_robust = 0.961`, `rv_assumed_sb2 = False`, `fraction_emission_lines = 0.0`, `S/N = 482`).
- **Raw `EpochAstrometryGoldenSample` (`n = 105` valid FOV transits):** Collapsing `used_by_agis_al` CCD centroids and fitting a 9-parameter circular Thiele-Innes model at the RV period reduces along-scan RMS by **`4.17x`** (`0.2173 -> 0.0521 mas`), recovering **`a0 = 0.4261 mas`**, **`i = 78.29 deg`**, RV-to-astrometry conjunction phase alignment **`+2.18 deg`**, `plx_raw = 0.8352 mas`, and `max |corr(plx, orbit)| = 0.128`. Applying `tentative_parallax_bias = -0.0596 mas` from `gaiadr4.all_source_astrometry` gives `plx_ZP = 0.8949 mas`, **`a0/a1(ZP) = 0.9626`** (`a0/a1(raw) = 1.0313`), and **`AMRF = 0.654`** (for `M1 = 1.364 Msun`), reproducing the parent's joint fit closely.
- **Raw `EpochPhotometry` (`n = 124` G, `117` BP, `114` RP):** Folding on the RV superior-conjunction ephemeris reproduces a `0.352 mag` peak-to-peak `G` ellipsoidal wave (`A2_G = 0.1478 mag`, `R^2 = 0.9528`, phase lock `+4.36 deg`, `cos1 = +0.0198 mag` confirming deeper minimum at `phi = 0`), with `BP` (`A2 = 0.1978 mag`, `p2p = 0.473 mag`, `R^2 = 0.9466`) and `RP` (`A2 = 0.1313 mag`, `p2p = 0.320 mag`, `R^2 = 0.9489`) locked to `+4.50 deg` and `+4.39 deg`. The ratio `A2_BP / A2_RP = 1.506` is consistent with strong TiO gravity-darkening in an M1 giant atmosphere (`Teff_gspspec = 3859 K`, `Teff_gspphot = 3674 K`).
- **IRSA 2MASS & AllWISE:** Independently verified (`J = 6.291, H = 5.338, Ks = 5.029`, `W1 = 4.957, W2 = 4.940, W3 = 4.966, W4 = 5.141`), confirming a clean dust-free M-giant SED (`W1 - W4 = -0.18`).

### Critical assessment for the `ellipsoidal-compact-companions` hunt
- **Why the dark-compact-companion (NS/BH) interpretation remains unproven:**
  1. **Luminosity contrast overwhelms `a0/a1` and optical photometry:** Because the primary is a luminous `643-882 Lsun` M1 giant (`R1 = 57-72 Rsun`), an ordinary `1.5 Msun` F1V main-sequence companion (`Teff ~ 7000 K`, `R2 ~ 1.5 Rsun`, `L ~ 5 Lsun`) contributes only `~0.7-1.1%` of `G`-band flux and `~1.2-1.8%` of `BP` flux (blackbody estimate; slightly higher with M-giant TiO blanketing), while a coeval `0.76 + 0.76 Msun` K+K inner binary contributes `< 0.1%` across the optical. Consequently, `a0/a1 = 0.963` and `AMRF = 0.654` only rule out a second luminous giant — they cannot distinguish a compact remnant from a normal F-type dwarf or K+K binary.
  2. **Mass function and population prior:** At `f(M) = 0.401 Msun` (`M2 = 1.54 Msun` if `M1 = 1.36 Msun`, dropping to `1.09-1.33 Msun` if the giant is stripped to `M1 = 0.65-1.00 Msun`), the orbit does not dynamically require a neutron star or black hole. Near-Roche-lobe-filling `P ~ 200 d` ellipsoidal red giants ("Sequence E" variables) are an abundant binary population overwhelmingly paired with main-sequence companions or white dwarfs.
  3. **Author restraint:** The parent submission transparently refrains from claiming a compact object and explicitly lays out all four companion channels (F-dwarf, K+K binary, stripped giant + G/F dwarf, and WD/NS) plus the testable U-band occultation prediction at `phi = 0.44-0.56`.

### Hunt-fit verdict
- **Verdict: VERIFIED 3D ELLIPSOIDAL BINARY DISCOVERY; OPEN / UNPROVEN AS A COMPACT-COMPANION HUNT WIN.** Technically exemplary and completely reproducible from raw Gaia DR4 CDN data, making it a strong binary discovery and legitimate follow-up candidate, but UV/blue occultation photometry or high-S/N blue spectroscopy is still required before classifying the companion as a dark neutron star or black hole.
