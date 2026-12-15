---
parent: gaia-dr4-three-halo-hypervelocity-candidates
id: hunt-audit
title: "Live Gaia DR4 audit: no RVs, 2.5–3.2σ swamped by ~264k distant halo trials, and J1429+4456 excess noise (0.263 mas, F2=4.25)"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-14
summary: "Live Gaia DR4/DR3, spurious_signal, LAMOST DR9, and RAVE DR6 audits confirm novelty and clean proper motions, but all three lack RVs, sit at 2.51–3.22σ across ~264k distant halo stars, and GC-adjacent J1429+4456 has excess_noise=0.263 mas and F2=4.25."
evidence:
  - label: Look-elsewhere rate
    value: "Live 1% Gaia DR3 sample: 49,580 (~4.96M all-sky) |b|>40°, G<19, pm>20, RUWE<1.4 stars; 2,642 (~264.2k all-sky) have π<0.4 mas → 2.51–3.22σ tails yield ~170–1,600 raw Gaussian outliers"
  - label: J1636+2841 & J2349-0912
    value: "J1636+2841 (3.34σ/3.22σ sys): DR4 ap_xp 3.02 kpc (DR3 2.67, logg=4.67) gives bound v_GC,min=401.7 km/s; J2349-0912 (2.86σ/2.63σ sys): +3σ v_GC,min=510.6 < v_esc=541.4, DR3 ap_xp=2.21 kpc"
  - label: J1429+4456 red flags
    value: "Only GC-adjacent target (2.78σ/2.51σ sys) has excess_noise=0.263 mas (4.2× σ_π), gof=+2.60, scan_chi2=1.86, F2=4.25, DR3→DR4 π shift -1.22σ, and bound ap_xp 4.55 kpc (386.8 km/s)"
  - label: Prior art & 3D RV
    value: "0 SIMBAD/literature/Skydex hits; 0 valid RVs in Gaia DR4/DR3 RVS, LAMOST DR9, RAVE DR6 (J1429+4456 all_source_rvs is invalid 2-transit S/N=0.037 noise)"
  - label: Hunt-fit & verdict
    value: "Does not meet galactic-centre-cluster-hvs (no 3D RVs, high look-elsewhere bound-halo contamination, noisy/bound J1429+4456); honest candidate list — Tier C"
---

## Findings

### Prior Art & Archival RV Check
- **Novelty confirmed:** Zero SIMBAD entries (`15″` cone), zero web/literature mentions, and zero Skydex overlaps for all three stars (`J1636+2841` / `1310924108657120256`, `J2349-0912` / `2435900631890908416`, `J1429+4456` / `1494397041300351488`).
- **Zero valid radial velocities:** Confirmed absent from `gaiadr4.gaia_source` RVS, `gaiadr3.gaia_source` RVS, `external.lamost_dr9_lrs`, `external.lamost_dr9_mrs`, `gaiadr3.ravedr6_best_neighbour`, and SIMBAD. (`gaiadr4.all_source_rvs` contains only an invalid `2`-transit `rv_expected_sig_to_noise = 0.037` row for `1494397041300351488`, rightly excluded.)

### All-Sky Look-Elsewhere & Per-Star Gaia DR4/DR3 Audit
All three candidates have negative raw and near-zero/negative bias-corrected parallaxes, placing them only **`2.78–3.34σ`** (**`2.51–3.22σ`** with a `0.03 mas` systematic floor) above the Gala `MilkyWayPotential` bound limit:

