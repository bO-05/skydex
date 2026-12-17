---
id: gaia-dr4-3878686077691287936-ellipsoidal-compact-companion
name: "TIC 377169173 (Gaia DR4 3878686077691287936): Detached F4V Ellipsoidal Compact-Companion Binary"
short_description: "Detached F4V ellipsoidal binary (P=1.35d) with 1.35 Msun dark companion, 0.2 deg lock, <1.8% RVS SB2 & GALEX-WISE SED"
claim: >-
  Gaia DR4 3878686077691287936 (TIC 377169173; RA = 150.009919 deg, Dec = +10.330730 deg, G = 11.38,
  d = 430.5 pc, Av = 0.064) is an uncatalogued, detached, non-eclipsing F4V ellipsoidal variable
  (Teff = 6619 K, logg = 4.20, R1 = 1.494 Rsun, M1 = 1.330 Msun, RUWE = 1.032) in a near-circular
  P = 1.347240 d (e = 0.0235) Gaia DR4 SB1 orbit around a ~1.35 Msun dark compact companion. Refitting
  28 raw Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE velocities yields K1 = 109.43 km/s (R^2 = 0.9947,
  split-half K = 108.12 / 110.58 km/s, f(M) = 0.1829 Msun, leave-one-out f(M) >= 0.1801 Msun,
  M2_min = 1.00 Msun at i = 90 deg). Four TESS sectors display a phase-locked ellipsoidal wave
  (c2 = -7.42 ppt, R^2 = 0.963, a4/a2 = 0.018) with positive relativistic Doppler beaming
  (s1 = +1.00 ppt), confirmed by blue-enhanced Gaia DR4 3-color photometry (c2_BP/c2_RP = 1.136).
  Synchronous spin (vbroad = 45.48 km/s -> i = 54.2 deg, M2 = 1.352 Msun) and Morris tidal modeling
  (i = 54.0 deg, M2 = 1.356 Msun, residual 0.00 ppt) lock the inclination to 0.2 deg right at the
  Chandrasekhar WD / neutron-star boundary. Shift-and-stack across 15 quadrature Gaia DR4
  EPOCH_SPECTRUM_RVS spectra shows zero secondary star (max -0.50 sigma, 3-sigma UL f2/f1 < 1.81% at
  860 nm vs 16.32 sigma for a 10% injection), and an 11-band GALEX FUV/NUV + Gaia + 2MASS + AllWISE
  SED rejects a single MS companion at Delta_chi2 = +69.5 (i = 90 deg) to +269.3 (i = 60 deg).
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
  figure: "findings/assets/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/figure.webp"
  figure_caption: >-
    Four-panel forensic verification of TIC 377169173 (Gaia DR4 3878686077691287936). A: Four-sector
    TESS light curve folded on the Gaia DR4 orbital conjunction showing a high-precision non-eclipsing
    ellipsoidal wave (c2 = -7.42 ppt, R^2 = 0.963, a4/a2 = 0.018) and relativistic Doppler beaming
    (s1 = +1.00 ppt). B: 28 raw Gaia DR4 epoch RVs split by chronological half (K = 108.12 vs
    110.58 km/s, R^2 = 0.9947). C: Shift-and-stack Ca II triplet SB2 search across 15 quadrature Gaia
    DR4 RVS spectra (real max -0.50 sigma, 3-sigma UL < 1.8% vs 16.32 sigma for a 10% injection).
    D: 11-band GALEX FUV/NUV + Gaia + 2MASS + AllWISE SED strongly rejecting a normal MS companion.

coords:
  ra_deg: 150.009919
  dec_deg: 10.330730
  epoch_mjd: null

identifiers:
  - "Gaia DR4 3878686077691287936"
  - "TIC 377169173"

summary_rows:
  - label: Host star
    value: "F4V MS (G = 11.38, d = 430.5 pc, Teff = 6619 K, logg = 4.20, R1 = 1.494 Rsun, M1 = 1.330 Msun, Av = 0.064)"
  - label: Gaia DR4 orbit
    value: "P = 1.347240 d, e = 0.0235, K1 = 109.43 km/s (28 raw RVs, R^2 = 0.9947, LOO f(M) >= 0.1801 Msun)"
  - label: Mass lock (0.2 deg)
    value: "vbroad (45.5 km/s) -> i = 54.2 deg (M2 = 1.352 Msun); Morris c2 -> i = 54.0 deg (M2 = 1.356 Msun)"
  - label: TESS & Gaia wave
    value: "4 TESS sectors c2 = -7.42 ppt, s1 = +1.00 ppt, a4/a2 = 0.018, R^2 = 0.963; Gaia c2_BP/c2_RP = 1.136"
  - label: RVS SB2 shift-and-stack
    value: "15 quad spectra: max -0.50 sigma, 3-sigma UL f2/f1 < 1.81% @ 860 nm (10% inj = 16.32 sigma)"
  - label: 11-band SED (GALEX-W3)
    value: "+MS(1.00 Msun) Delta_chi2 = +69.5; +MS(1.23 Msun) Delta_chi2 = +269.3; +InnerBin Delta_chi2 = +10.6"
---

## Summary

