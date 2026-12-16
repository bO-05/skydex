---
parent: gaia-dr4-vcc-tess-ellipsoidal-confirmations
id: hunt-audit
title: "Hunt audit: Gaia q_min bug drops both targets to M2_min ~ 0.63 Msun; FLAME radii overflow Roche lobes"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: "2026-12-14"
summary: "Recomputing Gomel+2021 q_min with flux amplitudes lowers both candidates by -21% to q_min = 0.456 and 0.511 (M2_min = 0.63 Msun); both FLAME radii exceed their Roche lobes (1.26x-1.48x), and 5511875670060788352 has an uncredited DR4 EclipsingBinary contact solution."
evidence:
  - label: "5511875670060788352 q_min bug fix"
    value: "Catalog q_min = 0.580 (from A2_mag = 0.06907) drops -21.3% to q_corr = 0.456 (1-sigma: 0.367; below DR4's 0.50 entry cut) using A2_flux = 0.06358 -> M2_min = 0.633 Msun"
  - label: "5989301696392830592 q_min bug fix"
    value: "Catalog q_min = 0.655 (from A2_mag = 0.07191) drops -21.9% to q_corr = 0.511 (1-sigma: 0.407) using A2_flux = 0.06617 -> M2_min = 0.631 Msun"
  - label: "Uncredited DR4 nss_two_body_orbit"
    value: "5511875670060788352 has a gaiadr4.nss_two_body_orbit EclipsingBinary solution (i = 46.0 +/- 4.5 deg, q = 0.193, fill = 1.032 / 1.078, g_luminosity_ratio = 0.335)"
  - label: "Roche-lobe overflow (luminous MS+MS)"
    value: "FLAME R1 = 1.943 and 2.049 Rsun exceed Eggleton R_L1 = 1.54 and 1.39 Rsun by 1.26x and 1.48x (even R1_lower exceeds R_L1), indicating ~sqrt(2) two-star overluminosity"
  - label: Hunt-fit verdict
    value: "NOT A COMPACT-COMPANION FIND (Tier D for ellipsoidal-compact-companions hunt): ordinary low-inclination contact/near-contact MS binaries with no NS/BH evidence"
---

## Findings

### Prior art & uncredited Gaia DR4 orbital solution
- Live queries to SIMBAD return `0` entries within 20 arcsec of either target (`Gaia DR4 5511875670060788352` / `TIC 60080520` and `Gaia DR4 5989301696392830592` / `TIC 254651979`), and neither appears in `gaiadr3.vari_compact_companion` or `gaiadr4.bh_two_body_orbit`.
- **Uncredited Gaia DR4 binary solution:** Live ESA Gaia DR4 TAP queries reveal that `5511875670060788352` is **already solved in `gaiadr4.nss_two_body_orbit`** (`solution_type = EclipsingBinary`, `subtype = MassS2T2`, `P = 0.5175978 d`), which the submission omitted. Gaia's physical light-curve fit models it as a low-inclination (`i = 46.03 +/- 4.45 deg`), overcontact/near-contact binary (`fill_factor_primary = 1.032`, `fill_factor_secondary = 1.078 +/- 0.115`, `mass_ratio = 0.193 +/- 0.140`, `g_luminosity_ratio = 0.335`).

### Gaia DR4 `vari_compact_companion` magnitude-vs-flux bug audit
Both targets are selected from `gaiadr4.vari_compact_companion` using `mod_min_mass_ratio = 0.580` and `0.655`. As established in `gaia-compact-companion-mass-ratios-overstated`, Gaia DPAC inserted magnitude harmonic amplitudes (`A2_mag`) into the Gomel, Faigler & Mazeh (2021) relation defined for relative-flux amplitudes (`A2_flux`). Using exact Gomel+2021 Eq. (8, 11, 12) (`f = 0.95`, `alpha2 = 1.30`):

- **`5511875670060788352` (`P = 0.517597 d`, `G = 15.94`, `plx = 0.228 +/- 0.021 mas`):**
  - Reproducing with `A2_mag = 0.069072 +/- 0.001024 mag` matches Gaia's `q_min = 0.579945` to `+3.7e-7`.
  - Converting the published three-harmonic `G` light curve to relative flux gives `A2_flux = 0.063580 +/- 0.000943`, dropping the minimum mass ratio by **`-21.3%` to `q_corr = 0.456`** (`1-sigma` lower bound `0.367`, `3-sigma` `0.254`) — **below Gaia DR4's own `q_min > 0.50` catalog entry threshold**.
  - With Gaia `ap_xp` `mass_flame = 1.387 Msun`, the corrected minimum companion mass is **`M2_min = 0.633 Msun`** (`1-sigma` lower `0.509 Msun`), an ordinary K/M main-sequence star.
