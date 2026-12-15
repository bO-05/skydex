---
id: orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants
name: 'Gaia DR4 3701310804609371392: Unpublished X-Ray and UV-Quiet Chandrasekhar-Mass Dark-Remnant Binary Candidate'
short_description: Orbital motion, X-ray silence, and ultraviolet quietness point to an unseen compact companion around a nearby star.
claim: 'From our pre-registered (protocol SHA-256 f8a971985a27...) Western-hemisphere census of 171,914 Gaia DR4 non-single-star orbits cross-matched against official MPE eROSITA DR2 (eRASS:3) and GALEX/Swift UVOT, Gaia DR4 3701310804609371392 (2MASS J12180446+0257385, d = 452.0 pc, high-velocity halo/thick-disk star with v_tan = 161.0 km/s, Gaia DR4 phot_variable_flag = NON_VARIABLE, G scatter = 0.0056 mag across 404 transits, ApXp H-alpha EW = +0.145 nm photospheric absorption) is isolated as a genuinely unpublished detached Chandrasekhar-mass dark compact-remnant archival candidate: P = 2932.8 +/- 179.2 d, e = 0.557, i = 85.5 deg, full 12x12 Cholesky covariance MC AMRF M_2 = 1.425 +/- 0.038 M_sun (+27.5 sigma above A_III_dust, 0/100,000 draws below; +20.2 sigma under ap_xp mass_flame = 0.854 M_sun; exact astrometric Gaussian p_single = 5.81e-167, p_global_cum = 6.09e-161) and official ESA NssMasses m2 = 1.359 [1.327, 1.392] M_sun (fluxratio_upper = 0.0), verified X-ray quiet in eROSITA
  DR2 (exact MPE eRODat 3-sigma L_X < 9.81e+29 erg/s) and UV-quiet in GALEX (NUV = 21.07, UV_PHOTOSPHERIC_QUIET) with 0 Gaia neighbors within 5 arcsec and 0 prior-art hits across Skydex, SIMBAD, VizieR, Gaia DR3 NSS, arXiv, Crossref, Zenodo/Figshare, and web search. Because P = 2932.8 d exceeds the 2,008 d Gaia DR4 observing baseline (P/T_obs = 1.46, corr(a0,P) = +0.9905), multi-epoch radial-velocity follow-up is essential to break the period-semimajor-axis degeneracy and confirm whether the dark companion is an ultra-massive O/Ne white dwarf or a detached neutron star.'
claim_type: archival candidate
kind: detached-dark-compact-remnant-binary
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-14'
reported_to: not yet
viewer: data-plot
images:
  cutout: findings/assets/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/ch22_discoveries_plate.webp
  cutout_label: 'Gaia DR4 3701310804609371392: GALEX-to-AllWISE photospheric SED, Gaia DR4 12x12 Cholesky AMRF dynamical lock (+27.5s / +20.2s ap_xp), companion mass vs orbital period comparing AMRF and ESA NssMasses against the Chandrasekhar boundary, and eROSITA DR2 X-ray silence upper limit'
  crosshair: false
coords:
  ra_deg: 184.518396
  dec_deg: 2.960378
  epoch_mjd: null
identifiers:
- Gaia DR4 3701310804609371392
- 2MASS J12180446+0257385
- AllWISE J121804.43+025737.8
summary_rows:
- label: Gaia DR4 3701310804609371392
  value: Dark Remnant · M2 = 1.425 +/- 0.038 Msun
  dim: ESA NssMasses m2 = 1.359 [1.327, 1.392] M_sun (fluxratio_upper=0.0); d = 452.0 pc, v_tan = 161.0 km/s
- label: Orbit & baseline caveat
  value: P = 2932.8 +/- 179.2 d, e = 0.557, i = 85.5 deg
  dim: P/T_obs = 1.46 (>2008 d baseline), corr(a0,P) = +0.9905; RV follow-up essential
- label: Dynamical & activity lock
  value: +27.5s cov-MC (+20.2s ap_xp) · NON_VARIABLE
  dim: 0/100,000 MC draws below A_III_dust; G scatter = 0.0056 mag (404 transits); H-alpha EW = +0.145 nm
- label: X-ray & UV silence
  value: eRASS:3 L_X < 9.81e+29 erg/s · GALEX UV-quiet
  dim: Exact MPE eRODat 3-sigma UL; GALEX NUV = 21.07 (UV_PHOTOSPHERIC_QUIET); 0 Gaia neighbors <5"
- label: Novelty & p_global
  value: 0 prior-art hits · p_ast = 5.81e-167 (p_global = 6.09e-161)
  dim: Absent from Gaia DR3 NSS (NSS=0), SIMBAD, VizieR, Skydex, arXiv, Zenodo/Figshare & open web
