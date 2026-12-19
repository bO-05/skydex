---
id: toi-738-b
name: TOI-738 b (TIC 260304800 b)
short_description: Statistically validated 8.61 Earth-radius hot Saturn orbiting metal-rich G/K star TOI-738 across 33 TESS sectors
subtitle: 394.8 pc metal-rich G/K dwarf (V = 13.50, T = 12.75) · P = 3.440596 d · 8.61 R⊕ · Unboosted TRICERATOPS FPP = 3.51 × 10⁻⁶
claim: Thirty-three NASA TESS SPOC 2-minute sectors spanning Cycles 1-7 (2,498.53 d baseline, 203 transits, red-noise-adjusted SNR = 165.15), combined with live ESA Gaia DR4 astrometry (RUWE = 1.0118, 0/36 non-single-star/variability/exoplanet table hits, null field-calibrated DR4-DR3 proper-motion anomaly SNR_MAD = 0.942) and 32-transit RVS velocities (+26.588 +/- 0.854 km/s, non-SB2), native single-band Gemini-South 8.1 m Zorro 832 and 562 nm speckle imaging (0 companions; Delta m = 5.703 and 4.634 mag at 1.0 arcsec), SOAR 4.1 m HRCam I-band speckle imaging (0 companions; Delta I = 4.3 mag at 1.0 arcsec), sky-rotated 33-sector WCS centroids (203-transit pooled 0.46 sigma, 3 sigma < 0.322 arcsec), 8-sector pointing-aligned Bryson difference-image PRF localization (0.214 arcsec, 0.79 sigma, clearing all 12 Gaia DR4 neighbors within 75 arcsec at >= 71.2 sigma), and four archival multi-band ground-based transits (TRAPPIST-South B, MtStuart g', DSC 540 nm, Brierfield I), statistically validate
  the prior TESS Object of Interest TOI-738.01 as an 8.614 +0.389/-0.376 Earth-radius (0.768 R_Jup) hot Saturn orbiting the metal-rich late-G/early-K main-sequence dwarf TIC 260304800 (2MASS J06180852-5733318, UCAC4 163-007461, WISE J061808.51-573331.5, Gaia DR4 5495310294733519744; V = 13.496, T = 12.7474, K_s = 11.550, d = 394.81 +/- 0.97 pc, [M/H] = +0.397 dex) near the TESS Southern Continuous Viewing Zone at P = 3.4405958 +/- 0.0000005 d (T_eq = 1156.7 +/- 26.3 K at A_B = 0, or 1169.7 K at Keplerian a = 0.04420 AU; pure single-planet M = 1 TRICERATOPS FPP_mean = 3.510e-6 +/- 1.353e-5, FPP_median = 3.291e-9, FPP_max = 6.070e-5, 0/20 realizations > 0.015, NFPP_mean = 0.0 with native Zorro 832 nm speckle; 3.398e-5 with Zorro 562 nm; 1.868e-5 with no contrast curve; 0/80 trials > 0.015 across all six configurations; Zenodo 10.5281/zenodo.25386813). Formal planetary confirmation and official IAU nomenclature for TOI-738 b (TOI-738.01) are explicitly deferred to community peer review and
  TFOP. Statistical validation does not constitute dynamical mass confirmation.
claim_type: confirmation
kind: exoplanet
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-18'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: dss2
  blink_surveys:
  - dss2
  - unwise
coords:
  ra_deg: 94.535466
  dec_deg: -57.558713
identifiers:
- TOI-738 b
- TOI-738.01
- TOI-738
- TIC 260304800
- 2MASS J06180852-5733318
- UCAC4 163-007461
- WISE J061808.51-573331.5
- APASS 27290541
- 1SWASP J061808.52-573332.2
- Gaia DR4 5495310294733519744
- Gaia DR3 5495310294733519744
summary_rows:
- label: period
  value: 3.440596 d
  dim: ±0.0000005 d (203 TESS transits across 33 SPOC sectors; null TTVs)
- label: radius
  value: 8.614 R⊕
  dim: +0.389/−0.376 R⊕ (0.768 R_Jup hot Saturn · est. 52.0–59.1 M⊕)
- label: eq. temp
  value: 1157 K
  dim: at A_B = 0 (1170 K Keplerian · S = 298 S⊕ · a = 0.0452 AU)
- label: FPP (TRICERATOPS)
  value: 3.51 × 10⁻⁶
  dim: ±1.35 × 10⁻⁵ (median 3.29 × 10⁻⁹ · 0/80 > 0.015 · Zorro 832 nm · NFPP = 0.0)
- label: high-res imaging
  value: Gemini Zorro
  dim: 832/562 nm Δm = 5.70/4.63 @ 1.0" (0 comp.; SOAR ΔI = 4.3 mag)
- label: host star
  value: TIC 260304800
  dim: Metal-rich G/K dwarf (0.91 R☉, [M/H] = +0.40) · V = 13.50, T = 12.75 · 394.8 pc
- label: RV & TSM / ESM
  value: 22.4–25.5 m/s
  dim: 0 archived RVs · TSM = 69.4–78.8 (Q3) · ESM = 19.5 · 144/213 JWST
- label: localization
  value: On target
  dim: Bryson 0.214" (0.79σ; 12/12 < 75" ≥ 71.2σ) · WCS 0.042" · 4 ground bands
