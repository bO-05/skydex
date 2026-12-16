---
id: vlass-nuclear-radio-variables
name: Three candidate nuclear radio variables
batch_count: 3
short_description: "VLASS measured two declines and one rise at 3 GHz. ASKAP independently detected radio emission at all three positions."
claim: >-
  Four VLASS epochs show candidate radio variability near three optical centers.
  J152459 and J080333 faded, and J043435 brightened by 2020.
  ASKAP RACS-mid independently detected radio emission at each position.
claim_type: new observation
status: candidate
kind: radio-variability-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-16"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: ps1
  figure: null
coords:
  ra_deg: 231.247408
  dec_deg: 32.712819
  epoch_mjd: null
identifiers:
  - "VLASS J152459.38+324246.1"
  - "VLASS J043435.69+155715.8"
  - "VLASS J080333.46+140052.0"
  - "RACS_1531+32_2667"
  - "RACS_0432+14_2318"
  - "RACS_0810+14_4382"
summary_rows:
  - label: J152459 · 2017 to 2025
    value: "−2.511 ± 0.181 mJy/beam"
    dim: "VLASS change at the cutout center"
  - label: J043435 · 2017 to 2020
    value: "+1.613 ± 0.285 mJy/beam"
    dim: "VLASS detections continue in 2023 and 2025"
  - label: J080333 · 2017 to 2025
    value: "−0.868 ± 0.174 mJy/beam"
    dim: "VLASS changes use local image noise only"
viewer_data:
  plot:
    mode: timeseries
    title: "VLASS 3 GHz at fixed positions"
    x_label: Year
    y_label: "Brightness (mJy/beam)"
    y_ref: 0
    y_min: -0.3
    y_max: 2.9
    series:
      - label: J152459 (cutout)
        style: line+points
        color: "#2276d2"
        points:
          - [2017.9178, 2.544, 0.114]
          - [2020.7158, 1.000, 0.139]
          - [2023.0630, 0.270, 0.160]
          - [2025.7151, 0.033, 0.141]
      - label: J043435
        style: line+points
        color: "#df7523"
        points:
          - [2017.7836, 0.118, 0.220]
          - [2020.5847, 1.731, 0.181]
          - [2023.0767, 1.211, 0.135]
          - [2025.7178, 1.060, 0.134]
      - label: J080333
        style: line+points
        color: "#159780"
        points:
          - [2017.7616, 1.244, 0.118]
          - [2020.6284, 1.180, 0.181]
          - [2023.0767, 0.932, 0.128]
          - [2025.7178, 0.376, 0.128]
reproduce:
  command: python3 -I -B findings/code/vlass-nuclear-radio-variables/verify.py
  files:
    - path: findings/code/vlass-nuclear-radio-variables/verify.py
      label: "Offline checks of flux changes, thresholds, positions and plot"
    - path: findings/code/vlass-nuclear-radio-variables/remeasure.py
      label: "Optional VLASS extraction from CADC in memory"
    - path: findings/code/vlass-nuclear-radio-variables/catalog.csv
      label: "Search positions, VLASS tiles and Gaia DR3 match"
    - path: findings/code/vlass-nuclear-radio-variables/vlass.csv
      label: "Fixed-position photometry, beam axes, image identifiers and pixel hashes"
    - path: findings/code/vlass-nuclear-radio-variables/racs.csv
      label: "ASKAP components within 30 arcsec in three RACS catalogs"
    - path: findings/code/vlass-nuclear-radio-variables/ps1.csv
      label: "Pan-STARRS1 mean positions and r-band photometry"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I cutouts at the catalog coordinates, radius 0.01 degree,
    CSIRO CASDA AS110 RACS components, MAST Pan-STARRS1 DR2 mean objects and Gaia DR3.
