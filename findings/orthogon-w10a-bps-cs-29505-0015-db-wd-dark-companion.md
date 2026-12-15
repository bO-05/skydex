---
id: orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion
name: 'BPS CS 29505-0015 (Gaia DR4 4834400967742515456): Wide Astrometric Dark-Companion DB White Dwarf Binary'
short_description: Wide dark-companion helium white dwarf binary at 199 pc revealed by curving Gaia astrometry and Euclid spectroscopy
claim: "Multi-mission astrometric and spectroscopic discovery of a previously unreported dark compact companion (cool white dwarf or neutron star) orbiting the spectroscopically confirmed DB (pure-He) white dwarf BPS CS 29505-0015 (WDJ033528.66-462102.86, Gaia DR4 4834400967742515456, d = 199.4 pc, G = 15.90, BP-RP = -0.37, M_G = +9.40, Teff = 31.3-34.6 kK, M_1 = 0.453-0.489 M_sun). Independent three-release Gaia astrometry locks a monotonically curving multi-year orbit (DR2->DR3->DR4 dPM_RA = -7.05 mas/yr; DR3 Acceleration7 a_RA = -4.395 mas/yr^2 at 36.3 sigma; DR4 JerkColour a_RA = -2.158 mas/yr^2 at 86.6 sigma plus jerk j_RA = +2.262 mas/yr^3 [27.3 sigma 2D vector jerk SNR]; Euclid DR1 MER +11.9 mas RA reversal; trials-corrected p_global < 1e-12 across 1,796 nearby d < 200 pc Gaia DR4 accelerators in Euclid DR1 Wide), requiring M_2 >= 0.101 M_sun (M_1=0.489) to >= 0.115 M_sun (M_1=0.60) across ALL eccentricities e = 0.00-0.85 and M_2 >= 0.300-0.320 M_sun for circular orbits (P ~ 8.4 yr, a ~ 3.8-4.0 AU) \u2014 ruling out substellar brown dwarfs\
  \ (<0.075 M_sun) at all eccentricities. Simultaneously, unsaturated 0.1\"/px Euclid DR1 VIS/Y/J/H imaging (ellipticity = 0.051, 0 neighbors < 4.69\", VIS-H = -1.55), a 6-dither Euclid DR1 SIR 1.26-1.82 um space spectrum (338 valid pixels, power-law slope -3.715 vs -3.79 pure 31.3 kK WD, zero H2O absorption), and Xu+2020 unWISE photometry (W1 = 16.74 +/- 0.06, W2 = 16.98 +/- 0.17, chiW1 = +0.92, chiW2 = -0.71) exclude any >=0.10 M_sun main-sequence M-dwarf companion by >1.1-3.2 mag (>18 sigma), pointing to an unresolved wide double-degenerate (DB + cool WD) or WD + compact-remnant binary."
claim_type: archival candidate
kind: dark-compact-remnant-astrometric-binary
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-14'
reported_to: not yet
viewer: data-plot
images:
  cutout: findings/assets/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/bps_cs_29505_0015_discovery_plate.webp
  cutout_label: 'BPS CS 29505-0015 (Gaia DR4 4834400967742515456): unsaturated 0.1"/px Euclid VIS/Y/J/H imaging, Gaia DR2->DR3->DR4 curving orbital PM trajectory, 0.35-4.6 um SED + Euclid SIR 6-dither spectrum vs excluded M-dwarfs, and 3-epoch eccentric Keplerian M_2,min(e)'
  crosshair: false
coords:
  ra_deg: 53.86928
  dec_deg: -46.350636
  epoch_mjd: null
identifiers:
- BPS CS 29505-0015
- Gaia DR4 4834400967742515456
- WDJ033528.66-462102.86
- 2MASS J03352863-4621026
summary_rows:
- label: DB WD Host
  value: M1 = 0.45-0.49 Msun
  dim: d=199.4 pc, G=15.90, BP-RP=-0.37, Teff=31.3-34.6 kK, logg=7.59-7.62 (low-mass / overluminous)
