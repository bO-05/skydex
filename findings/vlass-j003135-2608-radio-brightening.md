---
id: vlass-j003135-2608-radio-brightening
name: "VLASS J003135.09−260801.9"
short_description: "VLASS found a candidate radio brightening in 2024. ASKAP detected lower-frequency emission in the same region."
claim: >-
  VLASS measured a 3 GHz peak of 2.958 ± 0.139 mJy/beam on 2024-09-30 after two
  earlier nondetections at the same position, indicating a candidate brightening.
  ASKAP independently detected lower-frequency emission in the same region.
claim_type: new discovery
kind: radio-brightening-candidate
status: candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  survey: legacy
  fov_arcsec: 36
coords:
  ra_deg: 7.89620
  dec_deg: -26.13387
  epoch_mjd: null
identifiers:
  - "VLASS J003135.09-260801.9"
  - "VLASS J003135-260802"
summary_rows:
  - label: "VLASS · 3 GHz"
    value: "2.958 ± 0.139 mJy/beam"
    dim: "September 2024 · one detection epoch"
  - label: "VLASS · earlier 3 rms sensitivities"
    value: "0.423 and 0.436 mJy/beam"
    dim: "July 2019 and February 2022"
  - label: "ASKAP · 855 MHz change"
    value: "+0.688 ± 0.151 mJy"
    dim: "January 2020 to January 2026 · blended emission"
  - label: "Projected separation"
    value: "About 3 arcsec"
    dim: "From the adopted optical centre"
viewer_data:
  plot:
    mode: timeseries
    title: "Radio fits including measurements below the detection threshold"
    x_label: "Days from 30 September 2024 (UTC dates)"
    y_label: "VLASS peak (mJy/beam) or ASKAP beam fit (mJy)"
    y_ref: 0
    y_min: -0.7
    y_max: 3.4
    series:
      - label: "VLASS · 3 GHz"
        color: "#2963b9"
        style: points
        points:
          - [-1910, 0.072505, 0.141052]
          - [-954, -0.070438, 0.145465]
          - [0, 2.957806, 0.139152]
      - label: "ASKAP · 855 MHz"
        color: "#a94282"
        style: points
        points:
          - [-1730, 0.248081, 0.092183]
          - [471, 0.936099, 0.119426]
      - label: "ASKAP · 943 MHz"
        color: "#008575"
        style: points
        points:
          - [-272, 1.065307, 0.261400]
          - [-269, 0.438592, 0.453485]
          - [752, 0.808755, 0.069156]
      - label: "ASKAP · 1367 MHz"
        color: "#d5741c"
        style: points
        points:
          - [-1373, 0.000802, 0.212499]
          - [166, 1.055475, 0.211052]
reproduce:
  command: "python3 -I -B findings/code/vlass-j003135-2608-radio-brightening/verify.py"
  files:
    - path: findings/code/vlass-j003135-2608-radio-brightening/verify.py
      label: "Offline calculations and optional cutout measurements"
    - path: findings/code/vlass-j003135-2608-radio-brightening/inputs.json
      label: "Coordinates, dates, product names, cube IDs and SHA-256 digests"
    - path: findings/code/vlass-j003135-2608-radio-brightening/vlass_diff_event.csv
      label: "VLASS epoch measurements and detection statistics"
    - path: findings/code/vlass-j003135-2608-radio-brightening/vlass_wide_radio_positions.csv
      label: "Wide-field Gaussian fits"
    - path: findings/code/vlass-j003135-2608-radio-brightening/forced_phot.csv
      label: "ASKAP target fits and noise estimates, including excluded epochs"
    - path: findings/code/vlass-j003135-2608-radio-brightening/field_sources.csv
      label: "ASKAP comparison-source fits"
    - path: findings/code/vlass-j003135-2608-radio-brightening/epoch_offsets.csv
      label: "Frame ties to EMU and VLASS"
    - path: findings/code/vlass-j003135-2608-radio-brightening/grid.json
      label: "Independent beam fits and local control amplitudes"
  data_inputs: >-
    CADC VLASS Quick Look T04t01.J003322-263000 and CASDA Stokes I continuum cutouts
    at 7.89620, −26.13387 degrees. See inputs.json for individual products.
