---
id: vlass-j064749-1543-radio-brightening
name: "VLASS J064749.29−154331.6"
short_description: "VLASS and ASKAP RACS measured a rise to about 2 mJy/beam where neither survey had detected a radio source."
claim: >-
  At J064749.29−154331.6, the 3 GHz brightness measured by VLASS rose from
  0.025 ± 0.186 mJy/beam in October 2020 to 2.004 ± 0.147 mJy/beam in March 2023.
  VLASS measured 2.077 ± 0.135 mJy/beam in November 2025.
  ASKAP RACS found no source at 1367.5 MHz in January 2021, then detected it
  at 1655.5 MHz in January and February 2022 and at 943.5 and 1367.5 MHz in 2024.
  At 1367.5 MHz, ASKAP independently measured a rise of 1.604 ± 0.280 mJy/beam
  from the non-detection to October 2024 (5.73σ using bilinear values and local map noise only).
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-17"
viewer: data-plot
images:
  cutout: null
  survey: ps1
  fov_arcsec: 36
coords:
  ra_deg: 101.95536235
  dec_deg: -15.72544376
  epoch_mjd: null
identifiers:
  - "VLASS J064749.29-154331.6"
  - "RACS_0643-14_1411"
  - "RACS_0644-12_3751"
  - "WISEA J064749.27-154331.5"
  - "PS1 DR2 89121019553469864"
summary_rows:
  - label: "VLASS · 3 GHz"
    value: "0.025 ± 0.186 to 2.004 ± 0.147 mJy/beam"
    dim: "October 2020 to March 2023; 2.077 ± 0.135 in November 2025"
  - label: "ASKAP RACS · 1367.5 MHz"
    value: "−0.099 ± 0.178 to 1.504 ± 0.216 mJy/beam"
    dim: "January 2021 to October 2024, change 5.73σ (bilinear, map noise only)"
  - label: "ASKAP RACS-high · 1655.5 MHz"
    value: "2.005 ± 0.222 and 2.365 ± 0.208 mJy/beam"
    dim: "January and February 2022 (bilinear)"
  - label: "Optical source"
    value: "PS1 DR2 89121019553469864"
    dim: "Extended, stack r(Kron) 19.33, 0.22 arcsec from the radio position"
viewer_data:
  export_pill: "VLASS and ASKAP RACS each measured about 2 mJy/beam at the same position after earlier non-detections."
  plot:
    mode: timeseries
    title: "Radio brightness at the fixed position, VLA and ASKAP"
    x_label: "Observation start (MJD, UTC)"
    y_label: "Bilinear value at the position (mJy/beam)"
    y_ref: 0
    y_min: -0.8
    y_max: 3.0
    series:
      - label: "VLASS 3 GHz"
        color: "#2963b9"
        style: points
        points:
          - [58131.278, 0.134, 0.132]
          - [59143.534, 0.025, 0.186]
          - [60028.054, 2.004, 0.147]
          - [60998.453, 2.077, 0.135]
      - label: "RACS 1367.5 MHz (mid, mid2)"
        color: "#d5741c"
        style: points
        points:
          - [59234.645, -0.099, 0.178]
          - [60612.878, 1.504, 0.216]
      - label: "RACS-high 1655.5 MHz"
        color: "#be502c"
        style: points
        points:
          - [59583.704, 2.005, 0.222]
          - [59623.535, 2.365, 0.208]
      - label: "RACS 887.5 MHz (low1, low2)"
        color: "#6854a1"
        style: points
        points:
          - [58972.305, -0.217, 0.302]
          - [59680.422, 1.531, 0.312]
      - label: "RACS-low3 943.5 MHz"
        color: "#008575"
        style: points
        points:
          - [60312.698, 1.898, 0.198]
