---
id: at-2022lri-radio-brightening
name: Candidate radio brightening near AT 2022lri
short_description: "VLASS shows a candidate radio brightening near AT 2022lri. ASKAP later detected nearby emission."
claim: >-
  VLASS shows a candidate 3 GHz brightening near AT 2022lri from 0.061 ± 0.131 mJy/beam in February 2022 to
  9.065 ± 0.130 mJy/beam in October 2024. ASKAP independently detected nearby emission at lower frequencies
  in March 2025 and January 2026.
claim_type: link
kind: radio-brightening-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: legacy
  blink_surveys: ["legacy", "ps1"]
coords:
  ra_deg: 35.03349
  dec_deg: -22.72090
  epoch_mjd: null
identifiers:
  - AT 2022lri
  - TDE 2022lri
  - ZTF22abajudi
  - ATLAS22pnz
summary_rows:
  - label: VLASS at 3 GHz
    value: "9.065 ± 0.130 mJy/beam"
    dim: "2024-10-03 at the radio position, 7.404 at the optical position"
  - label: Earlier VLASS visits
    value: "0.070 ± 0.155 and 0.061 ± 0.131 mJy/beam"
    dim: "July 2019 and February 2022, both consistent with noise"
  - label: ASKAP RACS and FLASH
    value: "12.095 ± 0.215 and 8.770 ± 0.079 mJy"
    dim: "Point-source fits in different bands and years. All errors are local noise only."
  - label: Radio to optical separation
    value: "0.435″ from the TNS position"
    dim: "The link to the tidal disruption event is tentative."
viewer_data:
  export_pill: "VLASS shows a candidate radio brightening near AT 2022lri. ASKAP later detected nearby emission."
  plot:
    mode: timeseries
    title: "AT 2022lri vicinity · each colour is a different radio band"
    x_label: "Year (UTC)"
    y_label: "VLASS brightness (mJy/beam) or ASKAP point-source fit (mJy)"
    y_ref: 0
    y_min: -1
    y_max: 14
    x_min: 2019
    x_max: 2026.5
    invert_y: false
    series:
      - label: "VLASS 3 GHz · fixed radio position"
        color: "#257de0"
        style: points
        points:
          - [2019.4975, 0.0705, 0.1552]
          - [2022.1259, 0.0606, 0.1313]
          - [2024.7551, 9.0652, 0.1297]
      - label: "ASKAP RACS 1367 MHz"
        color: "#d96222"
        style: points
        points:
          - [2025.2009, 12.0950, 0.2151]
      - label: "ASKAP FLASH 855 MHz"
        color: "#009877"
        style: points
        points:
          - [2026.0668, 8.7697, 0.0790]
reproduce:
  command: python3 -I -B findings/code/at-2022lri-radio-brightening/verify.py
  files:
    - path: findings/code/at-2022lri-radio-brightening/verify.py
      label: Offline calculation and consistency checks
    - path: findings/code/at-2022lri-radio-brightening/vlass.py
      label: Optional remeasurement from the CADC tiles
    - path: findings/code/at-2022lri-radio-brightening/check.csv
      label: VLASS image measurements at both positions and annular noise statistics
    - path: findings/code/at-2022lri-radio-brightening/stamps.csv
      label: Historical VLASS stamp comparison (author-reported, unverified)
    - path: findings/code/at-2022lri-radio-brightening/askap.csv
      label: ASKAP fits, both noise estimates, ObsCore metadata and cutout digests
    - path: findings/code/at-2022lri-radio-brightening/inputs.json
      label: Coordinates, optical dates, tile digests, RACS field measurements and ASKAP inventory
    - path: findings/code/at-2022lri-radio-brightening/sha256.txt
      label: SHA-256 checksums of the offline inputs
  data_inputs: >-
    CADC VLASS Quick Look tile T05t04.J021924-223000, epochs 1.2, 2.2 and 3.2.
    CASDA Stokes I cutouts of cubes 560341 and 589338, radius 5 arcmin at the listed coordinates.
    Archive queries and measurement details below.