viewer_data:
  plot:
    mode: phase
    title: TOI-738 b — 33-sector TESS SPOC 203-transit phase-folded light curve (P = 3.440596 d)
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm)
    y_ref: 0
    series:
    - label: TESS PDCSAP (binned)
      points:
      - - -3.875
        - -235.1
        - 135.5
      - - -3.625
        - -109.7
        - 135.1
      - - -3.375
        - -99.1
        - 135.5
      - - -3.125
        - 134.2
        - 134.7
      - - -2.875
        - -35.9
        - 135.3
      - - -2.625
        - -0.4
        - 134.6
      - - -2.375
        - -177.9
        - 135.3
      - - -2.125
        - 96.4
        - 134.6
      - - -1.875
        - -34.2
        - 135.2
      - - -1.625
        - -214.3
        - 134.7
      - - -1.375
        - -4.7
        - 135.2
      - - -1.125
        - -3776.3
        - 134.8
      - - -0.875
        - -7309.3
        - 135.6
      - - -0.625
        - -8301.4
        - 134.9
      - - -0.375
        - -8620.4
        - 135.2
      - - -0.125
        - -8700.6
        - 134.2
      - - 0.125
        - -8850.4
        - 135.2
      - - 0.375
        - -8540.6
        - 134.5
      - - 0.625
        - -8180.2
        - 134.9
      - - 0.875
        - -7276.0
        - 134.6
      - - 1.125
        - -3785.1
        - 135.4
      - - 1.375
        - -132.2
        - 135.3
      - - 1.625
        - -7.3
        - 136.0
      - - 1.875
        - -242.2
        - 135.4
      - - 2.125
        - -130.2
        - 136.0
      - - 2.375
        - 22.1
        - 135.4
      - - 2.625
        - -173.6
        - 135.9
      - - 2.875
        - -15.3
        - 135.3
      - - 3.125
        - 25.7
        - 135.9
      - - 3.375
        - 183.3
        - 135.6
      - - 3.625
        - -130.7
        - 136.5
      - - 3.875
        - 58.3
        - 135.6
    - label: TESS CROWDSAP-SAP (binned)
      points:
      - - -3.875
        - -234.4
        - 135.6
      - - -3.625
        - -103.5
        - 135.1
      - - -3.375
        - -100.0
        - 135.5
      - - -3.125
        - 126.2
        - 134.7
      - - -2.875
        - -61.5
        - 135.3
      - - -2.625
        - 32.5
        - 134.6
      - - -2.375
        - -144.4
        - 135.4
      - - -2.125
        - 105.8
        - 134.6
      - - -1.875
        - -32.7
        - 135.3
      - - -1.625
        - -187.4
        - 134.7
      - - -1.375
        - 34.1
        - 135.3
      - - -1.125
        - -3746.9
        - 134.8
      - - -0.875
        - -7290.2
        - 135.6
      - - -0.625
        - -8253.3
        - 135.0
      - - -0.375
        - -8587.3
        - 135.2
      - - -0.125
        - -8687.1
        - 134.3
      - - 0.125
        - -8840.8
        - 135.2
      - - 0.375
        - -8539.7
        - 134.5
      - - 0.625
        - -8194.6
        - 135.0
      - - 0.875
        - -7276.6
        - 134.6
      - - 1.125
        - -3757.0
        - 135.4
      - - 1.375
        - -109.4
        - 135.3
      - - 1.625
        - 2.9
        - 136.1
      - - 1.875
        - -216.3
        - 135.4
      - - 2.125
        - -140.1
        - 136.0
      - - 2.375
        - 27.0
        - 135.4
      - - 2.625
        - -174.1
        - 136.0
      - - 2.875
        - -4.7
        - 135.3
      - - 3.125
        - 3.3
        - 135.9
      - - 3.375
        - 193.3
        - 135.7
      - - 3.625
        - -117.9
        - 136.5
      - - 3.875
        - 25.5
        - 135.6
reproduce:
  command: python3 findings/code/toi-738-b/verify.py --offline
  files:
  - path: findings/code/toi-738-b/verify.py
    label: Standalone 33-sector TESS SPOC transit verification script
  - path: findings/code/toi-738-b/folds.json
    label: Binned 203-transit TESS PDCSAP & CROWDSAP-SAP phase-folded photometry
  repo: null
  data_inputs: 'Public NASA MAST TESS SPOC 2-minute light curves (33 sectors: 9-13, 27-29, 31-39, 61-66, 68-69, 88-90, 93, 95-98) and Target Pixel Files (8 multi-cycle sectors) for TIC 260304800, ExoFOP-TESS Gemini-South 8.1 m Zorro 832/562 nm speckle contrast curves, SOAR 4.1 m HRCam I-band speckle limits, archival ground-based transit light curves (TRAPPIST-South B, MtStuart g'', DSC 540 nm, Brierfield I), and ESA Gaia DR4/DR3 astrometry and 32-transit RVS.'