credit:
  observed_by: >-
    NRAO Karl G. Jansky Very Large Array (VLASS, Lacy et al. 2020, Kimball et al. 2026),
    CSIRO ASKAP (RACS, McConnell et al. 2020, Hale et al. 2021, Duchesne et al. 2023, 2025, 2026),
    Pan-STARRS1 Surveys and the PS1 Science Consortium (Chambers et al. 2016, Flewelling et al. 2020)
    and ESA Gaia (Gaia Collaboration 2016, 2023, astrometry by Lindegren et al. 2021).
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS, ASKAP RACS, Pan-STARRS1, Gaia"
  release: "VLASS Quick Look 1.1 through 4.1, RACS-mid and high components v01, RACS-low2 v02, PS1 DR2, Gaia DR3"
  usage_rules: >-
    Survey terms apply to the derived photometry and selected catalog fields. Associated Universities,
    Inc. operates NRAO under a cooperative agreement with the National Science Foundation. We obtained
    Quick Look images through the Canadian Astronomy Data Centre, operated by the National Research
    Council of Canada with Canadian Space Agency support. We used the CSIRO ASKAP Science Data Archive
    (CASDA) for observations from ASKAP, part of the Australia Telescope National Facility at
    Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory. We acknowledge the
    Wajarri Yamaji People as Traditional Owners and native title holders of the observatory site.
    We selected and reformatted RACS fields from the CSIRO releases credited below under CC BY 4.0.
    STScI's Mikulski Archive for Space Telescopes (MAST) supplied the PS1 DR2 mean catalog.
    The Gaia Data Processing and Analysis Consortium (DPAC) processed ESA Gaia data with funding
    from national institutions, particularly those participating in the Gaia Multilateral Agreement.
known_check:
  date: "2026-12-15"
  sources:
    - "Skydex main d5fa64aa32f1d26ee0ab3d0c38949bda324029f6, updated through fc38019ad9bde01699ab3629854ebfd9e1c68c98"
    - "Gordon et al., arXiv:2508.00976, Zenodo 18010746, Table1_variables.fits"
    - "SIMBAD, NED, TNS, CASDA, CADC, MAST, Gaia, ALeRCE, VSX and NASA Exoplanet Archive"
    - "Earlier TNS and NASA ADS search notes (2026-12-14)"
    - "Web search, arXiv, Zenodo and OpenAlex"
  result: >-
    The 2026-12-14 notes report no relevant TNS 10 arcsec or ADS full-text hits for the candidates
    (J-names, wildcards and coordinate strings). They report recovery of TDE 2022lri in TNS and
    J190132.9+145808 and VTJ0010−0600 in ADS. A separate ADS full-text search on the AT and ZTF
    names of AT 2019ywx and AT 2023bwp reportedly recovered the positive control AT 2019ijn
    but missed the published radio counterpart of AT 2023bwp. The original returns from
    these 2026-12-14 searches are unavailable for verification.
    On 2026-12-15 the successful searches found no prior report of these three variability patterns.
    We scanned Skydex findings, follow-ups, code and text tables for position names, short forms,
    sexagesimal strings and decimal RA followed by Dec within 190 bytes, testing separations up to
    60 arcsec. We found no overlap, including in Jacob West-Roberts's
    vlass-late-time-tde-and-supernova-rebrightenings and its tables and code. We did not check
    open or closed pull requests or directly compare these three positions with VAST DR1.
    Two identical summaries covering 23 samples lack target identifiers and omit VAST DR1.
    Neither Gordon et al.'s full VLASS epochs 1–2 variable table nor SIMBAD had a match within
    60 arcsec (CfA mirror succeeded after Strasbourg HTTP 404).
    TNS 10 arcsec cones returned no rows, including a retry for J080333 after HTTP 429.
    Direct NED 10 arcsec cones returned WISEA J152459.35+324246.2, WISEA J043435.76+155715.7
    and WISEA J080333.44+140052.0 respectively, plus a star near J152459. Web searches paired the integer
    J-name coordinates, precise and nearby rounded names, decimal coordinate prefixes and WISEA aliases with
    radio, VLASS, variable or transient terms. No relevant report found. Two quoted OR searches on arXiv
    (all fields) and Zenodo gave no hits. One used the three precise radio J-names, decimal RAs and RACS-mid
    component IDs above, the other the three WISEA J-names and nearest PS1 IDs in ps1.csv.
    Both OpenAlex requests returned HTTP 429. Gaia DR3 source cones of 3 arcsec returned one row
    at J152459 and none at the other positions. On 2026-12-15 and 2026-12-16 the Skydex checker
    queried only J152459. It found
    the same Gaia source and a nearby star (15 arcsec), the WISEA galaxy and star in that field
    (NED, 15 arcsec) and an off-center ALeRCE alert ZTF22aafsegd (15 arcsec).
    A web search for that alert or the central Gaia ID
    with radio VLASS transient returned no report. The checker found no SIMBAD object or NASA
    exoplanet within 30 arcsec, VSX or Gaia DR4 black hole candidate within 20 arcsec, or Gaia
    DR3/DR4 two-body orbit within 15 arcsec. The 15 arcsec DR4 planet query timed out on some
    attempts and returned no match on retry. VSX returned HTTP 404 on some attempts.
    Automated literature lookup skipped these designations. Catalog and metadata queries are described below.
    Indexes may miss machine-readable tables and other aliases. We make no priority claim.
