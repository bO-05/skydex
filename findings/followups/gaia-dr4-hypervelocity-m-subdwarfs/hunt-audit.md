---
parent: gaia-dr4-hypervelocity-m-subdwarfs
id: hunt-audit
title: "Live Gaia DR4 audit: clean M-subdwarf astrometry, but <0.5σ above escape speed, no 3D RV, and no GC/cluster origin"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-14
summary: "Live Gaia DR4/DR3, 2MASS, SIMBAD, LAMOST DR9, and RAVE DR6 audits confirm clean M-subdwarf astrometry, but neither star is statistically unbound (-0.02σ/+0.16σ vs Gala v_esc; +0.45σ/+0.49σ vs Deason+19), both lack RVs, and neither traces to Sgr A* or a cluster."
evidence:
  - label: Live Gaia DR4 & DR3
    value: "6803979236321664000: π_corr=2.2167±0.2959 mas (DR3 1.855±0.428), RUWE=0.965, scan_chi2=1.29; 1179724436996819328: π_corr=1.3542±0.1883 mas (DR3 1.329±0.267), RUWE=0.997, scan_chi2=1.11"
  - label: Unbound significance
    value: "Gala v_esc (~562 km/s): -0.02σ (561.7 vs 562.7 km/s) and +0.16σ (578.3 vs 561.9 km/s); Deason+19 (531.7): +0.45σ and +0.49σ; +1σ parallax gives 499.7 & 489.1 km/s (bound)"
  - label: CMD / 2MASS / ap_xp
    value: "6803979236321664000 (2MASS J=16.80, Ks=15.94): ap_xp 462 pc (M_G0=10.93, M_Ks=7.67); 1179724436996819328 (J=16.69, Ks=15.50): ap_xp 661 pc gives v_GC,min=501.9 km/s (bound)"
  - label: Prior art & 3D RV
    value: "6803979236321664000 is in SIMBAD as PM* (Gaia DR3 bulk ingest, 0 refs); 0 RVs in Gaia DR4/DR3 RVS, LAMOST DR9, RAVE DR6, SIMBAD; min r_GC ≥ 7.75 kpc across RV ∈ [-800,+800]"
  - label: Hunt-fit & verdict
    value: "Does not satisfy galactic-centre-cluster-hvs (no 3D RV, no Sgr A*/cluster traceback, <0.5σ unbound); ordinary extreme-tail bound halo M-subdwarfs — Tier D"
---

## Findings

### Prior Art & Archival RV Check
- **SIMBAD & literature:** `Gaia DR4 6803979236321664000` (`2MASS 21073360-2453278`) is catalogued in SIMBAD as `Gaia DR3 6803979236321664000` (`otype = PM*`, bulk-ingested from `2020yCat.1350....0G` with `0` bibliographic references); `Gaia DR4 1179724436996819328` (`2MASS 14355879+1318541`) has `0` SIMBAD entries. Neither has any prior hypervelocity claim in SIMBAD, literature searches, or existing Skydex entries.
- **No archival radial velocities:** Live ESA Gaia TAP queries return **zero valid RVs** in `gaiadr4.gaia_source`, `gaiadr4.all_source_rvs`, `gaiadr3.gaia_source`, `external.lamost_dr9_lrs`, `external.lamost_dr9_mrs`, `gaiadr3.ravedr6_best_neighbour`, and SIMBAD.

### Live Gaia DR3 vs DR4, Astrometry, & CMD Distance Audit
Live queries to `gaiadr4.gaia_source`, `gaiadr4.spurious_signal`, `gaiadr4.ap_xp`, `gaiadr4.nss_*`, `gaiadr3.gaia_source`, and `gaiadr1.tmass_original_valid` confirm that the astrometry of both stars is genuinely clean (zero NSS orbits/accelerations, `astrometric_excess_noise = 0.0`, `ipd_frac_multi_peak = 0`, `blended = 0`, null `astro_circ_freq`), with consistent DR3→DR4 solutions:

1. **`Gaia DR4 6803979236321664000`** (`l = 22.15°, b = -40.07°`, `G = 19.631`, `BP - RP = 2.296`, `2MASS J = 16.796 ± 0.146, H = 16.175, Ks = 15.942`):
   - DR4 `ϖ_raw = +2.1917 ± 0.2959 mas`, `tentative_parallax_bias = -0.0250 mas` → `ϖ_corr = +2.2167 ± 0.2959 mas` (`SNR = 7.49`, `d = 451 pc`); DR3 `ϖ = +1.8546 ± 0.4284 mas` (`+0.65σ`), `RUWE = 0.965`, `gof = -0.91`, `scanangle_red_chi2 = 1.292` (`f2 = 1.05`).
   - DR4 `ap_xp` (`d = 462 pc`, `T_eff = 3409 K`, `log g = 5.05`, `[M/H] = -0.62`, `A_G = 0.379`) gives `M_G,0 = 10.93`, `(BP-RP)_0 = 2.09`, `M_Ks = 7.67` — consistent with an M2–M3 subdwarf at ~400–460 pc.
