---
parent: gaia-dr4-j0839-4758-hypervelocity-star
id: hunt-audit
title: "Live Gaia DR4 audit confirms novel 5.40σ unbound 2D Vela HVS, but lacks 3D RV and has disk (not Sgr A*/cluster) origin"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-14
summary: "Independent live ESA Gaia DR4/DR3, spurious_signal, SIMBAD, LAMOST DR9, and RAVE DR6 audits verify J0839-4758 as a genuinely clean, novel 5.40σ unbound 2D hypervelocity star (expected all-sky FP 0.0044), but it lacks a radial velocity and misses Sgr A* (>8.2 kpc) and clusters."
evidence:
  - label: Live Gaia DR4 & DR3
    value: "5329230094152932864: π_raw=+0.0978±0.2729 (bias -0.0538 → π_corr=+0.1515±0.2729 mas; DR3 -0.497±0.413, +1.20σ), pm=189.88 mas/yr (DR3 189.83), RUWE=0.981, excess=0.000, 49 vis"
  - label: Spurious-signal & blend
    value: "astro_circ_freq=NULL, scan_chi2=1.032, f2=0.179, ipd_mp=0, ipd_amp=0.024, blended=0, DR3 bp_rp_excess=1.238, nearest Gaia DR4 neighbor 4.81″ (G=20.50); phot_chi2=2.03"
  - label: Unbound & look-elsewhere
    value: "Gala d_bound=0.616 kpc (v_esc=558.5) → +5.40σ (+5.36σ sys; +5.70σ Deason+19); +3σ d=1.031 kpc → v_GC,min=932.1 km/s; ~133.5k all-sky pm>150 stars → 0.0044 expected Gaussian FP"
  - label: Prior art & 3D RV
    value: "0 SIMBAD/literature/Skydex hits (SkyMapper DR2 i=19.54 only); 0 RVs in Gaia DR4/DR3 RVS, LAMOST DR9, RAVE DR6, SIMBAD; backward orbit min r_GC=8.25 kpc (Carina-Vela disk crossing)"
  - label: Hunt-fit & verdict
    value: "Scientifically strong novel 2D HVS/D6 candidate (Tier A quality), but partial/off-axis fit to galactic-centre-cluster-hvs (no RV, disk origin) — Tier B for hunt"
---

## Findings

### Prior Art & Archival RV Check
- **Novelty confirmed:** Live queries return `0` SIMBAD objects within `15″`, `0` literature/web mentions of `5329230094152932864` or `J0839-4758`, and `0` coordinate or ID overlaps across all `1,076` Skydex findings. External Gaia crossmatches confirm only unflagged photometric detections (e.g., SkyMapper DR2 `object_id 441505638`, `i_psf = 19.537`; DECaPS2; 1977 UKST GSC 2.3 `S66G147900`).
- **No archival radial velocity:** Confirmed absent from `gaiadr4.gaia_source` RVS, `gaiadr4.all_source_rvs`, `gaiadr3.gaia_source` RVS, `external.lamost_dr9_lrs`, `external.lamost_dr9_mrs`, `gaiadr3.ravedr6_best_neighbour`, and SIMBAD (`G = 20.12`).

