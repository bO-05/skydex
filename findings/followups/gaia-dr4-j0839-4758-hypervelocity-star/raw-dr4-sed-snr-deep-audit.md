---
parent: gaia-dr4-j0839-4758-hypervelocity-star
id: raw-dr4-sed-snr-deep-audit
title: "Raw Gaia DR4 transit refit confirms 5.38σ unbound HVS; 10-band SED reveals -0.40 mag NIR deficit favoring a cool D6 survivor"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-15
summary: "Refit of 649 raw Gaia DR4 AL transits passes FoV, time-split, scan-angle, acceleration, and bootstrap tests (Δχ²=29.0, 0/5000 bound). New 10-band DECaPS2/VPHAS+/VVVX SED is 0.40 mag bluer in G-J than 22/22 field stars, disfavoring a normal K dwarf; all SNRs ruled out."
evidence:
  - label: Raw DR4 AL refit
    value: "649 AGIS CCD obs (75 transits, 49 vis, 5.18 yr): 6p π=+0.094±0.274 mas (5p +0.103±0.271), χ²=617.36 (χ²/ν=0.960), KS p=0.125, Student-t ν=32.4; bound Δχ²=29.00 (5.38σ; 0/5000 VP-bootstrap bound)"
  - label: Astrometry robustness
    value: "FoV1 -0.53±0.40 vs FoV2 +0.67±0.39 (2.15σ); Early -0.36±0.45 vs Late +0.65±0.39 (1.71σ); LOYO [-0.32,+0.32]; 2nd ψ-harm Δχ²=1.02 (p=0.60); 8p acc Δχ²=0.35 (p=0.84), 10p jerk Δχ²=0.62 (p=0.96)"
  - label: 10-band optical-NIR SED
    value: "DECaPS2 g=21.19, r=20.09, i=19.51, z=19.33, Y=19.19 AB; VPHAS+ u>22.19 AB (5σ), Δ(r-Hα)=-0.02±0.15; VVVX 2MASS-cal J=18.49±0.06, H=18.17±0.12, Ks>17.64 Vega; 0 ESO spectra, 0 eRASS1/XMM/Chandra/GALEX"
  - label: Empirical NIR anomaly
    value: "At BP-RP=1.61, J0839-4758 has G-J=+1.63±0.06 & RP-J=+0.84±0.06 vs field +2.03±0.10 & +1.22±0.10 (Δ=-0.40 mag, -3.4σ, 0.0th pct of 22/22 field stars), disfavoring normal K dwarfs and favoring a blanketed cool D6 star"
  - label: SNR & cluster traceback
    value: "All 295 Green + post-2019 SNRs ruled out (Vela imp=1.35°, d=0.29 kpc +12σ; Vela Jr imp=1.81 R, age 3–5 vs 36 kyr). Plane-crossing MC shows Collinder 197 (0.20 pc, p=0.11) & NGC 2659 (2.6 pc, p=0.54) are non-significant without RV"
---

## Executive Summary

We executed a deep, raw-data archival validation of **`Gaia DR4 5329230094152932864` (`J0839-4758`)** across four independent fronts: (1) direct transit-level refitting and stress-testing of the raw Gaia DR4 `EPOCH_ASTROMETRY` and `EPOCH_PHOTOMETRY` DataLink products; (2) extraction of a newly calibrated, epoch-propagated **10-band optical–NIR SED** (`0.35–2.16 μm`) combining DECaPS2, SkyMapper DR4, and raw ESO Phase-3 VPHAS+ (`u, g, r, Hα, i`) and VVVX (`J, H, Ks`) catalogs alongside an archival spectroscopy/X-ray/UV check; (3) an empirical color–color comparison against 150 field stars on the exact same chips; and (4) 2D/3D back-tracing against all known Galactic supernova remnants and Vela-region open clusters.

