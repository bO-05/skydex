---
parent: hip-99770-gaia-dr4-astrometric-bend
id: hunt-audit
title: "Live Gaia DR4 audit: JerkColour acceleration is already in nss_acceleration_astro_supp; 34% of G=4.7–5.1 Gate-4 stars lie in _supp"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-14
summary: "Live Gaia DR4 TAP confirms HIP 99770's JerkColour bend (sig=24.41) is already catalogued in gaiadr4.nss_acceleration_astro_supp and far exceeds planet b, but 304/891 (34.1%) of G=4.7–5.1 Gate-4 stars occupy _supp tables and no closed orbit/mass is established."
evidence:
  - label: Live Gaia DR4 NSS supp
    value: "gaiadr4.nss_acceleration_astro_supp already lists JerkColour sig=24.41, a=(-0.3477,-0.3533) mas/yr², j=(+0.4325,-0.3890) mas/yr³, RUWE=0.977, TUWE=1.113, jitter=0.249 mas"
  - label: Live DR3→DR4 & transits
    value: "DR3 pm=(68.090±0.090, 69.404±0.101) vs DR4 (67.348±0.020, 69.249±0.022) mas/yr (Δpmra=-0.742 mas/yr, 8.1σ); early/late transit split Δpm=(-0.939,-0.885); FoV1/2 dBIC=63.4/71.2"
  - label: Planet b physics check
    value: "HIP 99770 b (16–17 M_J at 15.8–19.7 AU) yields max |a|=0.041–0.063 mas/yr² and |j|=0.004–0.009 mas/yr³ — 8–12× too weak in accel and 70–145× too weak in jerk"
  - label: Gate-4 bright-star base rate
    value: "Live Gaia DR4 G=4.7–5.1 (N=891): 304/891 (34.1%) in _supp NSS tables — 81 JerkColour (36 with sig≥15, 26 with sig≥24.41) + 223 in nss_two_body_orbit_supp"
  - label: Hunt-fit & verdict
    value: "Rigorous diagnostic but partial hunt-fit: no closed orbit, mass, or inclination measured (cubic beats orbit by 4.57 BIC) and Gate-4 systematics remain unexcluded; Tier C candidate"
---

## Findings

### Prior Art & Catalog Status
Live ESA Gaia DR4 TAP queries confirm that the astrometric acceleration and jerk of **HIP 99770** (`29 Cygni`, `Gaia DR4 2060523518197844608`, `G = 4.9098`, `BP-RP = 0.2305`) are **already published in `gaiadr4.nss_acceleration_astro_supp`** as a `JerkColour` solution (`solution_id 4329406000974479425`, `significance = 24.41`, `acceleration = (-0.3477 ± 0.0201, -0.3533 ± 0.0235) mas/yr²`, `jerk = (+0.4325 ± 0.0434, -0.3890 ± 0.0511) mas/yr³`, `RUWE = 0.977`, `TUWE = 1.113`, `jitter = 0.249 mas`, `90` transits, `729` good AL observations), with zero entries in `nss_two_body_orbit`, `nss_two_body_orbit_supp`, or `gaia_exoplanet_candidates`. OpenAlex literature checks confirm no published closed orbit for an inner companion `HIP 99770 c` (beyond the known outer directly imaged ~16–17 $M_J$ companion `HIP 99770 b` of Currie et al. 2023 and Winterhalder et al. 2025). The submission's genuine value-add is its independent epoch-level verification, split-FoV / peer-calibration check, and demonstration that `HIP 99770 b` cannot explain the bend.

