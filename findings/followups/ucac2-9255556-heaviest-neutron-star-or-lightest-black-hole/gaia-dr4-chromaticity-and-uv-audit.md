---
parent: ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole
id: gaia-dr4-chromaticity-and-uv-audit
title: Independent Gaia DR4 colour_factor_al refit, 4-sigma within-transit anomaly, and SkyMapper DR4 UV audit
kind: follow-up
author: Rick Barber (@barber5)
date: 2026-12-14
summary: "Independent ESA DR4 CDN refit recovers colour_factor_al, shifting P to 43-55 yr MAP (38-45 yr med, Delta ln Z=+4.3..+7.6) with a 4-sigma within-vs-between-transit tension vs 12 control giants; SkyMapper DR4 UV rules out a 2x1.15 Msun pair."
repo: https://github.com/barber5/UCAC29255556

reproduce:
  command: python3 findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/fetch_gaia_dr4.py && python3 findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/run_dynesty_exact.py
  files:
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/fetch_gaia_dr4.py
      label: Direct ESA Gaia DR4 CDN Parquet fetcher (HEALPix quaternary HTTP range requests)
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/orbit_core.py
      label: Independent joint astrometry + RV Keplerian model with Gaia DR4 colour_factor_al
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/run_dynesty_exact.py
      label: 12-model parallel dynesty (rslice) nested-sampling suite in straightened (ln P, q_peri, Tp) coordinates
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/profile_and_controls.py
      label: Period profile likelihoods (10-300 yr), 12-star DR4 control-giant benchmark, and SkyMapper UV benchmark
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/tess_and_sed_audit.py
      label: 6-sector MAST TESS QLP asteroseismology audit + 200-s BLS eclipse search + SED check
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/model_comparison_summary.csv
      label: Full 12-model nested-sampling comparison table (MAP, medians, 68%/95% intervals, logZ, RV forecasts)
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/period_profiles.csv
      label: Exact prior-free period profile likelihoods Delta chi2(P) across 10-300 yr
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/transit_residuals_with_color.csv
      label: 173 reduced ESA DR4 transits with colour_factor_al, FOV bit, and MAP AL residuals
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/control_stars_chromaticity.csv
      label: Within-transit vs transit-level chromaticity for 12 single K-giant control stars in DR4 region A2022
    - path: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/code/gaia-dr4-chromaticity-and-uv-audit/skymapper_uv_giants.csv
      label: SkyMapper DR4 u,v,g,r,i,z photometry for 15 field K giants matching g-i = 1.185 +/- 0.05
  data_inputs: "ESA Gaia DR4 public CDN (EpochAstrometryGoldenSample, GaiaSource, NssAccelerationAstro, NssEpochFlags, RvsEpochParametersSingle, ApXp, ApRvs, EpochPhotometry, SpuriousSignal; region A2022), SkyMapper DR4 TAP, MAST TESS HLSP QLP (Sectors 10, 11, 37, 99, 100, 101), IRSA 2MASS/AllWISE, Fink LSST broker, MAST Roman CAOM, HEASARC X-ray TAP, plus archival positions & Analysis-A host grid from Zenodo 25174910."

images:
  figure: findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/assets/gaia-dr4-chromaticity-and-uv-audit/fig1_residuals_vs_color.webp
  figure_caption: "Recovered ESA Gaia DR4 colour_factor_al diagnostics: (A) baseline AL transit residuals vs colour_factor_al across both FOVs (r=-0.370, p=5.4e-7), (B) orbit-free within-transit CCD check (+0.00031 +/- 0.00093 um^-1, 4.0-sigma tension), and (C) 12 single K-giant control stars in DR4 region A2022."

