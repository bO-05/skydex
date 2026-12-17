---
id: gaia-dr4-6790555608096181120-ellipsoidal-compact-companion
name: "TIC 326395240 (Gaia DR4 6790555608096181120): Bright G = 10.25 Ellipsoidal Compact-Companion Binary"
short_description: "Bright G=10.25 F6V ellipsoidal binary with 1.48-1.52 Msun dark companion, 0.9 deg triple lock & <0.8% RVS SB2 limit"
claim: >-
  Gaia DR4 6790555608096181120 (TIC 326395240; RA = 319.900929 deg, Dec = -27.050745 deg, G = 10.25,
  d = 258.5 pc, Av = 0.00) is an uncatalogued, detached, non-eclipsing F6V ellipsoidal variable
  (Teff = 6339 K, logg = 4.10, R1 = 1.625 Rsun, M1 = 1.293 Msun, RUWE = 1.037) in a circular
  P = 2.759705 d (e = 0.0057) Gaia DR4 SB1 orbit with an unseen compact companion. Refitting 33 raw
  Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE velocities yields K1 = 87.23 km/s (R^2 = 0.9995, RMS = 1.17 km/s,
  split-half K = 87.32 / 86.83 km/s, f(M) = 0.1898 Msun, leave-one-out f(M) >= 0.1891 Msun,
  M2_min = 1.00 Msun at i = 90 deg). Five TESS sectors show a rock-steady conjunction-locked ellipsoidal
  wave (c2 = -2.19 ppt, |s2/c2| = 0.011, a4/a2 = 0.019) plus positive relativistic Doppler beaming
  (s1 = +0.78 ppt), corroborated by blue-enhanced Gaia DR4 3-color epoch photometry (c2_BP/c2_RP = 1.403).
  Synchronous rotational broadening (vbroad = 22.8 km/s -> i = 49.9 deg, M2 = 1.48 Msun) and Morris
  ellipsoidal modeling (i = 49.0 deg, M2 = 1.52 Msun) agree to 0.9 deg, placing the dark companion in
  the neutron-star / Chandrasekhar white-dwarf mass regime. Shift-and-stack analysis of 15 quadrature
  Gaia DR4 EPOCH_SPECTRUM_RVS Ca II spectra detects no secondary star (max 0.21 sigma, 3-sigma upper
  limit f2/f1 < 0.79% at 860 nm vs 35.8 sigma for a 10% injection and 68% expected for a 1.48 Msun MS
  star), and the 9-band Gaia+2MASS+AllWISE SED rejects a single main-sequence companion at
  Delta_chi2 = +63.9 (i = 90 deg) to +235.0 (i = 60 deg).
claim_type: new discovery
status: candidate
kind: ellipsoidal-compact-companion-candidate
moving: false
hunt: ellipsoidal-compact-companions
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-16"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: dss2
  blink_surveys: ["dss2", "unwise"]
  figure: "findings/assets/gaia-dr4-6790555608096181120-ellipsoidal-compact-companion/figure.webp"
  figure_caption: >-
    Four-panel forensic verification of TIC 326395240 (Gaia DR4 6790555608096181120). A: Five-sector
    TESS light curve folded on the Gaia DR4 orbital conjunction showing clean non-eclipsing ellipsoidal
    modulation (c2 = -2.19 ppt, a4/a2 = 0.019) and relativistic Doppler beaming (s1 = +0.78 ppt).
    B: 33 raw Gaia DR4 epoch RVs split by chronological half (K = 87.32 vs 86.83 km/s, R^2 = 0.9995).
    C: Shift-and-stack anti-phased Ca II triplet SB2 search across 15 quadrature Gaia DR4 RVS spectra
    (real max 0.21 sigma, 3-sigma UL < 0.8% vs 35.8 sigma for a 10% synthetic companion). D: 9-band
    Gaia+2MASS+AllWISE SED matching a single 6339 K, 1.62 Rsun star and ruling out a normal MS companion.

coords:
  ra_deg: 319.900929
  dec_deg: -27.050745
  epoch_mjd: null