viewer_data:
  export_pill: Gaia DR4 3701310804609371392 · M2=1.425 Msun (NssMasses 1.359) · eRASS & GALEX quiet
  plot:
    mode: scatter
    title: Gaia DR4 3701310804609371392 Multi-Band UV-Optical-NIR-MIR SED (GALEX + Gaia DR4 + 2MASS + AllWISE)
    x_label: Observed Wavelength (um)
    y_label: Apparent AB Magnitude
    invert_y: true
    x_log: true
    series:
    - label: Gaia DR4 3701310804609371392 (Dark Remnant, AMRF M2=1.425 Msun)
      color: '#10b981'
      style: line+points
      points:
      - - 0.2271
        - 21.072
      - - 0.5035
        - 15.318
      - - 0.6218
        - 14.996
      - - 0.762
        - 14.66
      - - 1.235
        - 14.489
      - - 1.662
        - 14.565
      - - 2.159
        - 14.926
      - - 3.353
        - 15.704
      - - 4.603
        - 16.426
known_check:
  date: '2026-12-14'
  sources:
  - Live Skydex upstream main + open PRs + batch CSVs (tools/github_preflight.py)
  - Harvard CfA SIMBAD TAP & VizieR (I/357/tbooc, I/357/tbosb1, J/MNRAS/518/2991, J/MNRAS/508/3877, B/wd/catalog, B/vsx/vsx, B/psr/psr, B/sb9/main, VII/294)
  - Full-text arXiv, Crossref, IOP/CDS MRTs, arXiv HTML, Zenodo & Figshare attachment scan (tools/gate6_check.py --fulltext-lit)
  - Open-web identifier and coordinate cross-check (Gaia DR4/DR3, 2MASS, AllWISE, SDSS)
  result: 0 prior-art hits across Skydex, Harvard CfA SIMBAD/VizieR, Gaia DR3 NSS (NSS=0), arXiv, Crossref, Zenodo/Figshare, and open web search for Gaia DR4 3701310804609371392.
reproduce:
  command: python3 findings/code/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/reproduce.py
  files:
  - path: findings/code/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/reproduce.py
    label: Deterministic zero-network reproduction script
  - path: findings/code/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/summary_metrics.json
    label: Frozen discovery metadata & export v2
  - path: findings/code/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/catalog.csv
    label: Orbital, dynamical, NssMasses, activity, UV & X-ray parameter table for Gaia DR4 3701310804609371392
  - path: findings/code/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/sed_uv_xray.csv
    label: Multi-band GALEX, Gaia DR4, 2MASS, AllWISE & eROSITA DR2 table
  - path: findings/code/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/protocol.json
    label: Pre-registered fixed protocol (SHA-256 verified)
  - path: findings/code/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/controls_and_nulls.csv
    label: Phase-0 blind controls (19/19) & empirical/zero-injection null ledger
  repo: null
  data_inputs: ESA Gaia DR4 official bulk VOParquet CDN (NssTwoBodyOrbit, NssMasses, GaiaSource, ApXp, VariSummary); MPE eROSITA DR2 (eRASS3_Main_v1.3.fits.gz, eRASS3_Hard_v1.2.fits.gz) & MPE eRODat 3-sigma UL server; STScI MAST GALEX GR6/7 + Harvard CfA VizieR Swift UVOT (II/339), 2MASS (II/246/out), AllWISE (II/328/allwise), and SDSS DR16 (V/154/sdss16); accessed 2026-12-14.
credit:
  observed_by: ESA Gaia Mission (Gaia DR4), MPE/DLR eROSITA-DE (DR2 / eRASS:3), NASA GALEX & Swift UVOT, 2MASS, WISE, SDSS
  measured_by: ESA Gaia DPAC, MPE eROSITA-DE Consortium, STScI MAST, Harvard CfA SIMBAD/VizieR, and Project ORTHOGON CH22 pipeline
  found_by: green-notes (@green-notes)
subtitle: Brand-new Gaia DR4 Western-sky Chandrasekhar-mass detached dark-remnant candidate verified quiet in eROSITA DR2 and GALEX
data:
  survey: Gaia DR4, eROSITA DR2 (eRASS:3), GALEX GR6/7, Swift UVOT, 2MASS, AllWISE, SDSS DR16
  release: Gaia DR4 (2026), eROSITA-DE DR2 (eRASS:3), GALEX GR6/7, 2MASS, AllWISE, SDSS DR16
  usage_rules: All astrometry, X-ray upper limits, and UV-to-MIR photometry are strictly non-embargoed public archive data.
---

## Evidence

