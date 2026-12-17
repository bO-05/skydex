---
id: sn-2024rjq-late-radio-detection
name: "Late 3 GHz radio source at SN 2024rjq"
short_description: "VLASS detected a 3 GHz source at SN 2024rjq 449 days after ZTF discovery. ATLAS also detected the optical transient."
claim: >-
  On 2025-10-28, 449 days after ZTF discovered SN 2024rjq, VLASS detected a compact 3 GHz source
  0.06″ from the supernova. The fixed-position beam fit gave 3.10 ± 0.16 mJy/beam (local noise only)
  after three VLASS non-detections (3σ limit 0.41 mJy/beam on 2023-03-05). The source is a candidate
  radio counterpart of the Type Ib/c supernova classified by SCAT and independently detected in optical light by ATLAS.
claim_type: new observation
kind: late-time-radio-detection
uat:
  - Radio transient sources
  - Core-collapse supernovae
  - Type Ib supernovae
moving: false
known_host: true
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-16"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: legacy
  blink_surveys: ["ps1", "legacy"]
coords:
  ra_deg: 210.067792
  dec_deg: 73.817581
  epoch_mjd: null
identifiers:
  - SN 2024rjq
  - ZTF24aayucpn
  - ATLAS24mni
  - GOTO24ejz
  - Gaia24cfq
summary_rows:
  - label: "VLASS 3 GHz, 2025-10-28"
    value: "3.10 ± 0.16 mJy/beam"
    dim: "fixed-position restoring-beam fit, 19.7σ local noise only"
  - label: "VLASS 3 GHz, earlier visits"
    value: "−0.07, −0.03, −0.25 mJy/beam"
    dim: "2017-10-29, 2020-09-03 and 2023-03-05 (3σ limit 0.41 mJy/beam on 2023-03-05)"
  - label: "Optical transient"
    value: "ZTF discovery 2024-08-05, g = 19.09"
    dim: "SN Ib/c (SCAT, 2024-08-10). The SNID template estimate is z ≈ 0.04."
  - label: "ATLAS forced photometry"
    value: "c = 151 ± 7 µJy on 2024-08-09 (nominal 20.6σ)"
    dim: "Of 167 retained 30-day bins (2015-12 to 2026-08), only the reported c and o detections reach |z| = 5."
  - label: "Radio position"
    value: "0.06″ from the TNS position (nominal)"
    dim: "The free-centre beam fit lies 0.02″ from the mean ZTF alert position and 5.2″ from the host-galaxy model centre."
viewer_data:
  export_pill: "VLASS detected a candidate 3 GHz counterpart to SN 2024rjq 449 days after ZTF discovery. ATLAS also detected the optical transient."
  plot:
    mode: timeseries
    title: "SN 2024rjq position: VLASS 3 GHz beam fits and ATLAS o-band flux"
    x_label: Year
    y_label: "VLASS beam fit (mJy/beam); ATLAS o 30-day mean (100 µJy)"
    y_ref: 0
    y_min: -0.5
    y_max: 3.6
    annotations:
      - x: 2024.593
        y: 1.1
        text: "ZTF discovery 2024-08-05"
        align: right
    series:
      - label: "VLASS 3 GHz, fixed-position beam fit (mJy/beam)"
        color: "#2963b9"
        style: points
        points:
          - [2017.827, -0.068, 0.135]
          - [2020.672, -0.030, 0.167]
          - [2023.174, -0.247, 0.138]
          - [2025.824, 3.103, 0.158]
      - label: "ATLAS o, 30 bins in 2023-2025 at nominal 30-day midpoints (units of 100 µJy)"
        color: "#d5741c"
        style: points
        points:
          - [2023.027, -0.068, 0.079]
          - [2023.192, -0.033, 0.051]
          - [2023.274, -0.051, 0.070]
          - [2023.356, -0.015, 0.039]
          - [2023.438, -0.083, 0.050]
          - [2023.521, -0.073, 0.049]
          - [2023.603, -0.009, 0.040]
          - [2023.685, -0.065, 0.078]
          - [2023.932, -0.045, 0.091]
          - [2024.014, -0.084, 0.038]
          - [2024.096, -0.022, 0.038]
          - [2024.178, -0.034, 0.044]
          - [2024.260, -0.018, 0.033]
          - [2024.342, -0.041, 0.040]
          - [2024.423, -0.034, 0.027]
          - [2024.505, -0.029, 0.029]
          - [2024.587, 0.503, 0.030]
          - [2024.669, 0.708, 0.068]
          - [2024.751, 0.100, 0.108]
          - [2024.915, 0.139, 0.128]
          - [2024.997, -0.054, 0.034]
          - [2025.079, -0.064, 0.035]
          - [2025.162, -0.082, 0.025]
          - [2025.244, -0.050, 0.028]
          - [2025.326, -0.050, 0.037]
          - [2025.408, -0.018, 0.028]
          - [2025.490, -0.012, 0.031]
          - [2025.573, -0.030, 0.049]
          - [2025.655, -0.116, 0.059]
          - [2025.901, -0.178, 0.128]