- **`5989301696392830592` (`P = 0.477870 d`, `G = 16.09`, `plx = 0.238 +/- 0.034 mas`):**
  - Reproducing with `A2_mag = 0.071905 +/- 0.002168 mag` matches Gaia's `q_min = 0.654853` to `+1.6e-7`.
  - Converting to relative flux gives `A2_flux = 0.066171 +/- 0.001995`, dropping the minimum mass ratio by **`-21.9%` to `q_corr = 0.511`** (`1-sigma` lower bound `0.407`, `3-sigma` `0.269`).
  - With Gaia `ap_xp` `mass_flame = 1.234 Msun`, the corrected minimum companion mass is **`M2_min = 0.631 Msun`** (`1-sigma` lower `0.502 Msun`), likewise an ordinary K/M dwarf.

### Roche-lobe overflow & Rucinski `a4/a2` caveat
- **Both stars overflow their Roche lobes under single-star FLAME parameters:**
  - `5511875670060788352`: `ap_xp` gives `Teff = 7077 K`, `L = 8.50 Lsun`, `R_FLAME = 1.943 Rsun` (`lower = 1.879 Rsun`, `d_gspphot = 3521 pc` vs `1/plx = 4381 pc`). At `P = 0.5176 d` and `M1 = 1.387 Msun`, the Eggleton Roche-lobe radius is only **`R_L1 = 1.54 Rsun`** (`q = 0.46`; `1.44 Rsun` for `q = 1.0`, `1.67 Rsun` even at `q = 0.2`), so **`R_FLAME / R_L1 = 1.26x`** (and `R_lower / R_L1(q=0.2) = 1.12x`).
  - `5989301696392830592`: `ap_xp` gives `Teff = 5980 K`, `L = 4.83 Lsun`, `R_FLAME = 2.049 Rsun` (`lower = 1.949 Rsun`, `d_gspphot = 3390 pc` vs `1/plx = 4208 pc`). At `P = 0.4779 d` and `M1 = 1.234 Msun`, **`R_L1 = 1.39 Rsun`** (`q = 0.51`; `1.32 Rsun` for `q = 1.0`, `1.53 Rsun` at `q = 0.2`), so **`R_FLAME / R_L1 = 1.48x`** (`R_lower / R_L1(q=0.2) = 1.28x`).
  - Single-star FLAME radii exceeding `R_L1` by `~1.3-1.5x` (`~sqrt(2)`) are the textbook signature of two luminous stars contributing comparable flux in a contact or near-contact binary (matching the `nss_two_body_orbit` solution for `5511875670060788352`).
- **Low Rucinski `a4/a2` does not rule out low-inclination contact binaries:** The parent submission argues that `a4/a2 = +0.019 to +0.037` rules out W UMa contact binaries. In reality, Rucinski's `a4/a2 > +0.2` diagnostic only identifies *eclipsing* high-inclination contact binaries (`i >= 65-70 deg`); non-eclipsing contact binaries viewed at `i ~ 45-55 deg` (precisely the `i = 46 deg` fit in Gaia DR4 `nss_two_body_orbit` for `5511875670060788352`) produce nearly pure `cos(2 phi)` sinusoidal modulation with `a4/a2 ~ +0.01 to +0.04`.
- **No usable Gaia RVs:** At `G = 15.94-16.09`, Gaia `all_source_rvs` has `S/N = 1.7-1.9` (`rv_error = 53.5` and `13.9 km/s`), providing no dynamical mass function.

### Hunt-fit verdict
- **Verdict: NOT A COMPACT-COMPANION FIND.** While the multi-sector TESSCut pixel localization and blend pre-whitening confirm the photometric periods on target, neither star is a viable neutron-star or black-hole candidate: even before the Gaia `q_min` fix neither reached `q_min > 1`, after the flux-amplitude correction `M2_min ~ 0.63 Msun` (`5511875670060788352` drops below Gaia's own `q_min = 0.5` cut), both FLAME radii overflow their single-star Roche lobes by `1.26x-1.48x`, and `5511875670060788352` is already modeled in `gaiadr4.nss_two_body_orbit` as a `46 deg` luminous overcontact binary.