credit:
  observed_by: "VLA Sky Survey (VLASS, NRAO) and CSIRO ASKAP teams (FLASH, RACS and EMU)"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS and ASKAP"
  release: "VLASS Quick Look v1 epochs 1.2, 2.2 and 3.2 via CADC. ASKAP FLASH, RACS and EMU continuum images via CASDA."
  usage_rules: >-
    Only derived measurements and code are attached. Obtain images from the archives under their survey terms.
    The National Radio Astronomy Observatory is a facility of the National Science Foundation operated
    under cooperative agreement by Associated Universities, Inc. We used the Canadian Astronomy Data Centre
    and the CSIRO ASKAP Science Data Archive. ASKAP is part of the Australia Telescope National Facility.
    This work uses data from Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.
    We acknowledge the Wajarri Yamaji People as Traditional Owners and native title holders of the Observatory site.
    The optical reference point uses ESA Gaia DR3, processed by the Gaia Data Processing and Analysis
    Consortium (DPAC). The disk checks used DESI Legacy Imaging Surveys DR10 (Dey et al. 2019,
    photometric redshifts by Zhou et al.) and the 2dFGRS spectrum (Colless et al. 2001) via AAO Data Central.
known_check:
  date: "2026-12-15"
  sources:
    - >-
      Review date 2026-12-15 (US Eastern). Checks below are from that date unless marked earlier or undated.
      The cone centre is 7.89620, −26.13387 deg.
      Skydex main c3bec998adee and 911f610cb9e2, tracked findings including follow-ups, returned no text matches for J003135,
      003135-26080 or J0031-2608 (both minus signs), TGS139Z231, TGS 139Z231 or 00:31:35.
      The second scan added Gaia DR3 2346674408599159936. Repeating the expanded scan on local main
      8b0dadca509b and the changed findings through GitHub main 22d2b3b27cea, then 57f6a9fea5e0, also gave no matches.
      No position within 60 arcsec or in the wider 600 arcsec check among paired Markdown ra_deg/dec_deg
      and recognized numeric CSV, TSV, PSV and JSON coordinate fields. No nearby coordinate text hit
      (7.89… −26.13… or 00 31 3… −26 07/08). Non-numeric rows, unrecognized formats, images
      and unmerged work can escape this scan.
    - >-
      Separate scans of changed finding Markdown in open and closed-unmerged Skydex pull requests
      found no J003135 text or nearby paired ra_deg/dec_deg. GitHub search on
      macrogrants/skydex PR titles, bodies and comments, separately for open and closed PRs,
      and a separate search of public repository names, descriptions and READMEs returned no hits
      for "J003135" OR "J003135-260802" OR "J003135.09-260801.9" OR "TGS139Z231" OR "2346674408599159936".
      The "VLASS" control returned hits in each search. These queries do not cover all code or private work.
    - >-
      Earlier undated checks (author-reported, unverified) found no ALeRCE/ZTF object within
      5 arcsec and no TNS entry within 10 arcsec. The ALeRCE positive control reportedly passed.
      The TNS result is inconclusive because other tests returned false negatives.
    - >-
      An earlier ADS full-text search on 2026-12-14 for the VLASS J-names, TGS139Z231 or coordinate
      variants found no match and passed positive controls (author-reported, unverified).
      This review repeated the ALeRCE lookup separately and did not rerun ADS.
    - >-
      An undated search reported no match in Gordon et al. (2025), A Census of Variable Radio Sources
      at 3 GHz (arXiv:2508.00976, Table 1). The paper selects sources detected in both VLASS epochs
      1 and 2. A detection confined to epoch 3 cannot enter that sample, so absence carries no
      evidence of novelty.
    - >-
      SIMBAD CfA TAP basic, 60 arcsec, returned only galaxy 2dFGRS TGS139Z231.
      The later 60 arcsec TNS anonymous CSV query returned only a header. The SN 2023ixf
      control returned HTTP 429, leaving this TNS check inconclusive too.
    - >-
      Exact phrases joined by OR in arXiv all fields, OpenAlex works and Zenodo records were
      J003135.09-260801.9, J003135-260802, J003135-260801, TGS139Z231, 7.89620 and 00:31:35.09.
      arXiv returned no records and OpenAlex returned an unrelated chemistry title. Both found AT2018hyz
      as a control. Zenodo timed out on target and control. A shorter OR query for J003135,
      TGS139Z231 and 7.89620 also timed out, though the control then worked.
    - >-
      Web search for the three long J-names above joined by OR with VLASS radio transient,
      TGS139Z231 with radio transient ASKAP VLASS, and "00:31:35.09" "-26:08:01.9" radio transient
      yielded no matching report in the results inspected.
    - >-
      Local coordinate extracts from arXiv 2011.08872, 2202.04019, 2203.01461, 2208.08308,
      2303.06523, 2308.13595, 2310.03791, 2310.03795, 2406.08371, 2407.01039,
      2407.12097, 2410.06210, 2412.07702, 2501.04208, 2504.08424, 2504.08426,
      2506.04522, 2506.12729, 2507.15928, 2508.00976, 2510.01773, 2602.22739,
      2607.04328, 2612.10806 and VizieR J/A+A/695/A228 had no match within 60 arcsec
      or in row context for J003135, TGS139Z231 or J0030 to J0032 with −2607 to −2609.
      These extracts can miss tables, aliases and machine-readable supplements.
    - >-
      CADC TAP coverage query for VLASS calibration level 2 at the cone centre returned the three
      Quick Look intensity products used here, their noise maps and previews.
    - >-
      Skydex online searches found 2dFGRS TGS139Z231 in SIMBAD, WISEA J003135.05-260758.5
      in NED and Gaia DR3 2346674408599159936. A direct Gaia DR3 source_id query reproduced
      the adopted optical centre after rounding. The searches found no nearby ALeRCE/ZTF alert
      object, Gaia DR3/DR4 NSS orbit, Gaia DR4 planet or black hole candidate, VSX variable
      or NASA Exoplanet Archive planet.
      The automatic literature lookup skipped the nonstandard radio designation. This stationary
      radio candidate is outside the moving-object and TESS follow-up searches.
    - >-
      OpenAlex and arXiv searches for "2346674408599159936" OR "J003135.05-260758.5" returned no records.
      Zenodo returned no records for those phrases OR "TGS139Z231" OR "J003135-260802".
  result: >-
    The galaxy was known. The successful checks found no previous report of this specific radio
    brightening. The search is incomplete and establishes no priority. Refresh these checks if posting later.