reported_to: "not yet"
---

## Evidence

At 3 GHz, VLASS measured a decline at J152459 from 2.544 ± 0.114 mJy/beam in 2017
to 0.033 ± 0.141 mJy/beam in 2025. J080333 faded more gradually, from 1.244 ± 0.118 mJy/beam
in 2017 to 0.376 ± 0.128 mJy/beam in 2025. J043435 rose from below the detection threshold
in 2017 to 1.731 ± 0.181 mJy/beam in 2020.

ASKAP independently detected radio emission at all three positions in January 2021.
Each VLASS position has one RACS-mid match within 2.15″ and a Pan-STARRS1 mean position
within 0.19″. The optical cutout is centered on J152459.

## Measured

The J-names abbreviate the fixed VLASS search coordinates, given in degrees (J2000).
All brightnesses and thresholds below are in mJy/beam. For each VLASS nondetection,
the table lists the local 5 rms sensitivity and the light curve retains the measured brightness.

| Candidate | RA, Dec | Detecting instruments | VLA 3 GHz comparison | ASKAP 1367.5 MHz peak | VLASS limits (5 rms) |
|---|---|---|---|---|---|
| J152459 | 231.247408, +32.712819 | VLA, ASKAP | 2.544 ± 0.114 → 0.033 ± 0.141 | 1.674 ± 0.216 | 2023 <0.800, 2025 <0.705 |
| J043435 | 68.648700, +15.954385 | VLA, ASKAP | 0.118 ± 0.220 → 1.731 ± 0.181 | 1.996 ± 0.198 | 2017 <1.100 |
| J080333 | 120.889396, +14.014452 | VLA, ASKAP | 1.244 ± 0.118 → 0.376 ± 0.128 | 1.556 ± 0.240 | 2025 <0.640 |

| VLASS epoch | J152459 | J043435 | J080333 |
|---|---|---|---|
| 1.1 | 2017-12-02 · 2.544 ± 0.114 | 2017-10-14 · 0.118 ± 0.220 | 2017-10-06 · 1.244 ± 0.118 |
| 2.1 | 2020-09-19 · 1.000 ± 0.139 | 2020-08-02 · 1.731 ± 0.181 | 2020-08-18 · 1.180 ± 0.181 |
| 3.1 | 2023-01-24 · 0.270 ± 0.160 | 2023-01-29 · 1.211 ± 0.135 | 2023-01-29 · 0.932 ± 0.128 |
| 4.1 | 2025-09-19 · 0.033 ± 0.141 | 2025-09-20 · 1.060 ± 0.134 | 2025-09-20 · 0.376 ± 0.128 |

We sampled each VLASS Quick Look image at the same sky position for a given candidate,
using bilinear interpolation and the native beam. We estimated the local rms as 1.4826 times
the median absolute deviation in an annulus of radius 12–30 pixels. The 5 rms threshold
applies to individual detections. Lines in the plot connect observations across gaps.

| RACS-mid match | UTC date, scheduling block | Beam (arcsec) | Offset, raw / corrected Dec | Peak / catalog error | Nearest PS1 offset |
|---|---|---|---|---|---|
| J152459 | 2021-01-01, 20606 | 29.7 × 11.2 | 1.04″ / 1.56″ | 7.73 | 0.017″ |
| J043435 | 2021-01-02, 20709 | 16.8 × 10.7 | 2.14″ / 2.00″ | 10.08 | 0.181″ |
| J080333 | 2021-01-16, 21408 | 15.0 × 10.7 | 0.32″ / 0.41″ | 6.49 | 0.032″ |

We selected the nearest RACS-mid component within 15″ using catalog RA and Dec.
For each match, the peak exceeds five times both the catalog error and the image noise.
Using the catalog's corrected Dec preserves all three matches.

By 2026-12-14 we had identified all three candidates by comparing VLASS epochs and matched
each to ASKAP. On 2026-12-15 we remeasured the VLASS images and checked for prior reports.
We repeated the measurements on the submission date, 2026-12-16.

## Inferred

We subtracted the 2017 brightness from the 2025 brightness for the two declines
and used the 2017–2020 difference for the rise.