credit:
  observed_by: >-
    NRAO Karl G. Jansky Very Large Array Sky Survey (VLASS, via CADC) and CSIRO ASKAP
    (RACS AS110 and FLASH AS209, via CASDA). Optical discovery by ATLAS (Tonry et al.),
    classification by ZTF (Yao et al.). Astrometry and timing from TNS and ALeRCE (Förster et al. 2021).
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS Quick Look, ASKAP RACS and FLASH"
  release: >-
    VLASS Quick Look v1 (Lacy et al. 2020), RACS (McConnell et al. 2020, Hale et al. 2021)
    and FLASH (Allison et al. 2022). NRAO is a facility of the US National Science Foundation
    operated under cooperative agreement by Associated Universities, Inc. ASKAP is part of the Australia
    Telescope National Facility. We acknowledge the Wajarri Yamaji People as the Traditional Owners
    and native title holders of Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.
  usage_rules: >-
    Public archival observations from the Canadian Astronomy Data Centre and CSIRO ASKAP Science Data Archive.
    Only derived measurements and attributed metadata are included. Obtain images from the archives under
    their respective terms. The live optical cutout supplies sky context.
known_check:
  date: "2026-12-15"
  sources:
    - >-
      Checks on 2026-12-15 (US Eastern) used the radio position, with the historical RACS rounding below.
      Checked Skydex main at 1af6ec4c, then c3bec998 and 911f610c via GitHub commits/main, compare and raw files.
      Searched tracked findings, follow-ups and supporting text for 2022lri (including separators), abajudi,
      22pnz, J022008 with −224315/16, GLADE+ 4947182, Gaia 5123487760372434560, LEDA/PGC 809836
      and sexagesimal variants. No match. Great-circle search of numeric frontmatter positions within 60″
      and a scan for adjacent decimal coordinate pairs in text also found no match. Unlabelled images
      and arbitrary batch formats remain gaps. Coverage of both open and closed pull requests is incomplete.
    - >-
      TNS object 2022lri was inaccessible via web and returned HTTP 403 directly. TNS search CSV
      (ra=35.03349, decl=-22.72090, radius=10, coords_unit=arcsec) returned TDE 2022lri, ATLAS22pnz,
      discovery 2022TNSTR1521....1T, classification 2022TNSCR3103....1Y. ALeRCE /ztf/v1/objects/ZTF22abajudi
      supplied mean coordinates and timestamps. SIMBAD CfA TAP basic within 60″ returned AT 2022lri
      and LEDA 809836. These are identity checks.
    - >-
      The Skydex position check recovered the SIMBAD objects, a galaxy in NED, ZTF22abajudi in ALeRCE
      and Gaia DR3 5123487760372434560. No flagged matches in Gaia DR4 BH, VSX, Gaia DR3/4 NSS,
      DR4 exoplanets or NASA Exoplanet Archive. SkyBoT skipped for a stationary
      source. OpenAlex exact phrase "AT 2022lri" produced literature matches, screened below.
    - >-
      Search A combined quoted terms 2022lri, AT2022lri, ZTF22abajudi, ATLAS22pnz, J022008.01-224315.2,
      J022008.04-224315.2, 5123487760372434560 and "35.03349 -22.72090" with OR.
      Search B did the same for "LEDA 809836", "PGC 809836", "GLADE+ 4947182", "AT 2022lri"
      and "TDE 2022lri". Coordinate strings are text queries. Positive control "AT2018hyz".
    - >-
      arXiv API all: terms in A recovered Yao et al., B returned no records.
      OpenAlex works search A and B returned papers including Yao et al. in A and the OTTER catalogue
      paper in both (Franz et al. 2026, ApJ 999, 243, doi:10.3847/1538-4357/ae346e). No title identified
      this radio signal. We checked the text of Yao et al. (2024) for radio and discovery context.
      Supplementary tables and individual OTTER records remain unchecked.
      Zenodo records q=A, q=B returned no records at size=5. Earlier size=30 requests for A,
      "2022lri" and the control failed. All three services recovered the control
      on successful requests. No fresh ADS search.
    - >-
      Web results screened for '"AT2022lri" radio VLASS ASKAP GHz', '"AT 2022lri" radio VLA detection GHz',
      '"2022lri" site:wis-tns.org ZTF22abajudi', '"ZTF22abajudi" OR "J022008.01-224315.2" radio'.
      Optical and X-ray records, including SIMBAD, ZTF BTS and Yao et al., surfaced.
      Web queries '"AT2022lri" OTTER TDE radio catalog site:arxiv.org' and '"2022lri" "radio"'
      restricted separately to Zenodo and GitHub gave no results. Literature search '"2022lri" "radio" "VLASS"'
      returned unrelated snippets. No radio report identified in the results inspected.
    - >-
      Web searches for 2022lri with AstroNote 223 (TNS) and ATel 15751 (The Astronomer's Telegram)
      led to the optical and X-ray reports cited below. The TNS AstroNote alias failed but node 143902
      worked. Searches for OTTER TDE catalog 2022lri, ae346e OTTER and Förster 2021 ALeRCE ZTF broker
      gave journal citations. Direct OTTER article and TNS object text lookups failed.
    - >-
      CADC and CASDA queries under Reproduce recovered the images or metadata and all four RACS fields.
      An initial CASDA casda.image_cube lookup failed (unknown table). ObsCore dataproduct_type='image'
      at this point returned nothing with or without AS110/AS209 collection filters. The correct type
      is 'cube'. Publisher ID suffixes -560341 and -589338 include unrelated scans and spectra,
      so we selected only cube IDs. TAP_SCHEMA columns for casda.continuum_component returned none.
      A table-name search for continuum/component found survey tables, no generic component table.
      These failed paths cannot exclude emission.
    - >-
      Survey documentation searches "ASKAP FLASH survey overview Allison 2022 RACS mid Duchesne survey ASKAP GHz",
      "site:science.nrao.edu VLASS quick look flux density accuracy positional epoch 3" and
      '"The First Large Absorption Survey" FLASH ASKAP Allison survey design' supplied survey context
      including the NRAO Quick Look guide and FLASH design paper. These are not object searches.
  result: >-
    ATLAS reported the optical transient and ZTF classified it. In the successful searches above through
    2026-12-15 we found no earlier report of this particular VLASS brightening and subsequent ASKAP detections.
    Search coverage is incomplete and priority is open.
reported_to: "not yet"
---

## Evidence

**Read these limits first.**

- **The association is uncertain.** The VLA Sky Survey (VLASS) shows an apparent change near a known tidal disruption event (TDE). ASKAP later detected nearby emission. Its broader beams could include a variable active galactic nucleus, a blend or an unrelated transient.
- **Matched imaging is pending.** If a sidelobe, a deconvolution artefact or different filtering of extended emission explains the VLASS change, the compact brightening claim fails. The later ASKAP detections cannot rule this out.
- **The timing is sparse.** Only one of the three VLASS visits shows a clear detection. The gap from February 2022 to October 2024 spans the optical discovery. The brightening could have started before that discovery.
- **The bands differ.** ASKAP observed later, at lower frequencies and with broader beams. The plot shows separate measurements. Connecting them would mix time evolution, absorption, resolution and spectral shape.
- **Errors are local noise estimates.** Calibration, imperfect registration, image artefacts and the trials involved in selecting a radio position add uncertainty. The ASKAP measurements come from saved fits. We remeasured only the VLASS images here.

The original search differenced VLASS Quick Look images by tile and selected a source visible only in the last epoch. After matching radio sources to galaxies, the search checked SIMBAD, ZTF via ALeRCE and TNS for known transients. SIMBAD and ZTF pointed to AT 2022lri. The radio lead was recorded on 2026-12-14. The discovery date here refers to the joint VLASS and ASKAP analysis on 2026-12-15.

We also sampled the same images at the [TNS optical coordinates](https://www.wis-tns.org/object/2022lri) to check sensitivity to the selected radio position. There the October 2024 brightness is 7.404 mJy/beam, or 57.1 times the local noise. Both earlier values are within one noise unit of zero. The two positions sample overlapping pixels.

Tonry et al. (ATLAS) reported [ATLAS22pnz](https://www.wis-tns.org/object/2022lri). Yao et al. reported the ZTF identification, optical TDE classification and Swift UV and X-ray detections in [AstroNote 2022TNSAN.223](https://www.wis-tns.org/node/143902). Yao and Gezari reported day-scale NICER X-ray flares in [ATel 15751](https://www.astronomerstelegram.org/?read=15751). [Yao et al. (2024), §1.2 and conclusions](https://doi.org/10.3847/1538-4357/ad7d93) discuss radio observations as future work. None of these reports establishes a prior radio detection.

## Measured

The radio search position is ICRS 35.03349°, −22.72090°. Its separation from the TNS position (02:20:08.009, −22:43:15.42) is 0.435″ and from the [ALeRCE mean for ZTF22abajudi](https://api.alerce.online/ztf/v1/objects/ZTF22abajudi) is 0.416″. We use the TNS declination, which agrees with SIMBAD.

**VLASS Quick Look at 3 GHz.** Brightnesses and local noise are in mJy/beam. The same annular noise estimate applies at both positions. The plotted points use the radio column.

| UTC date | Beam FWHM (arcsec) | Radio | TNS | Local noise | Radio S/N |
|---|---:|---:|---:|---:|---:|
| 2019-07-01 | 2.93 × 1.85 | 0.070 | 0.021 | 0.155 | 0.45 |
| 2022-02-15 | 2.84 × 1.70 | 0.061 | 0.111 | 0.131 | 0.46 |
| 2024-10-03 | 2.06 × 1.87 | 9.065 | 7.404 | 0.130 | 69.89 |

We used bilinear interpolation in each native image. The noise is 1.4826 times the median absolute deviation (MAD) of finite pixels 60–180″ from the radio position. Neighbouring pixels are correlated, so this annular scatter is only a proxy for the error of a bilinear sample. Interpolation can suppress a compact peak. The [NRAO Quick Look guide](https://science.nrao.edu/vlass/data-access/vlass-epoch-1-quick-look-users-guide) describes additional astrometric and flux-scale uncertainties.

**Historical stamp comparison (author-reported, unverified).** The recorded samples are 0.074 ± 0.150, 0.062 ± 0.130 and 8.854 ± 0.135 mJy/beam in date order, using noise beyond 12 pixels. The last ratio is 65.6 from the rounded inputs. Our full-tile estimate is 2.38% higher. The brightest pixel in a 3 × 3 box gives 9.584 mJy/beam in the full image versus 9.586 in the stamp. Selecting a maximum favours positive noise.

**ASKAP at the fixed radio position.** The amplitudes assume an unresolved source. Offsets come from a separate free-centre fit relative to the radio position.

| UTC date | Survey and cube | MHz | Beam FWHM (arcsec) | Fit ± local noise (mJy) | S/N | Offset |
|---|---|---:|---:|---:|---:|---:|
| 2025-03-15 | RACS-mid2 560341 | 1367.490 | 8.3 × 7.3 | 12.095 ± 0.215 | 56.23 | 0.918″ |
| 2026-01-25 | FLASH 589338 | 855.491 | 13.3 × 12.1 | 8.770 ± 0.079 | 111.01 | 0.292″ |

CASDA marks both cubes GOOD. Frequencies use the midpoint of the ObsCore wavelength bounds converted to frequency. The fit uses the restoring beam plus a constant within one major-axis FWHM. The centroid fit can move one major-axis FWHM along each axis. We compare its radial displacement to that FWHM afterward. Neither field has an independent astrometric tie here.

The ASKAP mask uses the **pixels** in the 60–180″ annulus. Reject a candidate patch if any pixel is nonfinite or its absolute value exceeds four times the scaled annular pixel MAD. The error then comes from the **fit amplitudes** at 300 accepted, potentially overlapping centres. Both steps scale the respective MAD by 1.4826. The table uses the later per-cube draws. The earlier shared draw gave S/N of 57.62 and 102.04 with identical amplitudes. Both draws clear the local threshold of five.

**RACS catalogue limits.** No catalogue has a component within 15″. Five times the median component noise within 10′ estimates field sensitivity only. We have no forced measurements at the target from these images.

| Catalogue | Field date (UTC) | Components within 10′ | 5 × median noise (mJy/beam) |
|---|---|---:|---:|
| RACS-low1 | 2019-04-27 | 2 | 3.875 |
| RACS-low2 | Unknown | 20 | 0.9025 |
| RACS-mid | 2020-12-27 | 14 | 0.819 |
| RACS-high | Unknown | 13 | 0.898 |

Only RACS-mid (SB20425) matches the later RACS band. Its nearest component is 212″ away, so the median noise of 0.163818 mJy/beam may differ from the target noise. Low1 and low2 at 887.5 MHz and high at 1655.5 MHz differ from both fitted bands. Low1 is especially sparse. Low2 and high lack exact observation dates in the catalogue rows, so we draw no timing constraint from them.

## Inferred

The 3 GHz change between the last two visits is 9.005 ± 0.185 mJy/beam assuming independent local noise. The different beams complicate the comparison for extended emission. The earlier three-noise scales of 0.465 and 0.394 mJy/beam describe sensitivity and set no strict brightening factor. A constant compact source as bright as the late detections is hard to reconcile with the earlier VLASS images and RACS-mid catalogue.

The October 2024 visit fell 2.34 observer years after the TNS discovery date of 2022-06-01. The ALeRCE broker ([Förster et al. 2021](https://doi.org/10.3847/1538-3881/abe9bc)) gives 2022-08-14 for the start of ZTF history and 2022-09-01 for its first listed detection, respectively 2.14 and 2.09 years before the radio visit. These intervals date observations. They cannot date a launch.

Assuming steady unresolved emission and using the VLASS box maximum as a flux proxy gives apparent indices log(S_ASKAP/S_VLASS) / log(ν_ASKAP/ν_VLASS) of −0.296 and +0.071 in date order. Substituting the fixed radio-position samples from the full tile and the unverified stamp gives overall ranges of −0.397 to −0.296 for RACS and +0.008 to +0.071 for FLASH across all three estimators. All fall within the adopted range −2 to +2.5. The observations are non-simultaneous and establish neither a spectrum nor an association.

## Confidence

The VLASS change is large compared with local noise. Its interpretation as a compact rise awaits matched imaging. Even if the rise is real, scintillation, plasma lensing, a radio supernova in the host or nuclear variability could mimic a TDE flare. None of these alternatives is established here. Local S/N values do not give survey-wide false-alarm probabilities.

## Left out

- **ASKAP selection.** We kept both available target fits. CASDA returned 32 products in 18 scheduling blocks, including overlapping images. The dated GOOD cubes after the VLASS detection comprise 560341 in one block and 589338, 589344 and 589345 in the other. The saved fits cover one per block. No selection log explains the choice among the three FLASH products or establishes whether selection preceded inspection. The other 30 products have no fits here and give no onset constraint.
- **Stamp provenance.** The historical source CSV for `stamps.csv` has SHA-256 prefix `0bb86e13`, while its manifest lists `fdd33428`. The stamp grid and extraction log are missing. The discrepancy is unresolved. The primary measurements use all three full tiles independently of the stamps.
- **Image diagnostics.** The off-centre peak counts and logs of the bright-source scan, Gaussian fits and neighbour comparison are missing. Two compact neighbours reportedly gave a 2024 flux ratio of 0.90 relative to their individual medians (author-reported, unverified), suggesting roughly 10% scale uncertainty. We applied no correction.
- **Controls.** The two early VLASS nulls are local checks. The AT2018hyz searches check literature retrieval. The project-wide 11/11 radio recoveries, injection results and negated-image mirror tests are author-reported, unverified. Missing trial records prevent a completeness or false-alarm estimate here.
- **Earlier identity checks.** The old TNS internal-name query for ZTF22abajudi returned an empty list and NED was unavailable. The later TNS cone and NED checks above recovered the event and a nearby galaxy, respectively. The earlier photometric host redshift conflicts with the optical spectroscopy, and the AstroNote and TNS values also differ. We adopt no redshift.
- **Historical novelty checks.** The 2026-12-14 ADS search for event and host aliases with radio terms, including positive controls AT2018hyz and AT2022cmc, the earlier TNS 10″ cone recovery and the null cross-match against 23 published samples are author-reported, unverified. The original result sets or sample inputs are missing. The later TNS cone result is separate.
- We omit luminosity, launch date, outflow speed and energy. The radio source distance and physical origin are uncertain.

## Open questions

**One stress test.** Reimage the February 2022 and October 2024 VLA visibilities with matched baseline coverage and a common restoring beam. Register the maps on compact field sources, check relative gain and fit a beam at the TNS position in the difference map. Include gain and registration uncertainty in the error. If the upper bound on the increase (fit plus three errors) is below 5 mJy/beam, reject the large compact brightening proposed here. A lower bound above 5 supports it. An interval spanning 5 is inconclusive. This is a proposed decision threshold and cannot distinguish an active nucleus from a TDE.

## Reproduce

From the repository root, run the standard-library checks (tested with Python 3.13.1).

```sh
cd findings/code/at-2022lri-radio-brightening
python3 -I -B verify.py
```

The script checks the frozen inputs and recomputes offsets, dates, noise scales, S/N, differences, indices and inventory. It compares all five recalculated triples with `viewer_data.plot` in the finding, preserving series order. The inputs include measured amplitudes and centroid offsets. It does not repeat the original search or fit ASKAP pixels.

For the VLASS image check, download the three basenames in `inputs.json` from [CADC](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/VLASS/) into a separate directory. Run `python3 -I -B vlass.py DIRECTORY` and compare stdout with `check.csv`. The extractor checks the SHA-256 digests before applying the SIN projection. The [CADC TAP](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync) selection was

```sql
SELECT o.observationID, p.time_bounds_lower, a.uri, a.contentLength, a.contentChecksum
FROM caom2.Observation AS o JOIN caom2.Plane AS p ON o.obsID=p.obsID
JOIN caom2.Artifact AS a ON p.planeID=a.planeID
WHERE o.collection='VLASS' AND p.calibrationLevel=2
AND INTERSECTS(POINT('ICRS',35.03349,-22.72090),p.position_bounds)=1
```

Keep the Stokes I `tt0.subim.fits` images. For [CASDA TAP](https://casda.csiro.au/casda_vo_tools/tap/sync), run the following queries separately.

```sql
SELECT * FROM ivoa.obscore WHERE obs_publisher_did IN ('cube-560341','cube-589338')

SELECT obs_publisher_did,obs_id,t_min,obs_collection,quality_level,em_min
FROM ivoa.obscore WHERE dataproduct_type='cube'
AND dataproduct_subtype='cont.restored.t0' AND pol_states='/I/'
AND 1=CONTAINS(POINT('ICRS',35.03349,-22.72090),s_region)

SELECT ra,dec,noise,scan_start_mjd,sbid,field_id
FROM AS110.racs_mid_components_v01 WHERE 1=CONTAINS(
POINT('ICRS',ra,dec),CIRCLE('ICRS',35.03349,-22.72090,0.166666666667))
```

For low1, low2 and high, repeat the last query with `SELECT *`, the historical declination −22.720898° and tables `AS110.racs_dr1_gaussians_galacticcut_v2021_08_v02`, `AS110.racs_low2_v02` and `AS110.racs_high_components_v01`, respectively. Pair the great-circle separation in arcseconds with each row's `noise`. Low1 supplies `obs_start_time` in MJD.

Request 5′-radius Stokes I cutouts via [CASDA](https://data.csiro.au/domain/casdaObservation) at the radio coordinates. Access may require registration. The original cutout SHA-256 values in `askap.csv` are author-reported, unverified here. The blank-position lists are unavailable. A fresh draw can change the local errors.

The NumPy PCG64 states in `inputs.json` match only the later per-cube code. The earlier shared draw cannot be replayed. Convert the decimal strings to integers before restoring each state. Enumerate finite annulus pixels in row-major order, permute their indices and take the first 300 eligible centres. For a beam major axis of R pixels, apply the pixel mask above to a square of half-width floor(2R) pixels about each centre. Fit the elliptical beam at the header position angle plus a constant by least squares inside radius R. Use 1.4826 × MAD of the fitted amplitudes as the error. The offline check uses the saved errors.

## Corrections

No corrections to date.