### Independent Live Archive & Bright-Star Systematics Audit
1. **Reproduction & Cross-Release Consistency:** Running `reproduce_bend.py` on the 90 Gate-4 transits reproduces straight-to-cubic `ΔBIC = 145.54` (`FoV1 = 63.44`, `FoV2 = 71.20`), `accel = (-0.3494, -0.3567) mas/yr²`, and `jerk = (+0.4237, -0.4068) mas/yr³`. Live Gaia TAP confirms single-star DR4 `RUWE = 1.2888`, `astrometric_excess_noise = 0.4130 mas`, `astrometric_gof_al = 10.95`, `ipd_gof_harmonic_amplitude = 0.0100`, `ipd_frac_multi_peak = 0`, and a `8.1σ` proper-motion shift from DR3 (`J2016.0: pmra = 68.090 ± 0.090, pmdec = 69.404 ± 0.101 mas/yr, RUWE = 1.062`) to DR4 (`J2017.5: pmra = 67.348 ± 0.020, pmdec = 69.249 ± 0.022 mas/yr`). Splitting the 90 DR4 transits directly into early (`49` transits) vs late (`41` transits) recovers `Δpm = (-0.939, -0.885) mas/yr`.
2. **Outer Planet `HIP 99770 b` Physics Confirmed Insufficient:** For $M_b = 16.1\text{–}17.1\ M_J$ at $r = 15.8\text{–}19.7\ \mathrm{AU}$ ($\varpi = 24.52\ \mathrm{mas}$), the maximum gravitational acceleration on the host star is $|a| = 4\pi^2 (M_b/M_\odot)\varpi/r^2 = 0.041\text{–}0.063\ \mathrm{mas/yr}^2$ and maximum jerk is $|j| \approx 0.004\text{–}0.009\ \mathrm{mas/yr}^3$ — **8–12× smaller in acceleration and 70–145× smaller in jerk** than observed (`0.496 mas/yr²`, `0.582 mas/yr³`). A hypothetical inner companion matching the `P ≈ 2200–2600 d`, `a0 ≈ 0.83–1.08 mas` arc would require $M_c \approx 16\text{–}19\ M_J$ at $a \approx 4.1\text{–}4.5\ \mathrm{AU}$ (`100–111 mas`) with RV semi-amplitude $K_1 \approx 0.08\text{–}0.10\ \mathrm{km/s}$ — far below Gaia RVS precision for this rapidly rotating $\lambda$ Boo star (`vbroad = 81.10 ± 0.25 km/s`; note also the unexplained `-3.36 km/s` DR3→DR4 RVS zero-point shift from `-20.52` to `-17.16 km/s`).
3. **High Gate-4 Bright-Star Supplementary-Table Base Rate (`G = 4.7–5.1`):** Querying ESA Gaia DR4 TAP across all **`891`** stars with `G = 4.7–5.1` shows **`304 / 891` (34.1%)** appear in the *supplementary* NSS tables: **`81`** in `nss_acceleration_astro_supp` (100% `JerkColour`, including `36` with `sig ≥ 15` and **`26` [2.9%] with `sig ≥ 24.41`**) plus **`223`** in `nss_two_body_orbit_supp`. Even after fitting the 9-parameter cubic to HIP 99770, a residual FoV mean offset persists (`FoV1 = -0.017 mas`, `FoV2 = +0.112 mas`), and as the author notes, Gaia DR2 `pmdec = 70.446 ± 0.315 mas/yr` and Brandt HGCA proper motions exhibit tension with a simple two-planet fit.

### Hunt-Fit & Verdict
- **Hunt-fit (`gaia-dr4-known-exoplanet-astrometry`):** **Partial / incomplete.** The hunt asks to fit Gaia DR4 epoch astrometry to known exoplanet hosts to measure true masses, orbital inclinations, and hidden brown dwarfs. Here, the acceleration is already catalogued in `gaiadr4.nss_acceleration_astro_supp`, a smooth cubic still beats a closed Keplerian orbit by `4.57 BIC` post-calibration, and **no companion mass, inclination, or closed orbit is measured**.
- **Verdict:** While the author's independent analysis, peer-calibration tests, and restraint against overclaiming an inner planet are scientifically rigorous, the combination of prior Gaia DR4 supplementary cataloguing, high Gate-4 bright-star `_supp` occupancy (`34.1%`), historical PM tension, and lack of a closed orbital solution places this at **Tier C** (well-vetted anomalous acceleration candidate requiring `VLTI/GRAVITY` interferometry or Gaia DR5 rather than a solved exoplanet/brown-dwarf orbit).
