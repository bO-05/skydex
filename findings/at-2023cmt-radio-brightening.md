---
id: at-2023cmt-radio-brightening
name: "3 GHz radio brightening at AT 2023cmt"
short_description: "VLASS and ASKAP detected radio brightening at the site of Type II supernova AT 2023cmt 1.7 to 2.5 years after discovery."
claim: >-
  VLASS detected 3 GHz brightening at the position of AT 2023cmt, a spectroscopically classified Type II supernova.
  After three non-detections (5σ limit of 0.72 mJy/beam on 2023-02-26), the fixed-centre beam fit gave
  3.07 ± 0.16 mJy/beam on 2025-09-01, 923 days after Gaia discovered the supernova.
  ASKAP independently measured 2.23 ± 0.40 mJy/beam in the nearest pixel at 1367.5 MHz on 2025-08-06,
  5.2σ above the 2020-12 level (4.9σ when pooled with 2024-11-02).
claim_type: new observation
kind: radio-brightening
uat:
  - Radio transient sources
  - Type II supernovae
moving: false
known_host: true
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-17"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: legacy
  blink_surveys: ["ps1", "legacy"]
coords:
  ra_deg: 245.114833
  dec_deg: 36.36115
  epoch_mjd: null
identifiers:
  - AT 2023cmt
  - Gaia23avj
  - ZTF18aaowtgn
  - ATLAS23cqe
  - PS23aqt
  - SDSS J162027.56+362140.1
summary_rows:
  - label: "VLASS 3 GHz, 2025-09-01"
    value: "3.07 ± 0.16 mJy/beam"
    dim: "fixed-centre beam fit, 19.0σ local noise only"
  - label: "VLASS 3 GHz, earlier epochs"
    value: "+0.03, +0.02, −0.03 mJy/beam"
    dim: "2017-10-15, 2020-09-17 and 2023-02-26 (4.4 days after Gaia discovery). The 5σ limit was 0.72 mJy/beam on 2023-02-26."
  - label: "ASKAP RACS 1367.5 MHz"
    value: "2.23 ± 0.40 mJy/beam on 2025-08-06"
    dim: "Nearest pixel, local noise only. Relative to −0.10 ± 0.20 in 2020-12, the 2024-11-02 value of 0.99 ± 0.21 was 3.7σ higher. The increase was 5.2σ on 2025-08-06 and 4.9σ for both dates pooled."
  - label: "Optical discovery"
    value: "Gaia23avj, G = 17.8, observed 2023-02-21"
    dim: "Hall et al. (2026, Fig. 10) classified the earlier photometric TDE candidate as a Type II supernova."
  - label: "ATLAS forced photometry"
    value: "o = 194 ± 3 µJy, 2023-03-06 to 03-26 (nominal 56.5σ)"
    dim: "The 30-day bins show c = 204 ± 10 µJy on 2023-02-23 and fading through July 2023."
  - label: "NEOWISE"
    value: "W1 0.21 ± 0.02, W2 0.51 ± 0.06 mag brighter"
    dim: "February minus July 2023 visit means. Nominal uncertainties use only the standard errors of the visit means."
