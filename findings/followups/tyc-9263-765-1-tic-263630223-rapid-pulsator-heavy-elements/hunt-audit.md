---
parent: tyc-9263-765-1-tic-263630223-rapid-pulsator-heavy-elements
id: hunt-audit
title: "Independent audit: real new cool roAp star candidate, not a Przybylski's Star analog"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: "Live ESO UVES, MAST TESS, Gaia DR4, SIMBAD, and GALAH DR3/DR4 audits confirm the 15.84-min pulsation and Nd III/Pr III excess, identify why ESO 111.2558.001 observed it, and rule out a Przybylski's Star analog (solar Fe, ordinary cool roAp)."
evidence:
  - label: ESO 111.2558.001 origin
    value: "PI S. Borisov survey of GALAH young [alpha/Fe]-rich, high-Li dwarfs (26 targets; 0 telbib papers)"
  - label: Prior art (SIMBAD / GALAH)
    value: "SIMBAD otype '*' (1 ref: GALAH DR3); GALAH DR3 already listed [Nd/Fe]=+1.47, [Eu/Fe]=+1.15; 0 prior pulse papers"
  - label: TESS S65 independent check
    value: "f = 90.92416 d^-1 (15.837 min), amp = 284.8 ppm (SNR = 14.8, N = 10,206 QLP 200-s pts)"
  - label: UVES vs Przybylski (HD 101065)
    value: "Matched H-alpha Teff (~6500 K), solar Fe (Fe I 5434 depth 0.47 vs 0.29), Nd III 5845/Fe I 5434 = 0.51 vs 2.24"
  - label: Gaia DR4 & GALAH Fe-peak
    value: "M_G = 2.685, BP-RP = 0.767, RUWE = 0.965, NSS = 0; GALAH DR3/DR4 [Fe/H] = +0.29 / +0.035 (no Fe depletion)"
  - label: Hunt-fit & verdict
    value: "Verified new cool roAp candidate (not a Przybylski analog, extreme r-process, or CEMP star)"
---

## Findings

