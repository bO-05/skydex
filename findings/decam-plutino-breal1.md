---
id: decam-plutino-breal1
name: "3:2 Resonant Plutino Candidate Breal1 (9.2-yr DECam + G37 ITF Link)"
short_description: "Nine years of archival DECam images and a 2017 Lowell detection identify a candidate 3:2 Neptune-resonant Plutino."
claim: "Sixteen Gaia-DR3-calibrated archival CTIO DECam (W84) detections across five oppositions (2016–2025, 9.19 yr, 2D RMS = 0.119″, chi2/dof = 28.47/26), corroborated by an independent second-observatory MPC Isolated Tracklet File link to G37 tracklet LA2749 (2017-12-20, 0.07″–0.11″ residuals), identify Breal1 as a candidate 3:2 Neptune-resonant Plutino with barycentric elements (MJD 60000.0 TDB) a = 39.5440 ± 0.0014 AU, e = 0.19919 ± 0.00002, q = 31.6671 AU, and i = 3.6800°. A 25-kyr nominal giant-planet integration shows smooth resonant libration of phi_32 between 85.7° and 270.8°, and all 16 W84 observations were accepted by the MPC (2026-12-18T18:19:52.595_0000CQiY)."
claim_type: new discovery
status: reported
kind: plutino
uat:
  - Trans-Neptunian objects
  - Plutinos
  - Resonant Kuiper belt objects
  - Orbital resonances
moving: true
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)"
discovered_date: "2026-12-18"
viewer: solar-orbit
coords:
  ra_deg: 53.437104
  dec_deg: 19.499592
  epoch_mjd: 60948.340704
identifiers:
  - "Breal1"
  - "LA2749"
images:
  crosshair: false
  fov_arcsec: 12.0
  cutout_label: 'CTIO DECam (W84) single-exposure detections across 2016–2025 · 12.0" FOV (N up, E left)'
  scale_label: '2" (~49,000 km at 33.6 AU)'
  cutouts:
    - src: "findings/assets/decam-plutino-breal1/epoch_2016_z.webp"
      label: "DECam z · 2016-07-22 · z=22.33 · SNR 9.5"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-plutino-breal1/epoch_2017_r.webp"
      label: "DECam r · 2017-10-25 · r=22.54 · SNR 17.7"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-plutino-breal1/epoch_2018_g.webp"
      label: "DECam g · 2018-10-05 · g=23.34 · SNR 12.5"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-plutino-breal1/epoch_2023_i.webp"
      label: "DECam i · 2023-09-17 · i=22.73 · SNR 15.1"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-plutino-breal1/epoch_2025_i.webp"
      label: "DECam i · 2025-09-30 · i=22.60 · SNR 8.2"
      crosshair: [0.50, 0.50]
summary_rows:
  - label: Barycentric orbit
    value: "a 39.5440 ± 0.0014 AU · q 31.6671 AU · e 0.19919"
    dim: "i = 3.6800°, Q = 47.4 AU, P = 248.5 yr (MJD 60000.0)"
  - label: 3:2 Resonance
    value: "Librating Plutino (phi_32 = 85.7°–270.8°)"
    dim: "25-kyr nominal 5-body integration (a = 39.23–39.61 AU)"
  - label: Second observatory
    value: "ITF tracklet LA2749 (G37, 2017-12-20, 2 obs)"
    dim: "Joint fit residuals 0.105″ and 0.069″ (chi2 = 28.73/30)"
  - label: Photometry & size
    value: "H_V = 7.69 · g-r = +0.76 · r-i = +0.14"
    dim: "D ~ 77–193 km (p_V = 0.25–0.04)"
  - label: MPC status
    value: "Accepted for processing (16/16 unique IDs)"
    dim: "Submission 2026-12-18T18:19:52.595_0000CQiY (LA2749 noted)"
