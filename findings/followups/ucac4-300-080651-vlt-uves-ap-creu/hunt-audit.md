---
parent: ucac4-300-080651-vlt-uves-ap-creu
id: hunt-audit
title: "Independent audit: verified ordinary Ap (CrEu) star, already REE-rich in GALAH DR3, not a Przybylski analog"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: "Live ESO UVES, GALAH DR3/DR4, Gaia DR4, SIMBAD, and TESS audits verify the Ap (CrEu) spectrum, explain why ESO 111.2558.001 observed it, confirm no rapid pulsation, and rule out a Przybylski's Star analog."
evidence:
  - label: ESO 111.2558.001 origin
    value: "PI S. Borisov survey of GALAH young [alpha/Fe]-rich, high-Li dwarfs (26 targets; 0 telbib papers)"
  - label: Prior art (SIMBAD / GALAH)
    value: "SIMBAD otype '*' (2 refs: GALAH DR2/DR3); GALAH DR3 already listed [Cr/Fe]=+1.25, [Ce/Fe]=+1.87, [Sm/Fe]=+2.09, [Eu/Fe]=+2.28"
  - label: UVES vs Przybylski (HD 101065)
    value: "Warmer Teff (~7200-7900 K), strong Fe II & Cr II (Cr II 5237=146 mA), Eu II 6645/Fe II 6456 depth 0.85 vs 2.52"
  - label: Gaia DR4 variability & RV
    value: "M_G = 2.018, BP-RP = 0.490, phot_variable_flag = VARIABLE (prob_cp=0.069); RVS RV scatter (std/err=1.23) likely template mismatch"
  - label: TESS S65 rapid-pulse check
    value: "No roAp pulsation in QLP 200-s S65 (20-215 d^-1 max SNR = 3.5; DET_FLUX < 300 ppm)"
  - label: Hunt-fit & verdict
    value: "Accurate classification of a routine non-pulsating Ap (CrEu) star; weak hunt-fit for Przybylski analogs"
---

## Findings

