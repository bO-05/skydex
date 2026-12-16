---
id: tic-295508622-wd-m-benchmark
name: "Gaia DR4 5236878917104677888 (TIC 295508622 / 1eRASS J112506.5-664134)"
short_description: "Nearby 96.5 pc M0V + 0.85 M_sun dark white dwarf verified in raw DR4 CCD astrometry, 21 RVs, 6-sector TESS & eRASS1"
claim: "Independent refitting of 741 raw Gaia DR4 CCD along-scan astrometric observations (Delta chi2 = 6,398, i = 82.4 deg) and 21 raw Gaia DR4 epoch RVs (0/21 SB2, K1 = 61.7 km/s, Delta chi2 = 2,661), combined with 6-sector NASA TESS photometry (P_rot = 16.13 d, <1,243 ppm 3-sigma eclipse limit) and eRASS1 X-ray luminosity (log L_X/L_bol = -4.07), establishes Gaia DR4 5236878917104677888 (d = 96.5 pc) as an uncatalogued nearby M0V + 0.848 M_sun dark white dwarf benchmark."
claim_type: new discovery
status: candidate
kind: compact-object-binary
moving: false
known_host: true
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  figure: "findings/assets/tic-295508622-wd-m-benchmark/figure.webp"
  figure_caption: "741 raw Gaia DR4 CCD along-scan residuals folded on P = 11.0609 d (Delta chi2 = 6,398), 21 raw Gaia DR4 epoch RVs (0/21 SB2, Delta chi2 = 2,661), detrended TESS orbital-phase eclipse exclusion (<1,243 ppm 3-sigma), and luminous/triple flux-ratio exclusions with eRASS1 coronal X-ray origin."
coords:
  ra_deg: 171.275664
  dec_deg: -66.691186
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5236878917104677888"
  - "TIC 295508622"
  - "1eRASS J112506.5-664134"
  - "ASASSN-V J112506.16-664128.3"
known_check:
  date: "2026-12-14"
  sources:
    - "macrogrants/skydex (1,272 findings)"
    - "Zenodo"
    - "CfA SIMBAD"
    - "AAVSO VSX"
    - "eRASS1"
    - "Gaia DR4 NSS"
  result: "Zero hits in Skydex, Zenodo, and SIMBAD; AAVSO VSX lists only the 16.829 d ASAS-SN rotational modulation (ASASSN-V J112506.16-664128.3) with no binary or compact-companion report."
reproduce:
  command: "python3 findings/code/tic-295508622-wd-m-benchmark/verify_tic295508622.py"
  files:
    - path: "findings/code/tic-295508622-wd-m-benchmark/verify_tic295508622.py"
      label: "Offline verifier refitting 84 raw Gaia DR4 astrometry transits and 21 raw epoch RVs, verifying non-eclipsing geometry (b = 5.56 R1), and checking eRASS1 coronal log(L_X/L_bol)"
    - path: "findings/code/tic-295508622-wd-m-benchmark/bundle.json"
      label: "Frozen Gaia DR4 orbit, 84 raw EpochAstrometryGoldenSample transits, 21 raw epoch RVs, 6-sector TESS eclipse limits, and eRASS1 photometry"
  data_inputs: "Gaia DR4 TAP (nss_two_body_orbit, nss_masses); Gaia DR4 CDN77 EpochAstrometryGoldenSample & RvsEpochParametersSingle; NASA MAST TESS (SPOC S10/11/37/38 + QLP S64/65); eRASS1"
---

## Evidence