reported_to: "not yet"
---

## Evidence

On 2024-09-30, VLASS measured a **3 GHz peak of 2.958 ± 0.139 mJy/beam** at a position where it had recorded two earlier nondetections. The strongest evidence for brightening comes from comparing the fitted peaks at the same position and frequency. The increase from February 2022 to September 2024 was **3.028 ± 0.201 mJy/beam**.

ASKAP independently detected lower-frequency emission in the same region. The detections with the highest signal-to-noise ratios were at 855 MHz in January 2026 and 943 MHz in October 2026. At 855 MHz the fitted amplitude changed by +0.688 ± 0.151 mJy from January 2020 to January 2026.

A free Gaussian fit to the wider 2024 VLASS image places the peak within 0.04 arcsec of the adopted radio position and gives 2.986 mJy/beam. The fitted width at half maximum is 3.17 × 1.77 arcsec, compared with median axes of 2.91 × 1.89 arcsec for the other 12 compact fits. This comparison supports a compact source.

A separate fit to the same VLASS images using the restoring beam and a constant background gives 0.089 ± 0.144, −0.052 ± 0.165 and 3.086 ± 0.145 mJy/beam in time order. Using the scatter of nearby fits, this check also gives a signal-to-noise ratio near 21 in 2024.

## Measured