### Independent Live Gaia DR3 vs DR4 & Astrometry Audit
Live ESA Gaia TAP queries reproduce every reported astrometric and diagnostic quantity for **`Gaia DR4 5329230094152932864`** (`l = 266.25°, b = -3.86°`, `G = 20.121`, `BP - RP = 1.607`):
- **DR3 → DR4 consistency:** Proper motion is rock-solid (`DR4: (-30.704, -187.380) = 189.88 mas/yr` vs `DR3: (-30.486, -187.370) = 189.83 mas/yr`), while raw parallax improved 1.51× in precision from `DR3: -0.4969 ± 0.4128 mas` to `DR4: +0.0978 ± 0.2729 mas` (`+1.20σ` shift, `tentative_parallax_bias = -0.0538 mas` → `ϖ_corr = +0.1515 ± 0.2729 mas`).
- **Single-star quality & isolation:** `649/653` good AL observations across `49` visibility periods, `astrometric_chi2_al = 617.4`, `astrometric_gof_al = -0.66`, `RUWE = 0.981` (`DR3: 1.002`), `astrometric_excess_noise = 0.000 mas`, `ipd_frac_multi_peak = 0`, `ipd_frac_odd_win = 0`, `ipd_frac_high_gof = 0`, `ipd_gof_harmonic_amplitude = 0.024`, `blended = 0`, `pseudocolour = 1.372 ± 0.057` matching `nu_eff = 1.381`, and `DR3 phot_bp_rp_excess_factor = 1.238` (normal for `BP - RP = 1.61`). Zero entries in `gaiadr4.nss_two_body_orbit` or `nss_acceleration_astro`.
- **Spurious-signal & neighbor check:** `gaiadr4.spurious_signal` confirms `astro_circ_freq = NULL`, `astro_scanangle_red_chi2 = 1.032`, and `astro_scanangle_f2 = 0.179`. Only minor note: `phot_g_scanangle_red_chi2 = 2.034` reflects modest faint-star Galactic-plane background scatter at `G = 20.12`, with the nearest Gaia DR4 neighbors verified at `4.81″` (`G = 20.50`), `5.36″` (`G = 20.71`), and `6.03″` (`G = 17.85`) — well outside Gaia's astrometric window.

### Independent Kinematics, Look-Elsewhere, & 3D Traceback Audit
- **Unbound significance verified:** In the Gala `MilkyWayPotential`, the exact bound distance is `d_bound = 0.616 kpc` (`v_esc = 558.5 km/s`, `ϖ_bound = 1.624 mas`), sitting **`+5.40σ`** above `ϖ_corr` (`+5.36σ` with a `0.03 mas` systematic floor; **`+5.70σ`** vs Deason+19 `531.7 km/s`). At the `+3σ` parallax floor (`d = 1.031 kpc`), `v_GC,min = 932.1 km/s` (`RV_min = +246 km/s`).
- **Look-elsewhere check:** A live 0.2% `random_index` query of `gaiadr3.gaia_source` finds `267` stars with `pm > 150 mas/yr, RUWE < 1.4` (~**133,500** all-sky trials). At `5.40σ` (`p = 3.33×10⁻⁸`) to `5.36σ` (`p = 4.16×10⁻⁸`), the Gaussian false-positive expectation is only **`0.0044–0.0056`** all-sky, independently confirming the author's `<0.007` false-positive bound. Cool normal white dwarfs (`M_G = 12.5–13.5`) remain ruled out at `13–21σ`, leaving a reddened Type Ia D6 supernova survivor (`1.0–1.5 kpc`) or hypervelocity K dwarf (`1.5–2.5 kpc`) as the plausible physical interpretations.
- **Traceback:** Independent backward orbit integration across `RV ∈ [-800, +800] km/s` confirms `min_r_GC = 8.25 kpc` — it never approaches Sgr A* (nor any Harris globular cluster, >2.1 kpc as noted by the author), instead crossing the Carina-Vela Galactic disk ~70–100 kyr ago.

### Hunt-Fit & Verdict
- **Hunt-fit (`galactic-centre-cluster-hvs`):** **Partial / off-axis fit.** Although J0839-4758 is a genuinely compelling, cleanly vetted 5.40σ unbound 2D hypervelocity star discovery, it does **not** satisfy the hunt's two specific requirements: it has **no radial velocity** (2D kinematics only) and originates in the **Carina-Vela Galactic disk** rather than Sgr A* or a specific star cluster.
- **Verdict:** **Verified high-significance novel 2D HVS/D6 candidate** (scientifically **Tier A**; **Tier B** specifically for the `galactic-centre-cluster-hvs` hunt pending 8m optical spectroscopy for RV/classification and acknowledging its disk rather than Sgr A*/cluster origin).