evidence:
  - label: Raw DR4 parity & calibration
    value: "ESA DR4 CDN EpochAstrometryGoldenSample matches Zenodo v5 CSVs exactly (max |diff|=0.0 across 1,960 CCDs & 82 RVs) and supplies missing colour_factor_al; JerkColour sign verified to 6 digits (nu_eff=1.42502 vs ESA 1.42496 +/- 0.00070 um^-1)"
  - label: Baseline replication (no colour)
    value: "P = 34.1 (+19.8/-8.6) yr (95%: 21.1-108.5), M2 = 2.338 (+0.272/-0.220) Msun (95%: 1.94-2.91), MAP P = 32.5 yr; blind Gaia-only 2012 RV = -71.37 (+2.09/-2.39) km/s vs RAVE -70.65 +/- 1.75 km/s"
  - label: Colour-term period & mass shift
    value: "Transit free C_AL: MAP P = 55.1 yr, med P = 45.0 (+33.6/-14.6) yr, M2 = 2.445 (2.01-3.01) Msun, Delta ln Z = +6.63 +/- 0.20 (BF 760:1); 1,527-CCD free C_AL: MAP P = 45.4 yr, med P = 41.1 yr, M2 = 2.408 Msun, Delta ln Z = +4.27; fixed ESA JerkColour: MAP P = 42.5 yr, med P = 37.8 yr, Delta ln Z = +7.56"
  - label: Within-vs-between-transit anomaly
    value: "Orbit-free within-transit CCD slope = +0.00031 +/- 0.00093 um^-1 (+0.33 sigma) vs transit-level +0.00611 +/- 0.00110 um^-1 (4.0-sigma tension); 12 single K-giant controls in DR4 region A2022 follow 1:1 (mean diff +0.26 sigma, max +2.25 sigma, median s_AL=1.07)"
  - label: Free-kappa & FLAME host mass
    value: "Full Bayesian free kappa = 0.936 (+0.116/-0.105) (95%: 0.746-1.163) with colour; non-seismic Gaia DR4 FLAME host (1.57 +/- 0.12 Msun) + colour gives M2 = 2.879 (+0.309/-0.260) Msun (P(>2.5)=93.8%)"
  - label: SkyMapper DR4 UV test (2x1.15 Msun)
    value: "u=15.603 +/- 0.012, v=15.144 +/- 0.011, g=12.601 +/- 0.010, i=11.416 +/- 0.012; u-g=3.003 (53rd pct) and v-g=2.544 (47th pct) vs 15 matching field K giants (med u-g=3.003 +/- 0.112) — zero UV excess; 2x1.15 Msun F8V/turn-off pair shifts u-g by -0.28 to -0.40 mag (>2.5-3.6 sigma tension)"
  - label: TESS BLS & external archives
    value: "TESS 200-s (S99-101, 81 d) BLS finds 0 eclipses >1,566 ppm (10 sigma) over P=0.4-25 d; DR4 RvsEpochParametersDouble=0 rows, vbroad=9.94 km/s (field med 9.73), IPD phase=108.3 deg (scan-law med 117.7 deg); AllWISE W1-W2=-0.127; 0 Fink LSST alerts (30'), 0 Roman WFI exposures (MAST), 0 HEASARC ROSAT/XMM/Chandra detections (6')"
---

## Summary