credit:
  observed_by: NASA TESS Mission (SPOC), Gemini-South 8.1 m / Zorro (S. Howell & E. Furlan), SOAR 4.1 m / HRCam (A. Tokovinin), TRAPPIST-South, MtStuart, DSC, Brierfield (ExoFOP-TESS TFOPWG), ESA Gaia
  measured_by: Anton Wilhelm Doos (@dlab-anton)
  found_by: TESS Science Office / SPOC (TOI-738.01); statistically validated by Anton Wilhelm Doos (@dlab-anton)
data:
  survey: NASA TESS (SPOC 2-min), Gemini-South/Zorro, SOAR/HRCam, TFOPWG ground photometry, ESA Gaia DR4/DR3
  release: TESS Sectors 9–98 (Cycles 1–7), ExoFOP-TESS (2026), Gaia DR4/DR3
  usage_rules: Public NASA MAST, ExoFOP-TESS, and ESA Gaia archive data
known_check:
  date: '2026-12-18'
  sources:
  - NASA Exoplanet Archive (ps, pscomppars, toi)
  - ExoFOP-TESS (TOIs, CTOIs, planet_parameters, imaging, spectroscopy, observing notes)
  - SIMBAD (TIC 260304800 / TOI-738 / 2MASS J06180852-5733318 / UCAC4 163-007461 / WISE J061808.51-573331.5)
  - VizieR (Giacalone et al. 2021, Guerrero et al. 2021, Prša et al. 2022, Valizadegan et al. 2023, Mistry et al. 2023, Hord et al. 2024)
  - ESA Gaia DR4 & DR3 (astrometry, 32-transit RVS, all 36 NSS/variability/exoplanet tables, 600-star PMa control)
  - ESO Science Archive TAP (ObsCore & dbo.raw 90/120 arcsec + target-name queries, public & proprietary)
  - TNG/IA2 HARPS-N TAP Archive (90 arcsec cone + OBJECT queries)
  - Keck Observatory Archive (HIRES & KPF, 90 arcsec cone + target-name queries)
  - WIYN NEID Archive (L0 & L2, 90 arcsec cone + target-name queries)
  - Recent validation catalogs & registries (RAVEN / Lafarga et al. 2026, Piccinini et al. 2026, Escolà-Rodrigo et al. 2026, Pagès-Navarrete et al. 2026, Sharma 2026, Hadjigeorghiou 2024 thesis, auto-fpp.com, Eumemic)
  - arXiv API, Crossref REST API, OpenAlex full-text search, Zenodo API
  - Public GitHub code & repository searches
  - Skydex published findings, code CSVs, & open pull requests (refreshed 2026-12-18 UTC)
  result: Confirmed unvalidated TESS Planet Candidate (TOI-738.01, TFOPWG disp = PC); absent from RAVEN validated tables (unvalidated vetting tables only at prob_NSFP_mean = 0.9793 < 0.99); 0 auto-fpp.com hits; 0 precision-RV science spectra across ESO, TNG/IA2 HARPS-N, Keck HIRES/KPF, and WIYN NEID; 0 prior validations in arXiv, Crossref, OpenAlex, Zenodo, VizieR, or recent 2026 catalogs; 0 Skydex finding pages or open PRs (TIC 260304800 appears solely as an incidental Sector 93 centroid control inside an unrelated eclipsing-companion code directory).