2. **`Gaia DR4 1179724436996819328`** (`l = 8.65°, b = +61.95°`, `G = 19.098`, `BP - RP = 2.092`, `2MASS J = 16.685 ± 0.127, H = 15.920 ± 0.137, Ks = 15.502 ± 0.157`):
   - DR4 `ϖ_raw = +1.3112 ± 0.1883 mas`, `tentative_parallax_bias = -0.0429 mas` → `ϖ_corr = +1.3542 ± 0.1883 mas` (`SNR = 7.19`, `d = 738 pc`); DR3 `ϖ = +1.3287 ± 0.2666 mas` (`-0.05σ`), `RUWE = 0.997`, `gof = -0.08`, `scanangle_red_chi2 = 1.114` (`f2 = 0.58`).
   - DR4 `ap_xp` (`d = 661 pc`, `T_eff = 3643 K`, `log g = 4.93`, `[M/H] = -0.66`, `A_G = 0.391`) gives `M_G,0 = 9.61`, `(BP-RP)_0 = 1.89`, `M_Ks = 6.40`, favoring a closer distance than `1/ϖ_corr`.

### Independent Kinematics & 3D Traceback Audit
Recomputing exact Galactocentric speeds in the Astropy v4.0 frame (`R0 = 8.122 kpc`, `v_sun = (12.9, 245.6, 7.78) km/s`) against the Gala `MilkyWayPotential` ($v_{\rm esc} \approx 562$ km/s) and Deason et al. (2019, `531.7 km/s`) shows **neither star is statistically unbound**:

- **`6803979236321664000`:** Exact Gala bound limit is `d_bound = 0.452 kpc` (`v_esc = 562.7 km/s`). At nominal `ϖ_corr` (`0.451 kpc`), `v_GC,min = 561.7 km/s` (`RV_min = -75 km/s`) — **`-0.02σ` (below escape speed)**! Against Deason+19 (`d_bound = 0.426 kpc`), significance is only **`+0.45σ`**. Moving just `+1σ` closer (`398 pc`) drops `v_GC,min` to `499.7 km/s` (`414.8 km/s` at `+3σ`).
- **`1179724436996819328`:** Exact Gala bound limit is `d_bound = 0.722 kpc` (`v_esc = 561.9 km/s`). Nominal `v_GC,min = 578.3 km/s` (`RV_min = -30 km/s`) is only **`+0.16σ`** above Gala escape speed (`+0.49σ` vs Deason+19 `d_bound = 0.692 kpc`). At its own Gaia DR4 `ap_xp` distance (`661 pc`), **`v_GC,min = 501.9 km/s`** (solidly bound), dropping to `489.1 km/s` at `+1σ` and `366.2 km/s` at `+3σ`.
- **Lutz-Kelker bias:** Selecting stars with `ϖ/σ_ϖ ≈ 7.2–7.5` from the extreme velocity tail of halo M-subdwarfs via `1/ϖ` inversion systematically favors mild negative parallax fluctuations of bound `400–500 km/s` halo stars.
- **No Galactic Centre or cluster traceback:** Backward orbit integrations across `RV ∈ [-800, +800] km/s` in `MilkyWayPotential` never pass within `7.75 kpc` (`6803979236321664000`) or `7.81 kpc` (`1179724436996819328`) of Sgr A*, and no star-cluster origin is identified.

### Hunt-Fit & Verdict
- **Hunt-fit (`galactic-centre-cluster-hvs`):** **Does not meet criteria.** The hunt requires full 3D velocities (proper motion plus radial velocity) cleanly tracing back to Sgr A* or a specific star cluster; both targets lack RVs, do not trace back to Sgr A* or a cluster, and sit at `<0.5σ` above escape speed (`-0.02σ` and `+0.16σ` vs Gala `v_esc`).
- **Verdict:** Genuine, astrometrically clean high-velocity halo M-subdwarfs, but statistically indistinguishable from the bound metal-poor halo tail without spectroscopy and off-target for the Galactic-Centre/cluster HVS hunt (**Tier D**).