reproduce:
  command: "python3 -I -B findings/code/vlass-j064749-1543-radio-brightening/verify.py"
  files:
    - path: findings/code/vlass-j064749-1543-radio-brightening/verify.py
      label: "Standard-library verifier: significances, differences, spectral-index bounds, plot points; optional re-measurement of archive cutouts"
    - path: findings/code/vlass-j064749-1543-radio-brightening/measurements.json
      label: "Per-epoch measurements: value, local rms, estimator, annulus, beam, DATE-OBS, product or cube ID, cutout SHA-256"
    - path: findings/code/vlass-j064749-1543-radio-brightening/archive.json
      label: "Archive retrieval steps, RACS catalogue rows, flux-scale controls, registration offsets, ancillary results"
    - path: findings/code/vlass-j064749-1543-radio-brightening/searches.json
      label: "Novelty and archive search records"
    - path: findings/code/vlass-j064749-1543-radio-brightening/manifest.json
      label: "SHA-256 digests of the bundled inputs"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I tile T07t11.J064612-153000, epochs 1.1, 2.1, 3.1 and 4.1, fetched with
    caom2ops/sync (CIRCLE 101.95536235 −15.72544376 0.17). CASDA Stokes I continuum images of the Rapid ASKAP
    Continuum Survey covering the position, cut out with radius 90 arcsec at the same centre. Product names,
    cube IDs and SHA-256 digests are in measurements.json; request details are in archive.json.
credit:
  observed_by: "VLA Sky Survey (VLASS, NRAO) and CSIRO ASKAP RACS teams"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS and ASKAP RACS"
  release: "VLASS Quick Look epochs 1.1–4.1 via CADC. RACS-low1, mid, high, low2, low3 and mid2 continuum images via CASDA; RACS AS110 catalogues."
  usage_rules: >-
    Only derived measurements and code are attached; no image pixels are redistributed. Obtain the original
    images from the archives under their survey terms. The National Radio Astronomy Observatory is a facility
    of the National Science Foundation operated under cooperative agreement by Associated Universities, Inc.
    We used the Canadian Astronomy Data Centre and the CSIRO ASKAP Science Data Archive. ASKAP is part of the
    Australia Telescope National Facility. This work uses data from Inyarrimanha Ilgari Bundara, the CSIRO
    Murchison Radio-astronomy Observatory. We acknowledge the Wajarri Yamaji People as Traditional Owners and
    native title holders of the Observatory site. Optical identification uses Pan-STARRS1 DR2 (MAST);
    infrared identification uses AllWISE and NEOWISE (IRSA) via NED; X-ray limits use the eROSITA DR1 and DR2
    upper-limit servers; optical light curves use ZTF via IRSA.