reported_to: Zenodo archival preprint & reproducibility bundle (doi:10.5281/zenodo.25386813; Concept DOI doi:10.5281/zenodo.25386812; https://zenodo.org/records/25386813)
---

## Summary

I present the multi-cycle, pure single-planet ($M = 1$) statistical validation and physical characterization of the prior TESS Object of Interest **TOI-738.01** as **TOI-738 b**, a hot Saturn ($R_p = 8.614^{+0.389}_{-0.376}\,R_\oplus = 0.768^{+0.035}_{-0.034}\,R_{\mathrm{Jup}}$, $P = 3.4405958 \pm 0.0000005\,\mathrm{d}$, $S_{\mathrm{inc}} = 298.3^{+28.2}_{-26.1}\,S_\oplus$, $T_{\mathrm{eq}} = 1156.7 \pm 26.3\,\mathrm{K}$ at $A_B = 0$, or `1169.7 K` at Keplerian $a = 0.04420\,\mathrm{AU}$) transiting the metal-rich late-G/early-K main-sequence dwarf **TIC 260304800** (`2MASS J06180852-5733318`, `UCAC4 163-007461`, `WISE J061808.51-573331.5`, `APASS 27290541`, `Gaia DR4 5495310294733519744`; $V = 13.496$, $G = 13.2837$, $T = 12.7474$, $J = 12.003$, $K_s = 11.550$, $d = 394.81 \pm 0.97\,\mathrm{pc}$, $[\mathrm{M}/\mathrm{H}] = +0.397\,\mathrm{dex}$) near the TESS Southern Continuous Viewing Zone ($\beta = -80.76^\circ$). Combining 33 TESS SPOC 2-minute sectors spanning Cycles `1–7` (`2,498.53 d`, `203` transits, $\mathrm{SNR}_\beta = 165.15$) with live ESA Gaia DR4 astrometry and 32-transit RVS velocities, native single-band Gemini-South `8.1 m` `Zorro` `832` and `562 nm` speckle imaging (`0` companions), SOAR `4.1 m` `HRCam` `I`-band speckle imaging (`0` companions), pointing-aligned 8-sector difference-image PRF localization (`0.214"`, clearing all `12` Gaia DR4 neighbors within `75"` at $\ge 71.2\sigma$), and four archival multi-band ground-based transits (`B`, `g'`, `540 nm`, `I`), I obtain a pure single-planet `TRICERATOPS` false-positive probability of **`FPP_mean = 3.510 × 10⁻⁶ ± 1.353 × 10⁻⁵`** (`FPP_median = 3.291 × 10⁻⁹`, `FPP_max = 6.070 × 10⁻⁵`, `NFPP_mean = 0.0`, `0/20` trials `> 0.015`) with native Zorro `832 nm` speckle imaging, corroborated across all five additional imaging, noise-stress, and background-density suites (`0/80` realizations `> 0.015`).

The complete archival technical preprint and `CC-BY-4.0` reproducibility bundle are archived on Zenodo at [`https://doi.org/10.5281/zenodo.25386813`](https://doi.org/10.5281/zenodo.25386813) (Concept DOI [`10.5281/zenodo.25386812`](https://doi.org/10.5281/zenodo.25386812)).

## Prior-art & Novelty Check

I completed a live multi-archive prior-art, literature, and radial-velocity audit on **`2026-12-18 UTC`** across aliases `TOI-738`, `TOI-738.01`, `TOI-738 b`, `TIC 260304800`, `2MASS J06180852-5733318`, `UCAC4 163-007461`, `WISE J061808.51-573331.5`, `APASS 27290541`, `1SWASP J061808.52-573332.2`, and `Gaia DR4/DR3 5495310294733519744`, querying all of the following sources:

- **NASA Exoplanet Archive (`ps`, `pscomppars`, `toi`):** `0` confirmed-planet entries in `ps` and `pscomppars` (exact identifier and `60"` cone); `1` active TESS Object of Interest row (`TOI-738.01`, alerted `2019-05-15 UTC`, TFOPWG disposition `PC`).
- **ExoFOP-TESS (TOIs, CTOIs, `planet_parameters`, imaging, spectroscopy, observing notes):** Records Master priority `3`, SG4 priority `4`, `0` spectroscopy rows, `0` resolved companions, one public observing note (`2020-12-03 mlund`: *"TOI 738.01 PC Active planet candidate"*), Gemini-South `8.1 m` `Zorro` (`832/562 nm`) and SOAR `4.1 m` `HRCam` (`879 nm`) speckle non-detections, four ground-based transit light curves (`TRAPPIST-South B`, `MtStuart g'`, `DSC 540 nm`, `Brierfield I`), and four actual `planet_parameters` rows: the SPOC `TESS project` pipeline solution, the unvalidated RAVEN vetting entry (`lafargamagro`), a `2008–2012` WASP-South + TESS ephemeris (`hellier`, `1SWASP J061808.52-573332.2`, $P = 3.4406046 \pm 0.0000075\,\mathrm{d}$), and a benign `2026-05-12` user-uploaded label-concatenation typo (`jroth`, string `TIC 260304800.01NGTS-1 b` annotated *"Matches existing TOI"*, unrelated to `NGTS-1 b` at `TIC 45160946`).
- **SIMBAD & VizieR:** SIMBAD lists only three survey-catalog bibcodes — Gemini/Zorro speckle imaging (`2021AJ....162...75L`, Lester et al. 2021), SOAR speckle imaging (`2021AJ....162..192Z`, Ziegler et al. 2021), and a TESS flare-rate census (`2022MNRAS.512L..60H`, Howard & MacGregor 2022) — with zero validation, confirmation, or refutation papers. VizieR queries (via the CfA mirror) return `0` entries in Giacalone et al. (2021), Prša et al. (2022), Valizadegan et al. (2023), Mistry et al. (2023), and Hord et al. (2024), matching solely the Prime Mission TOI catalog (Guerrero et al. 2021).
- **Recent Validation Catalogs, `auto-fpp.com`, & `Eumemic`:** Absent from both validated planet tables in RAVEN (Lafarga et al. 2026; appears strictly in the unvalidated vetting tables at `prob_NSFP_mean = 0.9793`, below the `0.99` validation threshold). Zero matches in Piccinini et al. (2026), Escolà-Rodrigo et al. (2026), Pagès-Navarrete et al. (2026), Sharma (2026), Hadjigeorghiou (2024), and `auto-fpp.com` (`0` exact or cone hits). In `Eumemic`, `0` vetted or promoted planet entries appear (only `2` unvetted bulk TOI-host table rows at unrelated/non-validated periods).
- **Literature & Preprint Indices (`arXiv`, `Crossref`, `OpenAlex`, `Zenodo`):** `0` matches in `Crossref` and `0` hits across `32` scanned `Zenodo` records (`171` attachments). Unquoted `arXiv` queries returned only unrelated targets sharing numeric tokens (`TOI-1268b`, `1928+738`, etc.) and `0` papers validating `TOI-738 b`. Full-text `OpenAlex` queries (`12` queries, `0` errors) returned `46` text matches, all manually triaged as non-blocking passing catalog mentions or distinct targets (`0` validations, confirmations, or false-positive refutations).
- **Precision Radial-Velocity Archives (`90"`/`120"` cones & target-name sweeps):** `0` science spectra across the **ESO Science Archive TAP** (`ObsCore` and `dbo.raw` within `90"` and `120"`, including proprietary exposures, plus target-name queries), the **TNG/IA2 HARPS-N TAP Archive** (`90"` cone and `OBJECT`), the **Keck Observatory Archive** (`HIRES` and `KPF`, `90"` cone and target-name queries; `0` sky-matched exposures out of substring name hits, and $\delta = -57.56^\circ$ lies below Maunakea's horizon), and the **WIYN NEID Archive** (`neidl0` and `neidl2_all`, `90"` cone and name queries: `0` matched observations).
- **ESA Gaia DR4 & DR3:** `0/36` hits across all `16` Gaia DR4 Non-Single-Star tables, `19` Variability tables, and `1` Exoplanet table.
- **Skydex & Public GitHub:** `0` published Skydex finding pages and `0` open Skydex pull requests claim `TOI-738 b` (refreshed `2026-12-18 UTC`). Inside `macrogrants/skydex`, `TIC 260304800` appears solely as an incidental Sector 93 known-TOI centroid control target inside an unrelated eclipsing-companion code directory (`findings/code/tic-349197137-eclipsing-companion/`), and three bulk catalog CSVs reference unrelated TOI numbers (`TOI-7384`, `TOI-7387`, `TOI-7389`). Public GitHub code searches returned only distinct targets (`toi-7384`, `toi-7388`) and generic TOI target lists (`exohuntr`, `ExoVision`, `cse532-project`).

## Evidence

### 1. Host Star Properties, Gaia DR4 Diagnostics, & Speckle Imaging

- **Host star (`TIC 260304800`, Gaia DR4 XP/FLAME + Tayar et al. 2022 systematic floors):** Metal-rich late-G/early-K main-sequence dwarf near the TESS Southern CVZ ($l = 266.37^\circ$, $b = -27.00^\circ$, $\beta = -80.76^\circ$): $T_{\mathrm{eff}} = 5352.1 \pm 107.5\,\mathrm{K}$, $R_\star = 0.9079 \pm 0.0396\,R_\odot$, $M_\star = 0.9731 \pm 0.0599\,M_\odot$, $L_\star = 0.6129 \pm 0.0287\,L_\odot$, $\log g = 4.510 \pm 0.046$, $\rho_\star = 1.8330 \pm 0.2652\,\mathrm{g\,cm}^{-3}$, $[\mathrm{M}/\mathrm{H}] = +0.397\,\mathrm{dex}$, FLAME age `5.36 Gyr`, agreeing closely with TIC v8.2 ($5285 \pm 132\,\mathrm{K}$, $0.942 \pm 0.054\,R_\odot$, $0.91 \pm 0.12\,M_\odot$, contamination ratio `0.00426`) within `0.52σ` in radius and `0.47σ` in mass.
- **Gaia DR4 astrometry, 32-transit RVS, & DR4–DR3 PMa:** $\varpi = 2.53288 \pm 0.00625\,\mathrm{mas}$ ($d = 394.81 \pm 0.97\,\mathrm{pc}$), $(\mu_{\alpha*}, \mu_\delta) = (-5.14930 \pm 0.00393, +25.63588 \pm 0.00429)\,\mathrm{mas\,yr}^{-1}$, $\mathrm{RUWE} = 1.0118$ (DR3 `1.0038`), astrometric excess noise `0.0000 mas`, IPD multi-peak `0`, IPD GoF harmonic amplitude `0.01758` (`6.8`th percentile of `600` local $G$-matched field stars), `NON_VARIABLE` photometric flag, and `0/36` NSS/Variability/Exoplanet hits. Field-calibrated against `600` stars within `2.0°` ($12.08 \le G \le 14.48$), the 2D DR4–DR3 proper-motion anomaly is null ($\Delta\mu_{\mathrm{corr}} = (-0.00899, +0.01815)\,\mathrm{mas\,yr}^{-1}$, $\mathrm{SNR}_{\mathrm{MAD}} = 0.942$, $p = 0.642$, $3\sigma < 0.0932\,\mathrm{mas\,yr}^{-1}$). Gaia DR4 32-transit RVS measures $\mathrm{RV} = +26.588 \pm 0.854\,\mathrm{km\,s}^{-1}$ ($p_{\chi^2} = 0.226$, non-SB2, $\Delta\mathrm{RV}_{\mathrm{DR4-DR3}} = -0.84 \pm 1.83\,\mathrm{km\,s}^{-1}$).
- **Resolved neighbors & speckle imaging:** Gaia DR4 detects `0` sources within `20.96"`, `6` within `60"`, `12` within `75"`, and `38` within `120"`, with `0` comoving companions anywhere inside `120"`. The nearest neighbor at `20.963"` ($\Delta G = +5.50$) has a maximum 100%-eclipse blended depth of `6,616 ppm`, strictly too faint to cause the `8,375 ppm` transit. Archival Gemini-South `8.1 m` `Zorro` dual-channel speckle imaging (`2020-11-25`, PI: S. Howell; Lester et al. 2021) detects zero companions down to strictly monotonic lower-envelope $5\sigma$ limits of $\Delta m = 4.783 / 5.085 / 5.573 / 5.703\,\mathrm{mag}$ (`832 nm`, native `TESS` band) and $\Delta m = 4.288 / 4.394 / 4.567 / 4.634\,\mathrm{mag}$ (`562 nm`, native `Vis` band) at `0.1" / 0.2" / 0.5" / 1.0"`. Archival SOAR `4.1 m` `HRCam` `I`-band (`879 nm`) speckle imaging (`2019-11-09`, A. Tokovinin; Ziegler et al. 2021) independently detects zero companions down to $\Delta I = 4.3\,\mathrm{mag}$ at `1.0"`.

### 2. 33-Sector TESS Photometry, Forensics, & Multi-Band Localization

- **Multi-pipeline parity & stability (`33` SPOC 2-min sectors spanning `S9–98`, `2,498.53 d`, `203` transits, `519,907` cadences):** Red noise across `6,268` transit-duration OOT bins is nearly white ($\beta_{\mathrm{red}} = 1.0498$, $\mathrm{SNR}_\beta = 165.15$). Matched-filter depths agree tightly across all five independent extractions: `PDCSAP` (`8,375.2 ± 50.0 ppm`), `CROWDSAP`-corrected `SAP` (`8,370.0 ± 55.9 ppm`, `0.07σ`), uncorrected `SAP` (`8,235.7 ± 54.6 ppm`, `1.88σ`), 8-sector optimal-aperture TPF flux (`8,286.0 ± 87.4 ppm`, `0.89σ`), and raw-counts background-subtracted TPF aperture photometry (`8,479.8 ± 113.4 ppm`, `0.84σ`). Odd (`103` transits, `8,303.7 ± 69.7 ppm`) and even (`100` transits, `8,451.0 ± 71.5 ppm`) depths agree within `1.48σ` ($p = 0.160$), per-sector depths across all `33` sectors are completely homogeneous ($\chi^2/\nu = 22.72/32 = 0.710$, $p = 0.887$), and an unconstrained trapezoid fit confirms a sharp flat-bottomed transit ($T_{14} = 2.5403 \pm 0.0120\,\mathrm{h}$, $T_{23}/T_{14} = 0.7331 \pm 0.0073$, rejecting a V-shaped grazing EB by $\Delta\mathrm{BIC} = +1663.9$).
- **Secondary eclipse, phase curve, & stellar variability:** Circular occultation at $\phi = 0.50$ is null (`-10.0 ± 41.0 ppm`, $3\sigma < 122.9\,\mathrm{ppm}$; local 218-orbit detrended `-30.8 ± 47.1 ppm`), and a full-phase `[0.05, 0.95]` eccentric secondary-eclipse scan across four trial durations (`0.5×–2.0× T_14`) calibrated against `1,000` circular orbit-shift empirical null trials is completely null ($\max z_\beta = 2.863$ vs. null median `3.067`, $p_{\mathrm{global}} = 0.678$). Undistorted phase-curve harmonics across `194` complete orbits are all null (reflection `-22.0 ± 18.3 ppm`, Doppler beaming `-35.2 ± 23.2 ppm`, ellipsoidal `-22.6 ± 15.2 ppm`, all $p \ge 0.13$), and a GLS periodogram on `33,384` 30-min OOT bins shows only ~110 ppm low-amplitude scatter consistent with a quiet mature dwarf.
- **Pixel localization & multi-band ground-based transits:** (1) Sky-rotated 33-sector WCS `MOM_CENTR` centroids measure a Birge-inflated shift of `(-1.10, +0.40) ± 0.70 mas` (`1.76σ`, $3\sigma < 0.358"$), sharpening to `(-0.28, -0.21) mas` (`0.46σ`, implied offset `0.042"`, $3\sigma < 0.322"$) across the `203`-transit pooled analysis; (2) 8-sector pointing-aligned Bryson (2013) difference-image PRF localization (`52` transits spanning Cycles `1–7`) yields `(-0.171, -0.128)"` (`0.214"`, `0.79σ`, $\chi^2/\nu = 20.83/14$, $p = 0.106$, $3\sigma$ radius `1.106"`), excluding all `12` Gaia DR4 neighbors within `75"` at `71.2–215.5σ` (including the bright Sector 96 aperture-adjacent star `Gaia DR4 5495310500891948672` at `62.953"`, $\Delta G = +2.75$, cleared at `215.5σ`); and (3) four archival ExoFOP-TESS ground-based full transits (`TRAPPIST-South 0.60 m B` `3.84"` aperture `~7.2 ppt`, `MtStuart 0.317 m g'` `4.4"` aperture `~7 ppt`, `DSC 0.4 m 540 nm`, and `Brierfield 0.36 m I` `5.4"` aperture `9.17 ppt`) independently confirm an achromatic on-target transit.

### 3. Converged MCMC Modeling & Pure $M = 1$ Statistical Validation

Two converged four-chain quadratic limb-darkened `emcee` models (`Run A` circular on `31,947` 2-min `PDCSAP` cadences: $\hat{R}_{\max} = 1.00579$, $\mathrm{ESS}_{\min} = 2{,}956$; `Run B` free $(e, \omega)$ on `0.5`-min phase-folded bins: $\hat{R}_{\max} = 1.00463$, $\mathrm{ESS}_{\min} = 1{,}888$) confirm a non-grazing hot Saturn ($P[b + R_p/R_\star > 1] = 0.000000$) whose photoeccentric density ($\rho_{\mathrm{tr}} = 2.051^{+0.195}_{-0.193}\,\mathrm{g\,cm}^{-3}$) matches the host star ($1.833 \pm 0.265\,\mathrm{g\,cm}^{-3}$) to `0.67σ` ($\xi_T = 0.9783^{+0.0369}_{-0.0486}$, $e_{95} < 0.425$):

| Parameter | Adopted Run A (Circular `PDCSAP`) | Run B (Free $(e, \omega)$) / Notes |
| --- | --- | --- |
| $P$ | $3.44059578 \pm 0.00000047\,\mathrm{d}$ | `200`-epoch Wilks LRT TTV: $\Delta\chi^2 = 155.23/198$, $p = 0.989$ |
| $T_0$ ($E = 364$, $\mathrm{BJD}_{\mathrm{TDB}}$) | $2459796.634455^{+0.000105}_{-0.000108}$ | IVW TTV RMS `2.50 min`; $\Delta\mathrm{BIC}_{\mathrm{quad-lin}} = +4.06$ |
| $R_p / R_\star$ & Geom. Depth | $0.08693^{+0.00061}_{-0.00058}$ (`7,556 +107/-100 ppm`) | Run B: $0.08663^{+0.00081}_{-0.00075}$ (`7,504 ppm`) |
| $R_p$ | $8.614^{+0.389}_{-0.376}\,R_\oplus$ ($0.768\,R_{\mathrm{Jup}}$) | Run B: $8.581 \pm 0.377\,R_\oplus$ (`0.44σ` vs. ExoFOP SPOC) |
| $b$ & $i$ | $0.3321^{+0.0547}_{-0.0657}$ ($b_{95} < 0.4198$), $88.22^{+0.38}_{-0.34}{}^\circ$ | $a/R_\star = 10.703 \pm 0.220$, $T_{14} = 2.5464\,\mathrm{h}$ |
| $a$, $S_{\mathrm{inc}}$, $T_{\mathrm{eq}}$ ($A_B = 0$) | $0.04517\,\mathrm{AU}$, $298.3\,S_\oplus$, $1156.7 \pm 26.3\,\mathrm{K}$ | Keplerian $a = 0.04420\,\mathrm{AU}$: $313.8\,S_\oplus$, `1169.7 K` |

- **Pure $M = 1$ `TRICERATOPS` Validation (`80 × 10⁶` total draws across six suites, zero dropped scenarios, 18-scenario sum `1.0000000`, all `33` exact SPOC apertures, `TRILEGAL` parity `1.226×` vs. Gaia DR4):**
  - **Adopted native Gemini-South/Zorro `832 nm` (`20 × 10⁶` draws):** **`FPP_mean = 3.510 × 10⁻⁶ ± 1.353 × 10⁻⁵`** (`FPP_median = 3.291 × 10⁻⁹`, 95% bootstrap CI `[8.69 × 10⁻⁸, 9.87 × 10⁻⁶]`, `FPP_max = 6.070 × 10⁻⁵`, `0/20 > 0.015`), **`NFPP_mean = 0.0`**. On-target host-planet sum $\mathrm{TP} + \mathrm{PTP} + \mathrm{DTP} = 0.9999965$ (`TP = 0.8105`, `PTP = 0.1793`, `DTP = 0.0102`); residual false-positive probability sits mainly in `STP = 3.398 × 10⁻⁶` and `SEB = 1.121 × 10⁻⁷`.
  - **All five corroborating suites (`0/60` additional trials `> 0.015`, `NFPP = 0.0` identically):** Native Zorro `562 nm` (`20 × 10⁶`): `FPP_mean = 3.398 × 10⁻⁵` (`max = 6.791 × 10⁻⁴`); no-contrast-curve baseline (`10 × 10⁶`): `1.868 × 10⁻⁵` (`max = 1.868 × 10⁻⁴`); `1.25×` red-noise inflation (`10 × 10⁶`): `1.306 × 10⁻⁷`; `0.5×` and `2.0×` TRILEGAL scaling (`10 × 10⁶` each): `2.103 × 10⁻⁶` and `6.511 × 10⁻⁶`.
  - **Six-prior eccentric `STP` sensitivity:** Anchored at TRICERATOPS's native Kipping (2013b) $\mathrm{Beta}(0.867, 3.030)$ distribution, all six eccentricity priors — from Van Eylen & Albrecht (2015) `Rayleigh(0.049)` (`2.80 × 10⁻⁶`) up through the extreme thermal stress limit $p(e) = 2e$ (`6.04 × 10⁻⁶`) — remain more than `2,400×` below `0.015`.
- **Dynamics & 2027–2028 Ephemeris:** Orbits safely outside the Rappaport et al. (2013) incompressible fluid Roche limit ($a / a_{\mathrm{Roche}} = 2.74\text{–}2.86$, $P / P_{\min} = 4.4\text{–}6.1$), with circularization timescale $\tau_{\mathrm{circ}} = 4.3\text{–}430\,\mathrm{Myr}$ ($Q_p' = 10^4\text{–}10^6$), negligible stellar tidal inspiral ($\tau_P = 193.7\,\mathrm{Gyr}$ at $Q_\star' = 10^6$), regular 5,000-orbit `REBOUND WHFast` motion ($\mathrm{MEGNO} = 2.00362$), and analytic 1PN precession $8{,}970.1''\,\mathrm{century}^{-1}$. All `213` strictly future `2027–2028` geocentric UTC transits (`144/213 = 67.6%` inside the JWST Field of Regard; covariance-propagated $1\sigma$ uncertainties `0.342–0.474 min`, median `0.407 min`) are archived on Zenodo.

## Confidence

**Formal planetary confirmation and official IAU nomenclature for TOI-738 b (TOI-738.01) are explicitly deferred to community peer review and TFOP. Statistical validation does not constitute dynamical mass confirmation.**

- **Transparent limitations:** (1) `TRICERATOPS` assigns $P(\mathrm{PTP}) = 17.93\%$, consistent with a diagnostic-only 200,000-orbit bound-companion completeness simulation (combining strictly monotonic Zorro `832/562 nm` curves, Gaia DR4 RUWE, 2D Keplerian DR4–DR3 PMa, and $q \le 0.75$ RVS limits; never folded into FPP) that yields `16.12%` overall companion survival — principally near-equal-mass $q > 0.75$ twins inside the speckle inner working angle and faint M-dwarfs across `20–100 AU`. Even a hypothetical equal-mass $q = 1$ unresolved twin would inflate $R_p$ by $\sqrt{2}$ to $12.18\,R_\oplus$ (`1.09 R_Jup`), leaving the transiting body unambiguously planetary; (2) no high-resolution stabilized optical spectra are yet publicly archived to directly measure host spectroscopic metallicity, $v\sin i$, or dynamical mass; and (3) empirical mass predictions do not account for potential hot-Saturn radius inflation at $T_{\mathrm{eq}} \approx 1157\,\mathrm{K}$.
- **Follow-up outlook:** Five applicable empirical mass–radius relations (Parc et al. 2024, Otegi et al. 2020, Chen & Kipping 2017, Kempton et al. 2018, Müller et al. 2024) predict $M_p = 52.0\text{–}59.1\,M_\oplus$ and circular RV semi-amplitudes $K_{\mathrm{RV}} = 22.4\text{–}25.5\,\mathrm{m\,s}^{-1}$, readily accessible to Southern-hemisphere stabilized spectrographs (`HARPS`, `ESPRESSO`, `CORALIE`, `PFS`, `CHIRON`) despite $V = 13.50$. At $J = 12.003$ and $K_s = 11.550$, TOI-738 b yields $\mathrm{TSM} = 69.4\text{–}78.8$ (third quartile per Kempton et al. 2018 Table 1) and $\mathrm{ESM}(7.5\,\mu\mathrm{m}) = 19.5$, with `144` JWST-visible transits across `2027–2028`.

## Reproducibility

The binned 203-transit 33-sector TESS `PDCSAP` and `CROWDSAP`-corrected `SAP` phase-folded photometry shown in the plot is bundled in [`findings/code/toi-738-b/folds.json`](code/toi-738-b/folds.json) alongside a standalone verification script [`findings/code/toi-738-b/verify.py`](code/toi-738-b/verify.py) (`--offline` or live MAST). The full archival technical preprint (`toi738_preprint.pdf`) and reproducibility bundle (`toi738_reproducibility_bundle.zip`) are published on Zenodo at [`https://doi.org/10.5281/zenodo.25386813`](https://doi.org/10.5281/zenodo.25386813) ([`https://zenodo.org/records/25386813`](https://zenodo.org/records/25386813); concept DOI [`10.5281/zenodo.25386812`](https://doi.org/10.5281/zenodo.25386812)).
