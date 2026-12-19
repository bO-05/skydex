---
id: tyc0001-ps1-dr2-inner-mba
name: "TYC0001"
short_description: "Unlinked inner-belt asteroid candidate recovered across two nights in 2011 Pan-STARRS 1 warps"
claim: "Eight archival Pan-STARRS 1 DR2 single-epoch detections across two nights in August 2011 (5.04-day arc) fit a bound Mars-approaching inner main-belt orbit (a = 2.465 AU, e = 0.326, i = 8.76 deg, RMS = 0.132 arcsec) with no matching known Solar System body in SkyBoT or JPL sb_ident."
claim_type: new discovery
kind: main-belt asteroid candidate
uat:
  - Main belt asteroids
  - Asteroids
moving: true
discoverer: "Chris Korhonen (@ckorhonen)"
discovered_date: "2026-12-17"
viewer: solar-orbit
images:
  fov_arcsec: 12.0
  cutouts:
    - src: findings/assets/tyc0001-ps1-dr2-inner-mba/epoch1.webp
      label: "2011-08-23 12:03 UTC · PS1 g-band (N up, E left)"
      crosshair: [0.503, 0.469]
    - src: findings/assets/tyc0001-ps1-dr2-inner-mba/epoch2.webp
      label: "2011-08-23 12:20 UTC · PS1 r-band (N up, E left)"
      crosshair: [0.492, 0.474]
    - src: findings/assets/tyc0001-ps1-dr2-inner-mba/epoch4.webp
      label: "2011-08-28 11:36 UTC · PS1 r-band (N up, E left)"
      crosshair: [0.508, 0.487]
    - src: findings/assets/tyc0001-ps1-dr2-inner-mba/epoch7.webp
      label: "2011-08-28 12:42 UTC · PS1 g-band (N up, E left)"
      crosshair: [0.494, 0.470]
  scale_label: '12" (~6,150 km at 0.71 AU)'
coords:
  ra_deg: 343.823469
  dec_deg: -6.842968
  epoch_mjd: 55796.49147
identifiers:
  - "TYC0001"
  - "MPC 2026-12-17T13:25:28.759_0000CQIj"
summary_rows:
  - label: "Arc"
    value: "8 epochs, 2 nights (5.04 d)"
    dim: "2011-08-23 and 2011-08-28, PS1 F51"
  - label: "Orbit (2-body)"
    value: "a = 2.465 AU, e = 0.326, i = 8.76 deg"
    dim: "q = 1.661 AU, Q = 3.269 AU, rho0 = 0.708 AU"
  - label: "Astrometric RMS"
    value: "0.132 arcsec"
    dim: "max residual 0.168 arcsec across 8 epochs"
  - label: "Brightness"
    value: "g = 21.35-21.80, r = 21.26-21.55"
    dim: "PS1 DR2 single-epoch warps"
viewer_data:
  export_pill: "TYC0001 · 2-night PS1 DR2 inner-MBA candidate"
  el:
    a: 2.464862
    e: 0.326272
    i: 8.7598
    node: 155.1641
    peri: 207.7657
    M0: 346.3482
    n: 0.254692
    epoch: 2455796.99147
  obs_jd:
    - 2455796.99147
    - 2455797.00242
    - 2455797.01445
    - 2455797.02509
    - 2455801.984018
    - 2455801.99396
    - 2455802.006024
    - 2455802.029491
reproduce:
  command: "python3 findings/code/tyc0001-ps1-dr2-inner-mba/reproduce.py"
  files:
    - path: findings/code/tyc0001-ps1-dr2-inner-mba/astrometry.psv
      label: "8-epoch MPC ADES 2017 PSV astrometry submitted to MPC"
    - path: findings/code/tyc0001-ps1-dr2-inner-mba/orbit.json
      label: "Fitted J2000 ecliptic Keplerian elements and residuals"
    - path: findings/code/tyc0001-ps1-dr2-inner-mba/reproduce.py
      label: "Self-contained topocentric F51 2-body orbit refit script"
  repo: "https://doi.org/10.57967/hf/12508"
  data_inputs: "MAST Pan-STARRS 1 DR2 detection catalog and single-epoch warp FITS cutouts (observatory code F51)"