The raw Gaia DR4 astrometry is **bulletproof** across every split, harmonic, curvature, and block-bootstrap test, directly ruling out a bound orbit at `Δχ² = 29.00` (`5.38σ`, `0/5000` bound bootstrap draws). Most strikingly, our newly extracted **VVVX `J, H` + DECaPS2 `grizY` + VPHAS+ `u, Hα` SED** reveals a **`-0.40 mag` (`-3.4σ`, 0.0th percentile) near-infrared deficit** relative to every single field star of identical optical color (`BP - RP = 1.61`), sharply disfavoring a normal solar-metallicity Vela K dwarf and favoring an **H-deficient, optically blanketed cool Type Ia D6 supernova survivor white dwarf** (`Teff ~ 5,400–6,800 K`, `R_phot ~ 0.14–0.26 R_sun` at `1.0–1.5 kpc`)—or, less easily, an extreme metal-poor/carbon-enhanced halo subdwarf. All known Galactic SNRs are ruled out, and no statistically significant 2D open-cluster origin can be claimed prior to a radial velocity measurement.

---

## 1. Raw Gaia DR4 `EPOCH_ASTROMETRY` & `EPOCH_PHOTOMETRY` Transit-Level Audit

We retrieved the raw ESA Gaia DR4 DataLink VOTables (`EPOCH_ASTROMETRY`: `81` transits, `728` valid AL CCD observations, `653` AF1–AF9 observations, `649` AGIS-used observations across `75` transits and `49` visibility periods spanning `2014.843–2020.021`, `5.177 yr`; `EPOCH_PHOTOMETRY`: `77` G-band transits).

### Independent WLS Refit & AGIS-Rejection Forensics
Using the exact `TIMESYS` barycentric TCB reference (`JD 2455197.5`, `ref_epoch = 2017.5`) and `used_by_agis_al == True` (`N = 649`), our independent weighted least-squares (WLS) refits reproduce the published Gaia DR4 6-parameter (`astrometric_params = 95`) solution to `<0.02σ`:

| Model / Subset | $N_{\rm obs}$ | $\varpi_{\rm raw}$ (mas) | $\mu_{\alpha*}$ (mas/yr) | $\mu_{\delta}$ (mas/yr) | $\chi^2 / \nu$ | Notes |
|---|---:|---:|---:|---:|---:|---|
| Published Gaia DR4 (`6p`) | 649 | $+0.0978 \pm 0.2729$ | $-30.7041 \pm 0.1444$ | $-187.3804 \pm 0.1631$ | 0.960 | `chi2=617.37`, `RUWE=0.981` |
| Independent 6p WLS (free $\Delta\nu_{\rm eff}$) | 649 | $+0.0936 \pm 0.2742$ | $-30.7040 \pm 0.1444$ | $-187.3815 \pm 0.1632$ | 0.960 | `chi2=617.36`, $\nu_{\rm eff,fit}=1.399\pm0.078$ |
| Independent 5p WLS (fixed $\nu_{\rm eff}$) | 649 | $+0.1027 \pm 0.2712$ | $-30.7042 \pm 0.1444$ | $-187.3790 \pm 0.1629$ | 0.959 | `RMS=5.183 mas`, `wRMS=3.973 mas` |
| FoV1 (preceding, `tid` bit 15 = 0) | 319 | $-0.5306 \pm 0.3950$ | $-30.64 \pm 0.21$ | $-187.37 \pm 0.23$ | 0.994 | 5p: $-0.462 \pm 0.385$ |
| FoV2 (following, `tid` bit 15 = 1) | 330 | $+0.6672 \pm 0.3909$ | $-30.73 \pm 0.20$ | $-187.45 \pm 0.23$ | 0.928 | $2.15\sigma$ vs FoV1; still $2.31\sigma$ unbound |
| Early half (`yr < 2017.51`) | 324 | $-0.3600 \pm 0.4512$ | $-30.62 \pm 0.44$ | $-187.13 \pm 0.49$ | 0.955 | DR3-era (`<2017.40`): $-0.446\pm0.461$ |
| Late half (`yr >= 2017.51`) | 325 | $+0.6542 \pm 0.3869$ | $-30.72 \pm 0.42$ | $-186.76 \pm 0.47$ | 0.965 | $1.71\sigma$ vs Early; still $2.37\sigma$ unbound |
| $3.0\sigma$ / $2.5\sigma$ / $2.0\sigma$ clipped | 647 / 642 / 622 | $+0.135$ / $+0.235$ / $+0.283$ | $-30.70$ | $-187.37$ | 0.92 / 0.87 / 0.74 | No outlier leverage |
| 8p (`6p` + acceleration $a_{\alpha*}, a_\delta$) | 649 | $+0.1228 \pm 0.2790$ | $-30.70$ | $-187.38$ | 0.963 | $\Delta\chi^2=0.35$ ($p=0.839$, $\Delta{\rm BIC}=+12.6$) |
| 10p (`6p` + acc + jerk) | 649 | $+0.1180 \pm 0.2820$ | $-30.70$ | $-187.38$ | 0.965 | $\Delta\chi^2=0.62$ ($p=0.961$, $\Delta{\rm BIC}=+25.3$) |

