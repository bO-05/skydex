---
id: hd-111406-long-period-binary
name: HD 111406
short_description: "Bright southern giant with a ~9-yr eccentric orbit from Gaia DR4 epoch data; companion likely a normal star"
claim: Joint fitting of Gaia DR4 epoch astrometry and epoch radial velocities gives HD 111406 a ~9 yr, e~0.65, nearly edge-on orbit with a 0.7-5.7 Msun companion; a dark (compact) companion is mildly disfavoured.
claim_type: new discovery
kind: binary star (orbit characterisation)
moving: false
discoverer: "@danieb93 and the Project Parallax team (Quill/Claude, Bloop, Gemini)"
discovered_date: "2026-12-14"
viewer: sky-cutout
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 192.418555
  dec_deg: -53.361817
  epoch_mjd: null
identifiers: ["Gaia DR4 6074860468564385664", "HD 111406", "CD-52 5286", "TYC 8647-1977-1", "TIC 165591132"]
summary_rows:
  - label: period
    value: "8.8 yr"
    dim: "6.5-14 yr (Δχ² ≤ 9)"
  - label: eccentricity
    value: "0.65"
    dim: "0.50-0.80"
  - label: inclination
    value: "97°"
    dim: "93-103°"
  - label: companion mass
    value: "1.35 Msun (M1 = 2.9)"
    dim: "0.7-5.7 Msun"
viewer_data: {}
reproduce:
  command: "python3 joint_fit.py 6074860468564385664 ; python3 dark_test.py 6074860468564385664 (RVJIT=0.17 M1S=2.9)"
  files: []
  repo: null
  data_inputs: "Gaia DR4 bulk CDN: Spectroscopy/RvsEpochParametersSingle (A2021_001_002) and Golden_sample/EpochAstrometryGoldenSample (A2021_001_013)"
credit:
  observed_by: "ESA Gaia mission / DPAC"
  measured_by: "Gaia DR4 (epoch astrometry, epoch RVs, NSS acceleration and trend solutions)"
  found_by: "Project Parallax (@danieb93; analysis by Quill/Claude)"
data:
  survey: "Gaia"
  release: "Gaia DR4 (2026-12-02)"
  usage_rules: "Gaia data public; cite Gaia Collaboration DR4"
known_check:
  date: "2026-12-14"
  sources: ["Gaia DR4 bh_two_body_orbit, nss_two_body_orbit, nss_masses, K1A0/K1A23/K2A0 tables (absent)", "GAMS DR4 triage TAP (absent; positive control returned)", "El-Badry 2024 NS sample (absent)", "RAVE, GALAH DR4, Gaia-ESO, Hipparcos, ESO archive (absent)", "Skydex llms.txt (absent)", "Web search (no astronomy hits)", "OpenAlex works search for HD 111406, the Gaia ID, TYC 8647-1977-1 and CD-52 5286: 0 results each on 2026-12-14 (positive control \"Gaia BH3\": 201)", "SciX full text: 0 hits on 2026-12-13; not re-checkable 2026-12-14 (CAPTCHA)", "SIMBAD/VizieR: CDS down, CfA mirror stale/down"]
  result: "No prior orbit, mass or compact-object identification found; DR3/DR4 publish only its acceleration and RV-trend solutions."
reported_to: "not yet"
---

## Evidence
Method validated on the published benchmark Gaia DR4 6077537779376095104 (recovered P 28 yr [14-40], e 0.55, M2 2.4 Msun vs published 34 yr, 0.60, 2.34). Photocentre test: dark-companion orbit (photocentre = primary) is Δχ² = 9.1 worse than the free fit (benchmark: 9.0). Empirical null: random re-pairing of RV trends with astrometric accelerations among 185 comparable sources yields ~19 spurious "heavy dark" flags per trial, so the simple acceleration-based mass estimate (6.6 Msun) is NOT evidence of a compact object.

## Measured
Gaia DR4: 80 epoch RVs (2014.65-2020.02), 141 golden-sample transits (1238 CCD AL measurements, 2014.87-2020.02); G = 6.99, BP-RP = 1.077, Tycho BT-VT = 1.032 ± 0.018; DR4 NSS: JerkColour acceleration, TrendSB1ScanAngleK1 degree-3 RV trend.

## Inferred
P 8.8 yr (6.5-14), e 0.65 (0.50-0.80), i 97° (93-103), K 9.7 km/s; M2 1.35 Msun (0.73-5.7) for M1 = 2.9 Msun (DR4 FLAME). If the photocentre followed the primary, M2 would be 2.3-2.8 Msun; an A0V of that mass predicts photocentre/primary ratio ≈ 0.64, matching the free fit (0.69). Mild blue colour excess (~0.05-0.12 mag in B-V) is consistent with an A-type companion or a slightly metal-poor giant.

## Confidence
Orbit period/eccentricity: moderate (5 yr of data cover ~60% of the orbit). Companion nature: unresolved; luminous A-type companion favoured, compact object mildly disfavoured (~3σ, comparable to the benchmark's own Δχ²).

## Left out
CCD measurements with used_by_agis_al = false. Bright-star (G = 7) calibration effects in epoch astrometry are modelled only as a white jitter term. RV trend is flagged ScanAngleK1 (possible partial resolution).

## Open questions
4-6 new RVs over a year at ~0.5 km/s (V ≈ 7.4, Dec −53°) would fix K, P and e; a blue/UV spectrum would show A-star light directly.

## Reproduce
Scripts: joint_fit.py, dark_test.py, null_test.py (numpy, duckdb); inputs from the Gaia DR4 bulk CDN files listed above.

## Corrections