The plot shows signed fits, including subthreshold values. Day zero is 2024-09-30. The nominal detection threshold is a signal-to-noise ratio of ≥5 before rounding. The quoted errors describe local noise.

### VLASS

The VLASS epoch-differencing search identified the position on tile T04t01.J003322-263000. Dividing each signed peak in the discovery record by its signal-to-noise ratio gives the implied noise.

| VLASS date (UTC) | 3 GHz peak (mJy/beam) | Signal-to-noise | Interpretation |
|---|---:|---:|---|
| 2019-07-09 | 0.073 ± 0.141 | 0.51 | Undetected, 3 rms = 0.423 mJy/beam |
| 2022-02-19 | −0.070 ± 0.145 | −0.48 | Undetected, 3 rms = 0.436 mJy/beam |
| 2024-09-30 | 2.958 ± 0.139 | 21.26 | Detection |

### ASKAP

We fitted a point-source beam at the rounded VLASS position. Frequencies are rounded to MHz. The errors are scaled median absolute deviations of fits at 300 screened positions per usable image, 60–180 arcsec away.

| ASKAP date (UTC) | Block | MHz | Fit (mJy) | Signal-to-noise | Use |
|---|---|---:|---:|---:|---|
| 2020-01-05 | SB11053 | 855 | 0.248 ± 0.092 | 2.69 | Baseline |
| 2020-12-25 | SB20334 | 1367 | −0.619 ± 0.917 | −0.68 | Edge, excluded |
| 2020-12-27 | SB20420 | 1367 | 0.001 ± 0.212 | 0.00 | Baseline |
| 2024-01-02 | SB56565 | 943 | 1.065 ± 0.261 | 4.08 | Below threshold |
| 2024-01-05 | SB56753 | 943 | 0.439 ± 0.453 | 0.97 | Noisy edge comparison |
| 2024-11-10 | SB67768 | 1367 | — | — | Blanked |
| 2024-11-11 | SB67831 | 1367 | 4.165 ± 1.217 | 3.42 | Edge, excluded |
| 2025-03-15 | SB71837 | 1367 | 1.055 ± 0.211 | 5.001 | Marginal detection |
| 2026-01-14 | SB81114 | 855 | 0.936 ± 0.119 | 7.84 | Detection |
| 2026-10-22 | SB89519 | 943 | 0.809 ± 0.069 | 11.69 | Detection |

## Inferred

### Changes within each ASKAP band

At 855 MHz the change from 2020 to 2026 is +0.688 ± 0.151 mJy (4.56σ). At 1367 MHz the change from December 2020 to March 2025 is +1.055 ± 0.299 mJy (3.52σ). We added the two noise estimates for each band in quadrature, assuming independent epochs. Using an unscreened grid to estimate the noise gives 4.13σ and 3.69σ, respectively.

At 943 MHz the October 2026 fit differs from each January 2024 fit by less than one nominal standard error using the original errors. There is no clear rise in that band.

### Positions and registration

The adopted optical centre of 2dFGRS TGS139Z231 is 7.89604°, −26.13305° using the rounded position of Gaia DR3 2346674408599159936. It lies 3.00 arcsec from the rounded radio point. The SIMBAD galaxy coordinates give 2.73 arcsec.

We registered ASKAP centroids through the October 2026 EMU image, using median field offsets and a three-source tie from EMU to VLASS. The fit offsets come from pixel shifts scaled along the image axes. Applying sky-coordinate corrections directly to those offsets gives approximate separations, rounded here to 0.1 arcsec. The discrepancy is small compared with the injection scatter.

