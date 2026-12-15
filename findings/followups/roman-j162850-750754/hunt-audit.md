---
parent: roman-j162850-750754
id: hunt-audit
title: "Hunt Audit: Clean Uncataloged Roman-Only Strong-Lens Candidate Outside Euclid/HST"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: "Independent audit confirms Roman J162850.04+750754.6 is uncataloged in SIMBAD, lenscat, and Euclid Q1/DR1 ECLIPSE, lies outside Euclid sky, and has consistent SIE scales, though spectroscopy is still needed to exclude a spiral arm or ring."
evidence:
  - label: "Prior art (lenses)"
    value: "CLEAR: 0 matches in SIMBAD (30\"), lenscat (32,838 rows, 60\"), Euclid Q1 SLDE (2,584 rows), and Euclid DR1 ECLIPSE (26,662 rows)"
  - label: "Euclid / Gaia / SDSS"
    value: "0 Euclid Q1/DR1 MER sources (outside Euclid footprint); 0 Gaia DR4 sources (6\"); 0 SDSS DR18 spectra (20\")"
  - label: "Physics check (LCDM)"
    value: "theta_E = 0.7975\" at z_L = 0.844 -> R_E = 6.09 kpc, sigma_SIE = 251-311 km/s, M_E = 2.80-4.29e11 Msun (z_S = 1.35-2.0)"
  - label: "Hunt fit & verdict"
    value: "Strong fit to strong-lenses-roman; viable Grade-A Roman-only candidate pending spectroscopy (Tier A)"
---

## Findings

**Prior art & archive coverage:** Independent live queries confirm no prior strong-lens listing or space-imaging coverage outside Roman:
- **SIMBAD TAP (30"):** 0 hits.
- **Strong-lens master catalogs (60"):** 0 matches in `lenscat` (32,838 entries), 0 matches in the Euclid Q1 Strong Lensing Discovery Engine catalog (`Zenodo 15025832`, 2,584 entries), and 0 matches in the Euclid DR1 ECLIPSE catalog (`Zenodo 19654904`, 26,662 entries).
- **Space & spectroscopic archives:** 0 sources in ESA Euclid Q1 or DR1 (`mer_catalogue_deep_survey` / `mer_catalogue_wide_survey`), confirming the target sits on virgin non-Euclid sky; 0 Gaia DR4 sources within 6"; 0 SDSS DR18 spectra within 20".
- **Internal Skydex overlap:** `roman-1020-lens-search-null` (w172) independently flagged this galaxy (`score = 116.9`) but graded it C and explicitly credits `roman-j162850-750754` as the prior discovery.

**Physics & morphology audit:**
- Independent flat $\Lambda$CDM ($H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_m = 0.3$) calculations exactly reproduce the claimed lensing scales for $\theta_E = 0.7975''$: at $z_L = 0.844$, $R_E = 6.09\text{ kpc}$, $\sigma_{\rm SIE} = 310.5$, $287.8$, and $251.0\text{ km s}^{-1}$, and $M_E(<R_E) = 4.29$, $3.69$, and $2.80 \times 10^{11}\,M_\odot$ for $z_S = 1.35$, $1.50$, and $2.00$ (at $z_L = 0.768$, $R_E = 5.90\text{ kpc}$ and $\sigma_{\rm SIE} = 286.1\text{ km s}^{-1}$ for $z_S = 1.35$). These values are physically plausible for an $F158 = 18.74$ AB early-type deflector ($n = 4.94$).
- The pixel-level model selection ($\Delta\mathrm{BIC}_{\rm eff} = +658\text{ to }+957$ for 13-parameter SIE+shear over 37–46-parameter clumpy unlensed ring/spiral models), tight mass–light alignment ($|\Delta r| = 0.028''$, $|\Delta\mathrm{PA}| = 4.6^\circ$), and dual single-exposure `F106` detections (`S/N = 16–30`) provide strong quantitative support.
- **Remaining caveats:** Visually (`roman_rgb.webp`, `roman_arc_residual.webp`), the blue emission wraps continuously over $\sim 270^\circ$ from NE through W to S, and the deflector's two-component fit includes an outer disk-like profile ($n = 1.95$, $R_e = 1.78''$) alongside a relatively blue Legacy `g - r = 1.13`. As the author transparently notes, the unlensed arm+segment model matches the NE counter-arc sector alone ($\chi^2 = 893$ vs $821\text{–}1,286$) and knot achromaticity requires a 5% subtraction-systematic allowance ($p < 10^{-4}$ statistical only). Spectroscopy measuring $z_{\rm arc} > z_L$ remains essential for confirmation.

**Hunt fit & verdict:** Exact fit to `strong-lenses-roman` (clean galaxy-scale arc + counter-arc candidate in virgin Roman imaging outside Euclid and HST catalogs). **Verdict: Strong, uncataloged Roman strong-lens candidate (Tier A).**