| Candidate | VLASS change (mJy/beam) | Absolute change / combined local rms |
|---|---:|---:|
| J152459 | −2.511 ± 0.181 | 13.85 |
| J043435 | +1.613 ± 0.285 | 5.66 |
| J080333 | −0.868 ± 0.174 | 4.99 |

In table order, the nearest optical objects have PS1 r-band PSF minus Kron magnitudes
of 0.70, 1.28 and 0.84, consistent with extended light. The original search flagged all
three radio positions as close to galactic nuclei. The measured offsets are consistent
with nuclear associations.

## Confidence

Only VLASS provides evidence for the changes. ASKAP independently establishes the presence
of radio emission at each position. The errors on the differences combine independent local
image noise in quadrature. The ratios in the table apply only to the selected epoch pairs.

### Individual candidates

- **J152459** has the largest change. Both late measurements fall below threshold.
  The elongated ASKAP beam can include surrounding emission. Gaia DR3 1277649352045215360
  lies 0.038″ away and has a catalog declination motion of −6.27 ± 1.94 mas/yr. A stellar
  counterpart or a biased optical centroid remains possible despite the extended optical light.
- **J043435** shows a rise only relative to VLASS 1.1. It remains detectable in the last two
  epochs at lower brightness than in 2020. Both RACS-mid Gaussians share source ID
  `RACS_0432+14_1663`. CASDA defines `flag=1` in `AS110.racs_mid_components_v01` as a resolved
  source. The second Gaussian lies 29.12″ from the search position. We use only the nearer peak.
  RACS-high gives 0.970 ± 0.183 at 1655.5 MHz. The 887.5 MHz low2 value of 1.054 ± 0.214
  has peak/error 4.93 and does not count as a detection here.
- **J080333** has the weakest change. Its last VLASS value is 2.94 times the local rms.
  RACS-low2 gives 1.633 ± 0.263. The RACS-mid integrated flux of 2.050 ± 0.480 mJy allows
  extended emission. The RACS-mid fit has `s_code=M` and may include blended emission.
  A second PS1 entry lies 1.65″ away, so the host assignment is ambiguous.

### Localization and variability

The offsets do not resolve individual nuclei. We measured geometric offsets from the search
coordinates without propagating positions to a common epoch. The available positions lack a
joint astrometric error model. Proximity alone cannot identify the host. Chance projection
and off-nuclear emission remain possible, so the nuclear associations are tentative.