| Epoch | Beam (arcsec) | Ties to EMU | To radio point (arcsec) | To optical centre (arcsec) |
|---|---:|---:|---:|---:|
| March 2025 | 8.3 × 7.3 | 3 | 0.3 | 3.3 |
| January 2026 | 16.4 × 12.8 | 6 | 0.9 | 3.6 |
| October 2026 | 15.0 × 15.0 | Reference | 1.4 | 1.7 |

For each ASKAP detection, the original centroid test injected a beam-shaped source at the free-fit amplitude at the first 60 of the 300 screened positions and refitted its position. The east/north scatters in date order are 0.67/0.54, 1.01/0.71 and 0.88/0.67 arcsec. They exclude registration error. The earlier allowance of 0.5 arcsec per axis was a heuristic and is omitted here.

The March 2025 and January 2026 centroids favour the VLASS position. The October 2026 centroid, from the ASKAP measurement with the highest signal-to-noise ratio, falls between the radio position and the adopted optical centre.

## Confidence

### VLASS detection and variability

VLASS detected the source at 3 GHz on one date. The observations leave the start time, duration and any later fading open. Both the free Gaussian fit and the restoring-beam check reuse the discovery exposure.

The 2022–2024 contrast at 3 GHz is 15.04σ under the independent-noise assumption. The quoted errors exclude absolute calibration, source confusion biases and survey-wide selection effects. The 2024 peak is 6.99 times the 2019 three-rms sensitivity and 6.78 times the 2022 three-rms sensitivity. Neither ratio sets a strict lower bound on the increase.

The search selected this position from the images. Local grids estimate scatter and cannot measure the search false-alarm rate. The trial count is unavailable.

### Discovery controls and imaging artefacts

The authors report a blind recovery of the known transient ASKAP J005512.2−255834 and no mirror event at the candidate position. The mirror test method is undocumented. A separate search checked both signs of the roughly 32 arcmin wide VLASS 3.2 minus 2.2 difference without matching the beams. Only this compact feature reportedly remained at ≥10σ after discounting bright-source residuals. These outcomes are **author-reported, unverified** because the run logs and feature counts are incomplete. Fitting cutouts at known coordinates cannot establish blind recovery.

The sidelobe check sampled a ring around the brightest pixel at the candidate’s radius, excluding the candidate. In the 2024 image the 99.9th percentile of absolute pixel intensity on that ring was 1.09% of the peak. The maximum was 7.06%. This check cannot rule out a sidelobe in one direction.

Sidelobes from a bright source or deconvolution residuals could produce a compact peak. Calibration errors could bias the flux scale. A different beam could blend steady structure differently, and a registration shift could move that structure into the fixed fit. No split-exposure or matched-beam replication is supplied. If an imaging artefact or residual radio-frequency interference accounts for the 2024 peak, the inferred rise is spurious.

### ASKAP flux and position

Screening the ASKAP comparison positions avoids bright features and can suppress the estimated scatter. SB71837 at 1367 MHz is marginal. Its signal-to-noise ratio of 5.00102 exceeds five by only 0.020%. The independent ASKAP evidence rests mainly on the stronger 855 and 943 MHz detections.

For a flux-scale check we matched compact, isolated field sources above signal-to-noise 10 within 8 arcsec between epochs. The median late/early flux ratios are 1.068 (six pairs at 855 MHz) and 0.975 (three pairs at 1367 MHz). At 943 MHz the medians for SB89519 are 0.913 relative to SB56565 (six pairs) and 0.881 relative to SB56753 (four pairs). These small samples cannot establish calibration precision. We applied no gain correction.

The ASKAP beams cover both the radio position and the nearby galaxy nucleus. Emission from these two locations could contribute in different proportions at different frequencies and epochs. Sparse reference matches, different beams and shared frame errors limit the centroid comparison. ASKAP supports variability in the blend, with weaker evidence that the same physical source varied.