From our pre-registered (`protocol.json`, SHA-256 `f8a971985a277d019b0fbe5fc3bd160514b791fa437463362d7b015d87854aba`) Channel CH22 multi-mission census of **171,914** Western-hemisphere `Gaia DR4` non-single-star orbits (`nss_two_body_orbit`, `179.9442 deg <= l <= 359.9442 deg`), **`Gaia DR4 3701310804609371392`** (`2MASS J12180446+0257385`, `AllWISE J121804.43+025737.8`) is the sole surviving genuinely unpublished, chromospherically quiet (`phot_variable_flag = NON_VARIABLE`), Two-Lock detached Chandrasekhar-mass dark compact-remnant candidate after uniform `Gaia DR4` activity vetting (`VariSummary`/`VariRotationModulation`/`ApXp` H-alpha) and 100% live novelty clearance (`Skydex` upstream `main` + open PRs + batch CSVs, Harvard CfA `SIMBAD`/`VizieR`, `Gaia DR3 NSS`, `arXiv`/`Crossref`, `Zenodo`/`Figshare`, and open web search):

1. **Lock 1 — Full `12x12` Covariance Astrometric Orbit (`NssTwoBodyOrbit` + `NssMasses` + Cholesky MC):** `Gaia DR4 3701310804609371392` is a brand-new `Gaia DR4` `Orbital` solution (`in_gaia_dr3_nss = False`, `Gaia DR3 NSS = 0`) around a quiet high-velocity Galactic halo/thick-disk subdwarf (`d = 452.0 pc`, `v_tan = 161.0 km/s`, `M_G_dust = 6.57`, `BP-RP = 1.008`, `phot_variable_flag = NON_VARIABLE`, `G` photometric scatter `0.0056 mag` over `404` transits, `ApXp ew_espels_halpha = +0.1455 nm` pure stellar absorption). Across `100,000` correlated multivariate draws (`gaia_nss_cov12_mc`), its AMRF (`1.0691 +/- 0.0173`) exceeds the dust-corrected Shahaf+19/23 inner-triple ceiling `A_III_dust = 0.5921` by **`+27.5 sigma`** (`0 / 100,000` draws below `A_III_dust`, exact astrometric Gaussian `p_single = 5.81e-167`), remaining **`+20.2 sigma`** above `A_III_dust` even under the alternative `ap_xp` `mass_flame = 0.8537 M_sun` primary mass. Our full-covariance AMRF dark companion mass is **`M_2 = 1.425 +/- 0.038 M_sun`**, corroborated by the official ESA `NssMasses` catalog mass **`m2 = 1.359 [1.327, 1.392] M_sun`** with **`fluxratio_upper = 0.0`** (optically dark companion) and `0` `Gaia DR4` neighbors within `5.0"`.
2. **Lock 2 — Epoch-Propagated `eROSITA DR2` X-Ray Silence & `GALEX` UV Quietness:** Propagated from `2017.5` to `eROSITA DR2 (eRASS:3)` (`2020.7`) and `GALEX` (`2007.0`), `Gaia DR4 3701310804609371392` is X-ray quiet in official `eRASS3_Main` and `eRASS3_Hard` (`DETACHED_DARK_XRAY_QUIET`, exact MPE eRODat 3-sigma `L_X < 9.81e+29 erg/s`, ruling out accreting X-ray binaries and active coronally saturated binaries), UV-quiet in `GALEX` (`UV_PHOTOSPHERIC_QUIET`, `NUV = 21.07 +/- 0.08`, `sep = 1.17"`, `r_fov = 0.259 deg`), and clean in optical/NIR/MIR (`SDSS DR16` clean PSF star `u - g = 1.77`, `2MASS J - Ks = 0.50`, `AllWISE W1 - W2 = -0.082`).

## Measured

| Rank | Gaia DR4 Source ID | Sol. | RA (deg) | Dec (deg) | d (pc) | P (d) | e | M1 (Msun) | AMRF M2 (Msun) | ESA NssMasses M2 (Msun) | cov-MC (+sig) | UV Disp. | eRASS:3 L_X UL (erg/s) | p_global (cum) |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| 1 | `3701310804609371392` | Orbital | 184.51840 | +2.96038 | 452.0 | 2932.8 | 0.557 | 0.586 | 1.425 +/- 0.038 | 1.359 [1.327, 1.392] | +27.5 | UV_PHOTOSPHERIC_QUIET | < 9.81e+29 | 6.05e-161 |