Beam size, source structure, blending, calibration and registration can affect the peaks.
[NRAO documents pointing errors in VLASS 1.1](https://science.nrao.edu/vlass/vlass-data/basic-data-products).
Residual sidelobes or changing backgrounds can mimic variability. The annular median centers
the noise estimate only. We did not subtract it from the measured brightness.

We used the same survey to select the epochs and positions and to measure the changes.
The noise ratios are local. We lack the full trial count and matched controls needed to
estimate the batch false-positive rate. Ordinary variability of an active galactic nucleus
and scintillation remain possible explanations. These data do not establish intrinsic
variability or a transient origin.

## Left out

### Excluded candidate and comparison object

Of four candidates, we excluded AT 2019ywx because only one VLASS epoch yielded a detection
and the independent radio evidence was inconclusive. Earlier ASKAP fits gave signal-to-noise
ratios of 4.04 and 6.69. Uncertain FLASH data quality and possible steady host emission weaken
the latter result. We did not refit either observation.

AT 2023bwp was a separate comparison object outside the four candidates.
[de Ruiter et al. (VAST DR1, arXiv:2602.22739)](https://arxiv.org/abs/2602.22739)
had already reported its radio counterpart. According to the search notes, the ADS name
search missed this paper even though it found radio papers for the control AT 2019ijn.
The original results are unavailable for verification.

### Earlier VLASS measurements and controls

The new measurements include all four VLASS epochs per position. We did not maximize over
nearby pixels or treat overlapping tiles as extra epochs in this reduction. The earlier search
table retains 3×3 pixel maxima but lacks off-position exceedance counts and fractions.
The records document neither a blind recovery test nor a matched variability null test for
this batch. The search values in `vlass.csv` are for comparison only.

The original stamp arrays were unavailable. Both the three-source VLASS search table and the
VLASS table for AT 2019ywx and AT 2023bwp have checksums that differ from the recorded values.
We derived the quoted changes from fresh archive measurements. These differ from
the three-candidate search values by at most 0.080 mJy/beam and preserve every detection decision.
For J152459 in 2025 the search gave 0.033 ± 0.142 mJy/beam, also a nondetection.

### Catalog searches and spectral estimates

The low1 catalog had no components within 10′ of J152459. Image coverage is uncertain.
The 2026-12-14 RACS-low1 check found no match within 15″ at either other position.
RACS-high and low2 lacked matches at J152459, as did RACS-high at J080333.
Earlier FIRST (5″), NVSS (15″) and ALeRCE ZTF (3″) searches returned empty extracts
at all three positions. The file containing these extracts and the separate crossmatch file
for the AT pair both have checksums that differ from the recorded values. These catalog
results give no image limits.

ASKAP and VLASS differ in beam size and observing band. Earlier spectral estimates assumed
RACS-high and low2 dates and interpolated VLASS brightnesses across long gaps.
We omit spectral indices and cross-band trends.

### Host properties, optical variability and infrared emission

The original search classified all three proposed hosts as non-AGN. We set aside that
classification and the AllWISE colors for all three, along with the proposed host redshifts
for J152459 and J080333. The colors cannot rule out variability from an active galactic
nucleus. These uncertainties affect the interpretation of the radio changes only.

The earlier ATLAS analysis reports that stricter fit cuts removed the excursions at J152459
and J043435. The early-2016 excess at J080333 was tentative. Early coverage was weak and
the underlying rows are unavailable here. The ATLAS results are author-reported, unverified.

For J080333 the revised NEOWISE W2 cut excludes four exposures with missing errors.
The checksum of the revised visit table differs from the recorded value. We reproduced its W2 visit
medians and errors from the individual exposure file, which matches its recorded checksum.
Without per-exposure source IDs we cannot check whether the measurements mix objects.
We did not test the other two positions for an infrared echo. We draw no conclusions about
optical variability, host distance or infrared emission.

## Open questions

Does each quoted VLASS change survive a common-beam reduction? Register the same epoch pairs on
nearby compact sources, match the spatial-frequency coverage and restoring beam, and repeat the
fixed-position differences with field-source scatter included in the error. Reject the variability
candidate for any pair whose change reverses sign or falls below three combined errors.

## Reproduce

From the repository root run `python3 -I -B findings/code/vlass-nuclear-radio-variables/verify.py`.
This checks the frozen CSVs and recomputes the plotted points, detection decisions, differences and
offsets. To repeat the pixel measurements run
`python3 -I -B findings/code/vlass-nuclear-radio-variables/remeasure.py`. Both use the Python standard library.
The second command requests the listed CADC image identifiers one at a time and checks the SHA-256 of
each unpadded pixel array. Dates come from DATE-OBS. Beam axes are in arcsec.

On 2026-12-15 we selected calibration level 2 VLASS Quick Look planes intersecting each position in
[CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/) and used the tiles in `catalog.csv`.
A combined metadata query timed out and a mirror returned HTTP 404. Individual CADC queries succeeded.
For [CASDA TAP](https://casda.csiro.au/casda_vo_tools/tap) use 30″ ICRS cones on ra, dec in
`AS110.racs_mid_components_v01`, `AS110.racs_high_components_v01` and `AS110.racs_low2_v02`.
See [Duchesne et al. on RACS-mid](https://doi.org/10.1017/pasa.2023.60) for catalog flags.
Query [MAST PS1 DR2 mean](https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.html)
within 3″ with at least three detections. Use the same radius on ESA Gaia DR3 gaia_source. For the prior-variable check use the RA and Dec columns of
[Gordon et al.'s table](https://zenodo.org/records/18010746) from their
[VLASS census](https://arxiv.org/abs/2508.00976).

The CSIRO catalog releases by Duchesne et al. for [RACS-mid](https://doi.org/10.25919/p524-xb81),
[RACS-high](https://doi.org/10.25919/g3jd-av02) and [RACS-low2](https://doi.org/10.25919/m8t2-b486)
carry [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The optical extracts use
[PS1 DR2](https://doi.org/10.17909/s0zg-jx37) and [Gaia DR3](https://gea.esac.esa.int/archive/documentation/GDR3/Miscellaneous/sec_credit_and_citation_instructions/).
We thank the [PS1 survey and archive partners](https://outerspace.stsci.edu/spaces/PANSTARRS/overview),
including the University of Hawaiʻi Institute for Astronomy, NASA (NNX08AR22G), NSF (AST-1238877)
and the Gordon and Betty Moore Foundation.

## Corrections

None.