known_check:
  date: "2026-12-16"
  sources:
    - >-
      Dates use US Eastern time. Skydex main at 4bca3f63fa105aa42dc9d40777f40700464f7fd0
      (all 14,987 text files under findings, including follow-ups) and the 153 finding text files
      changed through GitHub main cb371266b6e478f4d660b5ddba67adc74f955b47 were scanned for
      J064749, J0647−1543, 064749−1543, 06:47:49, 06 47 49, PS1 89121019553469864,
      RACS_0643-14_1411 and RACS_0644-12_3751, and for any decimal RA/Dec pair within 60 arcsec.
      No entry matched. The two string hits were a timestamp and a numeric grid. Positive controls
      at VLASS J093308.22+091106.3 (local) and ap-col-gaia-dr4-jwst-1184 (changed on main) returned
      their entries. GitHub pull-request searches on macrogrants/skydex for J064749, J0647-1543 and
      89121019553469864 returned zero open or closed hits; a "VLASS" control returned hits.
      A separate scan of the public Skydex listings (1,401 entry/position pairs, 1,236 names,
      ten VLASS bundles) found no name match; the closest listed position is 7,631.5 arcsec away
      and 214 entries have no parsed position.
    - >-
      Skydex checker runs (each recorded separately in searches.json) found no SIMBAD object within
      30 arcsec, no Gaia DR3 source, DR3/DR4 NSS orbit or DR4 planet candidate within 15 arcsec, no DR4
      black hole candidate within 20 arcsec, no confirmed planet within 30 arcsec and no ALeRCE/ZTF alert
      object within 15 arcsec. VSX returned HTTP 404 and NED timed out in every run. In the second run the
      Gaia DR4 NSS and DR4 planet queries timed out. The literature lookup skipped these designations, so no
      OpenAlex result is documented. ExoFOP-TESS does not apply to this stationary radio source.
    - >-
      TNS 60 arcsec cone (anonymous CSV) returned only a header in two separate runs. The same query at
      AT 2021jve, run as a positive control at the same time, returned AT 2021jve. Earlier TNS attempts that
      day returned HTTP 429.
    - >-
      NASA ADS full text: full:"J0647" full:"−1543" returned six records (4FGL releases, a FAST
      pulsar database, cyclic spectroscopy of pulsars, the 100 pc white dwarf sample), none about
      this position. full:"J064749" returned one SPHEREx ultracool-dwarf library whose text names
      WISEA J064750.85−154616.4, about 166 arcsec away. Neighbouring minute combinations returned
      2, 9 and 5 unrelated records. Seconds-level and styled names (VLASS, RACS, WISEA, PS1) returned
      zero exact matches. The ADS position query returned HTTP 400. arXiv full text returned no
      paired J064749/154331 or /154332 hit; Zenodo returned no relevant record.
    - >-
      SIMBAD CDS returned HTTP 404; the CfA mirror returned only ATO J101.9722−15.7255, a variable
      star 58.6 arcsec away. NED TAP returned HTTP 503; the NED cone service succeeded and returned 18 entries
      within 60 arcsec, nearest WISEA J064749.27−154331.5 at about 0.25 arcsec (class IrS, no
      redshift or references). No ATNF pulsar within 60 arcsec.
    - >-
      Published samples checked by position, no match within 60 arcsec: arXiv 2510.01773 (24 radio
      transients), 2310.03791 (VLASS TDEs), 2407.12097 (RACS TDEs), 2406.08371 (VAST Pilot),
      2604.11881 (short Galactic transients), 2608.15711 (VAST AGN) and 2602.22739 (VAST
      extragalactic, nearest 38,090 arcsec); Flaires (VizieR J/A+A/695/A228, nearest 2.06 deg);
      the 4,124 VLASS epoch 1/2 variables in Zenodo 18010746 (nearest 0.78 deg; that sample requires
      early detections); the 104 association rows in Zenodo 23223067 and the ten FIRST/RACS candidates in
      Zenodo 25089550 (no match in either). The VAST extragalactic DR1 of de Ruiter et al.
      (doi:10.25919/nh9d-t846) has no coverage of this field. The low-latitude VLASS sample in
      2026AAS...24840302M selected ≥20σ single-epoch sources, above these detections, and its abstract
      does not identify all objects. These checks use published tables and parsable text and can miss
      supplements.
  result: >-
    The WISE and Pan-STARRS sources and the two RACS catalogue components were known. No parent entry or
    prior report of this radio brightening surfaced in the completed searches. Search failures and
    incomplete position indexing leave priority open. Refresh these checks if posting later.
reported_to: "not yet"
---

## Evidence

**VLASS (3 GHz).** The bilinear brightness rose from 0.025 ± 0.186 mJy/beam on 2020-10-21 to 2.004 ± 0.147 mJy/beam on 2023-03-25, a change of **+1.979 ± 0.238 mJy/beam** (8.33σ, local map noise only). VLASS measured 2.077 ± 0.135 mJy/beam on 2025-11-19. The 2018 image shows no significant detection.

**ASKAP RACS.** ASKAP independently measured a **+1.604 ± 0.280 mJy/beam** change at 1367.5 MHz (5.73σ, bilinear, local map noise only). After a non-detection at 1367.5 MHz on 2021-01-20, ASKAP detected the source in all five later best-centred fields (887.5–1655.5 MHz, 2022–2024).

**Position.** The brightest pixels in those five primary fields lie 0.64–1.56 arcsec from the VLASS position. The fitted VLASS 3.1/4.1 centroids lie 0.17/0.23 arcsec away and the extended Pan-STARRS1 source 89121019553469864 lies 0.22 arcsec away.

RACS AS110 lists single, unflagged components in RACS-high (2.683 ± 0.335 mJy/beam, 1.48 arcsec offset) and RACS-low2 (1.736 ± 0.281 mJy/beam, 6.3 × noise, 0.71 arcsec offset). Neither RACS-mid nor RACS-low1 lists a component within 45 arcsec.

## Measured

The table gives bilinear (primary) and nearest-pixel values in mJy/beam at ICRS 101.95536235°, −15.72544376°. Local noise is 1.4826 × MAD in annuli of 20–90 arcsec (VLASS) or 20–60 arcsec (ASKAP). The ASKAP cutouts (90 arcsec radius) include the full annulus for all tabulated fields. `measurements.json` lists beams, frames, IDs and digests.