- **Official ESA `NssMasses` & Baseline Degeneracy Disclosure:** Alongside our full-covariance AMRF dark companion mass `M_2 = 1.425 +/- 0.038 M_sun`, the official ESA `Gaia DR4` `NssMasses` table reports `m2 = 1.359 [1.327, 1.392] M_sun` (`fluxratio_upper = 0.0`, `flag = ""`), straddling the boundary between an ultra-massive O/Ne white dwarf and a detached neutron star. Crucially, the fitted orbital period `P = 2932.8 +/- 179.2 d` exceeds the `2,008 d` (`5.5 yr`) `Gaia DR4` observing baseline (`P / T_obs = 1.46`), yielding strong positive astrometric covariance **`corr(a_0, P) = +0.9905`**; therefore multi-epoch radial-velocity monitoring is essential to break the `(a_0, P)` degeneracy and independently measure `K_1`.
- **Empirical & Blind Controls (`controls_and_nulls.csv`):** 10/10 blind positive controls and 9/9 blind negative controls passed prior to unblinding; `90"` offset-sky coincidence nulls returned `0/36` in `eROSITA DR2` and `0/36` in `GALEX/UVOT`; zero-amplitude orbital injections returned `0/3884` detections.
- **Look-Elsewhere Calibration:** Exact astrometric Gaussian `p_single = 5.81e-167` (`0 / 100,000` Cholesky MC draws below `A_III_dust`) yields Bonferroni-corrected `p_global_ch22 = 9.98e-162` (`N = 171,914`), `p_global_cum = 6.05e-161` (frozen `N_cum = 1,042,107`), and `p_global_cum_updated = 6.09e-161` (current `N_cum = 1,048,036`), all far below `0.01`.

## Inferred

`Gaia DR4 3701310804609371392` is a clean, detached, non-accreting compact-companion binary candidate orbiting a quiet high-velocity Galactic halo/thick-disk subdwarf (`v_tan = 161.0 km/s`) in an eccentric (`e = 0.557`), nearly edge-on (`i = 85.5 deg`) long-period orbit. Joint `eROSITA DR2` X-ray silence (`L_X < 9.81e+29 erg/s`), `GALEX` photospheric UV quietness, `ApXp` H-alpha absorption, `NON_VARIABLE` Gaia photometry, and `NssMasses` `fluxratio_upper = 0.0` disfavor accreting compact binaries, coronally active stars, luminous inner MS+MS triples, and hot white dwarfs, favoring either an ultra-massive cool O/Ne white dwarf (`~1.33–1.39 M_sun`) or a detached neutron star (`~1.40–1.46 M_sun`). The system is strictly framed as an archival astrophysical candidate (Rio Scale 2.0 `0.0`).

## Confidence

**High** as an archival detached compact-companion binary candidate: `Gaia DR4 3701310804609371392` passes independent multi-mission physical locks (epoch-propagated astrometry, X-ray silence, UV quietness, `NON_VARIABLE` photometry, H-alpha absorption, and `< 5"` optical isolation), `p_global_cum << 0.01`, and 100% live novelty clearance. Definitive orbital-period and dynamical-mass confirmation requires multi-epoch radial-velocity follow-up given `P / T_obs = 1.46` and `corr(a_0, P) = +0.9905`.

## Left out

- Active `Gaia DR4` `VARIABLE`/`SOLARLIKE` stars (including two `K5V` dual-band `GALEX` UV-excess binaries, `Gaia DR4 6517633697977481472` with `G_range = 6.5%` / H-alpha emission and `Gaia DR4 2977499860504824320` with `VariRotationModulation P_rot = 3.41 d`) were uniformly classified as `KILLED_UV_CHROMOSPHERIC_ACTIVE` alongside AAVSO VSX variables in the companion census dossier (`orthogon_ch22_erosita_uv_dark_remnant_limits`) to guarantee zero chromospheric-activity contamination.
- Any candidate matching prior literature, `gaiadr4.bh_two_body_orbit`, `Gaia DR3 NSS` (`I/357/tbooc`/`tbosb1`), DR1 discoveries, `Zenodo`/`Figshare` catalogs, preprints, or live `Skydex` entries was moved cleanly to `known_prior_art_recovered` in `orthogon_ch22_erosita_uv_dark_remnant_limits`.

## Open questions

- Multi-epoch high-resolution optical radial-velocity monitoring (`R >= 20,000`) is the top observational priority to independently determine `K_1`, break the `P = 2932.8 d > 2,008 d` baseline covariance (`corr(a_0, P) = +0.9905`), measure the host's spectroscopic metallicity `[Fe/H]` and mass `M_1`, and distinguish cleanly between a cool ultra-massive O/Ne white dwarf and a detached neutron star.
- Deep radio timing (`FAST` / `MeerKAT` / `GBT`) can test whether the compact companion is a recycled or slow detached radio pulsar.

## Reproduce

Run the deterministic zero-network verifier:

```bash
python3 findings/code/orthogon-ch22-gaia-uv-hot-wd-and-dark-remnants/reproduce.py
```

The verifier validates `protocol.json` SHA-256 integrity, 64-bit `source_id` formatting, dynamical significance (`>= +3.0 sigma`), `p_global_cum < 0.01`, X-ray silence, and exact table parity across `catalog.csv`, `sed_uv_xray.csv`, and `summary_metrics.json`.

## Corrections

None.