viewer_data:
  export_pill: "After the optical discovery of AT 2023cmt, ASKAP (1.37 GHz from 2024-11) and VLASS (3 GHz in 2025-09) detected radio brightening at its position."
  plot:
    mode: timeseries
    title: "AT 2023cmt position: VLASS 3 GHz, ASKAP 1367.5 MHz and ATLAS o-band flux"
    x_label: Year
    y_label: "VLASS beam fit, ASKAP pixel (mJy/beam); ATLAS o 30-day mean (100 µJy)"
    y_ref: 0
    y_min: -0.55
    y_max: 3.5
    annotations:
      - x: 2023.142
        y: 2.3
        text: "Gaia discovery 2023-02-21"
        align: right
    series:
      - label: "VLASS 3 GHz, fixed-centre beam fit (mJy/beam)"
        color: "#2963b9"
        style: points
        points:
          - [2017.786, 0.028, 0.119]
          - [2020.711, 0.024, 0.150]
          - [2023.154, -0.030, 0.145]
          - [2025.668, 3.069, 0.162]
      - label: "ASKAP RACS 1367.5 MHz, pixel nearest the position (mJy/beam)"
        color: "#1a8a5a"
        style: points
        points:
          - [2020.992, -0.195, 0.326]
          - [2020.997, -0.037, 0.262]
          - [2024.837, 1.132, 0.236]
          - [2024.837, 0.507, 0.431]
          - [2025.596, 2.234, 0.398]
      - label: "ATLAS o, 39 bins from 2022-05 to 2025-10 at nominal 30-day midpoints (units of 100 µJy)"
        color: "#d5741c"
        style: points
        points:
          - [2022.370, -0.019, 0.028]
          - [2022.452, 0.013, 0.026]
          - [2022.534, 0.027, 0.027]
          - [2022.616, -0.037, 0.028]
          - [2022.699, -0.029, 0.041]
          - [2022.781, 0.087, 0.059]
          - [2022.863, 0.011, 0.119]
          - [2023.027, -0.122, 0.061]
          - [2023.192, 1.945, 0.034]
          - [2023.274, 1.147, 0.038]
          - [2023.356, 0.593, 0.040]
          - [2023.438, 0.459, 0.040]
          - [2023.521, 0.283, 0.038]
          - [2023.603, 0.159, 0.034]
          - [2023.685, 0.222, 0.043]
          - [2023.767, 0.215, 0.042]
          - [2023.849, -0.097, 0.125]
          - [2024.014, 0.117, 0.048]
          - [2024.096, 0.006, 0.038]
          - [2024.178, 0.140, 0.032]
          - [2024.260, 0.086, 0.027]
          - [2024.342, 0.073, 0.035]
          - [2024.423, 0.081, 0.020]
          - [2024.505, 0.088, 0.020]
          - [2024.587, 0.042, 0.022]
          - [2024.669, 0.068, 0.026]
          - [2024.751, 0.092, 0.034]
          - [2024.833, 0.060, 0.053]
          - [2024.997, 0.061, 0.072]
          - [2025.079, 0.047, 0.028]
          - [2025.162, 0.066, 0.023]
          - [2025.244, 0.027, 0.025]
          - [2025.326, 0.042, 0.029]
          - [2025.408, 0.059, 0.023]
          - [2025.490, 0.036, 0.029]
          - [2025.573, 0.078, 0.030]
          - [2025.655, 0.113, 0.041]
          - [2025.737, 0.027, 0.044]
          - [2025.819, 0.117, 0.051]
reproduce:
  command: "python3 -I -B findings/code/at-2023cmt-radio-brightening/verify.py"
  files:
    - path: findings/code/at-2023cmt-radio-brightening/verify.py
      label: "Standard-library selected arithmetic and bin checks from the supplied summaries (significances, limits, ratios, separations, intervals, ATLAS bin scores, ASKAP combinations, ordered plot series)"
    - path: findings/code/at-2023cmt-radio-brightening/measurements.json
      label: "Per-epoch VLASS scalar samples and fits with the exact estimator recipe, image checks, field controls, positions, ZTF alerts, NEOWISE visit means, SDSS line fluxes, other checks"
    - path: findings/code/at-2023cmt-radio-brightening/askap_measurements.csv
      label: "ASKAP forced pixel values for 26 CASDA images (date, SB, frequency, nearest and bilinear values, annular rms, local maximum, beam, image-cube ID, cutout hash); scalar pixel values only, no image arrays"
    - path: findings/code/at-2023cmt-radio-brightening/atlas_bins_30d.csv
      label: "ATLAS forced photometry in 30-day bins (derived; input file hash in the header)"
    - path: findings/code/at-2023cmt-radio-brightening/atlas_bins.py
      label: "Standard-library rebinning of the ATLAS server output"
    - path: findings/code/at-2023cmt-radio-brightening/archive.json
      label: "Archive retrieval steps: CADC query and cutout IDs with hashes, CASDA ObsCore query and cutout steps, ATLAS request, ZTF, NEOWISE, TNS, SDSS and literature identifiers"
    - path: findings/code/at-2023cmt-radio-brightening/searches.json
      label: "Novelty searches with queries, counts, controls and failures"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I tile T20t21.J162214+363000, epochs 1.1, 2.1, 3.1 and 4.1, cut out with
    caom2ops/sync (CIRCLE 245.11482307 36.36117222 0.15). ATLAS forced photometry server, ra 245.11482307,
    dec 36.36117222, mjd_min 57000. CASDA ObsCore (TAP) restored Stokes I images containing the position, cut
    out with astroquery Casda.cutout (radius 100″). ZTF18aaowtgn alerts from ALeRCE. NEOWISE single exposures from IRSA
    (2″ cone). Radio images: only scalar pixel values and fits are redistributed, no image arrays. Tabulated photometry: ALeRCE alert fields, binned ATLAS fluxes and NEOWISE visit statistics.