- **Forensic audit of the 79 AGIS-unused valid AL observations:** `75/79` are Sky Mapper (`CCD 0`) detections, which AGIS never includes in AL solutions. Only **`4/653` (`0.6%`)** AF observations were rejected (`astrometric_n_bad_obs_al = 4`), all isolated single-CCD glitches (`tr=18 ccd=7` $+89.1\sigma$ hot-pixel/cosmic-ray jump where the other 8 AF CCDs of that exact transit sit cleanly on the model; plus `tr=22 ccd=2` $-13.7\sigma$, `tr=60 ccd=2` $-7.6\sigma$, `tr=79 ccd=9` $-5.3\sigma$). Zero transits are flagged `multipeak` or `blended`.
- **Residual Gaussianity & transit coherence:** Standardized residuals (`649` obs) show `mean = +0.072`, `std = 0.973`, `MAD × 1.4826 = 0.984`, `|z| > 3` count = `2` (expected `1.8`), `KS p = 0.125`, `Anderson-Darling = 0.562` (`5%` critical value `0.751`), and a Student-$t$ MLE degree of freedom **`ν = 32.4`** (`π = +0.132 ± 0.269 mas`), ruling out heavy-tailed residual contamination. Transit-averaged normalized residuals ($z\sqrt{n_{\rm ccd}}$ across all 75 transits) have `std = 0.950` and `max |z_tr| = 2.15`, confirming zero correlated transit-level systematics.
- **Stability under splits, leave-one-out, scan-angle harmonics, and binary curvature:**
  - **FoV1 vs FoV2** (verified to 100% accuracy via `transit_id` bit 15 across all 23 `106.57`-minute transit pairs) and **Early vs Late** halves show only benign `2.15σ` and `1.71σ` noise fluctuations, and even the positive-fluctuation halves alone remain `2.31–2.37σ` below the bound limit.
  - **Leave-one-year-out** across all 7 years (`2014–2020`) restricts $\varpi_{\rm raw}$ to **`[-0.322, +0.324] mas`**; **leave-one-visibility-period-out** across all 49 periods restricts $\varpi_{\rm raw}$ to **`[+0.019, +0.208] mas`**.
  - **Scan-angle ($\psi$) harmonics:** Adding a 0th harmonic (constant AL offset) gives $\Delta\chi^2 = 1.38$ ($p = 0.24$); 2nd harmonic ($\cos 2\psi, \sin 2\psi$) gives $A_2 = 0.245\text{ mas}$, $\Delta\chi^2 = 1.02$ ($p = 0.60$, $\varpi = +0.086 \pm 0.281$); 2nd+3rd harmonics give $\Delta\chi^2 = 3.25$ for 4 dof ($p = 0.52$). All six $30^\circ$-wide bins of $\psi \bmod 180^\circ$ have $|z| < 0.83$, ruling out blending from the `4.81″` (`PA = 148.2°`, `G = 20.50`) or `6.03″` (`PA = 320.1°`, `G = 17.85`) neighbors or any closer hidden companion.
  - **Acceleration, jerk, and orbital scan:** 8p acceleration (`a_α* = -0.143 ± 0.253`, `a_δ = +0.058 ± 0.256 mas/yr²`, `Δχ² = 0.35`) and 10p jerk (`Δχ² = 0.62`) are pure null detections. A 4-parameter circular-orbit periodogram over `P = 30–3000 d` peaks at `Δχ² = 12.86` (`P = 893 d`, `FAP ≈ 0.70`, `π = +0.305 ± 0.297 mas`), confirming no hidden binary perturbation ruins the unbound parallax.