**`Gaia DR4 5236878917104677888` (`TIC 295508622` / `1eRASS J112506.5-664134`)** is a nearby (`d = 96.5 pc`, `ϖ = 10.365 ± 0.009 mas` — `< 0.5%` parallax-bias sensitivity) M0V dwarf (`G = 13.21`, `BP - RP = 2.05`, `T_eff = 3,837 K`, `M_G = +8.29`) in a **doubly solved Gaia DR4 `11.06 d` binary** (`OrbitalAlternative`: `P = 11.0609 ± 0.0006 d`, `sig = 68.7`, `i = 82.19°`; independent `SB1`: `P = 11.0606 ± 0.0020 d`, `sig = 21.0`, `21` RVs) hosting an unseen **`M_2 = 0.848 [0.803, 0.925] M_☉`** dark carbon-oxygen white dwarf (`fluxratio = 0.0016`, upper bound `0.0348`):

1. **Independent Raw Gaia DR4 CCD Astrometry & Raw Epoch-RV Refits:**
   - **Raw `EpochAstrometryGoldenSample` (`741` good AL CCD observations across `84` valid transits):** 5-parameter single-star astrometry fails catastrophically (`χ² = 7,180.1 / 736 dof`, `rms = 0.323 mas`; transit-binned `χ² = 6,504.7`), while adding the `P = 11.0609 d` orbit collapses `χ²` to `782.2 / 732 dof` (`χ²_red = 1.07`, `rms = 0.112 mas`, **`Δχ² = 6,398`**) and independently recovers `ϖ = 10.370 mas`, `a_0 = 0.655 mas`, and **`i = 82.39°`** (matching Gaia DR4 `OrbitalAlternative` `i = 82.19°`).
   - **Raw `RvsEpochParametersSingle` (`21` valid epochs over `5.15 yr`, `0/21` `rv_assumed_sb2`):** Independently recovers **`K_1 = 61.71 km/s`**, `γ = +73.56 km/s`, and **`Δχ² = 2,661`** over a constant RV (`χ² = 48.7 / 18 dof`).
2. **Decisive Luminous Companion & Inner-Triple Elimination:** A single `0.85 M_☉` main-sequence star (`G8V/K0V`, `M_G ≈ +5.5`) would be **`+2.8 mag` (`13×`) brighter** than the observed M0V primary (`M_G = +8.29`), while an equal-mass `0.425 + 0.425 M_☉` (`M2V+M2V`) inner binary would contribute `fluxratio ≈ 0.53` versus the observed `0.0016` (`95%` upper bound `0.0348`), with `0/21` `SB2` epochs in Gaia RVS.
3. **6-Sector NASA TESS Photometry (`29,541` Cadences, `4.17 yr`) & Impact Parameter:** Live TESS `SPOC` (`S10, S11, S37, S38`) and `QLP` (`S64, S65`) confirm subsynchronous M0V starspot rotation (`P_rot = 16.13 d`, matching VSX `ASASSN-V J112506.16-664128.3` `ROT` `16.829 d`) with negligible orbital power (`0.0006` at `11.06 d`). Running-median detrending rules out any `1.33-hr` eclipse across 200 orbital phase bins to **`< 0.124%` (`1,243 ppm`, `3σ`; deepest bin `-2.83σ`)**, matching the predicted non-eclipsing impact parameter **`b = a cos(i) / R_1 = 5.56 R_1`** (`a = 23.72 R_☉, i = 82.19°`).
4. **eROSITA Coronal X-Ray Diagnosis (`1eRASS J112506.5-664134`):** At `d = 96.5 pc`, the eRASS1 flux (`1.794 × 10⁻¹⁴ erg s⁻¹ cm⁻²`) yields **`L_X = 1.98 × 10²⁸ erg s⁻¹` (`log L_X / L_bol = -4.07`)**, matching quiet coronal emission from a `16 d` rotating M0V dwarf rather than compact-object accretion.

## What Would Change This

Deep ultraviolet photometry or spectroscopy (`HST/COS` or `UVIT`) directly detecting the `0.85 M_☉` white dwarf's cooling continuum (or setting a `T_eff,WD < 7,000 K` cooling-age floor) and an optical spectrum verifying zero secondary absorption lines will complete the benchmark characterization.
