---
parent: euclid-dr1-des-j0248-3955-dspl
id: hunt-audit
title: "Hunt Audit: Independently Verified Euclid DR1 2D Slitless Confirmation of S2 at z = 2.230 on Known DSPL Candidate DES J0248-3955"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: "Euclid DR1 TAP and ECLIPSE audits confirm DES J0248-3955 (EUCL-DR1-L002027) is a known candidate DSPL unmodeled in ECLIPSE-D, S2.1-S2.4 are widely separated (9.7-16.8\") for NISP grisms, and Planck18 eta_GR = 0.6725 matches Urcelay+2025."
evidence:
  - label: "Prior art & ECLIPSE-D"
    value: "Known DES lens (Jacobs+2019; Urcelay+2025 z_BGG=0.685, z_S1=1.2722) & ECLIPSE Grade-A EUCL-DR1-L002027, but ECLIPSE-D has DR1_nofit (phz=-99, no z_S2 published)"
  - label: "Euclid DR1 MER sep"
    value: "Wide group quad: S2.1-S2.4 pairwise separations 9.66\"-16.83\" (32-56 NISP px); consistent VIS=23.03-23.67, H=21.61-22.59 (VIS-H = 1.08-1.54)"
  - label: "Euclid DR1 SPE audit"
    value: "Only 4 of 19 SPE objects within 15\" sit at z=2.2299-2.2302 (prob=0.989-1.000, low pipeline rel=0.122-0.154); [O III] 5008 SNR=75.6 (S2.4), 66.4 (S2.1), 35.3 (S2.3); S2.2 missing from auto line-fit table"
  - label: "Cosmology & hunt fit"
    value: "Planck18 eta_GR = 0.6725 (0.6690 at z_L=0.69), 0.7 sigma from Urcelay+2025 (0.63+/-0.06); high-value spectroscopic confirmation of a known DSPL candidate (Tier A)"
---

## Findings

**Prior art & novelty boundaries:**
- **Known DSPL candidate (not a new lens discovery):** `DES J0248-3955` was discovered in DES by Jacobs et al. (2019b, *ApJS* 243, 17; matched at `0.25"` in `lenscat` and `0.3"` in SIMBAD `Le?`), modeled as a candidate compact-group double-source-plane lens (DSPL) with VLT/X-shooter redshifts $z_{\rm BGG} = 0.685$ and $z_{S1} = 1.2722$ by Urcelay et al. (2025, *A&A* 694, A35), and listed as Grade-A **`EUCL-DR1-L002027`** (`Expert_Score = 3.000`, `large_system_warning = True`) in Euclid DR1 ECLIPSE (`Zenodo 19654904`, `ECLIPSE_object_catalogue.csv`).
- **Genuine spectroscopic gap closed:** Direct inspection of Euclid's own `ECLIPSE_D_dr1_redshifts_and_physical_properties.zip` (`eclipse_dr1_catalogue_key_v20261103.csv`) confirms this system was flagged **`DR1_nofit_EUCL-DR1-L002027`** (`eclipse_median_phz = -99.0`, `lens_model_success = False`, `not_fitted_reason = "lens model, multiband lens-light fits never converged"`), and neither Urcelay et al. (2025) nor ECLIPSE published a spectroscopic redshift for the outer source plane $S_2$.

**Independent ESA Euclid DR1 TAP & slitless-grism audit:**
- **Spatial separability in NISP slitless grisms:** Direct query of `dr1.mer_catalogue_wide_survey` confirms that `S2.1–S2.4` are **not** a compact $1.5''\text{–}2''$ blend: this is a wide galaxy-group quad with pairwise sky separations of **`9.66"` (`S2.1–S2.2`), `10.34"` (`S2.1–S2.4`), `11.84"` (`S2.2–S2.3`), `12.98"` (`S2.4–S2.3`), `14.62"` (`S2.4–S2.2`), and `16.83"` (`S2.1–S2.3`)** — corresponding to **32–56 NISP pixels** (`0.3"/px`). All four images share consistent photometry (`VIS = 23.03–23.67`, `H = 21.61–22.59`, `VIS - H = 1.08–1.54`) whose flux hierarchy matches the reported 2D `[O III]` detection strengths.
- **Euclid DR1 SPE verification:** Among all 19 rank-0 galaxy entries in `dr1.spectro_z_spe_galaxy_candidates_wide_survey` within `15"` of the lens center, **only** `S2.1–S2.4` lie at $z = 2.22990\text{–}2.23022$ (`spe_z_prob = 0.9888–0.9999`), all carrying low automated pipeline reliability (`spe_z_rel = 0.1224–0.1544`, below standard Euclid cosmological cuts because H$\alpha$ falls outside the Red Grism bandpass). Live `dr1.spectro_line_features_spe_line_features_wide_survey` queries independently recover `[O III] 5008` (`16175.4–16178.1 Å`, corresponding to $z = 2.2300$) at `SNR = 75.6` (`S2.4`), `66.4` (`S2.1`), and `35.3` (`S2.3`), whereas `S2.2` (`-420404586399320181`) is absent from the automated `SNR > 2` `[O III]` line-fit table (consistent with the masked 0th-order contaminant in exposure `25260`).
- **Value added beyond the raw SPE catalog:** Because automated Euclid SPE assigned low `REL` ($\le 0.15$) and dropped `S2.2` from Gaussian line fitting, the author's custom all-8-exposure 2D `SIR_SCIENCE_FRAME` VIS-template forward modeling (with opposing `RGS000`/`RGS180` grisms, bright-star trace masking, explicit `NE–E` $475\text{ Å}$ H$\beta$ cross-talk diagnosis, and 20 simultaneous competing field lines recovering `S2.1–S2.4` at $\sqrt{\Delta\chi^2} = 17.6\text{–}33.5$ zero-shift and $19.8\text{–}44.5$ shared-shift, plus `[O III] 5008/4960 = 3.133 ± 0.174`) is genuinely necessary and scientifically rigorous.

**Independent cosmology check:**
- Flat Planck 2018 cosmology ($H_0 = 67.4\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_m = 0.315$) for $z_L = 0.685$, $z_{S1} = 1.2722$, $z_{S2} = 2.2300$ yields $\eta_{\rm GR} = (D_{L,S1} D_{S2}) / (D_{S1} D_{L,S2}) = 0.6725$ ($0.6690$ for $z_L = 0.69$; range $0.6398\text{–}0.6967$ over $z_L = 0.69 \pm 0.04$), matching the finding's `0.6727` (`0.6691`) and sitting within $0.7\sigma$ of Urcelay et al.'s geometric single-plane estimate ($\eta_{\rm SIE} = 0.63 \pm 0.06$, $z_{S2} \lesssim 2.7$).

**Hunt fit & verdict:** While `DES J0248-3955` is a previously known candidate DSPL rather than a brand-new lens discovery (tempering pure discovery novelty for `einstein-spirals-multiply-lensed`), confirming the second source plane across all four quad images moves a rare compound lens from unconfirmed candidate into the ~20-known spectroscopically verified DSPL population with unusually thorough 2D slitless verification. **Verdict: Rigorous, verified spectroscopic confirmation of a known candidate DSPL (Tier A).**