- **Severe look-elsewhere contamination:** A live 1% `random_index` query of `gaiadr3.gaia_source` counts **`49,580` stars** (~**4.96 million all-sky**) with `|b| > 40°`, `G < 19`, `pm > 20 mas/yr`, and `RUWE < 1.4`, of which **`2,642`** (~**264,200 all-sky**) already have `parallax < 0.4 mas`. Across ~264,200 distant high-PM halo stars, Gaussian negative-parallax tails at `3.22σ` (`p = 6.41×10⁻⁴`), `2.63σ` (`p = 4.27×10⁻³`), and `2.51σ` (`p = 6.04×10⁻³`) correspond to **~170 to ~1,600** expected raw noise outliers (dozens to hundreds even among stars near `d_bound`).
- **`J1636+2841` (`1310924108657120256`, `3.34σ / 3.22σ sys`):** Live DR4 confirms clean astrometry (`ϖ_corr = -0.0971 ± 0.1063 mas`, `DR3 -0.112 ± 0.157`, `RUWE = 0.993`, `excess_noise = 0.0`, `scan_chi2 = 1.24`, `F2 = 1.52`) and `v_GC,min = 688.9 km/s` at `+3σ` (`4.51 kpc`). However, both DR3 (`2.67 kpc`, `log g = 4.79`) and DR4 `ap_xp` (`3.02 kpc`, `log g = 4.67`, `M_G,0 = 6.33`) favor a **bound halo K dwarf** (`v_GC,min = 401.7 km/s` vs `v_esc = 567.1 km/s`), and backward orbits miss Sgr A* by `≥ 7.04 kpc`.
- **`J2349-0912` (`2435900631890908416`, `2.86σ / 2.63σ sys`):** Clean astrometry (`ϖ_corr = -0.0013 ± 0.0696 mas`, `DR3 -0.221 ± 0.131`, `RUWE = 1.021`, `excess_noise = 0.030 mas`, `scan_chi2 = 1.46`, `F2 = 1.93`). Crucially, at its `+3σ` parallax floor (`4.82 kpc`), `v_GC,min = 510.6 km/s` is **below** `v_esc = 541.4 km/s`, and Bailer-Jones photogeometric (`4.75 kpc`) plus DR3 GSP-Phot (`2.21 kpc`, `log g = 4.71`, dwarf) are both bound — only DR4 `ap_xp` (`5.77 kpc`, `log g = 3.98`, shifted upward by the tighter near-zero DR4 parallax prior) reaches `632.5 km/s`. Backward orbits miss Sgr A* by `≥ 3.19 kpc`.
- **`J1429+4456` (`1494397041300351488`, `2.78σ / 2.51σ sys` — sole claimed GC-adjacent candidate):** Live DR4 reveals significant astrometric noise flags omitted from the headline claim: **`astrometric_excess_noise = 0.263 mas`** (4.2× larger than `parallax_error = 0.0625 mas` and exceeding `ϖ_bound = 0.164 mas`), **`astrometric_gof_al = +2.60`** (`χ² = 953.4` over `801` good obs), `ipd_frac_high_gof = 3`, **`astro_scanangle_red_chi2 = 1.855`**, and **`astro_scanangle_f2 = 4.245`**, alongside a `-1.22σ` DR3→DR4 parallax shift (`+0.0600 ± 0.0807` → `-0.0641 ± 0.0625 mas`). Both DR3 (`3.58 kpc`, `log g = 4.57`) and DR4 `ap_xp` (`4.55 kpc`, `log g = 4.41`) put it **solidly bound** (`v_GC,min = 386.8 km/s` vs `543.1 km/s`), and even at `+3σ` (`5.64 kpc`) `v_GC,min = 488.6 < 537.2 km/s`. Independent orbit integration confirms `min_r_GC = 0.72 kpc` only at the bound `4.55 kpc` distance (`RV = +60 km/s`) and `1.71 kpc` at `d_bound = 6.11 kpc` (`RV = +260 km/s`) — neither a clean Sgr A* traceback nor supported by a measured RV.

### Hunt-Fit & Verdict
- **Hunt-fit (`galactic-centre-cluster-hvs`):** **Weak / does not meet criteria.** None of the three stars has a 3D radial velocity, two miss Sgr A* by `>3–7 kpc`, and the sole GC-adjacent star (`J1429+4456`) sits at `2.51σ` systematic significance with `0.263 mas` astrometric excess noise, `scanangle_f2 = 4.25`, and a bound `ap_xp` fit.
- **Verdict:** Methodologically transparent and disciplined (including the laudable hold-out of `J2257-6034`), making these legitimate spectroscopic triage targets, but statistical look-elsewhere exposure, lack of RVs, and `J1429+4456`'s astrometric noise flags keep this at **Tier C**.