credit:
  observed_by: >-
    VLA Sky Survey (VLASS, NRAO; Quick Look images served by CADC). Rapid ASKAP Continuum Survey (RACS, CSIRO)
    and the ASKAP SMART RFI-monitoring survey (images served by CASDA). Optical discovery: Gaia Alerts, Gaia23avj,
    S. T. Hodgkin et al. (2023TNSTR.423....1H). Further reports via TNS: ATLAS (ATLAS23cqe), Pan-STARRS (PS23aqt)
    and ZTF (ZTF18aaowtgn). Photometric TDE candidate list: Pavez-Herrera et al. 2025, A&A 696, A153.
    Spectroscopic Type II classification: Hall et al. 2026, ApJS 285, 10 (DESI). ATLAS forced photometry server;
    ZTF alerts via ALeRCE; NEOWISE via IRSA; host spectrum from SDSS; host AGN flag from Liu et al. 2011
    (ApJ 737, 101) via SIMBAD. Context checks: FIRST, NVSS, LoTSS DR2/DR3, TGSS ADR1, AllWISE, Gaia DR3,
    Swift 2SXPS/LSXPS, XMM 4XMM, Chandra CSC, Milliquas, 4FGL, Swift-BAT and BASS.
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS Quick Look (3 GHz); ASKAP RACS (1367.5 and 943.5 MHz); ATLAS forced photometry; ZTF alerts; NEOWISE"
  release: "VLASS epochs 1.1-4.1 Quick Look images via CADC; RACS images via CASDA (queried 2026-12-17 UTC); ATLAS forced photometry server (queried 2026-12-16); ALeRCE ZTF alert database; NEOWISE-R single-exposure table (IRSA); SDSS DR18; TNS object 2023cmt."
  usage_rules: >-
    Derived radio scalar pixel values and fits, tabulated photometry (ALeRCE alert fields, binned ATLAS fluxes, NEOWISE visit statistics) and code only; no image arrays or raw photometry files are redistributed. Retrieve the
    originals from the archives under their terms. The National Radio Astronomy Observatory is a facility of the
    U.S. National Science Foundation operated under cooperative agreement by Associated Universities, Inc. We
    used the Canadian Astronomy Data Centre. ASKAP data are from Inyarrimanha Ilgari Bundara, the CSIRO
    Murchison Radio-astronomy Observatory; we acknowledge the Wajarri Yamaji People as the Traditional Owners and
    native title holders of the Observatory site. ASKAP is part of the Australia Telescope National Facility,
    managed by CSIRO; archived data were obtained through the CSIRO ASKAP Science Data Archive (CASDA). ATLAS forced photometry: Tonry et al. (2018), Smith et al. (2020),
    Shingles et al. (2021). ZTF alert data via ALeRCE (Förster et al. 2021). NEOWISE (Mainzer et al. 2014) via
    the NASA/IPAC Infrared Science Archive. Funding for SDSS has been provided by the Alfred P. Sloan Foundation,
    the Participating Institutions and the U.S. Department of Energy Office of Science.