reproduce:
  command: "python3 -I -B findings/code/sn-2024rjq-late-radio-detection/verify.py"
  files:
    - path: findings/code/sn-2024rjq-late-radio-detection/verify.py
      label: "Standard-library selected arithmetic and bin checks from the supplied summaries (significances, margins, ratios, separations, intervals, ATLAS bin scores, plot points)"
    - path: findings/code/sn-2024rjq-late-radio-detection/measurements.json
      label: "Per-epoch VLASS scalar samples and fits with the exact fitting and noise recipe, image checks, field controls, joint fits, positions, ZTF alerts, other catalogue checks"
    - path: findings/code/sn-2024rjq-late-radio-detection/atlas_bins_30d.csv
      label: "ATLAS forced photometry in 30-day bins (derived; input file hash in the header)"
    - path: findings/code/sn-2024rjq-late-radio-detection/atlas_bins.py
      label: "Standard-library rebinning of the ATLAS server output"
    - path: findings/code/sn-2024rjq-late-radio-detection/archive.json
      label: "Archive retrieval steps: CADC queries and cutout IDs with hashes, ATLAS request, ZTF and TNS identifiers"
    - path: findings/code/sn-2024rjq-late-radio-detection/searches.json
      label: "Novelty searches with queries, counts, controls and failures"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I tile T29t06.J135412+733000, epochs 1.1, 2.1, 3.1 and 4.1, cut out with
    caom2ops/sync (CIRCLE 210.06757246 73.81762277 0.16). ATLAS forced photometry server, ra 210.06757246,
    dec 73.81762277, mjd_min 57000. ZTF24aayucpn alert photometry from ALeRCE. No image pixels are redistributed.
credit:
  observed_by: >-
    VLA Sky Survey (VLASS, NRAO; Quick Look images served by CADC). Optical discovery: ZTF, report by
    J. Sollerman, C. Fremling, D. Perley and T. du Laz (2024TNSTR2774....1S). Classification: SCAT, D. Desai
    (UH88/SNIFS, 2024TNSCR2866....1D). Further optical reports via TNS: ATLAS (ATLAS24mni), GOTO (GOTO24ejz)
    and Gaia Alerts (Gaia24cfq). ATLAS forced photometry server; ZTF alert photometry via ALeRCE. Context checks:
    LoTSS DR3, NVSS, TGSS ADR1, Legacy Surveys DR9, Pan-STARRS1, AllWISE and NEOWISE, Gaia DR3, ZTF via IRSA,
    Swift 2SXPS/LSXPS, XMM-Newton 4XMM, Chandra CSC, Milliquas, Fermi 4FGL, Swift-BAT and BASS.
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS Quick Look (3 GHz); ATLAS forced photometry; ZTF alerts"
  release: "VLASS epochs 1.1-4.1 Quick Look images via CADC; ATLAS forced photometry server (queried 2026-12-16); ALeRCE ZTF alert database; TNS object 2024rjq."
  usage_rules: >-
    Derived measurements and code only; no image pixels or raw photometry files are redistributed. Retrieve the
    originals from the archives under their terms. The National Radio Astronomy Observatory is a facility of the
    U.S. National Science Foundation operated under cooperative agreement by Associated Universities, Inc. We
    used the Canadian Astronomy Data Centre. ATLAS forced photometry: Tonry et al. (2018), Smith et al. (2020),
    Shingles et al. (2021). ZTF is supported by the U.S. National Science Foundation; alert data via ALeRCE
    (Förster et al. 2021).
