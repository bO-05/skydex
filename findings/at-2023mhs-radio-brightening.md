---
id: at-2023mhs-radio-brightening
name: Candidate radio brightening near AT 2023mhs
short_description: "VLASS measured radio brightening near AT 2023mhs about a year after the optical flare. ASKAP also detected the source."
claim: >-
  VLASS measured an increase in 3 GHz brightness near AT 2023mhs from −0.019 ± 0.126 mJy/beam
  in October 2021 to 2.104 ± 0.127 mJy/beam in July 2024. At the same position, ASKAP independently
  detected 2.866 ± 0.230 mJy at 1367.49 MHz in November 2024.
claim_type: link
kind: radio-brightening-candidate
status: candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 205.81516
  dec_deg: 19.25020
  epoch_mjd: null
identifiers:
  - AT 2023mhs
  - TDE 2023mhs
  - ZTF23aaqdjhi
  - ATLAS23njv
  - SDSS J134315.65+191500.9
  - WISEA J134315.65+191500.9
summary_rows:
  - label: VLASS · 3 GHz
    value: "2.104 ± 0.127 mJy/beam"
    dim: "2024-07-04, 361 days after the brightest sampled ZTF g alert"
  - label: ASKAP · 1367.49 MHz
    value: "2.866 ± 0.230 mJy"
    dim: "2024-11-22, fixed-position beam fit"
  - label: VLASS change since 2021
    value: "+2.124 ± 0.179 mJy/beam"
    dim: "Errors reflect local image noise alone."
viewer_data:
  plot:
    mode: timeseries
    title: "Radio measurements near AT 2023mhs"
    x_label: "Days from brightest ZTF g alert (2023-07-09)"
    y_label: "VLASS (mJy/beam) or ASKAP point source (mJy)"
    y_ref: 0
    invert_y: false
    series:
      - label: "VLASS · 3 GHz"
        color: "#2365b8"
        style: points
        points:
          - [-1560, 0.08874, 0.13214]
          - [-637, -0.01950, 0.12568]
          - [361, 2.10433, 0.12707]
      - label: "ASKAP · 1367.49 MHz"
        color: "#cd5725"
        style: points
        points:
          - [502, 2.86570, 0.22959]
reproduce:
  command: "python3 -I -B findings/code/at-2023mhs-radio-brightening/verify.py"
  files:
    - path: findings/code/at-2023mhs-radio-brightening/verify.py
      label: Offline calculations and consistency checks
    - path: findings/code/at-2023mhs-radio-brightening/inputs.json
      label: Image hashes, positions, alert photometry, catalogue checks and comparison measurements
    - path: findings/code/at-2023mhs-radio-brightening/photometry.json
      label: Weighted contributions, fit statistics, offsets and blank fits
    - path: findings/code/at-2023mhs-radio-brightening/measure.py
      label: Optional remeasurement from the archive images
  data_inputs: >-
    CADC VLASS Quick Look T15t19.J134448+193000 and CASDA AS110 cube 544984.
    The Reproduce section gives the image and catalogue queries.
