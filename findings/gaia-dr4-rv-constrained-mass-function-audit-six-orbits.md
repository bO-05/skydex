---
id: gaia-dr4-rv-constrained-mass-function-audit-six-orbits
name: HD 74156 c
batch_count: 6
short_description: "Mass-function audit of 546 Gaia DR4 rv_constrained solutions and six corrected raw-epoch 3D exoplanet orbits"
claim: "A catalog-wide audit of all 546 rows (475 hosts) in ESA Gaia DR4's rv_constrained_single_systems table uncovers widespread violations of the radial-velocity mass-function identity a0,RV = a0 sin(i): 369/546 rows (67.6%) deviate by >30% and 105/546 (19.2%) report unphysical a0,RV > 1.05 a0 (sin i > 1), alongside 166/546 (30.4%) with zeroed RV ephemerides. Independent 1D along-scan modeling of raw Gaia DR4 EPOCH_ASTROMETRY with clean literature RV Msini values corrects six high-significance exoplanet 3D orbits (HD 74156 c, HIP 56640 b, HD 129445 b, GJ 463 b, HD 108202 b, HD 106270 b; dBIC = +29.0 to +211.6, cos_FoV = 0.915-0.993, p_null <= 0.001, 3/3 blind controls, 0/12 matched field-star false positives), removing up to 24-35 deg inclination biases, a +58% mass underestimate on HIP 56640 b, an omitted +7.3-BIC outer acceleration on HD 129445 b, and a 10x error inflation on GJ 463 b."
claim_type: reanalysis
kind: astrometric-exoplanet-orbit-audit
moving: false
hunt: gaia-dr4-known-exoplanet-astrometry

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-rv-constrained-mass-function-audit-six-orbits/figure.webp"
  figure_caption: "Four-panel audit of ESA Gaia DR4 rv_constrained_single_systems and raw along-scan 3D orbital corrections. (A) Physical RV mass-function test a0*sin(i) vs ingested a0,RV across all 546 table rows showing 369 mismatches (>30%) and 105 unphysical sin(i) > 1 entries, with six corrected systems marked. (B) Corrected 3D inclinations and true masses vs ESA DR4 and pre-DR4 HGCA literature. (C) Raw FoV1/FoV2 along-scan residuals vs 3D orbit models for GJ 463 b, HD 74156 c, and HIP 56640 b. (D) Independent FoV1/FoV2 alignment vs dBIC cleanly separating all six Gold corrections and three blind positive controls from flagged systems and 12/12 matched-magnitude field nulls."

coords:
  ra_deg: 130.604795
  dec_deg: 4.577122
  epoch_mjd: 57936.375

identifiers:
  - "HD 74156 c"
  - "Gaia DR4 582221750852254080"
  - "HIP 56640 b"
  - "Gaia DR4 5386076013538356992"
  - "HD 129445 b"
  - "Gaia DR4 5800013451037514496"
  - "GJ 463 b"
  - "Gaia DR4 1584088431025057792"
  - "HD 108202 b"
  - "Gaia DR4 3694842171545206656"
  - "HD 106270 b"
  - "Gaia DR4 3581292685166588672"

uat:
  - "Astrometric exoplanet detection"
  - "Exoplanet dynamics"
  - "Space astrometry"
  - "Radial velocity"

summary_rows:
  - label: catalog audit
    value: "369 / 546 mismatches"
    dim: "105/546 unphysical sin(i) > 1; 166/546 zeroed t0_rv or w_rv"
  - label: six corrected orbits
    value: "dBIC = +29.0 to +211.6"
    dim: "HD 74156 c, HIP 56640 b, HD 129445 b, GJ 463 b, HD 108202 b, HD 106270 b"
  - label: largest bias fixes
    value: "HIP 56640 b +23.7° · HD 129445 b -35°"
    dim: "HIP 56640 b true mass 4.4 → 6.94 M_J; GJ 463 b error shrunk 10×"
  - label: vetting & controls
    value: "3/3 pos · 0/12 field nulls"
    dim: "cos_FoV = 0.915–0.993, cos_H12 = 0.994–1.000, p_null <= 0.001"
  - label: 7-table census
    value: "580 / 674 in DR4 tables"
    dim: "86% of <300 pc giant planets already in 7 official DR4 tables"