We independently replicated the joint Gaia DR4 + RAVE orbit of UCAC2 9255556 from scratch (without running any code from the author's archive), directly recovered ESA Gaia DR4's missing along-scan chromaticity calibration column (`colour_factor_al`) from ESA's official DR4 CDN, tested how the colour term shifts the orbital period and companion mass, uncovered a $4.0\sigma$ within-transit vs. between-transit chromaticity discrepancy relative to 12 local single K-giant controls, and audited faint stellar-multiple alternatives with SkyMapper DR4 near-UV photometry, TESS 200-s eclipse searches, and multi-survey checks.

**Bottom line:** The baseline orbit and $\sim 2.34\,M_\odot$ unseen companion mass replicate cleanly to $0.005\,M_\odot$ and $0.2\text{ yr}$. Including Gaia DR4's `colour_factor_al` improves the fit decisively ($\Delta\ln Z = +4.3$ to $+7.6$) and lengthens both the profile best-fit period ($32.5 \to 42.5\text{–}55.1\text{ yr}$) and posterior median ($34.1 \to 37.8\text{–}45.0\text{ yr}$), while flattening the upper period tail ($\Delta\chi^2(300\text{ yr}): 4.13 \to 1.61$). SkyMapper DR4 near-UV photometry strongly disfavours a pair of $1.15\,M_\odot$ main-sequence/turn-off stars, while cooler K-dwarf triples ($\lesssim 0.8\,M_\odot$ each) and cool white-dwarf pairs remain viable pending multi-epoch high-resolution optical spectroscopy.

---

## 1. Recovery of ESA Gaia DR4 `colour_factor_al` & Period Shift

Mathur's Zenodo v5 `raw_epoch_astrometry.csv` omits `colour_factor_al`. Direct HTTP range queries of ESA's official Gaia DR4 CDN (`Golden_sample/EpochAstrometryGoldenSample`, HEALPix region `A2022`) recover all 196 transits (1,960 CCD rows; 1,527 after standard AGIS + $5\sigma$ transit cuts in 173 transits) and 82 RVs (`RvsEpochParametersSingle`) with bit-for-bit parity ($\max|\Delta| = 0.0$) plus per-CCD `colour_factor_al` ($C_{\mathrm{AL}}$, units $\mathrm{mas}\,\mu\mathrm{m}$). Reproducing ESA's published 10-parameter `NssAccelerationAstro` (`JerkColour`) solution directly from the 1,533 AGIS CCDs proves the exact sign convention:

$$w_{\mathrm{AL},j} = \Delta\alpha_j^*\sin\psi_j + \Delta\delta_j\cos\psi_j + \varpi f_j - \Delta\nu_{\mathrm{eff}}\,C_{\mathrm{AL},j}, \qquad \Delta\nu_{\mathrm{eff}} \equiv \hat{\nu}_{\mathrm{eff}} - \nu_{\mathrm{eff,used}},$$

recovering $\hat{\nu}_{\mathrm{eff}} = 1.42502 \pm 0.00070\,\mu\mathrm{m}^{-1}$ ($\Delta\chi^2 = 13.46$, $3.67\sigma$) against ESA's published `pseudocolour` $= 1.42496 \pm 0.00070\,\mu\mathrm{m}^{-1}$.

Running 12 independent `dynesty` (`rslice`, ESS $7{,}000\text{–}10{,}400$) models in straightened coordinates $(\ln P,\, q_{\mathrm{peri}} = (1-e)P^{2/3},\, T_p)$ with exact uniform-phase Jacobian $-\tfrac{5}{3}\ln P$ and Analysis-A host reweighting separates profile best fits (MAP) from posterior medians:

| Model (identical priors & sampler) | Profile Best-Fit $P$ (yr) | HP Sample $P$ (yr) | Posterior Median $P$ (68%; 95%) (yr) | Posterior Median $M_2$ (95%; $3\sigma$ floor) ($M_\odot$) | $\Delta\ln Z$ vs. no-colour |
|---|---:|---:|---|---|---:|
| Baseline (173 transits, no colour) | 32.5 | 31.8 | **34.1** (25.5–53.9; 21.1–108.5) | **2.338** (1.94–2.91; 1.79) | ref ($\ln Z=94.42$) |
| + Transit-level free $C_{\mathrm{AL}}$ | **55.1** | 41.0 | **45.0** (30.4–78.6; 24.5–166.8) | **2.445** (2.01–3.01; 1.82) | **$+6.63 \pm 0.20$** |
| + Fixed ESA `JerkColour` ($+0.00251$) | **42.5** | 33.1 | **37.8** (27.2–62.3; 22.0–127.6) | **2.376** (1.96–2.97; 1.78) | **$+7.56 \pm 0.21$** |
| No refocus: no colour $\to$ + free $C_{\mathrm{AL}}$ | 31.7 $\to$ **44.1** | 29.7 $\to$ 30.4 | 32.5 $\to$ **38.9** (22.5–134.9) | 2.338 $\to$ **2.418** (1.99–3.00; 1.84) | **$+4.98 \pm 0.23$** |
| Full 1,527-CCD: no colour $\to$ + free $C_{\mathrm{AL}}$ | 37.8 $\to$ **45.4** | 26.3 $\to$ 35.0 | 35.1 $\to$ **41.1** (23.3–141.6) | 2.348 $\to$ **2.408** (1.99–2.92; 1.82) | **$+4.27 \pm 0.25$** |
| Gaia-only (no RAVE): no col $\to$ + free $C_{\mathrm{AL}}$ | 30.1 $\to$ **72.2** | 29.2 $\to$ 41.9 | 30.8 $\to$ **44.7** (20.9–186.7) | 2.284 $\to$ **2.441** (1.91–3.16; 1.73) | **$+6.33 \pm 0.21$** |
| Free $\kappa$: no col $\to$ + free $C_{\mathrm{AL}}$ | 32.5 $\to$ **55.1** | 26.2 $\to$ 34.4 | 29.9 $\to$ **37.8** (19.6–170.5) | 2.284 $\to$ **2.379** (1.93–3.09; 1.75) | **$+6.58 \pm 0.23$** |
| Gaia DR4 FLAME host ($1.57\pm0.12$) + $C_{\mathrm{AL}}$ | 55.1 | 41.3 | 44.8 (30.7–77.7; 24.5–175.8) | **2.879** (2.42–3.52; 2.24) | $\ln Z=101.14$ |

![Period profile likelihoods, 2D (P, M2) posteriors separating medians from best fits, and marginal M2 distributions including Gaia DR4 FLAME host](findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/assets/gaia-dr4-chromaticity-and-uv-audit/fig2_period_mass_color_shift.webp)

- Adding `colour_factor_al` reduces transit AL RMS from $0.0405$ to $0.0374\text{ mas}$ ($s_{\mathrm{AL}}: 1.51 \to 1.41$, $\Delta\chi^2 = 25.1$), doubles the exclusion of short periods ($\Delta\chi^2(20\text{ yr}): 4.99 \to 9.36$), and flattens the long-period profile ($\Delta\chi^2(300\text{ yr}): 4.13 \to 1.61$), making the upper period tail more prior-driven.
- Blind Gaia-only 2012.19 RV predictions match RAVE DR6 ($-70.65 \pm 1.75\text{ km s}^{-1}$) both without colour ($-71.37^{+2.09}_{-2.39}$) and with colour ($-70.52^{+1.55}_{-2.25}$). The end-of-2026 RV forecast shifts from $-86.20$ ($-86.82$ to $-85.36$) to $-86.74$ ($-87.23$ to $-86.13\text{ km s}^{-1}$).

![Joint RV orbit with blind 2012 RAVE predictions and Dec 2026 forecast alongside AL residual time series before and after colour_factor_al](findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/assets/gaia-dr4-chromaticity-and-uv-audit/fig3_orbit_rv_rave_prediction.webp)

---

## 2. Critical Diagnostic: $4.0\sigma$ Within-Transit vs. Between-Transit Anomaly

Baseline AL transit residuals correlate strongly with $\bar{C}_{\mathrm{AL}}$ ($r = -0.370$, $p = 5.4 \times 10^{-7}$), with consistent slopes between Preceding/Following FOVs ($+0.0065 \pm 0.0018$), within FOV 0 ($+0.0055 \pm 0.0028$), and within FOV 1 ($+0.0059 \pm 0.0022\,\mu\mathrm{m}^{-1}$). However, regressing **within-transit** CCD-to-CCD residuals $(w_{\mathrm{AL},c} - \bar{w}_{\mathrm{AL}})$ on $-(C_{\mathrm{AL},c} - \bar{C}_{\mathrm{AL}})$ across all 1,527 CCDs — a **100% orbit-independent** test across 45-second transits — gives $\Delta\nu_{\mathrm{eff,within}} = +0.00031 \pm 0.00093\,\mu\mathrm{m}^{-1}$ ($+0.33\sigma$), a **$4.0\sigma$ tension** with the transit-level fit ($+0.00611 \pm 0.00110$).

Benchmarking **12 single K-giant control stars** ($G = 11.5\text{–}12.3$, $BP-RP = 1.3\text{–}1.7$, $\mathrm{RUWE} < 1.2$) from the exact same ESA DR4 `EpochAstrometryGoldenSample` region (`A2022`) shows normal 1:1 agreement between within-transit and transit-level chromaticity (mean difference $+0.26\sigma$, $\sigma = 1.24\sigma$, max $+2.25\sigma$; median $s_{\mathrm{AL}} = 1.07$). Because $\bar{C}_{\mathrm{AL}}$ correlates with time ($r = +0.22$) and steps across the 2018.92 refocus ($0.52 \to 1.44$), the full 1,527-CCD fit ($\Delta\nu_{\mathrm{eff}} = +0.00309 \pm 0.00070$, $P_{\mathrm{med}} = 41.1\text{ yr}$) and fixed ESA `JerkColour` fit ($P_{\mathrm{med}} = 37.8\text{ yr}$) provide conservative brackets alongside the unconstrained transit-level fit ($45.0\text{ yr}$).

---

## 3. Multi-Archive Tests of Faint Stellar Multiples & Caveats

- **Free-$\kappa$ full Bayesian posterior:** Freeing $\kappa = a_0/(\varpi a_1)$ in nested sampling yields $\kappa = 0.936^{+0.116}_{-0.105}$ (95%: $0.746\text{–}1.163$) with colour (and $0.938^{+0.117}_{-0.103}$ without), consistent with both a dark companion ($\kappa = 1$) and luminous multiples up to $\beta \approx 17\%$.
- **SkyMapper DR4 near-UV test (`u, v`):** SkyMapper DR4 (`object_id 322538107`) measures $u = 15.603 \pm 0.012$, $v = 15.144 \pm 0.011$, $g = 12.601 \pm 0.010$, $i = 11.416 \pm 0.012$ ($u-g = 3.003$, $v-g = 2.544$). Against 15 field K giants within $0.8^\circ$ at identical $g \in [11.5, 13.5]$ and $g-i = 1.185 \pm 0.05$ (median $u-g = 3.003 \pm 0.112$, $v-g = 2.552 \pm 0.099$), UCAC2 9255556 sits at the 53rd and 47th percentiles (**zero UV excess**). A pair of $1.15\,M_\odot$ F8V/turn-off stars adds $43\text{–}68\%$ of the giant's $u$-band flux, shifting $u-g$ bluer by $-0.28$ to $-0.40\text{ mag}$ ($>2.5\text{–}3.6\sigma$ tension, bluer than all 15/15 field giants). Cooler K-dwarf triples ($\Delta(u-g) \approx -0.02\text{ mag}$) and cool white-dwarf pairs remain unexcluded.
- **TESS 200-s eclipse search & seismology:** An 81-day Box Least Squares search of MAST TESS QLP Sectors 99–101 rules out diluted eclipses $>1{,}566\text{ ppm}$ ($10\sigma$, vs. $\sim 30{,}000\text{ ppm}$ for an eclipsing $1.15+1.15\,M_\odot$ pair) over $P_{\mathrm{in}} \in [0.4, 25]\text{ d}$; asteroseismic $\nu_{\max}$ shifts from $22.3$ (S10–37) to $25.8\,\mu\mathrm{Hz}$ (S99–101) under Harvey granulation backgrounds.
- **Gaia DR4 & multi-survey negative checks:** Official DR4 tables show 0 `RvsEpochParametersDouble` rows, `fraction_double_lined = 0`, normal field-matching `vbroad = 9.94 km/s` (134-star local K-giant median $9.73$), `ipd_gof_harmonic_phase = 108.3°` (local scan-law median $117.7^\circ$), flat `EpochPhotometry` ($G = 11.896 \pm 0.003$), and normal AllWISE IR colours ($W1-W2 = -0.127$). External queries find **0 Fink LSST alerts** within $30'$, **0 Nancy Grace Roman WFI exposures** covering the target in MAST CAOM, and **0 HEASARC X-ray counterparts** within $6'$ in ROSAT 2RXS, XMM-Newton, or Chandra.

![Multi-archive tests of stellar-multiple alternatives: free-kappa posterior, SkyMapper DR4 u-g vs v-g UV test against 15 field K giants, and TESS 200-s BLS eclipse search](findings/followups/ucac2-9255556-heaviest-neutron-star-or-lightest-black-hole/assets/gaia-dr4-chromaticity-and-uv-audit/fig4_multimessenger_alternatives.webp)

*AI disclosure:* Independent Python pipelines, archive queries, figures, and draft text were produced with Antigravity (Google DeepMind) powered by Gemini under human direction and verification.