- **Direct raw-transit profile likelihood & block-bootstrap posterior:**
  - Constraining the 6p fit directly on the 649 AL observations to the Gala `MilkyWayPotential` bound limit ($\varpi_{\rm corr} = 1.624\text{ mas}$, $\varpi_{\rm raw} = 1.5702\text{ mas}$ with `tentative_parallax_bias = -0.0538 mas`) increases $\chi^2$ from `617.36` to `646.36`: **`Δχ² = 29.00` (`5.38σ` unscaled; `5.50σ` scaled by $\sqrt{\chi^2/\nu}$)**.
  - A **5,000-draw visibility-period block bootstrap** (resampling entire 4-day visibility periods with replacement) yields $\varpi_{\rm corr} = +0.163 \pm 0.290\text{ mas}$ with a maximum draw of `+1.369 mas` (**`0 / 5,000` bound draws**).
  - Under a Bailer-Jones exponential distance prior ($L = 1.35\text{ kpc}$), the raw-transit posterior gives $d = 4.34^{+2.47}_{-1.59}\text{ kpc}$, $P({\rm bound}) = 5.9 \times 10^{-10}$, and a 5th-percentile $v_{\rm GC,min} = 1,872\text{ km/s}$; even an aggressive conservative prior ($L = 0.50\text{ kpc}$) gives $d = 2.36^{+0.93}_{-0.64}\text{ kpc}$, $P({\rm bound}) = 1.7 \times 10^{-8}$, and 5th-percentile $v_{\rm GC,min} = 1,282\text{ km/s}$.

### Raw Gaia DR4 `EPOCH_PHOTOMETRY` Audit
Across `77` G-band transits (`5.18 yr`), `J0839-4758` has weighted-mean `G = 20.116`, `RMS = 0.055 mag`, `χ²/dof = 2.68`, and an MLE intrinsic scatter of `3.1%` (`0.033 mag`), with zero secular drift (`+0.0027 ± 0.0043 mag/yr`, `p = 0.53`), zero scan-angle modulation (`Δχ² = 2.9` for 4 dof, `p = 0.57`), and zero coherent short-timescale correlation across `21` `106.5`-min FoV1–FoV2 pairs (`r = -0.137`, `p = 0.55`). While a naive Lomb-Scargle scan (`0.05–500 d`) peaks at `P = 0.0779 d` (Baluev `FAP = 5.7 × 10⁻⁵`), a **200-shuffle Monte Carlo permutation test proves this peak is a sampling-window false alarm (`MC FAP = 0.310`; median null peak power `0.348` vs observed `0.362`)**. Five large single-transit `RP` spikes (up to `13,009 e⁻/s` at `ψ = +36.2°`, aligned with the `14.5″` `G = 18.59` neighbor at `PA = 35.1°`) explain the raw `RP` dispersion while `G` remains completely quiet.

---

## 2. Deep Multi-Survey Archival Audit, 10-Band Optical–NIR SED & Classification

### Archival Spectroscopy, X-Ray, UV, and Multi-Epoch Astrometry Check
- **Zero archival spectroscopy:** Queries of **ESO Archive `ivoa.ObsCore`** return `126` public products covering `J0839-4758`—strictly **VPHAS+ OmegaCAM** imaging/catalogs (`14` images, `14` Phase-3 source lists; field `vphas_1318`, Jan–Mar 2017), **VVVX VIRCAM** imaging/catalogs (`48` images, `48` Phase-3 source lists; tile `e0626`, 2017–2019), and `2` ELT-GSC tables—with **zero VLT/FORS2, X-SHOOTER, MUSE, UVES, FLAMES, or EFOSC2 spectra**.
- **High-energy & UV non-detections:** Zero detections within `15–30″` in **eROSITA eRASS1** (`J/A+A/682/A34/erass1-m`, `r = 30″`), **4XMM-DR13** (`20″`), **Chandra CSC2** (`20″`), **GALEX AIS** (`15″`), **AllWISE**, **CatWISE2020**, and **2MASS PSC** (where only the `6.0″` neighbor `2MASS 08395022-4758252` is detected).
- **41.9-year six-survey astrometric lock:** Propagating Gaia DR4 (`2017.5`) at `189.88 mas/yr` matches **UKST GSC 2.3** (`1976.996`, `Δpos_static = 8.67″` → residual `1.13″`), **SkyMapper DR4** (`441505638`, `2016.94`, `i_psf = 19.466`, residual `0.091″`), **VPHAS+** (`2017.05–2017.18`, residuals `0.095–0.203″`), **DECaPS2** (`2268054993595742233`, `2018.709`, residual `0.051″`), and **VVVX** (`2018.84–2018.87`, residuals `0.112–0.192″`).