|Date|Survey, MHz|Cube|Bilinear|Nearest|S/N|
|---|---|---|---:|---:|---:|
|2018-01-13|VLASS 1.1, 3000|—|0.134 ± 0.132|0.095|1.0|
|2020-05-03|RACS-low1, 887.5|27779|−0.217 ± 0.302|−0.191|−0.7|
|2020-10-21|VLASS 2.1, 3000|—|0.025 ± 0.186|0.034|0.1|
|2021-01-20|RACS-mid, 1367.5|92674|−0.099 ± 0.178|−0.043|−0.6|
|2022-01-04|RACS-high, 1655.5|305281|2.005 ± 0.222|2.131|9.0|
|2022-02-13|RACS-high, 1655.5|311475|2.365 ± 0.208|2.393|11.3|
|2022-04-11|RACS-low2, 887.5|417215|1.531 ± 0.312|1.623|4.9|
|2023-03-25|VLASS 3.1, 3000|—|2.004 ± 0.147|2.077|13.6|
|2024-01-03|RACS-low3, 943.5|246354|1.898 ± 0.198|2.021|9.6|
|2024-10-29|RACS-mid2, 1367.5|493256|1.504 ± 0.216|1.609|7.0|
|2025-11-19|VLASS 4.1, 3000|—|2.077 ± 0.135|2.203|15.4|

## Inferred

The VLA and ASKAP independently recorded a non-detection followed by repeated detections. Early-to-late VLASS contrasts span 8.33–10.27σ. Detections span 1415 days across surveys. The VLASS detections, 970 days apart, differ by +0.074 ± 0.200 mJy/beam.

Assuming a single broadband rise, the tightest interval among primary epochs runs from the ASKAP non-detection at 1367.5 MHz to the first detection at 1655.5 MHz. Those 349 days fall within the 885-day VLASS gap.

## Confidence

**Radio uncertainties.** Radio significances use local map noise alone unless flux errors are specified. They exclude pixel correlations, beam differences and trials. The position was selected for variability. Contrasts sharing the 2021 ASKAP measurement are dependent. The 10%/15% tests add illustrative independent per-epoch flux errors in quadrature.

**ASKAP measurements.** At 1367.5 MHz the nearest-pixel change is +1.652 mJy/beam (5.90σ). The 30 arcsec request (clipped annulus) gives 7.00σ nearest and 6.80σ bilinear. Browser code (40–130 arcsec annulus) gives +1.605 ± 0.274 mJy/beam (5.85σ). With 15% errors the contrasts are 4.46σ bilinear, 4.47σ nearest and 4.51σ browser. Nearest-pixel values exceed bilinear values by ≤ 0.13 mJy/beam in the seven primary fields. The differences for cubes 453255 and 493296 are +0.180 and +0.326 mJy/beam, respectively. Both requests, browser code and catalogue fits agree but reuse data and add no epochs.

**Spectral assumptions.** The January and February 2022 RACS-high measurements exceed predictions from 2021 for a steady unresolved source (S ∝ ν^α, −1 ≤ α ≤ +2) by ≥ 6.29σ and 7.52σ, respectively. Curved or strongly inverted spectra invalidate this test (`verify.py` section 7 gives variants) but leave same-band changes unaffected.

**ASKAP calibration.** Clean catalogue median ratios are 1.032 mid/high and 0.716 mid/low2 (1.129 and 0.660 including flagged matches). The review reports mid matches for all 8 + 8 clean ≥ 8σ later controls. The 7 + 9 ratio pairs share six mid IDs and cannot establish those counts. Controls constrain only a common field error. Local imaging losses, flagging, sidelobes and blending remain possible. The mid2 gain is untested.

**Registration.** Registered offsets are 0.38 arcsec for RACS-high and 1.52 arcsec for RACS-low2 (poorer alignment, 13.8 × 11.5 arcsec beam). HIGH1 cube 453255 peaks 2.18 arcsec away (12.8σ).