An independent audit of **`TYC 9263-765-1`** (`TIC 263630223`, `Gaia DR4 5799134769442832640`, `GALAH 190211004301273`) was conducted using live queries to ESO Science Archive TAP/schedules, raw VLT/UVES Phase-3 FITS spectra (compared directly against Przybylski's Star `HD 101065` and a program peer), MAST TESS QLP light curves, ESA Gaia DR4 TAP, Data Central GALAH DR3/DR4, SIMBAD, and OpenAlex.

### 1. Prior Art & Origin of ESO Program `111.2558.001`
- **ESO Program `111.2558.001` (`0111.D-0046(A)`):** Querying ESO's archive schedule and proposal abstract confirms that PI Svyatoslav Borisov (with Soubiran, Charbonnel, Lagarde, Casamiquela, Hill, Fernández-Alvar, and Prantzos) was awarded 29.4 h on VLT/UVES for *"Understanding the origin of young and extremely [alpha/Fe]-rich dwarf stars in the Milky Way"* (26 targets, 52 Phase-3 spectra; `0` publications in ESO `telbib` and `Publication(s): N/A` in ESO schedule). It was **not** a targeted Ap/roAp survey.
- **Why GALAH selected it:** Live Data Central queries show `GALAH DR3` (`galah_dr3.main_star`, Buder et al. 2021) gave `flag_sp = 0`, `Teff = 6335 K`, `logg = 3.94`, `[Fe/H] = +0.291 ± 0.069`, `[alpha/Fe] = +0.149` (driven by `[Ti/Fe] = +0.531` with solar Mg/Si), and `[Li/Fe] = +1.339 ± 0.075` (a classic `6708 Å` Li/rare-earth blend in cool Ap stars). Importantly, **GALAH DR3 already cataloged its heavy-element excesses** (`[La/Fe] = +0.92`, `[Ce/Fe] = +1.09`, `[Nd/Fe] = +1.47`, `[Sm/Fe] = +0.86`, `[Eu/Fe] = +1.15`, `[Y/Fe] = +0.96`, all `flag = 0`), and `GALAH DR4` (`galah_dr4.mainstartable`) lists `Teff = 6447 K`, `[Fe/H] = +0.035 ± 0.056`, `[Cr/Fe] = +0.136`, `[Ba/Fe] = -0.032`, `[Y/Fe] = +0.713`, `[Nd/Fe] = +1.369 ± 0.044`.
- **SIMBAD & literature:** SIMBAD lists object type `*` with no spectral type and only **1 reference** (`2021MNRAS.506..150B`, GALAH DR3). OpenAlex returns `0` works for `"TYC 9263-765-1"`, `"TIC 263630223"`, `"5799134769442832640"`, and `"190211004301273"`. (VizieR mirrors timed out during this audit; Holdsworth+2021/2024 and VSX absence remains consistent with SIMBAD/OpenAlex and the submitter's logs.) No prior report of the rapid pulsation was found.

### 2. Independent Verification of TESS, Gaia DR4, and UVES Data
- **TESS rapid pulsation confirmed:** An independent FFT Lomb-Scargle periodogram on MAST QLP Sector 65 (`hlsp_qlp_tess_ffi_s0065-0000000263630223_tess_v01_llc.fits`, `N = 10,206` quality-0 200-s points) recovers **`f = 90.92416 d^-1` (`P = 15.837 min`)** at **`284.8 ppm` (`SNR = 14.8` across `20–215 d^-1`)**, matching the submission (`90.9232 d^-1`, `283.3 ppm`). The bundled `reproduce_summary.py` executes cleanly.
- **Gaia DR4 astrometry & parameters:** `G = 10.672`, `BP-RP = 0.767` (`(BP-RP)_0 = 0.764`), `parallax = 2.5269 ± 0.0064 mas` (`d = 395.7 pc`), `M_G = 2.685` (`M_{G,0} = 2.679`), `RUWE = 0.965`, `vbroad = 15.37 ± 1.37 km/s`, `phot_variable_flag = NON_VARIABLE`, and `0` rows in `gaiadr4.nss_two_body_orbit`. `gaiadr4.ap_rvs` gives `Teff_gspspec_calib = 6495 K`, `logg_gspspec_calib = 3.75`, `[M/H]_gspspec_calib = -0.165` (`[M/H]_gspspec_ann = -0.078`), `R = 1.92 R_sun`, `L = 5.98 L_sun`, `M = 1.40 M_sun` — squarely inside the cool roAp instability strip.
- **UVES rare-earth excess confirmed:** Independently measuring ESO `ADP.2023-09-25T11:38:29.400` (`SNR = 76.6`, `R = 42,310`) at `v_topoc = +20.35 km/s` (`±0.30 Å` windows, 92nd-pct continuum) confirms strong doubly-ionized lanthanides: `Nd III 5294.11` (`127.0 mA`), `Nd III 5845.02` (`100.7 mA`), `Nd III 6145.07` (`107.0 mA`), `Pr III 5284.69` (`129.6 mA`), `Pr III 6160.23` (`111.3 mA`), and `Eu II 6645.09` (`69.6 mA`), with 7-line core `Nd III + Pr III = 776.7 mA` vs `321.1 mA` in normal `111.2558.001` peer `BD-08 5781` (`ADP.2023-09-25T11:36:20.472`).

### 3. Przybylski's Star Analog vs. Ordinary Cool roAp Star
Przybylski's Star (`HD 101065`) is defined not merely by `Nd III`/`Pr III` absorption — which is standard in virtually all cool magnetic Ap/roAp stars — but by **severe Fe-peak depletion (`~1–2 dex`) combined with extreme (`+3 to +4 dex`) lanthanide dominance**. Comparing `TYC 9263-765-1` directly against ESO VLT/UVES `HD 101065` (`ADP.2020-07-23T14:50:08.741`, `SNR = 631`) rules out a Przybylski analog:
- **Matched `T_eff` from Hα wings (`±3 / ±5 / ±8 / ±12 Å` normalized flux):** `TYC 9263-765-1` (`0.762 / 0.842 / 0.874 / 0.898`) closely matches `HD 101065` (`0.743 / 0.816 / 0.859 / 0.911`), enabling a direct temperature-matched comparison.
- **No Fe-peak depletion:** `TYC 9263-765-1` has solar-to-super-solar Fe (`GALAH DR3/DR4 [Fe/H] = +0.29 / +0.035`; Gaia DR4 `[M/H]_ann = -0.08`). Its 8-line `Fe I` sum (`1154.0 mA`) exceeds `HD 101065` (`818.4 mA`, even with `HD 101065`'s dense lanthanide blending), and isolated `Fe I 5434.52` / `6494.98` central depths are `0.47` / `0.27` vs `0.29` / `0.18` in `HD 101065`.
- **Ordinary roAp lanthanide strength:** Central line depths (`1 - F_min/F_95`) are 2–4× shallower than `HD 101065`: `Nd III 5845` (`0.24` vs `0.65`), `Pr III 6160` (`0.30` vs `0.59`), `Eu II 6645` (`0.15` vs `0.63`), `Dy III 5730` (`0.08` vs `0.38`), `Ho III 6068` (`0.05` vs `0.27`), and `6707.8 Å` (`42.0 mA` vs `141.1 mA`). The diagnostic `Nd III 5845 / Fe I 5434` depth ratio is **`0.51`** vs **`2.24`** in `HD 101065` (4.4× lower), and `(Nd III + Pr III) / (Fe I + Fe II)` EW ratio is `0.407` vs `0.769`.

### 4. Verdict
**Verified, high-quality discovery of a new cool roAp star candidate — but NOT a Przybylski's Star analog (nor an extreme r-process or CEMP star).** The TESS rapid pulsation (`15.84 min`) and UVES rare-earth anomaly are real, well-audited, and properly attributed to PI S. Borisov's ESO program. For the `atypical-chemical-abundances` hunt specifically, it is a partial/tangential match (standard solar-Fe cool roAp chemistry, with heavy-element excesses already present in GALAH DR3/DR4).
