---
id: vlass-j093308-0911-radio-flare
name: "VLASS J093308.22+091106.3"
short_description: "VLASS measured a rise and fade at 3 GHz. ASKAP RACS detected candidate counterparts."
claim: >-
  Near a galaxy nucleus, VLASS measured a rise in 3 GHz brightness to
  5.343 mJy/beam in 2023 and a fade to 2.673 mJy/beam in 2025, with
  candidate ASKAP RACS counterparts in 2021 and 2022.
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-16"
viewer: data-plot
images:
  cutout: null
  survey: legacy
  fov_arcsec: 36
coords:
  ra_deg: 143.28424575588696
  dec_deg: 9.185096144597765
  epoch_mjd: null
identifiers:
  - "VLASS J093308.22+091106.3"
  - "SDSS J093308.20+091106.0"
  - "WISEA J093308.19+091105.9"
  - "LEDA 1361086"
  - "RACS_0940+09_3248"
summary_rows:
  - label: "VLASS at 3 GHz"
    value: "5.343 ± 0.138 to 2.673 ± 0.162 mJy/beam"
    dim: "January 2023 to November 2025, local noise"
  - label: "ASKAP RACS-high"
    value: "5.920 ± 0.623 mJy/beam"
    dim: "January 2022 at 1655.5 MHz"
  - label: "Candidate host"
    value: "SDSS J093308.20+091106.0"
    dim: "0.38 arcsec from the search position, spectroscopic z = 0.0506"
viewer_data:
  export_pill: "VLASS measured a rise and fade in radio brightness near a galaxy nucleus. ASKAP RACS detected candidate counterparts."
  plot:
    mode: timeseries
    title: "Radio brightness near the nucleus"
    x_label: "Observation start (MJD, UTC)"
    y_label: "Brightness (mJy/beam)"
    invert_y: false
    series:
      - label: "VLASS 3 GHz, fixed sky position"
        color: "#167274"
        style: points
        points:
          - [59969.39993750, 5.343, 0.138]
          - [60999.43304167, 2.673, 0.162]
      - label: "VLASS 3 GHz, 5 rms limits"
        color: "#808797"
        style: points
        points:
          - [58028.56834115, 0.608]
          - [59113.61860417, 0.696]
      - label: "RACS-mid 1367.5 MHz, peak"
        color: "#92703A"
        style: points
        points:
          - [59230.78193750, 0.984, 0.192]
      - label: "RACS-high 1655.5 MHz, peak"
        color: "#BE502C"
        style: points
        points:
          - [59581.82190509, 5.920, 0.623]
      - label: "RACS-low2 887.5 MHz, peak"
        color: "#6854A1"
        style: points
        points:
          - [59668.58200116, 3.142, 0.322]
reproduce:
  command: python3 -I -B findings/code/vlass-j093308-0911-radio-flare/verify.py
  files:
    - path: findings/code/vlass-j093308-0911-radio-flare/verify.py
      label: "Offline measurement checks and optional image analysis"
    - path: findings/code/vlass-j093308-0911-radio-flare/archive.json
      label: "Image headers, archive identifiers, hashes and catalogue fields"
    - path: findings/code/vlass-j093308-0911-radio-flare/measurements.json
      label: "Derived brightness, background statistics and Gaussian fit parameters"
    - path: findings/code/vlass-j093308-0911-radio-flare/searches.json
      label: "Archive queries, bibliography and prior sample search records"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I tile T13t15.J093410+093000, epochs 1.1 through
    4.1. CASDA AS110 RACS catalogue cones and ObsCore products, SDSS DR19,
    SIMBAD, NED, HEASARC and SkyView. Queries and SHA-256 digests are in the input files.
credit:
  observed_by: "VLA Sky Survey (NRAO) and CSIRO ASKAP RACS teams"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS and ASKAP RACS"
  release: "VLASS Quick Look v1 and RACS DR1, mid, high and low2"
  usage_rules: >-
    The files contain derived measurements and catalogue excerpts. Survey
    terms apply to catalogue excerpts and original images. The images
    remain at the archives.
    Credit NRAO, NSF, AUI, CADC, CSIRO, ATNF, CASDA, SDSS, FIRST, NVSS,
    NASA HEASARC and SkyView, CDS SIMBAD and NASA/IPAC NED.
    ASKAP operates at Inyarrimanha Ilgari Bundara, the CSIRO Murchison
    Radio-astronomy Observatory, on Wajarri Yamaji country.