credit:
  observed_by: "Pan-STARRS 1 Survey (F51, Haleakala)"
  measured_by: "Chris Korhonen (ORCID 0009-0005-5840-6649)"
  found_by: "Chris Korhonen (Project Tyche, using tyche-space/tyche-1 DOI 10.57967/hf/12508)"
data:
  survey: "Pan-STARRS 1 (F51)"
  release: "PS1 DR2 detections and single-epoch warps"
  usage_rules: "Public MAST Pan-STARRS 1 DR2 archival data and derived cutouts"
known_check:
  date: "2026-12-17"
  sources:
    - "IMCCE SkyBoT (F51, 15 arcmin cone on both nights)"
    - "JPL Small-Body Identification API (sb_ident)"
    - "PS1 DR2 stack (2.5 arcsec), Gaia DR3 (5 arcsec), SIMBAD (15 arcsec), Legacy Survey DR10"
  result: "Zero matching known Solar System bodies in SkyBoT (15 arcmin) or JPL sb_ident on either 2011-08-23 or 2011-08-28, and no stationary background counterpart in PS1 stacks, Gaia DR3, or Legacy DR10."
reported_to: "Minor Planet Center ADES production submission 2026-12-17T13:25:28.759_0000CQIj (2026-12-17, pending)"
---

## Plain-language summary
We found an uncatalogued asteroid candidate moving across two nights of 2011 Pan-STARRS 1 images, five days apart. Its eight positions trace a clean, bound orbit in the inner main asteroid belt that approaches the orbit of Mars, and the astrometry has been submitted to the Minor Planet Center for archival linkage.

## Introduction
Wide-field archival surveys such as Pan-STARRS 1 contain faint moving detections that were never linked across nights into catalogued orbits. Linking multi-night tracklets directly from single-epoch warps recovers genuine minor planets and extends archival baselines without requiring new telescope time.

## Methods
We screened Pan-STARRS 1 DR2 ecliptic detections in Aquarius using an automated linking and vetting pipeline built around `tyche-space/tyche-1`, rejecting optical ghosts and stationary stars via PS1 stack cutouts, Gaia DR3, and Legacy Survey DR10. Each surviving single-epoch position was inspected directly on raw MAST PS1 warp cutouts to confirm a stellar PSF (7.9-10.9 sigma aperture S/N on Night 1 and clean PSF detections on Night 2), then fitted with a topocentric (F51) heliocentric two-body orbit including light-travel-time correction. We checked both nights against IMCCE SkyBoT (15 arcmin cone) and JPL `sb_ident`, and confirmed the same pipeline blinds-recovers known main-belt asteroids in adjacent fields.

## Results
The eight detections span 5.038 days (2011-08-23.49 to 2011-08-28.53 UTC) with brightness g = 21.35-21.80 and r = 21.26-21.55 mag. A two-body fit from a multi-start distance grid (0.08 to 4.0 AU) converges cleanly to a single bound inner-belt solution with a = 2.465 AU, e = 0.326, i = 8.76 deg, perihelion q = 1.661 AU, aphelion Q = 3.269 AU, and initial topocentric distance 0.708 AU. The astrometric residual RMS is 0.132 arcsec (maximum 0.168 arcsec), and the ADES PSV astrometry was filed with the Minor Planet Center (ID `2026-12-17T13:25:28.759_0000CQIj`).

## Discussion
A five-day arc constrains the instantaneous plane-of-sky motion and confirms a bound inner-belt trajectory, but carries substantial uncertainty in semi-major axis and eccentricity; the quoted elements are a nominal two-body fit rather than a recovery-grade ephemeris. The first Night 1 catalog detection (11:47 UTC) has no warp file returned by `ps1filenames.py`, so only the seven archived warps were visually inspected while all eight catalog epochs enter the orbit fit. Linking a third night from 2011 Pan-STARRS, Catalina, or DECam archives, or matching against the MPC Isolated Tracklet File, is the decisive next step to secure a provisional designation.