### Host and possible explanations

The optical cutout shows the field. Neither catalogue position guarantees the location of the physical nucleus. The absolute radio-to-optical alignment remains unverified here. The radio measurements provide no redshift or secure host identification. The coordinate name is a working designation.

Chance projection onto the galaxy or a nearby optical knot would undermine the association alone. A foreground stellar flare would preserve the radio brightening while undermining its association with the galaxy. A variable nucleus, a background active galaxy, interstellar scintillation, a radio supernova, a gamma-ray burst afterglow or a tidal disruption flare could also explain the variability.

## Left out

SB67768 has no usable target pixel. SB20334 and SB67831 lack field ties and have large errors near the tile edge, so both are excluded from the plot and contrasts. SB56753 is shown for context. The January 2024 fits cannot date the onset. Differences across bands do not define a simultaneous spectrum.

**Separate ASKAP refit.** A second analysis reportedly found increases at 855 and 1367 MHz. The fit output is unavailable, so these results are author-reported, unverified. We give this refit no additional weight in the detection claim.

**RACS-low2.** The 2022-04-20 catalogue nondetection is author-reported, unverified. An earlier plot hardcoded zero at 888 MHz and quoted a 1.2 mJy limit in its legend. Neither a catalogue row nor a local sensitivity record supports a quantitative limit. We excluded the check from the plot, fits and onset constraints.

**Galaxy association.** After a NOIRLab Data Lab TAP connection-pool failure, the disk check used the Legacy DR10 photometric-redshift sweep for brick 184330. The elongated, blended arm has an uncertain photometric redshift. The 2dFGRS fibre on the nucleus cannot distinguish gas in the arm from gas in the bulge. Neither establishes disk membership or places the radio source in the galaxy. We assign no distance, physical offset or luminosity.

**Optical and infrared.** ATLAS difference-image stacks have gaps and a strong negative outlier. The galaxy’s ZTF light curve was inconclusive. Blended NEOWISE data end in June 2024, before the VLASS detection, leaving any later dust echo untested. Missing uncertainties and correlated exposures further limit the infrared comparison. We claim no optical or infrared counterpart or luminosity bound.

**High energies.** The Swift gamma-ray burst (GRB) nonmatch is author-reported, unverified. Fermi GBM coincidences were inconclusive. In the VizieR X-ray searches only 2RXS, 1RXS and 2SXPS returned rows in the wider control cones. The 4XMM query failed (`table exists 0`), and the CSC and J/ApJS/245/32 controls were empty. The position reportedly lacked eRASS1-DE coverage. Empty target cones cannot establish an X-ray nondetection. We have no useful X-ray or ultraviolet constraint.

**HEASARC pointings.** The reported search for nearby Swift, XMM-Newton, Chandra and ROSAT pointings found none (author-reported, unverified). The query output is unavailable. We infer no coverage or sensitivity limit from this search.

## Open questions

**Which position varies at 3 GHz?** Subtract two matched, phase-referenced VLA images with a common beam no wider than 1 arcsec. A variable component detected at ≥5σ within 0.5 arcsec of the optical centre and absent at the VLASS position at comparable sensitivity would challenge the offset interpretation. The reverse would support it. This tests the location of ongoing variability. A different source could have varied in 2024. No measured change, variability at both positions or registration errors comparable to the tolerance would leave this test inconclusive.

## Reproduce

Run `python3 -I -B findings/code/vlass-j003135-2608-radio-brightening/verify.py` from the repository root. It uses only the Python standard library. The script checks input hashes and recomputes contrasts, shape comparisons, field matches, registered separations and local noise. The final viewer block prints the ten plotted points, omitting the two excluded edges and the blank epoch. The original search fits, free centroids, screened noise, injection scatters and final EMU-to-VLASS tie are measured inputs. The individual random draws and injection logs are unavailable.