identifiers:
  - "Gaia DR4 6790555608096181120"
  - "TIC 326395240"

summary_rows:
  - label: Host star
    value: "F6V MS (G = 10.25, d = 258.5 pc, Teff = 6339 K, logg = 4.10, R1 = 1.625 Rsun, M1 = 1.293 Msun, Av = 0.00)"
  - label: Gaia DR4 orbit
    value: "P = 2.759705 d, e = 0.0057, K1 = 87.23 km/s (33 raw RVs, R^2 = 0.9995, RMS = 1.17 km/s)"
  - label: Mass function
    value: "f(M) = 0.1898 Msun (leave-one-out >= 0.1891 Msun); M2_min(90 deg) = 1.00 Msun"
  - label: Triple inclination lock
    value: "vbroad (22.8 km/s) -> i = 49.9 deg (M2 = 1.48 Msun); Morris c2 -> i = 49.0 deg (M2 = 1.52 Msun)"
  - label: TESS & Gaia wave
    value: "5 TESS sectors c2 = -2.19 ppt, s1 = +0.78 ppt, a4/a2 = 0.019; Gaia c2_BP/c2_RP = 1.403"
  - label: RVS SB2 shift-and-stack
    value: "15 quad spectra: max 0.21 sigma, 3-sigma UL f2/f1 < 0.79% @ 860 nm (10% inj = 35.8 sigma)"
  - label: Multi-band SED
    value: "9-band BP-W3 chi2 = 3.89; +MS(1.00 Msun) Delta_chi2 = +63.9; +MS(1.23 Msun) Delta_chi2 = +235.0"
---

## Summary

During a systematic cross-match of Gaia DR4 `nss_two_body_orbit` detached main-sequence `SB1` binaries ($M_G \ge 2.0$, $f(M) \ge 0.14\,M_\odot$, targeting the tilted neutron-star and ultra-massive white-dwarf regime below $f(M) = 0.30\,M_\odot$) against multi-sector NASA TESS photometry, we discovered **Gaia DR4 6790555608096181120** (`TIC 326395240`), a bright ($G = 10.25$), nearby ($d = 258.5\text{ pc}$, $A_V = 0.00$) uncatalogued F6V ellipsoidal variable orbiting a **$1.48\text{--}1.52\,M_\odot$ dark compact companion** (neutron star or ultra-massive white dwarf). The same screening pipeline independently recovered the published dormant neutron-star ellipsoidal candidate `2XMM J125556.57+565846.4` as a blind positive control.

## Independent Forensic Verification (7 Anti-Impostor Gates)

1. **Raw Gaia DR4 Epoch RV Refit (`EPOCH_PARAMETERS_RVS_SINGLE`):** Refitting all 33 valid single-transit RVs yields $K_1 = 87.23\text{ km/s}$ ($v_0 = -16.69\text{ km/s}$, $R^2 = 0.9995$, $\text{RMS} = 1.17\text{ km/s}$, `fraction_double_lined = 0.0`, `fraction_emission_lines = 0.0`). Chronological split-half fits agree to 0.5% ($K_{\text{half1}} = 87.32\text{ km/s}$, $K_{\text{half2}} = 86.83\text{ km/s}$), and leave-one-out jackknifing gives $f(M) \ge 0.1891\,M_\odot$ (full $f(M) = 0.1898\,M_\odot$).
2. **Multi-Sector TESS Stability & Relativistic Doppler Beaming:** Five TESS sectors show a stable conjunction-locked ellipsoidal wave ($c_2 = [-2.34, -2.29, -2.29, -2.35, -1.72]\text{ ppt}$, stacked $c_2 = -2.193\text{ ppt}$, $|s_2/c_2| = 0.011$, detached Rucinski ratio $a_4/a_2 = 0.019$) with zero eclipses and a clear positive relativistic Doppler beaming peak at $\phi = 0.25$ ($s_1 = +0.782\text{ ppt}$, matching the pure dark-companion prediction of $+0.84\text{ ppt}$).
3. **Gaia DR4 3-Color Chromaticity (`EPOCH_PHOTOMETRY`):** Independent 5.5-year Gaia photometry folded on the exact spectroscopic conjunction yields $c_2(G) = -3.14\text{ ppt}$ ($N=58$), $c_2(BP) = -4.11\text{ ppt}$ ($N=52$), and $c_2(RP) = -2.93\text{ ppt}$ ($N=49$), giving strongly blue-enhanced chromaticity $c_2(BP)/c_2(RP) = 1.403$ — directly ruling out blue dilution from a hidden hot main-sequence companion.
4. **Triple Inclination & Mass Lock ($0.9^\circ$ Agreement):** With Gaia FLAME parameters $M_1 = 1.293\,M_\odot$, $R_1 = 1.625\,R_\odot$ ($\log g = 4.095$, $T_{\text{eff}} = 6339\text{ K}$, $v_{\text{eq,sync}} = 29.8\text{ km/s}$):
   - Edge-on minimum mass: $M_{2,\min}(90^\circ) = 1.00\,M_\odot$.
   - Synchronous spin ($v\sin i = 22.80\text{ km/s}$): $i = 49.9^\circ \implies M_2 = 1.483\,M_\odot$.
   - Morris (1985) ellipsoidal amplitude ($|c_2| = 2.19\text{ ppt}$): $i = 49.0^\circ \implies M_2 = 1.516\,M_\odot$ (residual $0.01\text{ ppt}$).
