---
id: vlass-j160907-2323-radio-flare
name: "VLASS J160907.57+232309.1"
short_description: "VLASS tracked a candidate 3 GHz flare. ASKAP RACS detected emission in three bands within 1.31″ of the VLASS position."
claim: >-
  VLASS recorded a candidate nuclear radio flare at 3 GHz, with brightness rising from
  0.807 to 3.395 mJy/beam between 2020 and 2023 and falling to 2.012 mJy/beam in 2025,
  and ASKAP RACS independently detected emission in three bands within 1.31″ of the
  VLASS position in 2021–2022.
claim_type: new discovery
status: candidate
kind: nuclear-radio-transient-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-16"
viewer: data-plot
images:
  cutout: null
  survey: auto
  fov_arcsec: 30
coords:
  ra_deg: 242.281553
  dec_deg: 23.385849
  epoch_mjd: null
identifiers:
  - "VLASS J160907.57+232309.1"
  - "SDSS J160907.57+232309.1"
  - "WISEA J160907.56+232309.1"
  - "RACS_1559+23_774"
  - "RACS_1559+23_537"
  - "RACS_1618+25_4249"
summary_rows:
  - label: "VLASS at 3 GHz"
    value: "0.807 → 3.395 → 2.012 mJy/beam"
    dim: "July 2020, January 2023 and August 2025"
  - label: "ASKAP RACS"
    value: "Three detections within 1.31″"
    dim: "Mid, high and low2 catalogue peaks between the 2020 and 2023 VLASS visits"
  - label: "Candidate host"
    value: "SDSS J160907.57+232309.1"
    dim: "0.09″ from the radio position, photometric redshift 0.105 ± 0.028"
viewer_data:
  export_pill: "VLASS measured a rise and fall in brightness at 3 GHz, and ASKAP RACS detected emission within 1.31″ of the VLASS position."
  plot:
    mode: timeseries
    title: "Radio detections near the centre of SDSS J160907.57+232309.1"
    x_label: "Observation start (MJD, UTC)"
    y_label: "Brightness (mJy/beam)"
    invert_y: false
    y_min: 0
    series:
      - label: "VLASS 3000 MHz · fixed position"
        color: "#234169"
        style: line+points
        points:
          - [59046.18534, 0.807, 0.152]
          - [59960.59185, 3.395, 0.189]
          - [60915.09917, 2.012, 0.129]
      - label: "ASKAP RACS-mid 1367.5 MHz · peak"
        color: "#008877"
        style: points
        points:
          - [59218.04880, 1.533, 0.180]
      - label: "ASKAP RACS-high 1655.5 MHz · peak"
        color: "#c05b13"
        style: points
        points:
          - [59581.09464, 3.443, 0.402]
      - label: "ASKAP RACS-low2 887.5 MHz · peak"
        color: "#934c98"
        style: points
        points:
          - [59663.82736, 1.918, 0.301]
reproduce:
  command: "python3 -I -B findings/code/vlass-j160907-2323-radio-flare/verify.py"
  files:
    - path: findings/code/vlass-j160907-2323-radio-flare/verify.py
      label: "Photometry, shape fits, catalogue matches and viewer checks"
    - path: findings/code/vlass-j160907-2323-radio-flare/measurements.json
      label: "Image identifiers, checksums, derived measurements and catalogue data"
    - path: findings/code/vlass-j160907-2323-radio-flare/searches.json
      label: "Archive queries and dated search records"
    - path: findings/code/vlass-j160907-2323-radio-flare/literature.json
      label: "Literature search counts, exclusions and nearest extracted pairs by arXiv ID"
    - path: findings/code/vlass-j160907-2323-radio-flare/gordon.csv
      label: "Positions from Gordon et al., Table 1, Zenodo 18010746"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I tile T16t22.J160853+233000, epochs 1.1, 2.1, 3.1 and 4.1.
    CASDA AS110 RACS catalogues and ObsCore. Exact cones and selected products are in searches.json and measurements.json.