known_check:
  date: "2026-12-16"
  sources:
    - >-
      Skydex: local main 6358617b (9,192 text files under findings, including follow-ups and code) searched for
      2024rjq, ZTF24aayucpn, ATLAS24mni, GOTO24ejz, Gaia24cfq and J140016, and for any of 225,185 parsed
      coordinate pairs within 60″: no match (nearest 2,380″). The live skydex.org index (1,302 findings,
      1,043 with coordinates) gave no name match and nothing within 60″ (nearest 7,928″); entries without
      parsed positions are not covered. GitHub pull requests on macrogrants/skydex, open and closed: 0 for
      2024rjq, ZTF24aayucpn and J140016 (control "VLASS" returned 1 open and 34 closed).
    - >-
      TNS: the first batch returned HTTP 429 with empty results for both the target and the AT 2021jve control.
      The repeat returned only SN 2024rjq (ID 159047) in the 60″ cone and for the name, and recovered the
      control at 0.09″.
    - >-
      SIMBAD CDS returned HTTP 404; the CfA mirror returned no object within 60″. NED TAP timed out and the
      object service returned HTTP 503, so NED aliases and references were not checked. VizieR VSX returned
      HTTP 404; VizieR CfA timed out and catalogue cones used the IDIA mirror.
    - >-
      NASA ADS, 34 queries (SN/AT names, survey aliases, J-name splits, host identifiers): name hits are only the
      ZTF discovery and SCAT classification reports. Each alias combined with radio, VLA, VLASS, ATel or TNSAN
      returned 0 records. The four-digit J-name split returned four pre-2024 survey catalogues
      (2011ApJS..194...29R, 2013ApJS..207...19B, 2010A&A...510A..48C, 2021AJ....161...88P); the six-digit split
      returned 0; the coarse J140016 hit (2025ApJS..278...28G) lists objects at Dec −1.14°.
    - >-
      ATel search was offline for maintenance; the public title index through ATel 18208 (17000-18208 complete)
      had no match, but telegram bodies were not searched. TNS AstroNotes: none related. arXiv full text: 0 hits
      (control SN 1998bw 204). Zenodo: 8 queries, 0 hits. The Skydex checker's OpenAlex/arXiv lookup found no
      work for "SN 2024rjq". 4,044 positions from 25 published radio-transient tables (arXiv IDs in
      searches.json): none within 60″.
  result: >-
    SN 2024rjq is a known optical supernova, discovered by ZTF and classified by SCAT. These searches found no
    earlier public report of radio emission at this position. NED could not be checked, ATel bodies were not
    searched, and a negative search does not establish priority; refresh on the submission day.
reported_to: "not yet"
---

## Evidence

**VLASS (3 GHz).** On 2025-10-28, 449 days after optical discovery, the fixed-position restoring-beam fit at the SN site gave **3.10 ± 0.16 mJy/beam** (19.7σ, local noise only).

**Independent optical detections.** ZTF discovered the transient on 2024-08-05. Five ZTF difference alerts (ALeRCE) show brightening of 0.72 mag in g (6.36σ) and 0.80 mag in r (5.58σ) by August 10–11. SCAT classified the August 10 spectrum as SN Ib/c.

ATLAS forced photometry yielded c = 151 ± 7 µJy (nominal 20.6σ) in eight exposures spanning 67 minutes on 2024-08-09. The 30-day bins starting 2024-07-19 and 2024-08-18 gave o = 50 ± 3 and 71 ± 7 µJy (nominal 17.8σ and 10.8σ). No other retained bin (167 total) reached |z| = 5.

**Localization (nominal offsets).** The free-centre beam fit lies 0.06″ from the TNS position, 0.02″ from the mean ZTF alert position and 5.2″ from the host-galaxy model centre (Legacy Surveys DR9). A joint fit gave +3.19 ± 0.15 mJy/beam at the SN and −0.09 ± 0.16 at the galaxy centre.

## Measured

Earlier VLASS fits gave −0.07 ± 0.14, −0.03 ± 0.17 and −0.25 ± 0.14 mJy/beam on 2017-10-29, 2020-09-03 and 2023-03-05, respectively. The last visit was 519 days before discovery. The 2025 minus 2023 difference was 3.35 ± 0.21 mJy/beam (16.0σ assuming independent local noise).

|VLASS epoch|DATE-OBS (UTC)|Beam fit|Bilinear|Map rms|
|---|---|---:|---:|---:|
|1.1|2017-10-29 22:32|−0.068 ± 0.135|0.104|0.126|
|2.1|2020-09-03 01:16|−0.030 ± 0.167|0.116|0.145|
|3.1|2023-03-05 12:10|−0.247 ± 0.138|−0.217|0.118|
|4.1|2025-10-28 14:41|**3.103 ± 0.158**|2.508|0.133|

Units are mJy/beam at ICRS 210.06757246°, +73.81762277° (0.27″ from TNS). Fixed-position fits subtract the local median. Errors measure scatter across identical fits at 2,000 positions 13–100″ away (recipe and random seed in `measurements.json`).