viewer_data:
  export_pill: "Breal1 · 3:2 Plutino · a = 39.544 AU · e = 0.1992 · 9.19 yr · W84 + G37"
  el:
    a: 39.544011
    e: 0.199194
    i: 3.679998
    node: 239.027329
    peri: 118.649110
    M0: 35.547861
    n: 0.00396620
    epoch: 2460000.5
  obs_jd:
    - 2457591.936382
    - 2458051.750414
    - 2458051.761126
    - 2458365.856729
    - 2458365.890036
    - 2458368.858464
    - 2458369.767869
    - 2458396.751145
    - 2458397.706856
    - 2458426.734272
    - 2458433.664079
    - 2458485.581492
    - 2460204.860953
    - 2460204.862688
    - 2460204.864418
    - 2460948.840704
reproduce:
  command: "python3 -I -B findings/code/decam-plutino-breal1/verify.py"
  files:
    - path: findings/code/decam-plutino-breal1/verify.py
      label: Standard-library verifier checking ADES rows, GM_SSB orbital identities, RMS, controls, and manifest
    - path: findings/code/decam-plutino-breal1/astrometry.psv
      label: Public IAU ADES 2022 PSV astrometry (16 Gaia-DR3-calibrated W84 detections, 2016–2025)
    - path: findings/code/decam-plutino-breal1/measurements.json
      label: Canonical GM_SSB orbit, G37 LA2749 joint link, 25-kyr libration, 5-opp LOOO, and 2027 ephemeris
    - path: findings/code/decam-plutino-breal1/searches.json
      label: MPCORB, MPChecker, ITF corridor, OrbitSift, Skydex, and static-sky control logs
    - path: findings/code/decam-plutino-breal1/archive.json
      label: Public NOIRLab DECam exposure inventory, G37 ITF reference, and MPC receipt metadata
    - path: findings/code/decam-plutino-breal1/manifest.json
      label: File byte sizes and integrity digests
  data_inputs: "Public NOIRLab Astro Data Archive CTIO DECam (W84) InstCal exposures and DQMasks (2016–2025), MPC Isolated Tracklet File (G37 LA2749), ESA Gaia DR3, and Pan-STARRS1 DR2."
credit:
  observed_by: "CTIO Blanco 4 m / DECam (MPC W84) via NOIRLab Archive; Lowell Discovery Telescope (MPC G37) via MPC ITF"
  measured_by: "Josh Ludan, with AI agents (Claude, Gemini)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)"
data:
  survey: "CTIO DECam (NOIRLab Astro Data Archive) + MPC ITF (G37)"
  release: "Public NOIRLab InstCal FITS + MPC ITF + ESA Gaia DR3 + Pan-STARRS1 DR2"
  usage_rules: "100% public archival CTIO DECam (W84) and MPC ITF observations; zero proprietary or embargoed data used."
known_check:
  date: "2026-12-18"
  sources: "MPC MPCORB (1,601,563 orbits), live MPChecker, MPC ITF (2012–2026 corridor), OrbitSift, Skydex"
  result: |
    Zero matches in MPCORB, live MPChecker, OrbitSift, or Skydex (1,585 findings, 635 follow-ups, 14 open PRs).
    Full 2012–2026 topocentric ITF corridor search returned zero duplicate W84 observations and one independent
    G37 link: tracklet LA2749 (2017-12-20, 0.069" and 0.105" residuals). All 16 W84 observations were accepted
    by MPC (2026-12-18T18:19:52.595_0000CQiY). See findings/code/decam-plutino-breal1/searches.json.
reported_to: "IAU Minor Planet Center, 2026-12-18, Submission ID 2026-12-18T18:19:52.595_0000CQiY (16/16 W84 obs accepted; G37 ITF link LA2749 & Helpdesk ticket MPCHLP-7560 filed; provisional designation pending)"
---

## Plain-language summary

Sixteen archival Dark Energy Camera images spanning nine years, linked with a previously unlinked `2017` pair from Lowell Discovery Telescope, identify a small icy world locked in Pluto's `3:2` orbital resonance with Neptune. Low-inclination Plutinos constrain how smoothly Neptune migrated outward while sweeping up the primordial Kuiper belt.