reproduce:
  command: "python3 findings/code/gaia-dr4-rv-constrained-mass-function-audit-six-orbits/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-rv-constrained-mass-function-audit-six-orbits/reproduce.py"
      label: "Pure-stdlib offline verification recomputing 5p/7p/scan/step and 3D Campbell fits on all 6 Gold orbits, 3 controls, and 12 field nulls"
    - path: "findings/code/gaia-dr4-rv-constrained-mass-function-audit-six-orbits/catalog.csv"
      label: "Complete ESA comparison, corrected 3D orbital parameters, true masses, and referee vetting metrics for 6 Gold, 3 controls, and 2 flagged systems"
    - path: "findings/code/gaia-dr4-rv-constrained-mass-function-audit-six-orbits/transits.csv"
      label: "Compact Gaia DR4 transit-level along-scan astrometry (FoV, BJD, scan angle, parallax factor, AL centroid) for all 6 Gold and 3 control hosts"
    - path: "findings/code/gaia-dr4-rv-constrained-mass-function-audit-six-orbits/field_controls.csv"
      label: "12 matched-magnitude nearby field control stars verifying 0/12 false positives"
    - path: "findings/code/gaia-dr4-rv-constrained-mass-function-audit-six-orbits/esa_audit_summary.json"
      label: "Catalog-wide counts across all 546 gaiadr4.rv_constrained_single_systems rows and 250 pc 7-table completeness audit"
  data_inputs: "ESA Gaia DR4 EPOCH_ASTROMETRY (DataLink DATAMODEL_GAIA), gaiadr4.rv_constrained_single_systems, gaiadr4.nss_* / gaia_exoplanet_candidates, and NASA Exoplanet Archive ps/pscomppars"

credit:
  observed_by: "ESA Gaia (DR4 epoch astrometry) and published radial-velocity survey teams archived in the NASA Exoplanet Archive"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4 & NASA Exoplanet Archive"
  release: "Gaia DR4 (Dec 2026) & NEA ps/pscomppars (Dec 2026)"
  usage_rules: "ESA Gaia Archive and NASA Exoplanet Archive public data releases"

known_check:
  date: "2026-12-17"
  sources:
    - "All 7 Gaia DR4 orbital/exoplanet tables: nss_two_body_orbit, nss_two_body_orbit_supp, nss_multiple_orbits, gaia_exoplanet_candidates, rv_combined_orbital_solutions, rv_constrained_single_systems (546 rows / 475 hosts), rv_constrained_multiple_systems (89 hosts)"
    - "All 6 existing Skydex submissions in gaia-dr4-known-exoplanet-astrometry (including gaia-dr4-rv-constrained-ephemeris-fixes covering 16 Cyg B b and HD 134987 b)"
    - "December 2026 Gaia DR4 exoplanet arXiv preprints (2612.20585, 2612.15394, 2612.10883, 2612.06266, 2612.27197) and Zenodo records (incl. 10.5281/zenodo.25017552 / AS-033, 2026-12-09, which audited parameter-vector index shifts in Acceleration/Jerk rows and negative-mass overflows—complementary to our RV mass-function a0,RV = a0 sin i audit and six distinct corrected planets)"
  result: "0/6 corrected systems appear in prior Skydex findings or December 2026 Gaia DR4 exoplanet arXiv preprints. Prior Skydex reanalysis gaia-dr4-rv-constrained-ephemeris-fixes addressed Stassun+2017 t0_rv = w_rv = 0 rows on 16 Cyg B b and HD 134987 b; this audit identifies the broader mass-function pathology (369/546 rows violating a0,RV = a0 sin i by >30%, 105/546 unphysical sin i > 1 from HGCA Mass-as-Msini ingestion, plus omitted outer accelerations) and provides fully vetted raw-epoch 3D corrections for six distinct systems."

reported_to: "not yet"
---

## Plain-language summary

Gaia DR4 published 546 astrometric orbits for known giant exoplanets constrained by radial-velocity measurements, promising true 3D masses and inclinations. Auditing every row reveals that two-thirds violate basic orbital geometry—including 105 physically impossible solutions with $\sin i > 1$—and refitting Gaia's raw star-tracking transits fixes six giant-planet orbits by up to 35 degrees and 58% in mass.

## Introduction

Cross-matching all `681` confirmed giant exoplanets (`P = 30–8,000 d`, `M >= 0.15 M_J`, `d < 300 pc`) against all seven official Gaia DR4 orbital/exoplanet tables shows `580/674` Gaia-matched hosts (`86%`) already carry an official DR4 entry—primarily in `gaiadr4.rv_constrained_single_systems` (`546` rows, `475` hosts). Alongside index-shift bugs in Acceleration/Jerk rows (`doi:10.5281/zenodo.25017552`) and zeroed `t0_rv`/`w_rv` ephemerides, the table's ingestion of literature RV mass inputs requires a systematic physical audit.

## Methods

Across all `546` rows we tested the exact mass-function identity $a_{0,\mathrm{RV}} / (a_0 \sin i) = 1$. For affected single-star hosts (`sy_snum = 1`, `ipd_frac_multi_peak = 0`, zero bright neighbors `< 5"`), we collapsed raw Gaia DR4 `EPOCH_ASTROMETRY` (`DATAMODEL_GAIA`) CCD centroids into sigma-clipped transit means and fitted profile maximum-likelihood jitter models against 5-parameter (`X5`), 7-parameter acceleration (`X7`), scan-angle (`Xscan`), and refocus-step (`Xstep`) baselines using clean spectroscopic $M\sin i$ ephemerides enforcing $a_0 \sin i = a_{0,\mathrm{RV}}$. Every reported orbit required $\Delta\mathrm{BIC} > 20$ against all four baselines, $\cos\theta_\mathrm{FoV} > 0.90$, split-half $\cos\theta_\mathrm{H12} > 0.98$, leave-one-transit-out stability, and `0/1,000` residual-shuffle nulls ($p \le 0.001$), calibrated on `3` blind controls (`HD 22781 b`, `HD 81040 b`, `HD 164604 b`) and `12` matched-magnitude field stars (`0/12` false positives, $\Delta\mathrm{BIC}_{5\mathrm{p}} = -231.5$ to $-37.0$).

