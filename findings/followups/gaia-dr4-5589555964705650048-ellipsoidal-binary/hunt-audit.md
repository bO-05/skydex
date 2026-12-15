---
parent: gaia-dr4-5589555964705650048-ellipsoidal-binary
id: hunt-audit
title: "Hunt audit: raw Gaia DR4 RVs lift K1 to 130 km/s (M2_min = 1.30 Msun), but dark remnant nature stays open"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: "2026-12-14"
summary: "Raw Gaia DR4 CDN RVs and G/BP/RP photometry confirm an achromatic ellipsoidal wave (A2_G = 5.53 ppt) and clean 130 km/s SB1 orbit (f(M) = 0.356 Msun, M2_min = 1.30 Msun), but WD/MS impostors remain open and Gaia DR4 already published both periods."
evidence:
  - label: Prior art
    value: "Gaia DR4 already publishes SB1 orbit (nss_two_body_orbit: P = 1.56090 d, K1 = 120.0 km/s), m2_lower = 1.074 Msun (nss_masses), and P_phot = 0.78087 d (vari_rotation_modulation); 0 SIMBAD hits"
  - label: Raw Gaia DR4 epoch RVs (CDN, n = 48)
    value: "40/48 rv_validity_flag = True; 8 invalid incl. 4 noise spikes (-341 to +755 km/s); clean subset (p_out < 0.3, n = 29) gives P = 1.560929 +/- 0.000013 d, K1 = 130.0 +/- 3.1 km/s, RMS = 11.3 km/s, f(M) = 0.356 Msun"
  - label: Raw Gaia DR4 EpochPhotometry (CDN)
    value: "Unblended A2: G = 6.00 +/- 0.39 mmag (5.53 +/- 0.36 ppt, n = 92), BP = 5.91 +/- 0.68 ppt (n = 88), RP = 6.13 +/- 0.50 ppt (n = 86); achromatic, matching TESS 5.6 ppt"
  - label: Companion mass & activity diagnostics
    value: "M2_min = 1.30 Msun (i = 90 deg, M1 = 1.187 Msun); matching A2_G = 5.53 ppt for R1 = 1.40 Rsun implies i ~ 46-50 deg (M2 ~ 1.5-2.1 Msun); ap_emission Ca II activityindex = 0.0513 +/- 0.0027 (19 sigma), ew_espels_halpha = +0.176 +/- 0.015 nm"
  - label: Hunt-fit verdict
    value: "OPEN CANDIDATE (Tier C for ellipsoidal-compact-companions hunt): legitimate WD/NS spectroscopic follow-up lead, but unconfirmed dark compact companion and modest novelty beyond Gaia DR4 tables"
---

## Findings

### Prior art & catalog status
- Live queries to ESA Gaia DR4 TAP and SIMBAD confirm zero SIMBAD entries within 20 arcsec and no prior literature claim of a compact companion or TESS ellipsoidal confirmation.
- However, Gaia DR4 itself already publishes all underlying orbital and photometric detections: `gaiadr4.nss_two_body_orbit` lists the SB1 orbit (`P = 1.5608999 +/- 0.0000199 d`, `K1 = 119.99 +/- 4.67 km/s`, `e = 0.036 +/- 0.040`, `f(M) = 0.2788 Msun`, `34/46` transits), `gaiadr4.nss_masses` lists `m1 = 1.187 [1.133, 1.228] Msun` and `m2_lower = 1.074 Msun`, and `gaiadr4.vari_rotation_modulation` lists `best_rotation_period = 0.78087 +/- 0.00055 d` alongside `rv_period = 1.56093 +/- 0.00447 d`. The parent entry accurately credits these Gaia tables.

### Independent raw Gaia DR4 CDN audit
Because the parent submission did not refit the per-epoch Gaia RVs and the earlier TESS follow-up (`paradigma-candidates-check`) only checked TESS minimum timing, we streamed the raw Gaia DR4 public CDN Parquets (`region=92302`) for both `RvsEpochParametersSingle` (`n = 48`) and `EpochPhotometry` (`n = 93`):