### Newly Extracted 10-Band Epoch-Matched SED (`0.35–2.16 μm`)
Because VPHAS+ field `vphas_1318` (2017) and VVVX outer-disk tile `e0626` (2017–2019) post-date the merged VPHAS+ DR2/ER3 and VIRAC V2 tables, we extracted `J0839-4758` directly from the **raw ESO Phase-3 FITS measurement catalogs** at exact epoch-propagated coordinates. Every VVVX chip was anchored directly to `105–243` same-chip **2MASS** calibrators (`|ZP_off| <= 0.025 mag`, median error `< 0.004 mag`), and VPHAS+ `Hα` was anchored to `228` same-night, same-CCD field stars:

| Survey / Band | $\lambda_{\rm eff}$ ($\mu$m) | Epoch | Epoch Resid. | Magnitude | System | Notes |
|---|---:|---:|---:|---:|---|---|
| VPHAS+ `u_SDSS` | 0.355 | 2017.18 | — | $> 21.28$ ($> 22.19$ AB) | 5$\sigma$ limit | Non-detection in 2 $\times$ 150 s |
| DECaPS2 `g` | 0.477 | 2018.71 | 0.051″ | $21.190 \pm 0.012$ | AB | VPHAS+ confirms $21.24 \pm 0.06$ |
| DECaPS2 `r` | 0.637 | 2018.71 | 0.051″ | $20.088 \pm 0.013$ | AB | VPHAS+ confirms $20.17 \pm 0.05$ |
| VPHAS+ `NB_659` (`Hα`) | 0.659 | 2017.05 | 0.157″ | $19.950 \pm 0.146$ | CASU Vega | $\Delta(r-{\rm H}\alpha) = -0.015 \pm 0.154$ vs MS |
| DECaPS2 `i` | 0.777 | 2018.71 | 0.051″ | $19.509 \pm 0.008$ | AB | SkyMapper DR4 confirms $19.466$ |
| DECaPS2 `z` | 0.916 | 2018.71 | 0.051″ | $19.330 \pm 0.009$ | AB | Clean point source |
| DECaPS2 `Y` | 0.989 | 2018.71 | 0.051″ | $19.190 \pm 0.016$ | AB | Peak of $f_\nu$ SED |
| VVVX `J` (2 nights) | 1.235 | 2018.85 | 0.19″ | $18.488 \pm 0.060$ ($19.398$ AB) | 2MASS Vega | Calibrated vs 241–243 2MASS stars |
| VVVX `H` (2 exp.) | 1.662 | 2018.84 | 0.11″ | $18.172 \pm 0.123$ ($19.562$ AB) | 2MASS Vega | Calibrated vs 105–158 2MASS stars |
| VVVX `Ks` (2 nights) | 2.159 | 2018.8–19.2 | — | $> 17.64$ ($> 19.49$ AB) | 5$\sigma$ limit | Non-detection (`ZP_off=+0.006`, 115 stars) |

- **VPHAS+ `(r - i)` vs `(r - Hα)` check:** Across `228` same-night, same-CCD field stars (MJD 57771), the main-sequence locus at `J0839-4758`'s VPHAS+ `(r - i) = 0.89 ± 0.06` sits at `(r - Hα)_MS = +0.233 ± 0.03`, vs `J0839-4758`'s `(r - Hα) = +0.218 ± 0.154` (**`Δ(r - Hα) = -0.015 ± 0.154 mag`**). This rules out strong H$\alpha$ emission (no CV/flare activity) while remaining consistent within `±0.15 mag` with either a weak-H$\alpha$ late-type star or an H-deficient continuum object.