## Introduction

Plutinos occupy Neptune's `3:2` mean-motion resonance near `a ≈ 39.4 AU`, where phase-protected libration prevents close planetary encounters despite eccentricities reaching `e ≈ 0.2`. `Breal1` emerged as a `64.8`-day tracklet in `2018` DECam data and was extended across five oppositions (`2016–2025`, six calendar years), enabling both an independent second-observatory ITF linkage and a direct resonant-libration test.

## Methods

We re-measured `16` clean single-exposure NOIRLab DECam (`W84`) cutouts directly against Gaia DR3 (`0.012″–0.015″` plate RMS) and Pan-STARRS1 DR2 (`g, r, i, z`), fitted an 8-planet `DOP853` N-body orbit (`GM_SSB` barycentric elements), and scanned the `2012–2026` MPC Isolated Tracklet File corridor. Every archival detection passed NOIRLab DQMask checks alongside static-sky controls — deep off-epoch DECam frames for the `2016`, `2023`, and `2025` epochs (`SNR = -0.16` to `+0.16`) and Legacy Survey DR10 (`SNR = -2.18` to `+1.21`) for `2017–2019` — and we integrated the nominal orbit `25 kyr` under the four giant planets to track `φ_32 = 3λ − 2λ_N − ϖ`.

## Results

Independent second-observatory corroboration comes from Lowell Discovery Telescope (`G37`) ITF tracklet `LA2749` (`2017-12-20`, `2` obs), fitting the `9.19`-year `W84` orbit at `0.105″` and `0.069″` (`joint χ²/dof = 28.73/30`; pure-`W84` `2D RMS = 0.119″`, `χ²/dof = 28.47/26`), while all five oppositions (`2016`, `2017`, `2018/19`, `2023`, `2025`) pass blind leave-one-opposition-out prediction within `0.068″–0.169″` median. The `25-kyr` nominal integration shows clean `3:2` resonant libration (`φ_32 = 85.7°–270.8°`, `a = 39.23–39.61 AU`, enclosing the osculating `a = 39.544 AU`), and photometry yields a red surface (`g - r = +0.76 ± 0.08`, `r - i = +0.14 ± 0.09`, `H_V = 7.69`, `D ≈ 77–193 km` for `p_V = 0.25–0.04`).

| Quantity (Barycentric `GM_SSB`, MJD 60000.0 TDB) | Value | Notes |
|---|---|---|
| Semi-major axis `a` / Eccentricity `e` | `39.5440 ± 0.0014 AU` / `0.19919 ± 0.00002` | `q = 31.6671 AU`, `Q = 47.4 AU`, `P = 248.5 yr` |
| Inclination `i` / `3:2` libration | `3.6800° ± 0.00004°` / `85.7°–270.8°` | Nominal `25-kyr` libration (`a = 39.23–39.61 AU`) |
| Multi-observatory arc | `9.19 yr` (`16` `W84` + `2` `G37` ITF, `5` opps) | `W84` RMS `0.119″`; `G37` `LA2749` `0.07″–0.11″` |

## Discussion

Because `Breal1` combines a low inclination (`i = 3.68°`) with a wide `3:2` libration amplitude (`±93°`), `10–100 Myr` multi-clone integrations will test whether it is a long-lived primordial Plutino or a temporarily captured resonant body. Two `2018-10-13` `W84` detections were excluded for a fragmented PSF core and `+0.7 mag` anomaly, and `G37` tracklet `LA2749` was intentionally omitted from our `W84` ADES file to avoid duplicating third-party data pending MPC archival verification and linking. A paired `r/i` recovery exposure near `2027-09-15` (`RA = 57.5847°`, `Dec = +20.1551°`, `1σ = ±0.13″`, `r ≈ 22.8`) with DECam or Rubin will tighten the `11`-year arc and measure rotational variability.