5. **Raw Gaia DR4 `EPOCH_SPECTRUM_RVS` Shift-and-Stack SB2 Null:** Stacking primary-subtracted residuals across 15 quadrature RVS spectra ($|v_1 - v_0| \ge 0.45\,K_1$) over trial mass ratios $q = M_2/M_1 \in [0.4, 3.0]$ recovers synthetic 10% and 5% anti-phased Ca II companions at **$35.81\sigma$** and **$18.25\sigma$**, respectively, while real residuals remain dead flat ($\max = 0.21\sigma$, **$3\sigma$ upper limit $f_2/f_1 < 0.79\%$ at $860\text{ nm}$**). A normal $1.00\,M_\odot$ ($i=90^\circ$) or $1.48\,M_\odot$ ($i=50^\circ$) MS star would contribute $28.6\%$ or $68.1\%$ at $860\text{ nm}$ ($>100\sigma$).
6. **Multi-Band SED & Crowding/Literature Exhaustion:** The 9-band Gaia+2MASS+AllWISE SED ($\text{BP}$ through $\text{W3}$) fits a single $6339\text{ K}, 1.625\,R_\odot$ star ($\chi^2 = 3.89$) and strongly rejects adding a main-sequence companion ($\Delta\chi^2 = +63.9$ for $M_{2,\min} = 1.00\,M_\odot$; $+235.0$ for $1.23\,M_\odot$; $+9.9$ for an equal-mass inner K-dwarf binary). Zero bright neighbors ($\Delta G \le 3$) lie within $42''$, and zero entries exist in SIMBAD, AAVSO VSX, eROSITA eRASS1, or prior literature.

## Caveats & Follow-Up

While a single main-sequence companion is ruled out by $>100\sigma$ in RVS shift-and-stack and $\Delta\chi^2 > +63$ in the SED, a compact equal-mass inner binary of two $\sim 0.74\,M_\odot$ K-dwarfs (whose rapid inner orbital velocity could broaden its $5.5\%$ $860\text{ nm}$ Ca II lines) remains a low-probability triple-star impostor. A single high-resolution optical/NIR spectrum at quadrature (e.g., HARPS/ESPRESSO/CHIRON at $G = 10.25$) and GALEX/Swift UV photometry will definitively distinguish a $1.5\,M_\odot$ neutron star or ultra-massive white dwarf from an inner K+K binary.

## Companion Files

- Offline verification script: `findings/code/gaia-dr4-6790555608096181120-ellipsoidal-compact-companion/reproduce.py`
- Full forensic dataset: `findings/code/gaia-dr4-6790555608096181120-ellipsoidal-compact-companion/results.json`
- Publication figure: `findings/assets/gaia-dr4-6790555608096181120-ellipsoidal-compact-companion/figure.webp`