known_check:
  date: "2026-12-16"
  sources:
    - >-
      Skydex: local main 6358617b (9,192 text files under findings, including follow-ups and code) searched for
      2023cmt, Gaia23avj, ZTF18aaowtgn, ATLAS23cqe, PS23aqt and J162027, and for any of 225,185 parsed
      coordinate pairs within 60″. The only string hit is an unrelated white dwarf (WDJ162027.70+204455.13,
      Dec +20.7°); nothing lies within 60″ (nearest 2,733″). The live skydex.org index (1,302 findings) gave no
      name match and nothing within 60″ (nearest 14,285″). Positional indexing is incomplete. GitHub pull
      requests on macrogrants/skydex, open and closed: 0 for 2023cmt, Gaia23avj, ZTF18aaowtgn and J162027
      (control "VLASS" returned 1 open and 34 closed).
    - >-
      TNS: the 60″ cone and the name query return only AT 2023cmt (ID 125233); the AT 2021jve control cone
      succeeded. An earlier cone that day returned HTTP 429.
    - >-
      SIMBAD CDS returned HTTP 404; the CfA mirror returned HTTP 503 at first, then the host
      (2MASS J16202756+3621401, otype AGN) and the group MLCG 1300. NED TAP timed out and the object service
      returned HTTP 503; references were not refreshed. VizieR VSX returned HTTP 404.
    - >-
      NASA ADS: name, alias, host and coordinate forms, with radio, VLASS, VLA, ASKAP, ATel and TNSAN (the Gaia
      alias control returned 17); object: queries returned HTTP 400. Name hits: the Gaia discovery report and
      Pavez-Herrera et al. 2025, which mentions radio follow-up only as future work. The coarse J162027 query
      returned 5 records, none reporting this change; one is a 2020 MASTER report that predates the event and
      whose target was not resolved (TNS has no MASTER object within 60″).
    - >-
      arXiv full text: 2023cmt returned Hall et al. 2026 (DESI, Fig. 10) and ZTF18aaowtgn returned Pavez-Herrera
      et al. 2025; Gaia23avj, PS23aqt, ATLAS23cqe and J162027 returned none. The Skydex checker's OpenAlex/arXiv
      lookup found only Hall et al. 2026. Zenodo: individual metadata queries returned 0; combined requests failed;
      the Hall et al. spectra deposit was found by DOI. Web and ATel searches with radio terms: no relevant
      report. The checker's ALeRCE cone also lists two single-alert objects at 9.8″ and 13.5″.
  result: >-
    AT 2023cmt is a known optical transient (Gaia discovery), listed as a photometric TDE candidate and later
    classified spectroscopically as a Type II supernova. These searches found no earlier report of the 3 GHz
    change. NED references were not refreshed, positional indexing is incomplete, and a negative search does
    not establish priority; refresh on the submission day.
reported_to: "not yet"
---

## Evidence

**VLASS.** The 3 GHz beam fit at the transient position gave **3.07 ± 0.16 mJy/beam on 2025-09-01** (19.0σ). From 2023 to 2025 the flux rose by 3.10 ± 0.22 mJy/beam (14.3σ).

**ASKAP.** At 1367.5 MHz, the nearest RACS pixel measured **2.23 ± 0.40 mJy/beam on 2025-08-06**, 26 days before the VLASS detection. The change from −0.10 ± 0.20 mJy/beam in 2020-12 was **+2.33 ± 0.45 mJy/beam (5.2σ)**. The 2024-11-02 tiles gave 0.99 ± 0.21 mJy/beam (+3.7σ). Pooling three post-event pixels across both dates against two 2020 pixels gave +1.35 ± 0.27 mJy/beam (4.9σ).