credit:
  observed_by: "NRAO Karl G. Jansky Very Large Array (VLASS, FIRST and NVSS), CSIRO ASKAP (Rapid ASKAP Continuum Survey), SDSS and WISE"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS and ASKAP RACS, with FIRST and NVSS limits and SDSS DR19 host photometry"
  release: "CADC VLASS Quick Look 1.1–4.1, CASDA AS110 RACS DR1, mid and high v01, low2 v02, NASA SkyView, HEASARC, NED, SDSS DR19 and GLADE+ via VizieR"
  usage_rules: >-
    The image measurements are derived quantities. The archive images remain with their providers.
    The National Radio Astronomy Observatory is a facility of the National Science Foundation
    operated under cooperative agreement by Associated Universities, Inc. We used the Canadian Astronomy
    Data Centre and NASA SkyView at Goddard. The FIRST and NVSS image notices credit the University of
    California and Associated Universities, Inc., respectively (1994), and specify scholarly,
    educational and private noncommercial reproduction.
    We acknowledge the Wajarri Yamaji People as Traditional Owners and native title holders of
    Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.
    CSIRO operates ASKAP as part of the Australia Telescope National Facility and provides CASDA.
    ASKAP uses Pawsey computing resources. We acknowledge the Australian Government, NCRIS,
    Western Australia and the Science and Industry Endowment Fund for their support.
    Gordon, Ferguson, Martinez and Hooper's Table 1 (doi:10.5281/zenodo.18010746) is licensed under
    CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). We extracted RA and Dec as CSV.
    Other survey and catalogue rights remain with the respective providers.