known_check:
  date: "2026-12-16"
  sources:
    - >-
      Dates use US Eastern time. On 2026-12-16 the Skydex main scan covered
      14,466 text files in findings at ead3743894f0a96df98ffc779b068a0492ae5ccc,
      including follow-ups, plus 14 changed files through
      2634684a87fec884b8e0892275daebaee6eb3c10 and 48 more text files through
      cacd539d6af7070cd8fd1a8e41d7298b3c4609c5. Git blob IDs verified the
      local copies. No match within 60 arcsec of 143.284246 +9.185096 in labeled degree fields or
      nearby decimal pairs. No match for J093308 variants, J0933+0911,
      sexagesimal coordinates, LEDA 1361086, NSA 051807, ASK 293493,
      [TTL2012] 013535 or the RACS component IDs. Unusual encodings and
      image-only positions can escape this search. The 2026-12-15 main
      searches through ae24c3b30618e71ab7ef727ed038e2ac919bf27b and separate
      staged scan also found no duplicate. The earlier PR search lacked
      saved responses. GitHub PR title and body queries for "093308" and
      "J093308" each returned zero on 2026-12-16.
    - >-
      TNS returned zero objects (HTTP 200) within 10 arcsec of
      143.284246 +9.185096 on both 2026-12-15 and 2026-12-16. The saved
      SDSS, SIMBAD, NED, ADS and Zenodo records below date from 2026-12-15.
      The SDSS DR19 search for primary galaxies within 30 arcsec found the
      nearby spectroscopic galaxy. The exact SQL is in archive.json.
    - >-
      The following archive cones used 143.28424 +9.1850961. SIMBAD basic,
      ident and has_ref within 10 arcsec returned SDSS J093308.20+091106.0,
      four bibliography rows and a separate position/redshift citation at
      CfA after CDS HTTP 404. NED TAP and API within 10 arcsec returned
      WISEA J093308.19+091105.9 (same SDSS alias) and GALEXASC
      J093308.40+091106.2. NED returned 18 references for WISEA and one for GALEX
      after older routes failed (404/503). Initial local request errors
      for SIMBAD, NED, DR1 and ObsCore were retried. See searches.json.
    - >-
      Saved ADS results only. Queries full:"J093308.20+091106",
      full:"J093308+0911", full:"J0933+0911" AND (radio OR transient)
      and full:"WISEA J093308.19+091105.9" returned zero. Queries
      object:"SDSS J093308.20+091106.0" and object:"LEDA 1361086" failed
      with HTTP errors. The saved title screen of the 23 distinct reference
      codes flagged no radio transient or variability title. Saved Zenodo
      searches for "J093308" and "J0933+0911" returned zero.
    - >-
      The earlier combined alias queries and web searches lack saved
      responses. The 2026-12-16 refresh in searches.json records the queries,
      results and failures separately. An OR search for J093308.22+091106.3,
      SDSS J093308.20+091106.0, WISEA J093308.19+091105.9,
      GALEXASC J093308.40+091106.2, "143.284246 9.185096", J093308+0911
      and LEDA 1361086 returned zero in arXiv metadata. Zenodo returned
      HTTP 400, then timed out on retry. A shorter Zenodo search for
      "J093308" OR "J0933+0911" returned zero. OpenAlex returned HTTP 429
      for the combined query and the SDSS name alone. A later OpenAlex
      search with the combined query returned zero. Web searches by
      name, coordinates and radio variability terms found an SDSS index
      and unrelated results. None described this rise and fade.
    - >-
      On 2026-12-16 the local literature extracts from 2026-12-15 were
      rechecked at the VLASS position. In searches.json, 2407.01039__vizier
      identifies VizieR J/A+A/695/A228/tablea1. No parsed position within
      60 arcsec or matching 093308, 0933+0911 or LEDA 1361086 string.
      These extracts include incidental coordinates and incomplete or name-only
      samples, particularly the partial 2508.00976 table. Only nearest rows
      and file hashes are retained for the positional search.
    - >-
      On 2026-12-15 CASDA RACS AS110 mid, high and low2 cones of 30 arcsec each
      returned one match. DR1 within 10 arcmin gave no component within
      15 arcsec. Image-only ObsCore queries missed the AS110 cubes.
      The 10 arcsec footprint query recovered them. CADC ObsCore within
      10 arcsec returned all VLASS epochs. A tile query at /tap/sync
      returned 404, then /argus/sync and caom2ops returned the Quick Look data.
      HEASARC FIRST and NVSS within 10 arcmin gave no match within 10 arcsec
      via VOTable after CSV format errors. Direct cutouts timed out or
      returned HTTP 500 respectively. Both SkyView requests succeeded.
    - >-
      On 2026-12-16 the Skydex checker used the listed VLASS coordinates.
      SIMBAD within 30 arcsec returned the known galaxy. NED within
      15 arcsec returned the WISEA and GALEX entries. The first run found
      no Gaia DR3 source, DR3/DR4 NSS orbit or DR4 planet candidate within
      15 arcsec, no DR4 black hole candidate within 20 arcsec and no
      confirmed planet in the NASA Exoplanet Archive within 30 arcsec.
      The DR4 black hole query timed out twice, then returned zero on
      the third repeat. That repeat timed out for DR3 sources, both NSS
      searches and DR4 planet candidates. On a further run, robots.txt
      excluded the Gaia, NED and CfA SIMBAD queries. CDS SIMBAD returned
      HTTP 404. The confirmed planet, VSX and ZTF results were unchanged.
      See searches.json for each run. VSX within 20 arcsec returned zero.
      The 2026-12-15 log reports a VSX 404 and a CfA timeout,
      then zero matches and a final HTTP 404. Automatic literature lookup
      skipped these designations. ALeRCE ZTF within 15 arcsec reproduced
      the 2026-12-15 direct results for ZTF26aaqdlom, ZTF26aakobvi and ZTF26aaqdalx,
      each with one detection in 2026 at 3.4, 9.5 and 14.0 arcsec respectively.
    - >-
      The 2026-12-15 control searches and earlier sample comparisons are
      summarized in searches.json. The PS1 DR2 mean catalogue query within
      5 arcsec of J140953 succeeded. Empty responses elsewhere in the sample
      limit the optical coverage. This stationary radio candidate has no TESS claim.
      ExoFOP-TESS observing notes do not apply.
  result: >-
    The galaxy and RACS components are catalogued. The completed searches found
    no prior report of this 3 GHz rise and fade. Search failures, partial tables
    and indexing delays leave priority open.