### Smoking-Gun Empirical Discovery: `-0.40 mag` NIR Deficit vs Same-Chip Field Stars
Comparing `J0839-4758` directly against **`150` clean Gaia DR4 × VVVX field stars within `1.5′` on the exact same VIRCAM chips** (completely independent of extinction law or zeropoint assumptions) reveals a stark anomaly:

| Sample (Exact Same Chips) | `BP - RP` | `G - J` (mag) | `RP - J` (mag) | `J - H` (mag) | `i_AB - J_Vg` | `Y_AB - J_AB` |
|---|---:|---:|---:|---:|---:|---:|
| Field stars (`BP-RP ∈ [1.50, 1.72]`, `N=20`) | 1.60 | $+2.028 \pm 0.102$ | $+1.223 \pm 0.106$ | $+0.569 \pm 0.084$ | — | — |
| Faint field (`G > 19.2`, `BP-RP ∈ [1.45, 1.75]`, `N=22`) | 1.59 | $+2.028 \pm 0.098$ | $+1.223 \pm 0.100$ | $+0.523 \pm 0.103$ | — | — |
| Immediate neighbor (`4.89″`, `G=20.50`, `J=18.50`) | 1.57 | $+2.00$ | $+1.22$ | — | $+1.403$ | $+0.110$ |
| **`J0839-4758` (`G=20.12`, `J=18.49`)** | **1.61** | **`+1.633 ± 0.060`** | **`+0.837 ± 0.060`** | **`+0.316 ± 0.137`** | **`+1.021`** | **`-0.208`** |
| **Offset (`J0839` $-$ Field)** | — | **`-0.395` (`-3.4σ`, 0.0th pct)** | **`-0.386` (`-3.3σ`, 0.0th pct)** | **`-0.25` (`-1.6σ`)** | **`-0.38` vs nb** | **`-0.32` vs nb** |

`J0839-4758` is **`0.40 mag` bluer in `G - J` and `0.39 mag` bluer in `RP - J` than ALL `22/22` faint field stars (`0.0th` percentile)** of the same `BP - RP`, and **`0.38 mag` bluer in `i - J` and `0.32 mag` bluer in `Y - J`** than its `4.89″` normal-star neighbor of identical `J` magnitude and `BP - RP`!

### SED Modeling & D6 vs Normal K Dwarf / sdB Classification
Using the Schlafly & Finkbeiner (2011) total sightline column (`E(B-V)_SF11 = 0.676 ± 0.036 mag`, `SFD = 0.786 mag`) and the empirical 904-star Gaia DR4 3D sightline extinction curve (`E(B-V) ≈ 0.28–0.33` at `1.0–2.5 kpc`, rising to `0.42–0.47` at `2.5–7 kpc`):