|2025 image check|Result|
|---|---|
|Free Gaussian vs beam|3.42″ × 2.14″ vs 3.36″ × 2.13″|
|Bilinear / map rms|18.9|
|Annular MAD, 12–60/60–120/120–240″|0.136/0.130/0.133 mJy/beam|
|Line test, 90 angles|max mean 0.077 mJy/beam, 86/500 offsets as structured (weak diagonal texture)|
|Sidelobe or mirror peak|none seen|
|Six field sources, 2025/earlier|0.874–1.125 (median 0.965), shift scatter 0.119″ E, 0.164″ N|

Nominal ATLAS scores compare 30-day means with the all-data median (error floor 1.4826 × MAD/√n).

## Inferred

For z = 0.040 (SNID) to 0.067 (photometric), flat ΛCDM with H₀ = 70 km s⁻¹ Mpc⁻¹ and Ωm = 0.3 gives D_L = 176.5–301.5 Mpc. If unresolved, the source has an illustrative L_ν ≈ (1.1–3.2) × 10²⁹ erg s⁻¹ Hz⁻¹ at 3.12–3.20 GHz emitted.

## Confidence

**Radio detection.** Only the VLA detected radio emission, in one epoch. The signal is secure at 19.7σ (local noise), exceeding the 2023 3σ threshold by 12.8 combined local-noise units, or 10.4 after scaling the 2025 flux and error by 0.85 and the threshold and error by 1.15. Local errors exclude absolute calibration uncertainty and trial corrections. Image checks with correlated offsets and partly extended controls cannot exclude single-epoch calibration or deconvolution artifacts.

**Attribution.** Position and timing favour the candidate SN association. Alternatives affect attribution alone. Confusion with DR9 component 3252 (0.60″ away) remains possible. Substituting this heavily contaminated component, possibly a model artifact, raises the largest residual from 0.47 to 1.10 mJy/beam. Alternatives include a faint or background AGN, another transient in the galaxy or a faint foreground flare star (no Gaia DR3 source within 14.4″).

**Chance alignment.** For a preselected position, uniform Poisson probabilities using two other peaks above 2.5 mJy/beam are 1.5 × 10⁻⁶ within 0.5″ and 6.0 × 10⁻⁶ within 1″. Five peaks above 1.9 mJy/beam give 1.5 × 10⁻⁵ within 1″. Neither estimates the radio-selected VLASS search’s false-association rate.

**Scintillation.** Point-source Kolmogorov refractive scaling (unknown screen, assumed 6–10 GHz transition) gives modulation 0.51–0.68, less if extended. The 2025 flux was 7.5 times the 2023 3σ threshold, a poor fit for a steady sub-threshold source. One blank visit cannot bound the long-term mean. Rare propagation events remain untested.

## Left out

- One radio detection leaves light-curve shape, onset, duration and mechanism undetermined. The position lacks Gaia registration.
- No visibility-split imaging, documented blind recovery of a known radio transient or full-search null.
- No host spectrum exists (SDSS DR17/DR19, DESI DR1, 6dFGS, HyperLEDA, NED, 2026-12-17 UTC). NED lists only the TNS SNID estimate z = 0.040.
- No X-ray exposure covers the site (Swift only zero-exposure 2026 pointings, nearest XMM field 39.6′ away, outside eROSITA-DE sky). No FIRST/ASKAP data exist.
- Gaia DR3 found nothing within 15″. ZTF host light curve through 2024-05, 5 ALeRCE SN alerts from 2024-08. NEOWISE recorded 5 sparse detections, none post-SN.
- **Gaia24cfq (TEMP/ACCESS).** On 2026-12-17, gsaweb did not respond to Gaia24cfq alert light-curve requests over HTTP and HTTPS (03:05–03:09 UTC) or site requests (03:41 UTC). TNS gives only G = 18.57 (2024-08-07) and G > 21.5 (2024-07-08).
- **ATLAS.** 3,665/3,889 rows passed cuts, with 10 exposures in sub-3-point bins. Other o bins have z SD 1.31 (minimum −4.49). No exposures from 2025-09-08 to 12-10 (VLASS visit).

## Open questions

Resolve the SN site from the galaxy centre and component 3252 with deeper, astrometrically registered subarcsecond imaging (VLA A configuration, 3–10 GHz). Repeat months later. A compact, fading source at the SN position supports the association. Steady emission or emission centred elsewhere argues against it.

## Reproduce

`python3 -I -B findings/code/sn-2024rjq-late-radio-detection/verify.py` (repository root, standard library) checks selected arithmetic, bins and plot points from supplied summaries. It accepts fits and bin means without refitting images, rebinning exposures or replaying searches. To remeasure, apply the `measurements.json` recipe to the CADC cutouts in `archive.json` and rerun ATLAS forced photometry through `atlas_bins.py`.

## Corrections

None. Initial submission.