credit:
  observed_by: >-
    NRAO Karl G. Jansky Very Large Array (VLASS via CADC), CSIRO ASKAP (RACS via CASDA),
    ZTF at Palomar via ALeRCE and SDSS. Sollerman reported the optical discovery for ZTF
    (2023TNSTR1555....1S). Wise et al. described the rise in AstroNote 2023TNSAN.197....1W.
    Sollerman et al. (ZTF, 2023TNSCR1730....1S) and Newsome et al. (Global SN Project,
    2023TNSCR1754....1N) reported the classifications.
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS Quick Look and ASKAP RACS"
  release: >-
    VLASS 1.2, 2.2 and 3.2 (Lacy et al. 2020), RACS-mid2 Stokes I and earlier RACS catalogues
    (McConnell et al. 2020, Hale et al. 2021), and SDSS DR18. ZTF alerts from the Samuel Oschin
    Telescope at Palomar (NSF AST-1440341 and AST-2034437, Bellm et al. 2019, Masci et al. 2019)
    came through ALeRCE (Förster et al. 2021).
    NRAO is a facility of the National Science Foundation operated under cooperative agreement
    by Associated Universities, Inc. ASKAP is part of the Australia Telescope National Facility.
    We acknowledge the Wajarri Yamaji People as the Traditional Owners and native title holders of
    Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.
  usage_rules: >-
    In addition to derived radio photometry, fit statistics and catalogue values, inputs.json includes
    four fields from each of nine positive ZTF23aaqdjhi alerts via ALeRCE. Survey and archive terms
    apply to the extracts. No separate redistribution licence is asserted. Retrieve images from CADC
    and the CSIRO ASKAP Science Data Archive (CASDA) under their respective terms.
    The live Legacy Surveys cutout (Dey et al. 2019) supplies sky context.
known_check:
  date: "2026-12-15"
  sources:
    - >-
      Skydex macrogrants/skydex main 3e31ebf2, refreshed at 68d7caad, 00102b48 and d5fa64aa.
      Searched tracked findings, follow-ups and supporting text for 2023mhs, ZTF23aaqdjhi,
      ATLAS23njv, J134315.6x+19150x, J1343+1915, GLADE+ 2444194 and sexagesimal variants.
      ZTF23aadjahi was a search variant only. No name hit or coordinate match within 60 arcsec of
      205.81516 +19.25020 deg. The scan paired nearby decimal values in either order within 512 bytes.
      Apparent pairs in supernova template grids were model parameters. This can miss unusual formats and widely
      separated columns. Unmerged submissions were outside the scan.
    - >-
      Skydex checker at the radio position on 2026-12-15. SIMBAD (30″) and NED (6″, then 15″) identify
      the host and optical event. ALeRCE (15″) returns ZTF23aaqdjhi. Gaia DR3 (15″) includes
      1248367055293264512. No matching Gaia DR3/DR4 NSS orbit or DR4 exoplanet within 15″,
      DR4 black-hole candidate or VSX variable within 20″, or NASA Exoplanet Archive planet within 30″.
      OpenAlex exact phrase "AT 2023mhs" returned HTTP 429. This extragalactic search has no TESS target.
    - >-
      TNS object 2023mhs and WISeREP query "23514 2023mhs" identify ZTF23aaqdjhi and ATLAS23njv
      with WISeREP object 23514. The web reader could not open the TNS object page directly.
      Separate retrieval recovered Sollerman's discovery report 1555. The search for "2023mhs"
      "AstroNote" 197 ZTF ATLAS23njv discovery TNS found Wise et al. (2023TNSAN.197....1W).
      ZTF classified it as SN II (1730) and the Global SN Project later as a TDE (1754).
      No radio detection in these reports. The ALeRCE light curve for ZTF23aaqdjhi supplied the optical timing.
    - >-
      Web queries '"2023mhs" radio VLASS ASKAP GHz tidal disruption event', '"AT2023mhs" radio detection VLA OR MeerKAT OR RACS',
      '"ZTF23aaqdjhi" radio OR VLASS OR GHz', '"J134315.65+191500.9" radio transient', '"ATLAS23njv" radio transient VLA',
      '"2023mhs" "radio" site:arxiv.org GHz detection TDE radio emission', '"2023mhs" radio site:astronomerstelegram.org'
      and '"2023mhs" "radio" VLASS VLA ASKAP delayed radio TDE detection ZTF23aaqdjhi'
      returned optical records and sample studies, with no matching radio report in the results examined.
      Wichern et al. (2026, A&A 705, A250), section 4.3.3, names other events as radio sources.
      Its table marks delayed X-rays and lists radio coverage as unknown for AT 2023mhs.
    - >-
      arXiv full-text relevance searches '"AT 2023mhs" VLASS ASKAP late radio detection' and
      '"AT2023mhs" VLA radio TDE' surfaced other transients in the results inspected.
      Metadata query Q used quoted terms 2023mhs OR AT2023mhs OR ZTF23aaqdjhi OR ATLAS23njv OR
      J134315.65+191500.9 OR "205.81516 19.25020". arXiv API all-fields Q returned no records,
      with a successful AT2018hyz control. OpenAlex Q and control both failed with HTTP 429.
    - >-
      Zenodo records Q timed out, and the quoted AT2018hyz control gave HTTP 400.
      The unquoted OR of the first four identifiers timed out. A narrower 2023mhs search returned no records,
      and unquoted AT2018hyz returned records. The failed searches remain inconclusive.
    - >-
      CADC VLASS calibration level 2 point query and CASDA RACS cones at the stated coordinates
      returned the observations below. The initial low2 timeout cleared on retry.
      Earlier SDSS DR18 spectroscopy within 3 arcsec of the adopted galaxy position (2026-12-14) identifies
      a star-forming galaxy. The earlier sample cross-match summary lacks the underlying source lists,
      so it supplies no independent exclusion.
    - >-
      Historical ADS full-text search on 2026-12-14 (author-reported, unverified) used AT2023mhs,
      AT 2023mhs, TDE 2023mhs, ZTF23aaqdjhi, galaxy J-names and coordinate wildcards.
      The reported radio controls recovered AT2018hyz and SN 2014C. No outcome survives for
      J190132.9+145808. The results file is missing. Historical totals do not inform the novelty
      assessment. No new ADS search.
  result: >-
    AT 2023mhs is known optically. The successful checks through 2026-12-15 located no earlier report
    of the specific radio brightening. Literature and catalogue coverage is incomplete.