**Position.** A free Gaussian fit to the 2025 VLASS image gave 3.005 mJy/beam, 0.28″ from the TNS position. Our search position (ICRS 245.11482307°, +36.36117222°) lies 0.085″ from Gaia’s reported position and 0.12″ from the mean of 26 ZTF alert positions (2023-03-17 to 05-26).

**Optical and infrared.** Gaia’s discovery exposure recorded Gaia23avj at G = 17.8 (2023-02-21 23:18 UTC), 4.4 days before the VLASS non-detection. ATLAS 30-day bins gave c = 204 ± 10 µJy on 2023-02-23 (nominal 19.7σ) and o = 194 ± 3 µJy over 2023-03-06 to 03-26 (nominal 56.5σ).

NEOWISE visit means (February minus July 2023) show W1 and W2 brightening of 0.21 ± 0.02 and 0.51 ± 0.06 mag, respectively (nominal 9.1σ and 8.0σ). W1 was 14.330 (2024-02) and 14.325 (2024-07).

**Classification.** Hall et al. (2026, Fig. 10) classified the transient as a Type II supernova (DESI, broad Hα), superseding the photometric “Likely TDE” classification of Pavez-Herrera et al. (2025).

## Measured

VLASS measurements at the search position (mJy/beam)

| VLASS epoch | Date | Beam fit | Bilinear | Map rms |
|---|---|---:|---:|---:|
| 1.1 | 2017-10-15 | 0.028 ± 0.119 | 0.113 | 0.108 |
| 2.1 | 2020-09-17 | 0.024 ± 0.150 | −0.109 | 0.133 |
| 3.1 | 2023-02-26 | −0.030 ± 0.145 | −0.021 | 0.126 |
| 4.1 | 2025-09-01 | **3.069 ± 0.162** | 2.416 | 0.139 |

**ASKAP.** Of 26 CASDA products (20 RACS, 6 SMART), 25 yielded values (`askap_measurements.csv`). SB56456 was blank. The 1367.5 MHz comparison uses five scheduling-block images, excluding SMART, other bands and coarser 2020 RACS-MID1 mosaics of the same observations (+0.24 ± 0.20 mJy/beam).

The brightest pixels within 8″ lie 3.57″ (SB67415), 5.01″ (SB67416) and 2.74″ (SB75392) from the search position.

**ZTF.** Within 45 days of 2025-09-01, sampled means through 2025-10-12 differed from baseline by 0.000 mag (g) and −0.024 mag (r).

**Other checks.** FIRST, NVSS, LoTSS, TGSS and the RACS catalogues showed no pre-event detection. Milliquas, 4FGL, BAT, BASS, 2SXPS, LSXPS, CSC and 4XMM yielded no matches (no flux limits).

## Inferred

For an unresolved source in the SDSS galaxy (z = 0.03004319), flat ΛCDM (H₀ = 70 km s⁻¹ Mpc⁻¹, Ωm = 0.3) gives D_L = 131.6 Mpc (131.55–131.72 from redshift error alone, excluding peculiar velocity). At 3.09 GHz emitted, L_ν = (6.18 ± 0.33) × 10²⁸ erg s⁻¹ Hz⁻¹ (local noise only).

## Confidence

**Radio errors.** The VLASS and ASKAP uncertainties here reflect local noise only, excluding calibration and trials. The VLASS brightening is secure at this noise level. Lowering the weakest 2025 estimate and raising the largest earlier native-map 5σ limit (5 × 0.133 mJy/beam) by an illustrative 20% each leaves a ratio of 2.42 (2.14 with the beam-fit limit of 0.75 mJy/beam).

**VLASS controls.** Six field sources gave median 2025/earlier ratios of 0.87–0.97 (range 0.76–1.43). We rejected one complex source. Earlier positions were ~0.2″ east. Variable controls, sidelobes and striping limit image checks (strip and negative-peak tests in `measurements.json`). Two 0.5 mJy/beam bumps 6–10″ away are inconclusive.