**VLASS.** [Quick Look fluxes](https://science.nrao.edu/vlass/users-guide-to-quick-look-images) are uncertain, especially in epoch 1. With 15% errors the contrasts are 5.17–5.32σ. The median 2020/2023 field-control ratio is 1.040. Hiding the source would require a ratio ≲ 0.3. The faint control 287 arcsec away shifts 1.61 arcsec. A 2023 streak passes 78 arcsec away (maximum absolute line average through the position 0.111 mJy/beam). Repeated compact peaks disfavour an interloper or sidelobe (fits from the review). The 2018/2020 limits (3 × noise = 0.397/0.559 mJy/beam) allow nonzero flux.

**Sampling.** A sustained state, a long flare and repeated episodes are indistinguishable. Onset and peak remain undated. “Persistent” applies only to sampled epochs.

**Counterpart.** PS1 DR2 89121019553469864 is a likely host at 0.23 arcsec (mean r 20.11, Kron 19.49, extended-looking, no photo-z). The stack gives r Kron 19.33 at 0.22 arcsec. Sparse Pan-STARRS neighbours lie as close as 1.12 arcsec. WISEA J064749.27−154331.5 lies 0.25 arcsec away. Physical association remains uncertain, with no redshift or secure nuclear location. W1−W2 = 0.091 ± 0.095 allows a weak or obscured AGN.

**Cause.** Possibilities include an [AGN jet](https://arxiv.org/abs/2005.04734), background source, [delayed TDE outflow](https://doi.org/10.3847/1538-4357/ad5541), [interacting supernova](https://academic.oup.com/mnras/article/502/2/1694/6061386), off-axis GRB, Galactic star, binary, pulsar, YSO, [scintillation](https://academic.oup.com/mnras/article/494/2/2449/5821292) (b = −7.9°), focusing or plasma lensing. These data lack a simultaneous spectrum, polarization or periodicity test. The cause remains unknown.

**Other data** (`archive.json`). Five overlapping ASKAP fields agree within 0.9σ (three noisy edges). Four SB8579 low1 products sample noisy edges. DR products and cube 27780 re-image these data. ZTF r stayed flat within ~0.1 mag through the rise. NEOWISE W1/W2 changed by −0.01 ± 0.03/−0.08 ± 0.05 mag. Pre-rise NVSS/TGSS pixels (possible NVSS confusion) and SIMBAD, Milliquas, BAT, BASS, ALeRCE and 4FGL checks yielded no detection or match.

## Left out

**Excluded comparisons.** Neither the 887.5 MHz low1-to-low2 change (+1.747 ± 0.434 mJy/beam, 4.03σ) nor the inconclusive browser mid-to-low2 test (3.89σ, shared baseline) carries weight. The excluded 2021-01-21 DR measurement (cube 223660, −0.078 ± 0.180 mJy/beam, clipped annulus, native cube 93874 blank) would narrow the interval to 348.07 days.

**Coverage.** FLASH (2025-08-03) is blank here (nearest valid pixel 8 arcmin), as are three ASKAP fields. The field lacks Legacy Surveys DR8–DR10 bricks (b = −7.9°) and FIRST/LoTSS coverage. There is no SDSS, DESI or 6dFGS spectrum, Gaia DR3 source within 6 arcsec or pointed X-ray exposure within 20 arcmin. The eRASS1 and eRASS1–3 limits (8.3, 2.6 × 10⁻¹⁴ erg cm⁻² s⁻¹, 0.2–2.3 keV) predate the rise and assume server-default spectra.

**Cadence.** ZTF gaps reach 238 days, with no point near 2022-01-04. The bright 2021-02-05 point is seeing-sensitive. A nominal 3.07σ window falls in 2019. NEOWISE sampled every six months. None of these data excludes a brief flare.

## Open questions

Re-image the VLASS 2.1 and 3.1 visibilities with a common beam and report the signed E3−E2 difference with propagated noise and per-epoch flux errors. A precise near-zero result excluding +1.979 mJy/beam would challenge the amplitude. A positive >5σ result would show robustness to imaging choices without providing independent confirmation. Low-power results are inconclusive. Derive any 2020 limit from the new noise.

## Reproduce

`python3 -I -B findings/code/vlass-j064749-1543-radio-brightening/verify.py` (standard library) checks input digests, recomputes selected radio arithmetic from stored measurements and requires matching plot points in this entry. It reads stored fits, recovery counts and ancillary statistics without recomputing them.

No pixels are bundled. To re-measure, fetch the 29 cubes and four VLASS products per `archive.json` (bilinear primary) and add `--images DIR`. The verifier reports INCOMPLETE for fewer than 33 matches. The optional reader treats FK5 as ICRS (tolerance 0.01 mJy/beam, 2% of noise at edges). CASDA MD5 checksums matched at download.

**References**

Lacy et al. (2020), McConnell et al. (2020), Hale et al. (2021) and [Duchesne et al.](https://arxiv.org/abs/2311.12369).

## Corrections

None before first posting.