- **Unblended Gaia DR4 `G/BP/RP` photometry confirms an achromatic ellipsoidal wave:** Folding raw Gaia epoch photometry (which completely resolves out the 22.5 arcsec neighbor blended in TESS) on `P = 1.5609476 d` yields `A2_G = 6.00 +/- 0.39 mmag` (`5.53 +/- 0.36 ppt`, `n = 92`, phase offset `-8.8 deg`), `A2_BP = 6.41 +/- 0.73 mmag` (`5.91 +/- 0.68 ppt`, `n = 88`), and `A2_RP = 6.66 +/- 0.54 mmag` (`6.13 +/- 0.50 ppt`, `n = 86`). This independently confirms the parent's `~5.6 ppt` dilution-corrected TESS amplitude and shows an achromatic `BP/RP` ratio (`0.96 +/- 0.14`) consistent with tidal distortion rather than cool spots alone.
- **Raw Gaia DR4 epoch RVs resolve the `1095 km/s` outlier warning and lift `K1` to `130 km/s`:** Of the `48` raw RVS epochs, `8` have `rv_validity_flag = False` (including all four extreme velocity spikes at `-340.6`, `+346.1`, `+691.5`, and `+754.7 km/s` responsible for the `1095 km/s` total range in `all_source_rvs`). Fitting a circular orbit to the `29` clean transits (`rv_validity_flag = True`, `rv_outlier_probability < 0.3`) gives **`P = 1.5609287 +/- 0.0000133 d`** (`1.4 sigma` from TESS), **`K1 = 130.02 +/- 3.12 km/s`**, `gamma = +56.13 km/s`, `RMS = 11.28 km/s` (`reduced chi2 = 1.79`), raising the mass function from `0.279` to **`f(M) = 0.356 +/- 0.026 Msun`**. Filtering to `p_out < 0.2` (`n = 25`) gives virtually identical results (`K1 = 129.56 +/- 3.38 km/s`, `RMS = 10.91 km/s`). The 11 rejected/high-`p_out` transits occur mostly at low per-transit S/N (`1.37-2.37`) and do not trace a coherent antiphase SB2 track (`1/11` within `35 km/s` of an equal-mass secondary curve).
- **Photospheric SED and luminosity constraints:** Gaia DR4 gives `parallax = 1.2409 +/- 0.0069 mas` (`d = 805.8 pc`), `M_G = 3.45` (`A_G = 0.263`), `(BP-RP)_0 = 0.643`, `Teff_gspphot = 6297 K`, `R_FLAME = 1.396 Rsun`, `L_FLAME = 2.74 Lsun`, and `M_FLAME = 1.187 Msun`. 2MASS (`J = 12.271, H = 12.002, Ks = 11.916`, `AAA`) and AllWISE (`W1 = 11.883, W2 = 11.904`) show purely photospheric colors (`J - Ks = 0.355`, `W1 - W2 = -0.021`) with no mid-IR excess.
- **Impostor & companion-mass diagnostics:**
  1. For `M1 = 1.187 Msun` and `K1 = 130.0 km/s` (`f(M) = 0.356 Msun`), the edge-on minimum companion mass is **`M2_min = 1.30 Msun`** (`1.15 Msun` using Gaia's `K1 = 120.0 km/s`), still below the `~1.4 Msun` neutron-star threshold.
  2. Intriguingly, for a single `R1 = 1.396 Rsun` primary (`R1 / a ~ 0.18`), Morris & Naftilan ellipsoidal scaling predicts `A2 = 8.47 ppt` at `i = 90 deg` (`8 sigma` above the unblended Gaia `5.53 +/- 0.36 ppt`), and lack of eclipses (`< 0.23 ppt` in TESS) excludes `i > 70 deg` for any main-sequence companion. Matching `A2_G = 5.53 ppt` with `R1 = 1.40 Rsun` implies `i ~ 46-50 deg` (`M2 ~ 1.5-2.1 Msun`), where an ordinary MS star (`L >= 4-20 Lsun`) would strongly exceed the observed `L = 2.74 Lsun`.
  3. **However, non-compact impostors are not excluded without optical spectroscopy:** A massive white dwarf (`1.15-1.35 Msun` at `i ~ 70-80 deg`, with slight spot/limb-darkening adjustments) or a stripped subgiant (`M1 = 0.6-0.9 Msun`, reducing `M2_min` to `0.95-1.13 Msun`) orbited by an ordinary G/F dwarf remain viable. Furthermore, `gaiadr4.ap_emission` detects `19 sigma` chromospheric Ca II IRT activity (`activityindex = 0.0513 +/- 0.0027`), `ap_xp` shows `ew_espels_halpha = +0.176 +/- 0.015 nm`, and `all_source_rvs` reports `rv_mean_ccf_max_robust = 0.104` with failed `vbroad` and `[M/H]_gspspec = -2.54` (`flags = 999...`) — signatures of rapid synchronous rotation (`v_sync ~ 45 km/s`), magnetic activity, and/or unmodeled SB2 line blending.

### Hunt-fit verdict
- **Verdict: OPEN CANDIDATE (not a confirmed NS/BH hunt win).** Our raw Gaia DR4 RV and `G/BP/RP` audit actually makes `Gaia DR4 5589555964705650048` a more credible spectroscopic follow-up lead for a massive WD or NS than the catalog-only values suggested, but (i) Gaia DR4 already published both the SB1 orbit and `0.78 d` photometric period, (ii) `f(M) = 0.28-0.36 Msun` does not dynamically require a neutron star or black hole, and (iii) optical spectroscopy is still required to test for SB2 lines or a stripped primary.