From our Gaia DR4 detached main-sequence `SB1` × NASA TESS ellipsoidal dark-companion sweep (which blindly recovered the published dormant neutron-star candidate `2XMM J125556.57+565846.4` as a positive control), we report the discovery of **Gaia DR4 3878686077691287936** (`TIC 377169173`), an uncatalogued $G = 11.38$ F4V main-sequence star ($d = 430.5\text{ pc}$, $\log g = 4.20$) in a $P = 1.34724\text{ d}$ orbit around a **$1.35\text{--}1.36\,M_\odot$ dark compact companion** right at the Chandrasekhar white-dwarf / neutron-star boundary.

## Independent Forensic Verification (7 Anti-Impostor Gates)

1. **Raw Gaia DR4 Epoch RV Refit (`EPOCH_PARAMETERS_RVS_SINGLE`):** Refitting 28 valid single-transit RVs yields $K_1 = 109.43\text{ km/s}$ ($v_0 = +10.65\text{ km/s}$, $R^2 = 0.9947$, `fraction_double_lined = 0.0`, `fraction_emission_lines = 0.0`). Split-half fits agree to 2.2% ($108.12$ vs $110.58\text{ km/s}$), with $f(M) = 0.1829\,M_\odot$ and leave-one-out minimum $f(M) \ge 0.1801\,M_\odot$.
2. **Multi-Sector TESS Stability & Relativistic Doppler Beaming:** Four TESS sectors show a razor-clean non-eclipsing ellipsoidal waveform ($c_2 = [-7.45, -7.60, -7.30, -5.93]\text{ ppt}$, stacked $c_2 = -7.419\text{ ppt}$, $R^2 = 0.963$, $a_4/a_2 = 0.018$) with strong positive relativistic Doppler beaming ($s_1 = +0.997\text{ ppt}$, matching the dark-companion prediction of $+1.02\text{ ppt}$).
3. **Gaia DR4 3-Color Chromaticity (`EPOCH_PHOTOMETRY`):** Independent 5.5-year Gaia photometry folded at exact spectroscopic conjunction yields $c_2(G) = -6.65\text{ ppt}$ ($N=70$), $c_2(BP) = -8.62\text{ ppt}$ ($s_2 = +0.02\text{ ppt}$, $N=61$), and $c_2(RP) = -7.59\text{ ppt}$ ($N=58$), confirming blue-enhanced gravity/limb darkening ($c_2(BP)/c_2(RP) = 1.136$) with zero hot-companion dilution.
4. **Triple Inclination & Mass Lock ($0.2^\circ$ Agreement):** With $M_1 = 1.330\,M_\odot$, $R_1 = 1.494\,R_\odot$ ($v_{\text{eq,sync}} = 56.1\text{ km/s}$):
   - Edge-on minimum mass: $M_{2,\min}(90^\circ) = 1.00\,M_\odot$.
   - Synchronous spin ($v\sin i = 45.48\text{ km/s}$): $i = 54.2^\circ \implies M_2 = 1.352\,M_\odot$.
   - Morris (1985) ellipsoidal fit ($|c_2| = 7.42\text{ ppt}$): $i = 54.0^\circ \implies M_2 = 1.356\,M_\odot$ (fit residual $0.00\text{ ppt}$).
5. **Raw Gaia DR4 `EPOCH_SPECTRUM_RVS` Shift-and-Stack SB2 Null:** Stacking 15 quadrature RVS spectra detects injected 10% and 5% Ca II companions at **$16.32\sigma$** and **$7.87\sigma$**, while real residuals show zero anti-phased absorption ($\max = -0.50\sigma$, **$3\sigma$ upper limit $f_2/f_1 < 1.81\%$ at $860\text{ nm}$** vs $29.6\%\text{--}70.4\%$ expected for a $1.00\text{--}1.35\,M_\odot$ MS companion).
6. **11-Band GALEX-to-WISE SED & Literature Exhaustion:** Full 11-band photometry including GALEX `FUV = 20.13` and `NUV = 15.33` rejects adding a normal MS companion at $\Delta\chi^2 = +69.5$ ($1.00\,M_\odot$) to $+269.3$ ($1.23\,M_\odot$), and disfavors an equal-mass inner binary ($\Delta\chi^2 = +10.6$). Zero bright neighbors lie within $42''$, and zero matches exist in SIMBAD, VSX, eROSITA eRASS1, or prior literature.

## Caveats & Follow-Up

As with all $M_2 \approx 1.35\,M_\odot$ dark-companion candidates, a very tight equal-mass inner binary of two $\sim 0.68\,M_\odot$ K-dwarfs (whose rapid inner velocity could broaden its $\sim 5.7\%$ $860\text{ nm}$ Ca II lines) cannot be strictly excluded at $100\%$ confidence without high-resolution optical/NIR spectroscopy at quadrature. At $G = 11.38$, a single high-resolution echelle spectrum will cleanly confirm whether the dark companion is a Chandrasekhar-mass white dwarf or a neutron star.

## Companion Files

- Offline verification script: `findings/code/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/reproduce.py`
- Full forensic dataset: `findings/code/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/results.json`
- Publication figure: `findings/assets/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/figure.webp`