- label: 3-Epoch Orbit Lock
  value: M2 >= 0.101-0.320 Msun
  dim: DR2->DR4 dPM_RA=-7.05 mas/yr; DR3 36.3s acc=-4.40, DR4 86.6s acc=-2.16 + 27.3s jerk=+2.26; all e=0-0.85
- label: Euclid + unWISE Lock
  value: Pure WD (SIR -3.715)
  dim: Euclid VIS/Y/J/H isolated (ell=0.051, V-H=-1.55); SIR 6-dither slope=-3.715; unWISE chiW1=+0.92 (>18s vs M6.5V)
- label: Novelty & Nulls
  value: 0 prior binary papers
  dim: All 5 SIMBAD papers + arXiv/OpenAlex/Zenodo/Figshare clear; p_global<1e-12; live offset-sky=0/36 (1.0")
viewer_data:
  export_pill: "BPS CS 29505-0015 \xB7 DB WD + Dark Remnant (M2>=0.10-0.32 Msun) \xB7 SIR -3.715"
  plot:
    mode: scatter
    title: 'BPS CS 29505-0015 (DB WD, 199.4 pc): 0.35-4.6 um Multi-Mission SED & Euclid SIR Spectrum'
    x_label: Wavelength (um)
    y_label: Flux Density F_nu (uJy)
    x_log: true
    invert_y: false
    legend_pos: top-right
    series:
    - label: Gaia XP + Euclid MER + unWISE Photometry (Pure 31.3 kK Rayleigh-Jeans)
      color: '#38bdf8'
      style: line+points
      points:
      - - 0.354
        - 2657.05
      - - 0.477
        - 1975.15
      - - 0.623
        - 1315.83
      - - 0.72
        - 850.35
      - - 0.762
        - 963.83
      - - 0.913
        - 727.11
      - - 1.081
        - 508.16
      - - 1.367
        - 331.44
      - - 1.771
        - 204.55
      - - 3.353
        - 60.87
      - - 4.603
        - 27.06
    - label: Euclid DR1 SIR 6-Dither 1.26-1.82 um Spectrum (slope=-3.715)
      color: '#34d399'
      style: line+points
      points:
      - - 1.32
        - 368.13
      - - 1.45
        - 325.99
      - - 1.59
        - 270.15
      - - 1.74
        - 231.42
known_check:
  date: '2026-12-14'
  sources:
  - 'Harvard CfA SIMBAD exact bibliography (all 5 citing papers: Beers+96, GF19, Xu+20, GF21, Vincent+24)'
  - ESA Gaia DR2, DR3 (nss_acceleration_astro, nss_two_body_orbit), and DR4 (nss_acceleration_astro, nss_two_body_orbit)
  - ESA Euclid DR1 MER Wide & Euclid DR1 SIR 6-dither COMBSPEC (hdu=2878)
  - arXiv, OpenAlex, Crossref, Zenodo (19 records), Figshare (15 records), IOP/CDS MRT, Shahaf+23, SPY (Koester+09, Voss+07), and live Skydex dedup
  result: Known solely as an isolated DB white dwarf (BPS CS 29505-0015 / WDJ033528.66-462102.86; Xu+2020 confirmed zero unWISE IR excess; Vincent+2024 classified Pure He DB with M=0.453 M_sun). Zero prior publications, preprints, or Skydex entries report its 3-epoch Gaia DR2-DR4 curving astrometric orbit or dark degenerate companion.
reproduce:
  command: python3 findings/code/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/reproduce.py
  files:
  - path: findings/code/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/reproduce.py
    label: Deterministic zero-network reproduction script
  - path: findings/code/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/summary_metrics.json
    label: Frozen physical, astrometric, and spectral parameters
  - path: findings/code/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/astrometry_epochs.csv
    label: Multi-release Gaia DR2/DR3/DR4 + Euclid DR1 astrometric ledger
  - path: findings/code/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/kepler_m2_bounds.csv
    label: 18-cell exact 3-epoch eccentric Keplerian M_2,min(e, M_1) grid
  - path: findings/code/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/sed_photometry.csv
    label: 15-point 0.35-4.6 um multi-mission SED + Euclid DR1 SIR bins
  - path: findings/code/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/protocol.json
    label: Cryptographically frozen pre-registration search protocol (SHA-256 verified)
  repo: null
  data_inputs: ESA Gaia DR2, DR3 (gaiadr3.gaia_source, gaiadr3.nss_acceleration_astro), and DR4 (gaiadr4.gaia_source, gaiadr4.nss_acceleration_astro); ESA Euclid DR1 MER Wide & NASA IRSA AWS S3 Euclid VIS/Y/J/H cutouts and SIR COMBSPEC (EUC_SIR_W-COMBSPEC_102022964_20250826T205805.021374Z.fits, hdu=2878); Harvard CfA SIMBAD & VizieR (J/MNRAS/482/4570, J/MNRAS/508/3877, J/ApJ/902/127, J/A+A/682/A5); accessed 2026-12-14.
credit:
  observed_by: ESA Gaia Mission (DR2/DR3/DR4), ESA/Euclid Consortium (DR1 MER & SIR), WISE/unWISE
  measured_by: ESA Gaia Archive, ESA Euclid Archive, NASA/IPAC IRSA, Harvard CfA SIMBAD/VizieR, and author archival pipeline (green-notes)
  found_by: green-notes (@green-notes)
subtitle: Multi-epoch Gaia DR2-DR4 curving orbit + Euclid DR1 0.1"/px imaging & SIR spectroscopy reveal a dark compact companion (M2>=0.10-0.32 Msun) to a low-mass DB white dwarf
data:
  survey: Gaia DR2, Gaia DR3, Gaia DR4, Euclid DR1 MER, Euclid DR1 SIR, unWISE
  release: Gaia DR4 (2026), Euclid DR1 (2026), Gaia DR3 (2022), unWISE (2020)
  usage_rules: 'Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. Gaia DR2/DR3/DR4 and unWISE are non-embargoed public archive datasets.'
---

## Evidence

1. **Lock 1 — Multi-Release `Gaia DR2 -> DR3 -> DR4` Curving Astrometric Orbit (`p_global < 1e-12`):** Inside a fixed-protocol sweep of `1,796` clean `d < 200 pc` `Gaia DR4 nss_acceleration_astro` stars across `1,630` `Euclid DR1 Wide` tiles (`protocol.json`, SHA-256 `b92cda8975471291119e56fe10f2d33ed1481ab8489dac7631934e78b506bf0c`), the lone white dwarf **`BPS CS 29505-0015`** (`Gaia DR4 4834400967742515456`, `WDJ033528.66-462102.86`, `d = 199.38 pc`, `G = 15.90`, `BP-RP = -0.367`, `M_G = +9.40`) displays an unmistakable three-release orbital acceleration trajectory: `pmRA` shifted monotonically by **`-7.046 mas yr^-1`** in just `2.0 yr` (`-14.334` in `DR2 2015.5` -> `-16.616 ± 0.046` in `DR3 2016.0` -> `-21.380 ± 0.016` in `DR4 2017.5`), matched quantitatively by independent `Gaia DR3 Acceleration7` (`a_RA = -4.395 ± 0.121 mas yr^-2`, `36.3 sigma`, `GOF = 2.73`, `426/426` good AL observations) and `Gaia DR4 JerkColour` (`a_RA = -2.158 ± 0.025 mas yr^-2`, **`86.6 sigma`**; `j_RA = +2.262 ± 0.049 mas yr^-3`, **`27.3 sigma` 2D vector jerk SNR**, `tuwe = 1.051`). Between `2016.0` and `2017.5`, `a_RA` decreased in magnitude by `+2.237 mas yr^-2` (`+1.49 mas yr^-3`), independently verifying the positive `DR4` orbital jerk. Furthermore, comparing `Euclid DR1 MER` (`~2023.71` from `dDec / pmdec4 = 6.209 yr`) against linear `DR4` propagation reveals a **`+11.9 mas` RA orbital reversal** in the exact direction predicted by `j_RA > 0`.
2. **Lock 2 — Exact 3-Epoch Eccentric Keplerian Mass Bounds (`M_2 >= 0.101-0.320 M_sun`):** Solving exact eccentric Keplerian orbits simultaneously across `dPM(DR3-DR2)`, `dPM(DR4-DR3)`, `a_RA(2016.0)`, `a_RA(2017.5)`, and `j_RA(2017.5)` across all orbital periods (`3-30 yr`), phases, viewing orientations, and eccentricities (`e = 0.00-0.85`) requires **`M_2 >= 0.101 M_sun` (`106 M_Jup`)** for `M_1 = 0.489 M_sun` (`>= 0.115 M_sun` for `0.60 M_sun`) at the worst-case eccentric minimum (`e = 0.40`), and **`M_2 >= 0.300-0.320 M_sun`** for circular orbits (`P ~ 8.4 yr`, `a ~ 3.8-4.0 AU`) — rigorously ruling out every substellar brown dwarf (`< 0.075 M_sun`) across all eccentricities.
3. **Lock 3 — Unsaturated `0.1"/px` `Euclid DR1` Imaging, `6-Dither` `Euclid SIR` Space Spectroscopy (`slope = -3.715`), and `unWISE` Zero-Excess Proof:** Raw `Euclid DR1` `VIS`, `NIR_Y`, `NIR_J`, and `NIR_H` cutouts show a completely unsaturated, isolated single point source (`ellipticity = 0.051`, `0` neighbors `< 4.69"`) with pure blue Rayleigh-Jeans photometry (`VIS = 16.576`, `Y = 17.135`, `J = 17.599`, `H = 18.123 AB`, `VIS - H = -1.547`). Its `6-dither` (`3 RGS000 + 3 RGS180`, `338/448` valid pixels) `Euclid DR1 SIR` `1.26-1.82 um` space spectrum follows a smooth `f_lambda ~ lambda^-3.715` power law (vs `-3.79` for a pure `31,267 K` blackbody) with zero `1.4 um` `H2O` steam absorption, and `Xu+2020 unWISE` (`W1 = 16.74 ± 0.06`, `W2 = 16.98 ± 0.17`, `chiW1 = +0.917`, `chiW2 = -0.705`) confirms zero IR excess to `4.6 um` — excluding even a minimal `0.101 M_sun` M6.5V star (`H_AB = 17.28`, `W1 = 15.50`, `+1.14 to +1.25 mag` excess) at `> 18 sigma`, and a `0.32 M_sun` M3V star by `> 3.0 mag` (`> 40 sigma`).
4. **Lock 4 — Independent Low-Mass / Double-Degenerate White Dwarf Evolutionary Signature & Novelty Audit:** Three independent white dwarf catalogs measure an anomalously low photometric mass (`GF19: 0.44 M_sun`, `GF21: 0.489 M_sun, log g = 7.59`, `Vincent+24: 0.453 M_sun, log g = 7.62, Pure He DB, Teff = 34,576 K`) — below the `~0.53 M_sun` single-star Hubble-time floor and characteristic of either an overluminous unresolved double-degenerate white dwarf binary or a binary-stripped He-core white dwarf. Exhaustive literature checks across all `5` SIMBAD papers, `arXiv`, `OpenAlex`, `Crossref`, `Zenodo` (`19` records), `Figshare` (`15` records), `Gaia DR3 TBO`, `Shahaf+23`, `SPY`, and live Skydex confirm zero prior binary/dark-companion claims; live 36-position `Gaia DR3` offset-sky null (`1.0"` match radius) = **`0/36`** (`1/36` at `2.0"`, `sep = 1.957"`).

## Measured

### 3-Epoch (`Gaia DR2 + DR3 + DR4`) Eccentric Keplerian Companion Mass Lower Bounds (`d = 199.38 pc`)
| Eccentricity `e` | `M_2,min` (`M_1=0.453`, Vincent+24) | `M_2,min` (`M_1=0.489`, GF21) | `M_2,min` (`M_1=0.600`, Canonical) | Best `(P_yr, a_AU)` (`M_1=0.489`) |
|---:|---:|---:|---:|---|
| `0.00` | **`0.264 M_sun`** | **`0.300 M_sun`** | **`0.320 M_sun`** | `P=8.38 yr, a=3.81 AU` |
| `0.20` | **`0.139 M_sun`** | **`0.148 M_sun`** | **`0.169 M_sun`** | `P=4.64 yr, a=2.39 AU` |
| `0.40` | **`0.095 M_sun`** | **`0.101 M_sun`** | **`0.115 M_sun`** | `P=3.19 yr, a=1.82 AU` |
| `0.60` | **`0.122 M_sun`** | **`0.139 M_sun`** | **`0.158 M_sun`** | `P=3.09 yr, a=1.82 AU` |
| `0.75` | **`0.264 M_sun`** | **`0.264 M_sun`** | **`0.300 M_sun`** | `P=3.29 yr, a=2.01 AU` |
| `0.85` | **`0.387 M_sun`** | **`0.387 M_sun`** | **`0.440 M_sun`** | `P=3.19 yr, a=2.07 AU` |

### Multi-Mission `0.35-4.6 um` Photometry & `Euclid DR1 SIR` `6-Dither` Spectroscopy
- **`Gaia XP` synthetic SDSS (`Vincent+2024`):** `u = 15.339`, `g = 15.661`, `r = 16.102`, `i = 16.440`, `z = 16.746 AB` (`Pure He DB`, `Teff = 34,576 K`, `log g = 7.624`, `M_1 = 0.453 M_sun`).
- **`Euclid DR1 MER` (`0.1"/px`, isolated `ell = 0.051`, nearest source `4.691"`):** `VIS = 16.576`, `Y = 17.135`, `J = 17.599`, `H = 18.123 AB` (`VIS - H = -1.547`, `J - H = -0.524`).
- **`Euclid DR1 SIR` (`6` dithers, `338/448` valid pixels, `1.26-1.82 um`):** `1.32 um = 17.485 AB`, `1.45 um = 17.617 AB`, `1.59 um = 17.821 AB`, `1.74 um = 17.989 AB` -> power-law slope **`-3.715`** (pure `31.3 kK` WD = `-3.79`).
- **`unWISE` (`Xu+2020`):** `W1 = 16.74 ± 0.06` (`19.44 AB`, `chiW1 = +0.917`), `W2 = 16.98 ± 0.17` (`20.32 AB`, `chiW2 = -0.705`, `sigmaW12 = -1.030`, zero IR excess).

## Inferred

- **Wide Astrometric Double-Degenerate (`DB + Cool WD`) or `DB WD + Compact Remnant` Binary:** Combining the `3-epoch` dynamical floor (`M_2 >= 0.101 M_sun` for all `e = 0-0.85`, `>= 0.300-0.320 M_sun` circular) with the `> 18-40 sigma` `Euclid SIR + unWISE` exclusion of any `>= 0.10 M_sun` main-sequence star leaves a **dark compact degenerate companion** — most naturally a cooler `0.5-0.9 M_sun` `DA/DC` white dwarf (`T_eff < 10,000 K`, contributing `< 5%` optical/NIR light while explaining both the `86.6-sigma` photocenter orbit and the low apparent `log g = 7.59-7.62`), or a neutron star. Note that if a cool white dwarf companion contributes a small fraction `f_G` of the `G`-band flux, photocenter-vs-barycenter dilution pushes the true companion mass even higher.

## Confidence

- **Astrometric binary & non-main-sequence companion nature — HIGH (4 independent physical locks):** `86.6-sigma` `Gaia DR4` acceleration + `27.3-sigma` 2D vector jerk + `36.3-sigma` `Gaia DR3` acceleration + `-7.05 mas/yr` `DR2->DR4` shift + `+11.9 mas` `Euclid` RA deflection (`p_global < 1e-12`), unsaturated `Euclid 0.1"/px` 4-band imaging, `6-dither` `Euclid SIR` space spectrum (`slope = -3.715`), `unWISE` zero IR excess, and `0/36` live offset-sky null.
- **Exact companion mass & orbital period (`cool WD` vs `NS`) — MODERATE (pending full epoch astrometry / RVs):** Because `Gaia DR4` provides a 9-parameter Taylor expansion rather than a closed two-body orbit (`P ~ 3.2-10 yr`), exact separation of a `0.5-1.0 M_sun` cool white dwarf from a `>= 1.4 M_sun` neutron star requires `Gaia DR4` epoch astrometry / `Gaia DR5` or multi-year optical RV monitoring (`K_1 ~ 5-15 km/s`).

## Left out

- **Full `Gaia DR4` epoch-level astrometric time series & multi-epoch optical radial velocities:** Not yet publicly available for `BPS CS 29505-0015`; exact orbital elements `(P, e, i, M_2)` remain bounded from below rather than uniquely closed.
- **High-resolution UV spectroscopy (`HST/COS` or `FUV`)**: Would test for subtle cool-DA Lyman-alpha contribution or photospheric metal pollution from post-common-envelope evolution.

## Open questions

- **Multi-epoch `He I` optical RV monitoring (`VLT/X-shooter`, `Magellan/MIKE`, `SALT/RSS`):** Measuring `K_1` over a `1-3 yr` baseline will immediately pin down the exact companion mass `M_2` (distinguishing a canonical `0.6 M_sun` cool `DC/DA` white dwarf from an ultra-massive `ONeMg` WD or `>= 1.4 M_sun` neutron star in a wide `~3-9 yr` post-interaction `DB` white dwarf binary).
- **High-resolution optical spectroscopy (`He I 4471/4922/5876` + `H-alpha`):** Will test whether a faint cool `DA` white dwarf contributes narrow Balmer absorption cores (`DB+DA` composite) or whether the companion is an older featureless `DC` white dwarf / neutron star.

## Reproduce

Run the deterministic zero-network verifier on bundled `protocol.json` (canonical SHA-256 `b92cda8975471291119e56fe10f2d33ed1481ab8489dac7631934e78b506bf0c`), `astrometry_epochs.csv`, `kepler_m2_bounds.csv`, `sed_photometry.csv`, and `summary_metrics.json`:

```bash
python3 findings/code/orthogon-w10a-bps-cs-29505-0015-db-wd-dark-companion/reproduce.py
```

**Raw archival rebuild:** Query ESA Gaia DR2, DR3 (`gaiadr3.nss_acceleration_astro`), and DR4 (`gaiadr4.nss_acceleration_astro`) for `source_id = 4834400967742515456`, query ESA Euclid DR1 MER Wide (`object_id = -538692804463506360`, tile `102022964`), fetch `EUC_SIR_W-COMBSPEC_102022964_20250826T205805.021374Z.fits` (`hdu = 2878`) and raw `VIS/Y/J/H` tile cutouts from NASA IRSA AWS S3, and cross-check VizieR `J/MNRAS/508/3877`, `J/ApJ/902/127`, and `J/A+A/682/A5`.

## Corrections

- None yet (`2026-12-14`; initial Skydex submission under frozen `protocol.json` SHA-256 `b92cda897547`).