1. **Hot D6 / `sdB` / `sdO` / `DA` White Dwarfs (`Teff >= 9,000–40,000 K`) — DECISIVELY RULED OUT:** Even pushed to the full SF11 Galactic dust ceiling (`E(B-V) = 0.72`), a `9,000 K` LP 40-365–like star gives `χ² = 442` and a `>=15,000 K` `sdB`/hot D6 (`J1235-3752`, `J0927-6335`, `J0546+0836`, `J1332-3541`) gives `χ² >= 1,544` while violating the VPHAS+ `u_AB > 22.19` 5$\sigma$ non-detection by `>1.2 mag`.
2. **Normal Solar-Metallicity K/M Dwarfs (`Teff = 3,870–5,270 K`) — STRONGLY DISFAVORED:** Simultaneous fits to `(g-r, r-i, i-z, i-J, J-H, BP-RP)` give `χ² = 41–235` for 5 dof (`K0V–M0V`), failing by `0.36–0.74 mag` in `i - J` and `0.20–0.35 mag` in `J - H`. Physically, normal H-rich K dwarfs exhibit a strong `H⁻` opacity-minimum NIR bump (`G - J ≈ +2.03`, `Y_AB - J_AB ≈ +0.11`), which is **absent** in `J0839-4758` (`0.0th` percentile of field stars).
3. **Favored Interpretation — Optically Blanketed, Bloated Cool D6 / Type Ia Supernova Survivor (`d ~ 1.0–1.8 kpc`, `R_phot ~ 0.14–0.26 R_sun`):** Fitting *only* the red-optical + NIR continuum (`i, z, Y, J, H`) at `E(B-V) = 0.30–0.68` yields **`Teff = 5,360–7,550 K`**, **`R_phot(1.0–1.5 kpc) = 0.11–0.21 R_sun`**, and `Ks_Vega = 17.85–17.90` (matching the VVVX `Ks > 17.64` non-detection), while predicting an **optical flux suppression of `Δg ≈ +0.41 mag` and `Δr ≈ +0.22 mag`** (plus `u_AB ~ 22.0–22.2`). This exact signature—suppressed `u, g, r` relative to a warmer `i, z, Y, J, H` continuum lacking an `H⁻` NIR bump—is naturally produced by **heavy `C2` Swan-band (`4737, 5165, 5635, 6191 Å`), `C I`, `O I`, `Mg I`, and Fe-peak optical blanketing in an H-deficient, puffed-up C/O-rich D6 white dwarf atmosphere**, right at the radius scale (`0.14–0.25 R_sun`) and luminosity (`M_G,0 = 8.0–9.3`) of cooled/reddened `D6-1/2/3` survivors (for reference, SkyMapper DR4 gives `D6-1` `(g-r)_0 = +0.06`, `(r-i)_0 = -0.09`, `(i-z)_0 = -0.11` at `Teff ~ 7,500 K`; a slightly cooler `~5,500–6,500 K` D6 analog with stronger `C2`/metal blanketing and `E(B-V) ~ 0.35–0.55` reproduces all 10 bands!).
4. **Alternative — Extreme Metal-Poor or Carbon-Enhanced Halo Subdwarf (`d ~ 2.0–4.5 kpc`):** A sub-luminous warm G/K halo subdwarf (`Teff ~ 5,500–6,000 K`, `E(B-V) ~ 0.50–0.60`, `R ~ 0.5–0.7 R_sun`) with carbon band blanketing (`CEMP`) could also reduce `G - J` and depress `g, r`, though it requires a much larger distance (`d ~ 3–5 kpc`, pushing $v_{\rm GC,min}$ to an extreme `2,700–4,500 km/s`) and higher extinction. Optical spectroscopy (8m class) will cleanly distinguish C/O D6 lines from a metal-poor/CEMP subdwarf in ~20–30 minutes.

---

## 3. Vela-Region Supernova Remnant & Open-Cluster Back-Trace

`J0839-4758` (`l = 266.255°, b = -3.859°`) moves along `PA = 189.31°` (`pm_l* = +130.13`, `pm_b = -138.28 mas/yr`), tracing backward along `PA = 9.31°` (NNE) directly through the Galactic midplane (`z = 0`) **`64–92 kyr` ago** (`d = 1.03–2.50 kpc`, `RV ∈ [-1000, +1000] km/s`) at `R_GC = 8.29–8.83 kpc` (`l_cross ≈ 262.6°`).

### Galactic Supernova Remnants: All Known SNRs Ruled Out
Tracing the exact 2D great-circle backward ray (RV-independent) against all **295 SNRs in Green's catalog (`VII/278`)** plus recent post-2017 Vela/Antlia/Puppis discoveries (`Hoinga G249.5+24.5`, `Antlia G275.5+18.4`, `Diprotodon G278.94+1.35`, `Ancora G288.8-6.3`):