To repeat the independent fixed fits, append `--images VLASS_DIR ASKAP_DIR` with the original cutouts as uncompressed files ending in `.fits`. Each SHA-256 in `inputs.json` covers the cutout bytes. New archive headers can change a digest. Including the matching wide 2024 image also reproduces the sidelobe statistic. The ring spans radii within 30 pixels of the peak-to-target distance and excludes pixels within 8 pixels of the target.

- In [CADC TAP](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/), select VLASS level 2 planes covering 7.89620°, −26.13387°. Use the named primary-beam-corrected Quick Look Stokes I products, 10 arcmin square at that point. The wide 2024 cutout has the dimensions and reference pixel in the manifest.
- In [CASDA](https://data.csiro.au/domain/casdaObservation), request Stokes I continuum cutouts with a 9 arcmin radius at the same point for the listed cubes. The field and scheduling block identify each restored image.
- The check fits a unit-peak elliptical Gaussian using the header beam plus a constant inside one major-axis FWHM. The grid uses the same fit at offsets between 60 and 180 arcsec, with spacing equal to the larger of 12 arcsec and the major axis rounded up to whole arcseconds. It keeps finite fits without screening out sources. Each entry in `grid.json` holds the target amplitude and a list of control amplitudes, or null for a blank target. Noise is 1.4826 times the median absolute deviation. Nearby grid points can share noise.

### Column and unit key

Sky positions (`ra`, `dec`) are in degrees. Projected east and north offsets, their errors and fitted widths are in arcsec. Signal-to-noise values and flux ratios are dimensionless. Blank fields denote unavailable values.

| File | Columns |
|---|---|
| `vlass_diff_event.csv` | `tile` and `x,y` identify the image and pixel position. `epochs` orders the signed peaks `f1`–`f4` (mJy/beam) and signal-to-noise values `s1`–`s4`. `fmax` is the largest peak. `type=flash` is a search label for one detection (`pattern=001`). `score` is a search input equal here to the peak signal-to-noise ratio. `riser_E34`, `coh` and `n_pairs` are unused search fields. The original search pipeline is unavailable here. |
| `vlass_wide_radio_positions.csv` | `peak_mJy` is the Gaussian peak in mJy/beam, `snr` its signal-to-noise ratio and `fwhm_maj` and `fwhm_min` the major and minor full widths at half maximum. |
| `field_sources.csv` | `epoch` identifies the ASKAP image, `S` the fitted amplitude in Jy, `snr` its signal-to-noise ratio and `compact`, `isolated` the selection flags. |
| `epoch_offsets.csv` | For each epoch, UTC date and rounded MHz, `n_*` counts ties. `dRA_*` and `dDec_*` are median projected offsets of the epoch minus EMU (`ref`) or VLASS (`vlass`), with `e_*` errors. `flux_ratio_ref` is the median epoch/EMU ratio. The verifier separately matches same-band pairs to compute late/early ratios. |
| `forced_phot.csv` | `beam` gives major × minor axes in arcsec followed by position angle in degrees. `tile_dist_deg` gives distance from the tile centre. `rms_*` gives pixel scatter in mJy/beam. `S_*` and `sigS_MC_mJy` give amplitudes and screened scatter in mJy. `nMC` counts screened fits and `SN_fixed` is the fixed amplitude divided by that scatter. `free_d*` and `free_vs_nuc_d*` refer to the radio and optical points before registration. `cen_err_*` gives injection scatter and `free_at_bound` flags fits near the position limit. |

Survey references include Lacy et al. (2020) for VLASS, [Gordon et al. (2025)](https://arxiv.org/abs/2508.00976) for the prior VLASS variability census, McConnell et al. (2020), Hale et al. (2021) and [Duchesne et al.](https://arxiv.org/abs/2311.12369) for RACS, [Allison et al.](https://arxiv.org/abs/2110.00469) for FLASH and Norris et al. (2011) for EMU.

## Corrections

None before first posting.