## Results

In `gaiadr4.rv_constrained_single_systems`, **`369/546` rows (`67.6%`) deviate from $a_{0,\mathrm{RV}} = a_0 \sin i$ by `>30%`**, **`105/546` (`19.2%`) report unphysical $a_{0,\mathrm{RV}} > 1.05\,a_0$ ($\sin i > 1$)**—traced to ingesting Hipparcos–Gaia true `Mass` fits (`Feng+22`, `Philipot+23`) in place of spectroscopic $M\sin i$—and `166/546` (`30.4%`) have zeroed `t0_rv` or `arg_per_rv`. Raw-epoch refitting corrects six high-significance exoplanet 3D orbits:

| Planet | ESA $i$ (deg) | ESA $a_{0,\mathrm{RV}}/(a_0\sin i)$ | Raw DR4 $i$ (deg) | True $M_2$ ($M_\mathrm{J}$) | $\Delta\mathrm{BIC}_{5\mathrm{p}/7\mathrm{p}}$ | $\cos_\mathrm{FoV}$ | Root Cause Corrected |
|---|---:|---:|---:|---:|---:|---:|---|
| **HD 74156 c** | $93.42\pm0.05$ | **1.207** | $84.9^{+2.8}_{-4.0}$ | $8.01^{+0.05}_{-0.01}$ | $+136.4/+23.2$ | 0.993 | Feng+22 `Mass` as `Msini` ($\sin i > 1$); $180^\circ$ $\omega$ flip |
| **HIP 56640 b** | $124.0^{+5.6}_{-4.4}$ | **0.709** | $147.6^{+2.7}_{-3.3}$ | $6.94^{+0.50}_{-0.53}$ | $+77.9/+25.4$ | 0.989 | Feng+22 `Mass` & noisy $\omega$; $+23.7^\circ$ & $+58\%$ mass fix |
| **HD 129445 b** | $69.6^{+3.1}_{-5.3}$ | **0.490** | $48.6^{+5.8}_{-4.8}$ ($35.0^{+3.8}_{-3.2}$*) | $2.10^{+0.20}_{-0.16}$ ($2.73^*$) | $+61.4/+63.6$ ($+70.9^*$) | 0.987 | Outdated 2010 RV + omitted $+7.3$-BIC outer acceleration |
| **GJ 463 b** | $141.0^{+13.3}_{-7.1}$ | 0.844 | $146.7^{+1.0}_{-1.0}$ | $3.01^{+0.11}_{-0.06}$ | $+211.6/+43.6$ | 0.988 | Zeroed `t0_rv = 0`; $10\times$ tighter $i$; breaks HGCA bimodality |
| **HD 108202 b** | $72.5^{+1.0}_{-0.8}$ | **1.103** | $68.0^{+5.2}_{-4.6}$ | $2.67^{+0.09}_{-0.08}$ | $+105.9/+23.1$ | 0.961 | Philipot+23 `Mass` as `Msini`; realistic uncertainty |
| **HD 106270 b** | $92.47\pm0.23$ | 0.976 | $81.5^{+4.3}_{-4.7}$ | $10.20^{+0.15}_{-0.06}$ | $+29.0/+23.9$ | 0.915 | $-10.9^\circ$ shift & $20\times$ underestimated ESA error |

*Starred `HD 129445 b` values denote the simultaneous orbit+acceleration fit ($\Delta\mathrm{BIC} = +70.9$, $p_\mathrm{prograde} = 1.000$); all six orbits also resolve pre-DR4 HGCA conflicts, including the $66^\circ$ `HD 74156 c` discrepancy and `GJ 463 b`'s prograde/retrograde bimodality ($p_\mathrm{prograde} = 0.0000$).*

## Discussion

Vetting explicitly excluded `HD 8673 b` (`sy_snum = 2` visual binary with a `0.3"` M-dwarf companion and unphysical ratio `1.306`) and `BD-210397 b` (`cos_FoV = 0.699`). Among `14` remaining clean nearby hosts absent from all seven DR4 orbital tables, we confirm no new RV-coupled planet orbits (`Kepler-1697` shows a tentative $\Delta\mathrm{BIC} = +19.9$ residual near `1,283 d`, reserved for future RV/AO follow-up). Joint RV+DR4+Hipparcos fits using clean spectroscopic $M\sin i$ priors across the remaining `363` mismatched `rv_constrained_single_systems` rows will remove systematic inclination biases across the Gaia DR4 exoplanet population.