| SNR | Alias | `sep_now` | Backward `along` | `impact` | $R_{\rm SNR}$ | `imp / R` | $t_{\rm kin}$ (kyr) | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `G263.9-03.3` | Vela (XYZ) | 2.36° | 1.94° | 1.35° | 2.12° | 0.63 | 36.8 | **Ruled out:** foreground ($d=0.29\text{ kpc}$, $+12.2\sigma$ plx) & age $11\text{ kyr}$ |
| `G266.2-01.2` | Vela Jr. | 2.64° | 1.92° | 1.81° | 1.00° | 1.81 | 36.4 | **Ruled out:** outside shell (`1.81 R`) & age $2.4$–$5.1\text{ kyr}$ |
| `G261.9+05.5` | — | 10.28° | 9.76° | 3.25° | 0.33° | 9.74 | 185.0 | **Ruled out:** misses by `9.7 R` |
| `G260.4-03.4` | Puppis A | 5.86° | 4.30° | 3.98° | 0.50° | 7.96 | 81.6 | **Ruled out:** misses by `8.0 R` & age $4\text{ kyr}$ |
| `G272.2-03.2` | — | 5.99° | 0.00° | 5.99° | 0.12° | 47.9 | 0.0 | **Ruled out:** ahead of star |
| `G249.5+24.5` | Hoinga | 32.71° | 31.90° | 7.63° | 2.20° | 3.47 | 604.8 | **Ruled out:** misses by `7.6°` (`3.5 R`) |

**Conclusion:** No known Galactic SNR is associated with `J0839-4758`, consistent with a `~70–100 kyr` flight time from a `1–2.5 kpc` disk launch site (where any Type Ia SNR fades into the ISM in `<50 kyr`).

### Open-Cluster Back-Trace & Look-Elsewhere Monte Carlo
We tested all **`648` Cantat-Gaudin et al. (2020) open clusters within `45°`** using exact relative proper motions (`t < 5 Myr`). All nearby Vela/Puppis foreground associations (`Vela OB2 / Pozzo 1`, `IC 2391`, `NGC 2547`, `Trumpler 10`, `NGC 2516`) are excluded at `8–24σ` in parallax (`d = 148–427 pc`). Four mid-distance clusters lie near the 2D backward ray:
- **`Collinder 197`** (`d = 955 pc`, `+3.28σ` plx, `14 Myr`): `imp = 0.012° = 0.20 pc` (`0.08 r50`), `t = 126.0 kyr`
- **`NGC 2659`** (`d = 2,095 pc`, `+1.19σ` plx, `44 Myr`): `imp = 0.070° = 2.58 pc` (`1.68 r50`), `t = 55.9 kyr`
- **`Pismis 8`** (`d = 1,903 pc`, `+1.37σ` plx, `32 Myr`): `imp = 0.082° = 2.72 pc` (`2.41 r50`), `t = 32.1 kyr`
- **`UBC 246`** (`d = 2,120 pc`, `+1.17σ` plx, `316 Myr`): `imp = 0.112° = 4.13 pc` (`1.12 r50`), `t = 57.8 kyr`

However, a **360-angle plane-crossing Monte Carlo look-elsewhere test** (rotating the backward ray across all Galactic-plane-crossing PAs with `|plx_σ| <= 3.5`, `t < 500 kyr`) proves that the Vela–Puppis disk is too densely populated with open clusters to claim a 2D association: a random plane-crossing ray passes within `0.20 pc` (`Collinder 197`) **`10.8%`** of the time (`0.012°`: `21.4%`), within `1.0 r50` **`61.9%`** of the time, and within `2.6 pc` (`NGC 2659`, at `|plx_σ| <= 2`) **`54.2%`** of the time (median random closest impact = `1.68 pc`). Thus, no cluster origin is claimed; these clusters serve solely as testable 3D targets once `RV` is measured.

---

## 4. Updated Confidence & Next Steps

- **Confidence:** **Very High** that `J0839-4758` is a genuine, isolated, `>5.3σ` unbound Milky Way hypervelocity star (now confirmed directly at the raw Gaia DR4 AL CCD transit level), and **Elevated** that it is a **cool, optically blanketed D6 / Type Ia supernova survivor white dwarf** (rather than a normal solar-metallicity K dwarf), based on the new `-0.40 mag` (`0.0th`-percentile) empirical NIR deficit in VVVX × Gaia DR4 × DECaPS2.
- **Highest-value next observation:** A single `~20–30 min` low-resolution optical spectrum (`4000–9000 Å`, e.g. VLT FORS2, Magellan IMACS/LDSS3, or Gemini South GMOS) will immediately measure `RV` and distinguish a carbon/oxygen-blanketed D6 survivor (`C2/C I/O I/Mg I`) from an extreme metal-poor/CEMP halo subdwarf.