reported_to: "not yet"
---

## Evidence

VLASS measured **2.104 ± 0.127 mJy/beam at 3 GHz** on 2024-07-04 (local S/N 16.56).
Both earlier VLASS measurements were consistent with noise.
ASKAP independently detected **2.866 ± 0.230 mJy at 1367.49 MHz** at the same position
on 2024-11-22 (local S/N 12.48).

The radio search position lies 0.30″ from the adopted position of SDSS J134315.65+191500.9 and 0.63″ from the
[ZTF position reported to TNS](https://www.wis-tns.org/object/2023mhs).
Within fixed apertures, the fitted beam centres lie 0.24″ (VLASS) and 0.844″ (ASKAP) from the search
position. At the fixed optical position, VLASS gives 2.195 mJy/beam and ASKAP gives 2.923 mJy.

## Measured

All measurements in the table use the radio search position (ICRS 205.81516°, +19.25020°).
Days count UTC calendar dates from the brightest sampled ZTF g difference-flux alert,
15.826 ± 0.043 mag on 2023-07-09. The nine positive alerts for
[ZTF23aaqdjhi](https://api.alerce.online/ztf/v1/objects/ZTF23aaqdjhi/lightcurve)
include seven g measurements.

| Date | Days | Survey | Beam FWHM | Forced measurement | Local S/N |
|---|---:|---|---|---:|---:|
| 2019-04-01 | −1560 | VLASS 3 GHz | 3.70″ × 2.21″ | 0.089 ± 0.132 mJy/beam | 0.67 |
| 2021-10-10 | −637 | VLASS 3 GHz | 3.08″ × 2.20″ | −0.019 ± 0.126 mJy/beam | −0.16 |
| 2024-07-04 | +361 | VLASS 3 GHz | 2.58″ × 2.12″ | 2.104 ± 0.127 mJy/beam | 16.56 |
| 2024-11-22 | +502 | ASKAP RACS-mid2 | 11.30″ × 8.40″ | 2.866 ± 0.230 mJy | 12.48 |

For VLASS, we used bilinear interpolation on each image's own sky grid. We estimated local noise as
1.4826 times the median absolute deviation (MAD) of pixel values 60–180″ from the search position.

For ASKAP, we fitted the restoring beam plus a constant within one major-axis FWHM. The error is
1.4826 times the MAD of 300 comparison fits in the same angular annulus. None of the comparison
fits reached 5σ in absolute amplitude (0/300).

For each centroid fit, we fixed the aperture radius at 1.5 major-axis FWHM and allowed the centre
to move up to one major-axis FWHM from the search position. We centred the host catalogue queries
on the adopted galaxy coordinates.

Earlier ASKAP catalogues contain no component within 15″. Five times the median component noise within 10′ gives
approximate point-source thresholds of 1.305 mJy (low1), 0.9125 mJy (low2), 1.054 mJy (mid) and 0.902 mJy (high).
The 2024 ASKAP amplitude is 2.72 times the 2021-01-03 RACS-mid threshold at 1367.5 MHz.

## Inferred

Assuming independent local noise, the VLASS brightness increased by 2.124 ± 0.179 mJy/beam from 2021 to 2024.
A steady compact source at the 2024 level would be difficult to reconcile with the earlier visits in both bands.

At the SDSS host redshift of 0.048199, dividing the observed intervals by 1 + z places the VLASS and
ASKAP detections about 344 and 479 rest-frame days after the ZTF reference date, respectively.

## Confidence

The radio brightening is well supported. Its association with the tidal disruption event remains tentative.
The surveys have different beams, and registration errors or blended host emission could affect the
positional association.
A variable active nucleus, a radio supernova or a chance background source could account for the brightening.
Scintillation could also modulate a sufficiently compact source.

The VLASS search selected the position. Neither local S/N accounts for survey trials. The ASKAP comparison
apertures overlap, and we rejected windows containing invalid pixels or pixels whose absolute values
exceeded four times the annular noise. These choices preclude estimating a survey false-alarm rate from
the comparison count. The earlier ASKAP catalogue thresholds describe sensitivity and set no lower bound
on the brightening.

The quoted errors exclude calibration and beam systematics. As an illustration, adding an independent
10% flux-scale error per VLASS epoch in quadrature reduces the 2021–2024 contrast from 11.9σ to 7.7σ.
Point sampling can understate the peak of a compact source. Sidelobes or deconvolution residuals in the
VLASS Quick Look image could affect the July measurement. ASKAP establishes emission in November at a
different frequency and resolution. It cannot validate the July image.

The [TNS reports](https://www.wis-tns.org/object/2023mhs) record the initial ZTF SN II classification by Sollerman
et al. and the later TDE classification by Newsome et al. [Wichern et al.](https://doi.org/10.1051/0004-6361/202556270)
discuss delayed X-rays. The radio observations leave the onset unconstrained between visits, so we cannot
infer whether the radio and X-ray emission began simultaneously. The sampled optical maximum may also
differ from the true peak.

For a steady, unresolved source on comparable flux scales, the fixed-position measurements give an
apparent spectral index α ≈ −0.39 ± 0.13 (Sν ∝ ν^α). The uncertainty propagates independent local
errors alone. Using the 3 × 3 VLASS maximum of 2.387 mJy/beam gives −0.23. Selecting the maximum favours
upward noise excursions. The difference shows how the choice of photometry affects the estimate and
provides no error range.

Neither estimate measures a simultaneous spectrum. Absorption, differing beams and variability over
the 141-day gap complicate interpretation. The observations do not establish an outflow, launch date or energy.

## Left out

The plot includes all four forced measurements at the radio position. It omits catalogue thresholds because
they represent limits. The table uses the full images throughout.

Earlier VLASS stamp estimates of 0.088 ± 0.131, −0.034 ± 0.120 and 2.160 ± 0.130 mJy/beam used a common
grid position and a different noise region. The original stamp transforms and the earlier VLASS
off-centre comparison counts are unavailable.
The earlier VLASS Gaussian offset of 0.76″ (author-reported, unverified) used a rounded pixel origin.

The older ASKAP moving-aperture fit gave a 0.892″ offset, compared with 0.844″ in the current fixed aperture.
The older ASKAP noise draw gave 0.209 mJy (13.74σ), and the reproducible per-image draw gives 0.230 mJy.
Both describe the same observation.

Two earlier VLASS field checks are author-reported, unverified because the outputs are missing.
Four compact neighbours suggested the 2024 flux scale was about 8% low. A search of the tile found
no peak ≥10 mJy/beam within 30′. We applied no correction from these checks. The 10% illustration
in Confidence is independent of them.

Possible pre-flare LoTSS DR3 emission at 144 MHz is author-reported, unverified. The reported values
were 0.23 ± 0.08 mJy/beam at 6″ resolution and 0.60 ± 0.12 mJy/beam at 20″. The missing log leaves
unclear whether these refer to the central pixel or the selected 3 × 3 maximum. The larger beams can
include diffuse emission, and the spectrum of any compact component is unknown. These data cannot
establish its GHz baseline, so we made no host subtraction.

We also excluded the reported FIRST and NVSS non-detections and AllWISE W1 − W2 colour of 0.13 mag
from the host assessment. All three are author-reported, unverified.

## Open questions

Does the July detection survive independent imaging of the same VLA visibilities? With a matched restoring
beam and local noise at or below 0.13 mJy/beam, a fixed-position brightness below 0.65 mJy/beam
would challenge the reported brightening.

## Reproduce

Run `python3 -I -B findings/code/at-2023mhs-radio-brightening/verify.py` from the repository root.
It uses the standard library and the adjacent JSON files. It sums weighted VLASS contributions, solves
the ASKAP beam-plus-constant normal equations, recomputes the blank-fit scatter, and checks times,
offsets, flux contrasts, the comparison count and catalogue thresholds. For the spectral-index error,
divide the quadrature sum of the fractional local errors by the absolute natural log of the frequency ratio.
The input positions are in degrees. The nine ZTF rows in `inputs.json` use ALeRCE detections with
`isdiffpos = 1` and give MJD, filter ID (1 for g, 2 for r), PSF difference magnitude and uncertainty.
Catalogue comparison rows give
separation in arcseconds and noise in mJy/beam.

To regenerate the radio statistics, run `python3 -I -B findings/code/at-2023mhs-radio-brightening/measure.py IMAGE_DIR`.
It checks the SHA-256 values in `inputs.json` and prints the contents of `photometry.json`.
The ASKAP comparison draw uses PCG64 seed 42. It rejects windows extending two major-axis FWHM in each
direction if any pixel is invalid or exceeds four times the annular noise in absolute value.

- In [CADC TAP](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync), join caom2.Observation to Plane by obsID and
  Artifact by planeID. Select VLASS calibration level 2 planes whose position bounds intersect the search point.
  Retrieve the three listed `tt0.subim.fits` files from [CADC](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/VLASS/)
  with the plus sign encoded as `%2B`.
- Request a 5′ radius Stokes I cutout at the search point from [CASDA](https://data.csiro.au/domain/casdaObservation),
  project AS110, image cube 544984. A free account may be required. Use the filename in the manifest.
  A regenerated header can change the hash.
- For the catalogue thresholds, query [CASDA TAP](https://casda.csiro.au/casda_vo_tools/tap/sync) within 10′
  of the search position on columns ra and dec in AS110.racs_dr1_gaussians_galacticcut_v2021_08_v02,
  AS110.racs_low2_v02, AS110.racs_mid_components_v01 and AS110.racs_high_components_v01.
  Use the noise column and check for components within 15″.
- The [ZTF alert archive](https://www.ztf.caltech.edu/ztf-alert-stream.html) describes the stream.
  The [ALeRCE database API](https://science.alerce.online/services/ztf-database-api/) supplies the detections.
  See [Wise et al., AstroNote 2023-197](https://www.wis-tns.org/index.php/astronotes/astronote/2023-197)
  for the early optical observations.

## Corrections

None at initial submission.
