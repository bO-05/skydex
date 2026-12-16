---
parent: roman-wfi-lens-candidates-hendrik
id: hunt-audit
title: "Hunt Audit: Lead Candidate 1062_A Is Known Euclid Q1 Grade-A Lens; 1020_A Has 5-Sigma Velocity-Dispersion Tension"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: "Lead candidate 1062_A is already published in Euclid Q1 SLDE as Grade-A lens EUCL J035542.18-485723.75 (PyAutoLens theta_E = 1.239\"), failing Hunt A novelty. Uncataloged 1020_A's 3.5\" red arc exceeds its SDSS velDisp = 261.5 +/- 29.2 km/s by 5-8 sigma."
evidence:
  - label: "1062_A prior art"
    value: "KNOWN EUCLID Q1 GRADE-A LENS: 102020532_NEG589257492489565961 / EUCL J035542.18-485723.75 (0.01\" match, expert_score = 2.911, PyAutoLens theta_E = 1.239\" +0.007/-0.005\")"
  - label: "1020_A prior art"
    value: "CLEAR: 0 matches in SIMBAD (30\"), lenscat (60\"), Euclid Q1/DR1 ECLIPSE, or MAST HST/JWST (Roman WFI + TESS only)"
  - label: "1020_A SDSS DR18"
    value: "SpecObj 6526876499827775488: z = 0.41903 +/- 0.00010, velDisp = 261.5 +/- 29.2 km/s -> isolated SIS theta_E = 1.01-1.47\" vs observed 3.5\" arc (4.9-7.8 sigma tension)"
  - label: "Hunt fit & verdict"
    value: "Fails strong-lenses-roman on lead target (known Euclid Q1 lens); 1020_A alone is a weak unmodeled red single-arc/shell candidate (Tier D)"
---

## Findings

**1. Lead candidate `1062_A` (`RA 58.92575, Dec -48.95660`) — ALREADY PUBLISHED IN EUCLID Q1:**
- `1062_A` falls inside Euclid Deep Field South (verified in ESA Euclid TAP `q1.mer_catalogue`, `dr1.mer_catalogue_deep_survey`, and `dr1.mer_catalogue_wide_survey`).
- Direct cross-match against the official **Euclid Q1 Strong Lensing Discovery Engine** catalog (Walmsley et al. 2025/2026, *A&A* 711, A26; `Zenodo 10.5281/zenodo.15025832`, `q1_discovery_engine_lens_catalog.csv`) returns a **`0.01"` exact match**:
  - `id_str = 102020532_NEG589257492489565961` (`object_id = -589257492489565961`, `EUCL J035542.18-485723.75`), **`grade = A`**, **`expert_score = 2.911 / 3.0`** (also listed as Grade AA in Euclid Q1 AgileLens).
  - It was already forward-modeled with PyAutoLens in Euclid Q1 (`modeling_lens_mass.csv`, row 53), yielding **`einstein_radius_effective_median_pdf = 1.239"` (`+0.007/-0.005"`**, matching the submission's `r ≈ 1.2"`).
- While the Roman WFI data independently confirm a textbook Einstein ring, `strong-lenses-roman` explicitly requires candidates **"outside existing Euclid and HST lens catalogs"**. `1062_A` is therefore disqualified as a new hunt discovery (missed during the author's check because `lenscat` v1.1.3 did not yet include Euclid Q1).

**2. Second candidate `1020_A` (`RA 141.13832, Dec +26.75652`) — Uncataloged, but strong velocity-dispersion & tidal-shell tension:**
- **Prior art:** CLEAR — 0 hits in SIMBAD (30"), `lenscat` (60"), Euclid Q1 SLDE, Euclid DR1 ECLIPSE, or Euclid Q1/DR1 MER; MAST CAOM shows Roman WFI (7 bands) and TESS only (0 HST/JWST).
- **SDSS DR18 spectroscopy & lensing mass check:** Live query of SDSS DR18 `SpecObj` (`6526876499827775488`, `SDSS J092433.17+264523.2`) confirms $z_{\rm spec} = 0.41903 \pm 0.00010$ (`zWarning = 0`, $r = 19.42$, $g - r = 1.73$) and provides a measured stellar velocity dispersion of **$\sigma_* = 261.5 \pm 29.2\text{ km s}^{-1}$**.
- For an isolated SIS deflector at $z_L = 0.419$ with $\sigma_* = 261.5 \pm 29.2\text{ km s}^{-1}$, flat $\Lambda$CDM ($H_0 = 70$, $\Omega_m = 0.3$) predicts an Einstein radius of only **$\theta_E = 1.01'' \pm 0.22''$** ($z_S = 1.0$) to **$1.47'' \pm 0.33''$** ($z_S = 3.0$). Producing a tangential arc at **$r = 3.5''$ ($19.3\text{ kpc}$)** requires $\sigma_{\rm SIE} = 404\text{–}488\text{ km s}^{-1}$ and $M_E = 2.30\text{–}3.36 \times 10^{12}\,M_\odot$ — **$4.9\sigma\text{–}7.8\sigma$ above the galaxy's measured $\sigma_*$** ($\sim 5\times$ more mass than the galaxy itself).
- Yet SDSS DR18 lists **zero** other spectroscopic galaxies near $z \approx 0.42$ within 2' (the nearest spectroscopic neighbors are at $z = 0.794\text{–}0.800$, $1.2'\text{–}1.5'$ away). Combined with the arc's red color (undetected in `F062` in both visits), the lack of a secure counter-image, and the absence of a lens model, a **red stellar tidal shell** around an isolated elliptical remains a strong alternative.

**Hunt fit & verdict:** The lead Grade-A candidate (`1062_A`) is an already-published Euclid Q1 strong lens (explicitly outside `strong-lenses-roman` scope), leaving only the weak, unmodeled single-arc/tidal-shell candidate `1020_A`. **Verdict: Fails Hunt A novelty on lead candidate; remaining candidate `1020_A` is weak without group/spectroscopic support (Tier D).**