An independent audit of **`UCAC4 300-080651`** (`TIC 75612175`, `Gaia DR4 6211905552047583488`, `GALAH 170407004601116`) was conducted using live queries to ESO Science Archive TAP/schedules, raw VLT/UVES Phase-3 FITS spectra (compared directly against Przybylski's Star `HD 101065` and a program peer), Data Central GALAH DR3/DR4, ESA Gaia DR4 TAP, MAST TESS QLP light curves, SIMBAD, and OpenAlex.

### 1. Prior Art & Origin of ESO Program `111.2558.001`
- **ESO Program `111.2558.001` (`0111.D-0046(A)`):** Querying ESO's archive schedule and proposal abstract confirms that PI Svyatoslav Borisov and collaborators were awarded 29.4 h on VLT/UVES for *"Understanding the origin of young and extremely [alpha/Fe]-rich dwarf stars in the Milky Way"* (26 targets, 52 Phase-3 spectra; `0` publications in ESO `telbib` and `Publication(s): N/A` in ESO schedule).
- **Why GALAH selected it (and prior chemical evidence):** Live Data Central queries show `GALAH DR3` (`galah_dr3.main_star`, Buder et al. 2021) listed `flag_sp = 0`, `Teff = 7740 K`, `logg = 4.16`, `[Fe/H] = -0.138 ± 0.058`, **`[alpha/Fe] = +0.469 ± 0.020`** (driven by `[Ti/Fe] = +1.321` while `[Mg/Fe] = -0.10`, `[Ca/Fe] = -0.13`), and **`[Li/Fe] = +2.231 ± 0.050`** (`flag_Li_fe = 0`) — triggering Borisov's selection of young, extremely `[alpha/Fe]`-rich, high-Li dwarfs. Crucially, **GALAH DR3 already published extreme Ap (CrEu) abundances for this star**: `[Cr/Fe] = +1.251 ± 0.036`, `[Ce/Fe] = +1.869 ± 0.081`, `[Sm/Fe] = +2.089 ± 0.090`, `[Eu/Fe] = +2.277 ± 0.052` (all `flag = 0`), and `[Ba/Fe] = -0.769`. `GALAH DR4` (`galah_dr4.mainstartable`) lists `Teff = 7876 K`, `logg = 4.15`, `[Fe/H] = +0.234 ± 0.061`, `[Cr/Fe] = +0.635 ± 0.017`, `[Y/Fe] = +0.441`, `[Ba/Fe] = -0.415` (with lanthanides flagged `2`).
- **SIMBAD & literature:** SIMBAD lists object type `*` with no spectral type and 2 references (`2021MNRAS.506..150B` GALAH DR3, `2018MNRAS.478.4513B` GALAH DR2). OpenAlex returns `0` works for `"UCAC4 300-080651"`, `"TIC 75612175"`, `"6211905552047583488"`, and `"170407004601116"`. (VizieR mirrors timed out during this audit.)

### 2. Independent Verification of UVES, Gaia DR4, and TESS Data
- **UVES Ap (CrEu) spectrum confirmed:** Independently measuring ESO `ADP.2023-09-25T11:45:32.366` (`SNR = 71.4`, `R = 42,310`) at `v_topoc = +23.45 km/s` (`±0.30 Å` windows, 92nd-pct continuum) confirms strong `Cr II` (`5237.33`: `146.1 mA`, depth `0.47`; `5313.59`: `118.3 mA`, depth `0.40`), `Nd III` (`5294.11`: `162.5 mA`; `5845.02`: `124.7 mA`; `6145.07`: `126.7 mA`), `Pr III` (`5284.69`: `147.8 mA`; `6160.23`: `136.7 mA`), and `Eu II 6645.09` (`102.8 mA`), with 7-line core `Nd III + Pr III = 952.6 mA` vs `321.1 mA` in normal peer `BD-08 5781`. The bundled `reproduce_summary.py` runs cleanly.
- **Gaia DR4 properties & RV discrepancy:** `G = 12.454`, `BP-RP = 0.490` (`(BP-RP)_0 = 0.409`), `parallax = 0.8182 ± 0.0080 mas` (`d = 1222 pc`), `M_G = 2.018` (`M_{G,0} = 1.867`), `RUWE = 1.015`, `ipd_gof_harmonic_amplitude = 0.699`, `0` rows in `gaiadr4.nss_two_body_orbit`, and `phot_variable_flag = VARIABLE` (`vari_classifier_result`: `prob_other = 0.683`, `prob_solarlike = 0.161`, `prob_cp = 0.069`, `prob_acv = 0.010`). Gaia DR4 shows a classic Ap-star XP vs RVS metallicity mismatch (`mh_gspphot = +0.80` vs `mh_gspspec_calib = -1.52`, `flags_gspspec = 99911232...`). In `gaiadr4.vari_rad_vel_statistics` (`35` transits), `std_dev_rv = 29.39 km/s` yet `std_dev_over_rms_err_rv = 1.23`, indicating the `+11.8 ± 4.3 km/s` Gaia RV offset from UVES/GALAH (`-5.1 km/s`) is plausibly RVS template mismatch on a faint (`G_RVS = 12.04`) Ap star rather than confirmed orbital motion.
- **TESS rapid-pulsation null check:** Independent FFT Lomb-Scargle analysis of MAST QLP Sector 65 (`hlsp_qlp_tess_ffi_s0065-0000000075612175_tess_v01_llc.fits`, `N = 10,103` quality-0 200-s points) finds **no rapid roAp pulsation** (`20–215 d^-1` max `SNR = 3.5`; slow `SAP_FLUX` orbital drift is removed in `DET_FLUX` to `<300 ppm`).

### 3. Przybylski's Star Analog vs. Ordinary Ap (CrEu) Star
As the submission itself honestly notes, `UCAC4 300-080651` is **not** a Przybylski's Star analog (nor an extreme r-process or CEMP star):
- **Warmer late-A `T_eff` with undepleted Fe and strong Cr:** Hα wings (`±3 / ±5 / ±8 / ±12 Å` residual flux `0.644 / 0.699 / 0.761 / 0.819`) confirm a substantially hotter star (`~7200–7900 K`) than `HD 101065` (`0.743 / 0.816 / 0.859 / 0.911`). `Fe II` lines are strong (`Fe II 5234` depth `0.44` vs `0.36` in `HD 101065`; `Fe II 6456` depth `0.34` vs `0.25`; 6-line `Fe II` sum `769.1 mA` vs `725.4 mA` in `HD 101065`), `Cr II` is strongly enhanced (`434.8 mA`), and `GALAH DR4` gives super-solar `[Fe/H] = +0.234` — the opposite of Przybylski's severe Fe-peak depletion.
- **Ordinary Ap (CrEu) rare-earth strength:** Its `Nd III`, `Pr III`, and `Eu II` lines are slightly weaker than the ordinary known Ap control `HD 69013` and roughly half the core depth of `HD 101065` (`Nd III 5845`: `0.36` vs `0.65`; `Pr III 6160`: `0.35` vs `0.59`; `Eu II 6645`: `0.29` vs `0.63`; `Eu II 6645 / Fe II 6456` depth ratio `0.85` vs `2.52`). `Ba II 6141.7 / 6496.9` (`55.4 / 31.5 mA`) and `6707.8 Å` (`35.4 mA`) are far weaker than `HD 101065` (`221.4 / 179.2 mA` and `141.1 mA`).

### 4. Verdict
**Technically accurate and transparently scoped classification of an ordinary, non-pulsating Ap (CrEu) star — but low novelty and weak hunt-fit for `atypical-chemical-abundances`.** Standard Ap (CrEu) stars number in the thousands, this star's Cr/Ce/Sm/Eu enhancement was already published in GALAH DR3 (2021), TESS shows no rapid pulsation, and the star lacks Przybylski's Star's defining Fe-peak depletion and extreme lanthanide excess.