**ASKAP.** Post-event beams are elongated (~21.5″ × 8″). Nearest-pixel S/N was 4.80 (SB67415), 1.18 (SB67416) and 5.61 (SB75392). These single-pixel measurements may have correlated same-day errors. Blending, imaging errors and flux-scale uncertainties remain unmodelled.

**Origin.** The emitter remains unidentified. The radio source is a candidate counterpart of the supernova or of host activity. An [interacting supernova](https://academic.oup.com/mnras/article/534/4/3853/7811325) or a weak, intermittent nucleus could explain the brightening.

SIMBAD flags the host as an AGN (Liu et al. 2011). Its 2003 SDSS spectrum shows weak, low-S/N AGN-like ratios (log [N II]/Hα = 0.325 ± 0.133). MPA-JHU lists it as BPT unclassifiable, and [old stars can mimic AGN](https://academic.oup.com/mnras/article/413/3/1687/964366). AllWISE W1−W2 = 0.03 ± 0.05 disfavours a dominant hot nucleus. Gaia DR3 DSC classifies the source 0.09″ from our search position as a galaxy.

**Chance alignment.** Seven other 2025 peaks (~38% Poisson counting uncertainty) give an illustrative probability of 1.95 × 10⁻⁵ within 1″ of a preselected position. The estimate ignores trials and clustering. For this radio-selected target it cannot assess a supernova association or another host flare.

**Scintillation.** Assuming a 6–10 GHz transition, point-source scintillation ([1](https://academic.oup.com/mnras/article/494/2/2449/5821292), [2](https://academic.oup.com/mnras/article/482/2/2484/5136431)) predicts 3 GHz modulation of 0.51–0.68, less if extended. Three low VLASS epochs and the ASKAP rise strain this explanation, though extreme propagation remains possible.

**Photometry.** ZTF and ATLAS each reuse one survey’s data. Brief flares between ZTF visits remain possible. Nominal NEOWISE visit errors may reflect correlations or blending. ATLAS scores (`atlas_bins.py` cuts) are nominal relative to the all-data median, with errors floored at 1.4826 × MAD/√n. Five o bins ≤ −5σ (−9.97 to −5.10 from 2016-06 to 2017-04) and one c bin (−23.6 µJy, −5.57σ) reflect an unmodelled early offset.

## Left out

- We offer no TDE interpretation and infer no delay, onset date, radio peak or engine. We report no spectral index because dates and frequencies differ.
- Four 943.5 MHz images from 2023-12 and 2024-04 show no significant mean signal (0.17 ± 0.12 mJy/beam) and do not date the onset.
- No Gaia-registered astrometry, visibility-split imaging, blind recovery of a known transient or full-search null test.
- The VLASS fit supersedes an earlier search value (2.639 ± 0.148 mJy/beam) that we could not reproduce.
- Persistence after 2025-09-01 is untested. SB75392 (2025-08-06) was the latest qualifying CASDA Stokes I continuum image in the 2026-12-17 UTC query.
- No checked X-ray pointing covers the position (nearest 27–31 arcmin away). The position lies outside eROSITA-DE. NEOWISE visits ended 2024-07, before the radio detections.
- Three HTTP and HTTPS requests for the Gaia23avj alert light curve timed out (TEMP/ACCESS, 03:05–03:09 UTC, 2026-12-17). TNS supplied the only Gaia detection retrieved, the discovery point.
- `measurements.json` records the catalogue checks, a failed photo-z query, resolved NEOWISE and ZTF timeouts and a flagged Portsmouth fit.

## Open questions

A new 2–10 GHz VLA epoch on the date of the next ASKAP observation would test persistence after 2025-09-01 and give a spectral index.

## Reproduce

`python3 -I -B findings/code/at-2023cmt-radio-brightening/verify.py` checks selected arithmetic and bins from the supplied summaries and compares plot series in order. It does not refit images. `archive.json` gives remeasurement steps.

## Corrections

None. Initial submission.