reported_to: "not yet"
---

## Evidence

VLASS measured a 3 GHz brightness of 5.343 ± 0.138 mJy/beam in January
2023 after two nondetections. By November 2025, the brightness had fallen
to 2.673 ± 0.162 mJy/beam.

ASKAP RACS independently detected nearby components in three bands.
The brightest RACS component had a peak brightness of
5.920 ± 0.623 mJy/beam in January 2022.
Its raw catalogue position lies 0.42 arcsec from the VLASS search position.

The fitted centers of the two VLASS detections lie 0.29 and 0.43 arcsec
from the optical center of SDSS J093308.20+091106.0, respectively.
The fitted sizes closely match the restoring beams. In both detections,
the original search found no off-position 3 × 3 pixel peak as high as the
central one. The maximum pixel signal-to-noise ratio in the 4–12 arcsec
annulus was 3.71.

The control search at J140953 recovered all four VLASS epochs at CADC
and three RACS detections (mid, high and low2). TNS returned AT2022lri,
and an earlier Skydex scan recovered AT2018cqh. The blind search also
recovered VTJ0341−0500 within 0.30 arcsec of the position in
[Sharma et al.](https://arxiv.org/abs/2506.04522).

## Measured

The VLASS values are bilinear samples at a fixed sky position, with errors
estimated from local noise. The ASKAP RACS values are component peaks with
catalogue errors. Beam sizes are full widths at half maximum. Dates refer
to the UTC start of each image product.

| Date | Survey | MHz | Brightness ± error (mJy/beam) | Beam (arcsec) |
|---|---|---:|---:|---:|
| 2017-10-02 | VLASS 1.1 | 3000 | −0.042 ± 0.122 | 2.784 × 2.116 |
| 2020-09-21 | VLASS 2.1 | 3000 | −0.103 ± 0.139 | 2.567 × 2.463 |
| 2021-01-16 | RACS-mid | 1367.5 | 0.984 ± 0.192 | 12.8 × 10.3 |
| 2022-01-02 | RACS-high | 1655.5 | 5.920 ± 0.623 | 11.4 × 8.1 |
| 2022-03-30 | RACS-low2 | 887.5 | 3.142 ± 0.322 | 15.8 × 14.9 |
| 2023-01-25 | VLASS 3.1 | 3000 | 5.343 ± 0.138 | 2.900 × 2.096 |
| 2025-11-20 | VLASS 4.1 | 3000 | 2.673 ± 0.162 | 2.764 × 2.190 |

For the first two VLASS samples, the plot shows thresholds of 0.608 and
0.696 mJy/beam, each five times the local noise. The fitted Gaussian
sizes in 2023 and 2025 are 2.88 × 2.08 and 2.88 × 1.99 arcsec, respectively.

RACS-high lists a single unresolved component with an integrated flux of
5.654 ± 0.654 mJy. The table gives the offsets from the VLASS search
position using raw and corrected RACS declinations. Both columns use
the same right ascension.

| RACS band | Raw RA and Dec (arcsec) | With `dec_corr` (arcsec) |
|---|---:|---:|
| Mid | 0.717 | 0.712 |
| High | 0.417 | 0.362 |
| Low2 | 1.930 | 2.021 |

SDSS DR19 places the galaxy at 143.284178°, +9.185015°, with spectroscopic
redshift 0.05057141 and zWarning = 0.

## Inferred

At 3 GHz, the brightness rose by 5.446 ± 0.196 mJy/beam from 2020 to
2023 and then fell by 2.669 ± 0.213 mJy/beam by 2025. The 2025/2023
brightness ratio is 0.500 ± 0.033 assuming independent local noise alone.

The position favors a nuclear radio flare candidate. If RACS-high traces
the same component, it was already bright 468 days after the 2020 VLASS
limit and 388 days before the brightest VLASS sample.

## Confidence

**VLASS uncertainties.** Combining the local noise estimates in quadrature
for each pair of epochs gives a rise of 27.7 noise units and a fade of
12.5 noise units. Both comparisons use the 2023 measurement at a position
selected for variability. They omit search trials, flux calibration,
pixel correlations, beam differences and
[Quick Look imaging systematics](https://science.nrao.edu/vlass/data-access/vlass-epoch-1-quick-look-users-guide).

Adding an illustrative independent flux error of 10% per epoch in
quadrature gives contrasts of 9.57 and 8.11 combined error units for
2023 minus 2020 and 2025 minus 2020. Under the same assumption the
2023–2025 fade drops from 12.51 to 4.21 error units. Its amplitude stays
at 2.669 mJy/beam. No field flux-scale check or matched reimaging of
the visibilities is documented. Changes in spatial filtering or
deconvolution sidelobes could bias the amplitude.

**Subpixel sampling.** Reusing the first image's fractional pixel in all
epochs gives 5.828 mJy/beam in 2023. The reported 5.343 mJy/beam uses
that epoch's sky projection. Neither sample is an integrated flux.
Astrometric shifts between epochs could suppress the brightness sampled
at a fixed sky position.

**Local checks.** Two reported post-selection checks used the same VLASS
images. The first sampled 196 positions more than 12 arcsec from the target
on a 4 arcsec grid extending to ±28 arcsec along each axis. Neither the
2020–2023 nor the 2023–2025 change exceeded five combined noise units in
absolute value at any offset. The second check smoothed the images to a
circular 4 arcsec beam and scaled the brightness by beam area. The resulting
2025/2023 brightness ratio was about 0.46. These checks cannot establish a
survey-wide false positive rate. No survey-wide null test is documented.

**RACS positions and resolution.** All three raw catalogue positions pass
the verifier's strict separation cut of less than 2 arcsec. With corrected
declinations, only RACS-low2 falls outside the cut. This affects confidence
in the low2 association alone.

The RACS-high beam covers about 15 times the area of the 2023 VLASS beam
and can include diffuse host emission or nearby compact sources. RACS-mid,
observed 117 days after the second VLASS epoch, is flagged as resolved.
It has a deconvolved major axis of 16.4 arcsec and an integrated flux of
1.72 ± 0.49 mJy. It cannot date the onset of compact emission.

**Spectral constraints.** For a compact source with fixed spectral index
α = −0.7 (S ∝ ν^α), the RACS-mid peak would scale to 0.568 ± 0.111 mJy/beam
at 3 GHz. The uncertainty includes only the catalogue error. The central
estimate falls below the 2020 threshold of 0.696 mJy/beam.

RACS-high and the 2023 VLASS observation were 388 days apart, so their
ratio cannot give a simultaneous spectral index. The spectral tests are
inconclusive. The RACS detections support a counterpart candidate. Because
the bands and dates differ, RACS constrains neither the 3 GHz variation
nor the date of maximum.

**Nuclear association.** The optical and radio frames lack a local
astrometric tie. Another SDSS photometric entry lies 1.64 arcsec away
and has no spectrum in this query. A blend or an unrelated variable
source could invalidate the nuclear interpretation. A background source
or a jet knot could also bias the association.

Variability of an active galactic nucleus and a tidal disruption event
both remain possible. An off-nuclear radio supernova or changing absorption
could mimic a nuclear flare. Scintillation could also contribute.

## Left out

The 887.5 MHz RACS-low1 mosaic has no component within 15 arcsec.
Five times the median catalogue noise of three nearby components gives
a sensitivity estimate of 1.685 mJy/beam in a 25 arcsec beam. Their field
was observed on 2020-05-01, but overlapping footprints span 2019-04-24
to 2020-06-21. The target has neither a unique mosaic date nor forced
photometry here, so this proxy is omitted from the plot.

The earlier 1.4 GHz FIRST and NVSS maps give only limits. Their resampled
central pixels are −0.039 ± 0.127 and +1.108 ± 0.405 mJy/beam, respectively.
Neither sample includes a bias correction. The NVSS value is 2.74 times
the local noise in a broad beam. Faint earlier emission remains possible.
Neither map provides a unique epoch for the plotted series.

The VLASS and RACS measurements cover the listed products only. Other
overlapping fields, smoothed duplicates and later ASKAP footprints
without matched catalogue measurements are excluded.

The three nearby ZTF alerts each have a single detection after the last
VLASS epoch. They provide no optical identification for the variable radio source.

At J140953, RACS-low1 had no catalogue neighbors within 10 arcmin,
so no sensitivity limit was assigned. FIRST and NVSS had no matches
within 10 arcsec. No blind sample position matched an earlier search
pass within 3 arcsec. Retries after HTTP 429 responses succeeded for
all affected TNS queries.

The PS1 DR2 control at J140953 returned five rows, but 23 of 129 sample
queries returned empty HTTP 200 responses. The summary has no empty
response flag for this target. Whether its original response was empty
remains unverified. An empty response cannot exclude an optical source.

## Open questions

Does the variable component coincide with the optical nucleus? Reimage the
2020 and 2023 VLASS data with a common beam, register the difference image
to the optical frame using field sources and fit its positive residual.
A nucleus outside the residual's 99% positional confidence ellipse,
including registration and optical centering errors, would reject the
nuclear interpretation.

## Reproduce

From the repository root, run the standard-library verifier offline.

```sh
python3 -I -B findings/code/vlass-j093308-0911-radio-flare/verify.py
```

The [code directory](code/vlass-j093308-0911-radio-flare/) contains
derived measurements and retrieval information. The offline run uses
`measurements.json` to recompute noise, contrasts, ratios and offsets.
It checks the image metadata and catalogue excerpts in `archive.json`,
matches RACS fields to native-resolution [CASDA](https://casda.csiro.au/)
AS110 cubes by field, band and beam, and converts their start MJDs to UTC.
`searches.json` records the searches, controls and bibliography. The script
does not repeat the online searches or the original survey scan.

To repeat the image measurements, save the six original downloads in
one directory and append `--images DIRECTORY` to the command above.

1. For each `cutouts` record in `archive.json`, send a GET request to the
   [CADC cutout service](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync)
   with URL-encoded `ID=uri` and `CIRCLE=circle` using the stored values in
   degrees. Save the responses in epoch order as `E1.fits` through `E4.fits`.
2. Send the two SkyView query parameter sets in `searches.json` to
   [SkyView](https://skyview.gsfc.nasa.gov/current/cgi/runquery.pl) by GET.
   Save the 101 × 101 images as `FIRST.fits` and `NVSS.fits`.

The script checks SHA-256 digests of the big-endian primary planes.
It projects the position onto each VLASS SIN grid, centers a 65 × 65
crop on the nearest pixel at 1 arcsec per pixel, converts Jy/beam to
mJy/beam in single precision and rounds to binary16. It checks each
crop and the stacked hash before comparing the measurements. Image mode
also repeats the offset grid and beam smoothing checks and compares the
central 3 × 3 peak with the brightest pixel outside that box.

The local noise estimate is 1.4826 times the median absolute deviation
outside 12 arcsec for VLASS. The script samples the brightness by bilinear
interpolation and fits an elliptical Gaussian plus a constant to the
central 11 × 11 pixels in each detection. For FIRST and NVSS it measures
the resampled center and estimates noise in a 12–48 pixel annulus with
the same estimator.

See the [ASKAP system description](https://doi.org/10.1017/pasa.2021.1)
and the [ASKAP publication policy](https://www.atnf.csiro.au/facilities/askap/policy/ASKAP_Publication_Policy.pdf).

## Corrections

None.
