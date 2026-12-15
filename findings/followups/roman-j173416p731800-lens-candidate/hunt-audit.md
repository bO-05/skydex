---
parent: roman-j173416p731800-lens-candidate
id: hunt-audit
title: "Hunt Audit: Clean Uncataloged Roman-Only Candidate with 7-Sigma SIS Flux-Ratio Tension"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: "Audit confirms Roman J173416.98+731800.9 is uncataloged in SIMBAD, lenscat, and Euclid Q1/DR1 ECLIPSE and lies outside Euclid sky. Two-program detections are clean, but the 1.00 +/- 0.09 flux ratio sits 7 sigma from pure SIS and lacks pixel modeling."
evidence:
  - label: "Prior art (lenses)"
    value: "CLEAR: 0 matches in SIMBAD (30\"), lenscat (32,838 rows, 60\"), Euclid Q1 SLDE (2,584 rows), and Euclid DR1 ECLIPSE (26,662 rows)"
  - label: "Euclid / Gaia / SDSS"
    value: "0 Euclid Q1/DR1 MER sources (outside Euclid footprint); 0 Gaia DR4 sources within 5\"; 0 SDSS DR18 spectra (20\")"
  - label: "Physics & SIS check"
    value: "theta_E = 1.28\" at z_phot = 0.775 -> R_E = 9.51 kpc, sigma_SIE = 279-343 km/s; SIS flux ratio r1/r2 = 1.63 vs measured 1.00 +/- 0.09 (7.0 sigma tension)"
  - label: "Hunt fit & verdict"
    value: "Strong fit to strong-lenses-roman; credible Roman-only candidate needing pixel lens modeling and spectroscopy (Tier B)"
---

## Findings

**Prior art & archive coverage:** Independent live queries resolve the author's open SIMBAD check and confirm no prior lens listing or Euclid coverage:
- **SIMBAD TAP (30"):** 0 hits (resolving the 2026-12-12 SIMBAD outage noted in `known_check`).
- **Strong-lens master catalogs (60"):** 0 matches in `lenscat` (32,838 entries), 0 matches in Euclid Q1 SLDE (`Zenodo 15025832`, 2,584 entries), and 0 matches in Euclid DR1 ECLIPSE (`Zenodo 19654904`, 26,662 entries).
- **Space & spectroscopic archives:** 0 sources in ESA Euclid Q1 or DR1 (`mer_catalogue_deep_survey` / `mer_catalogue_wide_survey`); 0 SDSS DR18 spectra within 20"; 0 Gaia DR4 sources within 5" (nearest `Gaia DR4 1652357034979242624` at `5.28"`, $G = 20.58$, is unrelated).
- **Internal Skydex overlap:** Clear (`roman-commissioning-gravitational-arc-search-limits` explicitly excludes a 30" cone around this candidate).

**Physics & morphology audit:**
- Independent flat $\Lambda$CDM ($H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_m = 0.3$) calculations for $\theta_E = 1.28''$ at the flagged Legacy DR8 photometric redshift $z_{\rm phot} = 0.775$ yield $R_E = 9.51\text{ kpc}$ (the finding reports `9.8 kpc`, a minor 3% cosmology convention difference), $\sigma_{\rm SIE} = 343.1$, $305.6$, and $278.5\text{ km s}^{-1}$, and $M_E(<R_E) = 8.17$, $6.49$, and $5.39 \times 10^{11}\,M_\odot$ for $z_S = 1.5$, $2.0$, and $3.0$. This velocity dispersion is on the high-mass tail for an $F158 = 19.12$ AB galaxy, though still plausible for a massive elliptical or small group halo.
- **Strengths:** Both tangential blue features ($r_1 = 1.60''$, $\mathrm{PA} = -59.8^\circ$; $r_2 = 0.98''$, $\mathrm{PA} = +137.3^\circ$, $\Delta\mathrm{PA} = 163^\circ$, $(r_1+r_2)/2 = 1.29''$) are robustly real — confirmed across four Roman filters, split visit halves, and independent Program 1088 (`F106`, S/N 10.0 and 8.9, with rotated-footprint controls $|{\rm S/N}| \le 2.0$) — with mutually consistent blue colors ($F087 - F158 = 0.57 \pm 0.07$ and $0.50 \pm 0.10$, $\sim 0.75$ mag bluer than the galaxy core).
- **Key limitations:** A pure SIS predicts an outer-to-inner image flux ratio $\mu_1/\mu_2 = r_1/r_2 = 1.63$, which is in **$7.0\sigma$ tension** with the measured `F158` flux ratio $1.00 \pm 0.09$. Because the simple elliptical-annulus subtraction leaves strong dipole residuals inside $r < 0.5''$ (`j1734_resid.webp`), the inner counter-image flux may be biased, or the system may require ellipticity/shear, differential extinction, or a non-lens origin (star-forming arm/ring fragments or tidal debris). No pixel-level lens model or unlensed-model comparison was performed, and the deflector $z_{\rm phot}$ carries quality flags.

**Hunt fit & verdict:** Strong fit to `strong-lenses-roman` (genuine uncataloged Roman-only candidate outside Euclid and HST catalogs, with exemplary blind-grading transparency). **Verdict: Credible Roman-only strong-lens candidate; pixel-level SIE modeling and spectroscopy are needed (Tier B).**