known_check:
  date: "2026-12-16"
  sources:
    - >-
      On 2026-12-16 Eastern, name and 60″ position scans of Skydex main at ead37438 and 5d037536 found no match.
      We checked the findings files against their Git hashes, including the tables added between revisions.
      GitHub searches of open and closed PR titles, bodies and comments used the J-names, short forms,
      decimal coordinates and all three RACS identifiers. The only broad hit, closed PR 250,
      concerns a different Gaia source. These searches did not cover unmerged file contents.
    - >-
      On 2026-12-16, arXiv metadata and Zenodo searches for the J-names, RACS identifiers and decimal
      coordinates returned zero. Zenodo timed out before a successful retry. OpenAlex returned HTTP 429.
      Web searches found no earlier variability report. SIMBAD CfA returned no object within 10″,
      NED returned the same two references, and TNS returned no object within 10″ while recovering
      AT2022lri in the control cone. ExoFOP-TESS returned no TIC object for the coordinate string
      (https://exofop.ipac.caltech.edu/tess/target.php?id=242.281553%20%2B23.385849).
      No TESS target or observing notes were used.
      The refresh queries and results are in searches.json. We did not repeat the ADS queries.
    - >-
      The 2026-12-16 checker recovered the same offset Gaia, ZTF and NED sources listed below.
      VSX returned HTTP 404 and then zero within 20″ on retry. The first two Gaia DR4 exoplanet queries
      timed out. Gaia DR3 and DR3/DR4 orbit checks succeeded initially and timed out on repeat.
      A later run recovered the Gaia DR3 source and found no DR3 orbit. SIMBAD returned HTTP 404
      and the DR4 orbit and exoplanet queries timed out. Separate retries returned zero for SIMBAD
      within 30″ and DR4 exoplanets within 15″. Both orbit queries timed out on that retry.
    - >-
      The original checks below date to 2026-12-15 Eastern unless otherwise indicated.
      Skydex findings on GitHub main at a87bb447, da93cc8b and ae24c3b3, including follow-ups and
      text tables, gave no name or 60″ positional match at the listed coordinates. Searched J160907.5…+2323,
      J160907+2323, J1609+2323, sexagesimal equivalents and the listed RACS IDs. Checked numeric front matter
      and nearby decimal pairs in text. The scan excludes images, PDFs, unmerged PRs and unrecognized formats.
    - >-
      An earlier scan of 1,392 Skydex coordinates found zero matches and zero near matches among
      129 blind positions. It recovered the control AT2018cqh at 0.1″. The blind search recovered
      Sharma et al.'s VTJ0341−0500 (arXiv 2506.04522) and found no match within 3″ against
      275 earlier rows. The PS1 DR2 mean 5″ query returned five rows for J140953, but 23 of 129
      blind queries returned empty HTTP 200 bodies. The control summary leaves this target's PS1 status unspecified.
    - >-
      The reported name search across 24 papers found no match. The available numerical extracts gave
      no match within 60″. The 2026-12-16 recheck excluded 18 pairs from 2203.01461 and 2506.12729
      because they were Anderson–Darling probabilities or model fit values. These pairs provide no
      positional coverage. The remaining extracts include partial tables and incidental numbers.
      literature.json records the counts, exclusions and nearest retained pairs, without names.
      A web search for the Gordon et al. VLASS catalogue (arXiv 2508.00976) located Zenodo 18010746.
      The complete Table 1 gave no match within 60″ among 4,124 positions.
    - >-
      Saved NASA ADS searches returned zero for full:"J160907.57+232309", full:"J160907+2323",
      full:"J1609+2323" AND (radio OR transient), and full:"WISEA J160907.56+232309.1".
      object:"SDSS J160907.57+232309.1" failed with an HTTP error. The saved ADS title check
      for both NED references found no variability report. Saved Zenodo searches for J160907 and J1609+2323 returned zero.
    - >-
      arXiv metadata search for J160907.57+232309.1, J160907.56+232309.1, J160907+2323 or J1609+2323
      returned zero. OpenAlex returned HTTP 429 for each exact phrase. Web searches on the J-names, the coordinate
      fragments 160907.5 and 232309 on arXiv, and the RACS IDs with radio or transient terms found no report.
      searches.json records the query strings.
    - >-
      The saved TNS 10″ search returned zero for the target and recovered AT2022lri.
      The shared run recovered from 64 HTTP 429 responses on retry.
      SIMBAD CDS returned HTTP 404 during a service test at a different position.
      At the radio position the CfA mirror returned no object,
      alias or reference within 10″. NED TAP and the 10″ NED cone found WISEA J160907.56+232309.1.
      CrossidsOfObject links the SDSS name. Obsolete NED reference routes returned HTTP 404 and 503.
      ReferencesOfObject gives the AllWISE supplement
      (2013wise.rept....1C) and SDSS DR6 (2007SDSS6.C...0000:).
    - >-
      Archive cones used 242.28155°, +23.385849°. Initial local request errors for SIMBAD, NED, CASDA ObsCore
      and DR1 were retried. CADC and CASDA 10″ footprint queries recovered the VLASS tile and RACS products.
      CASDA image-only queries missed the cubes. AS110 mid, high and low2 each returned one component within 30″.
      DR1 returned two rows within 10′, neither within 15″. HEASARC FIRST and NVSS rejected CSV.
      VOTable retries over 10′ found no entry within 10″ of the target or the J140953 control in either catalogue.
      In earlier service tests the direct FIRST cutout timed out
      and the NVSS cutout returned HTTP 500. SkyView supplied both target fields.
    - >-
      SDSS DR19 primary galaxies within 30″ of the VLASS position and VizieR VII/291/gladep within 3″ of the
      nearest galaxy returned a photometric host candidate. No spectroscopic redshift in the SDSS join.
    - >-
      Skydex checker and direct cone checks at the listed position found Gaia DR3 1206639931889273216
      at 11.6″ and a single ALeRCE alert for ZTF22aahtuge at 11.2″ (15″ searches). Both are offset from
      the compact VLASS source. NED returned the same galaxy in 6″ and 15″ cones, plus the star WISEA J160908.34+232313.2
      at 11.4″ in the wider cone. SIMBAD and the NASA
      Exoplanet Archive returned no matches within 30″, Gaia DR4 black hole candidates none within
      20″, Gaia DR3/DR4 orbital solutions and DR4 exoplanet candidates none within 15″. VSX returned no matches
      within 20″ initially, HTTP 404 on a repeat and a reported zero on the final run. The checker skipped
      SkyBoT for a stationary target and its automated literature search for lack of a supported identifier.
  result: >-
    The galaxy and the radio catalogue components are known. The completed searches found no earlier report of
    this rise and fade. Coverage is incomplete, including the failed queries and papers with partial tables.
reported_to: "not yet"
---

## Evidence

VLASS measured a rise in 3 GHz brightness from 0.807 ± 0.152 mJy/beam in July 2020 to 3.395 ± 0.189 mJy/beam in January 2023. By August 2025 the brightness had fallen to 2.012 ± 0.129 mJy/beam.

Between the 2020 and 2023 VLASS observations, ASKAP RACS independently detected radio emission at 1367.5, 1655.5 and 887.5 MHz. All three catalogue positions lie within 1.31″ of the VLASS position.

The VLASS position lies 0.09″ from the centre of SDSS J160907.57+232309.1. In the two brightest VLASS images, the centroids of elliptical Gaussian fits lie 0.03″ and 0.08″ from the sampling position. The fitted widths of 2.57″ × 2.12″ and 2.53″ × 2.23″ are close to the respective restoring beams. In each of the four images, the brightest pixel in the surrounding 4″–12″ annulus was below four times the local noise.

## Measured

The table lists detections by UTC observation start date. For VLASS, we used bilinear interpolation at the same fractional pixel position on the 2017 reference grid and estimated the noise locally. For ASKAP RACS, we used the catalogue component peaks and their reported errors. We calculated the offsets from 242.281553°, +23.385849° (ICRS) using the catalogue RA and original declination.

| Date | Survey | MHz | mJy/beam | Beam FWHM (″) | Offset (″) |
|---|---|---:|---:|---:|---:|
| 2020-07-16 | VLASS 2.1 | 3000 | 0.807 ± 0.152 | 2.350 × 2.252 | fixed |
| 2021-01-04 | RACS-mid | 1367.5 | 1.533 ± 0.180 | 21.2 × 10.7 | 1.22 |
| 2022-01-02 | RACS-high | 1655.5 | 3.443 ± 0.402 | 18.6 × 7.1 | 0.95 |
| 2022-03-25 | RACS-low2 | 887.5 | 1.918 ± 0.301 | 32.6 × 17.1 | 1.30 |
| 2023-01-16 | VLASS 3.1 | 3000 | 3.395 ± 0.189 | 2.722 × 2.190 | fixed |
| 2025-08-28 | VLASS 4.1 | 3000 | 2.012 ± 0.129 | 2.617 × 2.270 | fixed |

The VLASS dates come from DATE-OBS. The RACS dates are the CASDA start times for the matching native-resolution field cubes. With the corrected catalogue declinations, the offsets are 1.13″, 0.84″ and 1.16″ in table order.

**Control source J140953.** The VLASS observation dates matched the earlier record for 2017-10-01, 2020-09-17, 2023-01-22 and 2025-10-26. All three RACS detection dates matched the archived cutout dates. RACS-mid measured 2.350 ± 0.249 mJy/beam on 2020-12-31, RACS-high measured 2.926 ± 0.349 mJy/beam on 2022-01-03 and RACS-low2 measured 2.011 ± 0.249 mJy/beam on 2022-03-23.

## Inferred

At the fixed sampling position, the 3 GHz brightness per beam rose by a factor of 4.21 ± 0.83 from 2020 to 2023 and fell by (41 ± 5)% from 2023 to 2025. The corresponding changes were +2.588 ± 0.243 and −1.383 ± 0.229 mJy/beam. We calculated the errors by propagating independent local noise to first order.

The alignment favours a nuclear flare in SDSS J160907.57+232309.1. SDSS DR19 gives a photometric redshift of 0.105 ± 0.028. The nearby GLADE+ entry lists a CMB-frame redshift of 0.11686.

## Confidence

**VLASS variability.** The strongest evidence for variability comes from the changes within VLASS. With local noise alone, the rise and decline have significances of 10.65σ and 6.03σ. Adding an illustrative independent 10% flux-scale error per epoch reduces them to 6.08σ and 3.03σ. No field stability test validates the assumed 10%.

Both comparisons use the 2023 measurement. The 2020 sample is just above threshold at 5.30 times the local noise. We selected the position in a search for changes, so the quoted significances are local and include no trials correction.

After selecting the source, we repeated both VLASS comparisons at integer pixel shifts beyond 12″ that kept all four interpolation pixels inside each image cutout. For each comparison, 0 of 3,655 shifts reached 5σ in absolute value. The largest absolute contrasts were 3.10σ for the rise and 3.69σ for the decline. The shifts are correlated and cannot calibrate the survey false-alarm rate.

**Imaging uncertainties.** Beam shape, image reconstruction and astrometric alignment can affect the brightness measured at a fixed position. In the later images, the same sky coordinates project up to 0.13 pixel from the reference position. Residual gain changes or sidelobes could mimic variability. A gain or imaging artifact that accounts for the changes would rule out intrinsic variability as their explanation.

**ASKAP detections.** ASKAP independently supports the presence of a radio source. The observations differ in frequency and date. The RACS measurements alone establish neither the rise nor a simultaneous spectrum. Even the similar RACS-high and 2023 VLASS measurements are 379 days apart.

The RACS-high beam covers 22 times the area of the 2023 VLASS beam. The RACS-high catalogue flags the source as unresolved despite a fitted deconvolved major axis of 9.99″. Extended emission or a blend could contribute. Source confusion makes the association of the ASKAP peaks with the compact VLASS source uncertain. Another emitter could dominate any of the catalogue peaks. The VLASS contrasts are independent of which source dominates each ASKAP beam.

**Host association.** The offsets are angular separations measured without a new astrometric registration. A second SDSS galaxy lies 1.71″ from the VLASS position. RACS-mid lies closer to that galaxy than to the proposed host (0.88″ versus 1.27″, or 0.67″ versus 1.15″ with corrected declination). Both galaxies lie inside the beam. ASKAP cannot locate the variable component in either galaxy.

**Interpretation.** The host and classification remain uncertain. The distance estimate is photometric. A blend or an unrelated background source remains possible. An off-nuclear radio supernova or a jet knot could mimic nuclear activity. Variability of an active galactic nucleus, including a jet flare, and a tidal disruption event remain viable explanations. Scintillation could contribute. The observing cadence leaves the onset and true maximum unknown.

## Left out

**Detection threshold.** The graph includes detections at or above five times the local VLASS noise or five times the RACS catalogue peak error. On 2017-09-25 the VLASS sample at the fixed position was 2.49σ. The 5σ sensitivity limit of 0.571 mJy/beam allows fainter persistent emission.

**RACS-low1.** The catalogue contains no component within 15″. The two neighbours within 10′ give a median noise of 0.4265 mJy/beam and a nominal 5σ sensitivity limit of 2.1325 mJy/beam, above the later low2 peak. We have no forced low1 measurement. The limit provides no evidence for a rise at 887.5 MHz.

The field containing those neighbours was observed on 2020-05-01. The intersecting low1 footprints span 2019-04-22 to 2020-05-01. Their weights at this position are unknown, so the overlapping 25″ mosaics have no unique effective date. We excluded other overlapping fields and smoothed copies.

**Other ASKAP observations.** For four 2024 observations (SB56535, SB57085, SB68903 and SB69434), we examined only component-catalogue metadata. SB56535 has quality `UNCERTAIN`. SB68903 and SB69434 lack `em_min`. We made no target measurement for any of the four. The metadata alone establish neither a nondetection nor a sensitivity limit.

**FIRST and NVSS.** The resampled SkyView images give approximate 5σ sensitivity limits of 0.624 and 2.215 mJy/beam at 1.4 GHz for FIRST and NVSS, respectively. We applied no bias correction and could not assign a unique observation date to either image. These thresholds do not strictly bound the source brightness.

**Analysis limits.** We applied no further primary-beam correction to the Quick Look images and did not reimage the visibilities or derive integrated fluxes. We excluded the trial spectral indices and extrapolations because the epochs and beam sizes differ. Variability and blended emission could each mimic a spectral slope. We inferred no luminosity, event rate or chance-alignment probability.

**Control limits.** The low1 footprints cover J140953, but the catalogue had no neighbours within 10′. This coverage gap precludes a control limit. Neither FIRST nor NVSS had a catalogue match within 10″ of J140953. Empty PS1 replies provide no evidence against an optical counterpart. The control recoveries do not calibrate the survey false-alarm rate.

## Open questions

Does the variable component coincide with the SDSS nucleus? Use compact field sources to register the 2023 and 2025 VLASS images to the SDSS frame. Match the beams and fit the 2023 minus 2025 difference image. Include registration scatter and optical position errors in the 99% two-dimensional confidence ellipse for the difference centroid. If the SDSS nucleus falls outside that ellipse, the result would disfavour the nuclear interpretation.

## Reproduce

From the repository root run `python3 -I -B findings/code/vlass-j160907-2323-radio-flare/verify.py` with Python 3.10 or later. The standard-library script checks the table and plot, dates, catalogue matches, offsets, brightness ratios and local contrasts offline. It uses two horizontally interpolated values per VLASS epoch, stored median absolute deviations, annular maxima and fit results. It checks the nearest retained pairs from the dated literature search and all 4,124 positions in [Gordon et al.](https://arxiv.org/abs/2508.00976), [Table 1](https://zenodo.org/records/18010746). It does not repeat the full literature search.

Append `--fetch` to repeat the pixel measurements in memory, or `--archive-dir DIR` for local copies with their original VLASS filenames and the SkyView responses saved as `FIRST.fits` and `NVSS.fits`. The CADC queries in `searches.json` select the [VLASS Quick Look](https://science.nrao.edu/vlass/vlass-data/basic-data-products) planes for T16t22.J160853+233000. Epochs 2.1 and 3.1 also have continuum images with the same start times. The verifier selects the four `.quicklook` products and their Stokes I `.I.iter1.image.pbcor.tt0.subim.fits` files by ID, resolution, URL and SHA-256 in `measurements.json`.

Project the unrounded ICRS position in `position_and_stamps` through the 1.1 FITS celestial WCS (RA/Dec SIN projection). Subtract one from the FITS pixel coordinates to get zero-based (x, y) = (1673.017293, 1449.145194). Use that fixed grid position in every epoch. Read 65 × 65 pixels centred on (1673, 1449) at 1″ per pixel, with x increasing along columns and y along rows. Multiply Jy/beam by 1000 in binary32, round to binary16 and check the combined little-endian row-major hash in epoch order.

Interpolate bilinearly at (32.017293, 32.145194) in each crop. Use 1.4826 times the median absolute deviation beyond 12″ for noise and fit a Gaussian plus a constant to the central 11 × 11 pixels. For the off-source check, shift that fractional position by the same integer offset in each epoch and divide each difference by the two local noise estimates added in quadrature. The offline script checks the shift count and the two recorded extrema. Image verification repeats the full scan.

For FIRST and NVSS, the script checks the SkyView primary-array hashes and applies the same noise estimator at radii of 12–48 pixels. The AS110 catalogue fields match native cubes by product name, frequency and beam.

Survey references include the RACS [low1](https://arxiv.org/abs/2109.00956), [mid](https://arxiv.org/abs/2311.12369), [high](https://arxiv.org/abs/2501.04978) and [low2](https://arxiv.org/abs/2606.16182) releases, [SDSS DR19](https://doi.org/10.3847/1538-4365/ae4697) and [GLADE+](https://arxiv.org/abs/2110.06184) via CDS VizieR. The older images come from FIRST (Becker et al. 1995) and NVSS (Condon et al. 1998) via [NASA SkyView](https://skyview.gsfc.nasa.gov/current/help/faq.html).

## Corrections

None.
