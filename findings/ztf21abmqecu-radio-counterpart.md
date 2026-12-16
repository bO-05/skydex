---
id: ztf21abmqecu-radio-counterpart
name: "ZTF21abmqecu and a candidate late radio counterpart"
short_description: "ZTF and ATLAS recorded a 2021 optical outburst. Four years later, VLASS detected a radio source 0.30″ away."
claim: >-
  ZTF and ATLAS independently detected the same optical outburst in July 2021.
  In September 2025, VLASS detected a 3 GHz source 0.30″ from the mean ZTF
  position. The source is a candidate late radio counterpart to the outburst.
claim_type: link
kind: radio-counterpart-candidate
status: candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  survey: ps1
  fov_arcsec: 36
coords:
  ra_deg: 300.547790
  dec_deg: 76.393208
  epoch_mjd: null
identifiers:
  - "ZTF21abmqecu"
  - "VLASS J200211.47+762335.5 (coordinate alias assigned here)"
summary_rows:
  - label: "ZTF and ATLAS"
    value: "6 ZTF exposures · ATLAS ≥5σ on 7 nights"
    dim: "July–August 2021, strict ATLAS cuts"
  - label: "VLASS · 27 September 2025"
    value: "1.869 ± 0.162 mJy/beam"
    dim: "Fixed beam fit at 3 GHz, one observation"
  - label: "Change since March 2023"
    value: "+1.488 ± 0.218 mJy/beam"
    dim: "Local noise only"
  - label: "Radio search position"
    value: "0.30″ from ZTF, 6.01″ from the galaxy centre"
    dim: "Offsets from the mean ZTF position across distinct exposures and the GLADE+ galaxy centre"
viewer_data:
  plot:
    mode: timeseries
    title: "VLASS measurements at the same sky position"
    x_label: "Observation date (MJD)"
    y_label: "Fitted peak (mJy/beam)"
    y_ref: 0
    y_min: -0.4
    y_max: 2.3
    series:
      - label: "VLASS · 3 GHz, including low-significance fits"
        style: points
        color: "#2963b9"
        points:
          - [58056.07533, -0.047193, 0.132917]
          - [59118.26198, 0.124705, 0.152386]
          - [60019.48770, 0.381360, 0.145304]
          - [60945.11479, 1.869086, 0.162073]
reproduce:
  command: "python3 -I -B findings/code/ztf21abmqecu-radio-counterpart/verify.py"
  files:
    - path: findings/code/ztf21abmqecu-radio-counterpart/verify.py
      label: "Light curves, separations and optional radio remeasurement"
    - path: findings/code/ztf21abmqecu-radio-counterpart/inputs.json
      label: "Archive products, SHA-256, comparison positions and search counts"
    - path: findings/code/ztf21abmqecu-radio-counterpart/alerts.csv
      label: "ZTF difference photometry and offsets by exposure ID"
    - path: findings/code/ztf21abmqecu-radio-counterpart/atlas.csv
      label: "ATLAS nightly weights and weighted flux sums by quality subset"
    - path: findings/code/ztf21abmqecu-radio-counterpart/measurements.json
      label: "Beam fits, comparison grid and annular noise statistics"
    - path: findings/code/ztf21abmqecu-radio-counterpart/vlass_diff_event.csv
      label: "Original radio search measurements"
    - path: findings/code/ztf21abmqecu-radio-counterpart/vlass_epochs_both_tiles.csv
      label: "Overlapping tile geometry, beams and Gaussian fits"
    - path: findings/code/ztf21abmqecu-radio-counterpart/vlass_neighbour_fluxes.csv
      label: "Field comparison peaks"
    - path: findings/code/ztf21abmqecu-radio-counterpart/vlass_bright_sources_30arcmin.csv
      label: "Bright peaks for the sidelobe check"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I, tiles T29t08.J195424+763000 and T29t08.J201056+763000.
    ATLAS forced differences and LoTSS DR3 cutouts at 300.547790°, +76.393208°.
    ZTF21abmqecu alerts via ALeRCE. Retrieval details below.
credit:
  observed_by: "ZTF at Palomar, ATLAS, NRAO Karl G. Jansky Very Large Array and LOFAR (ancillary maps)"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "ZTF, ATLAS, VLASS and LoTSS"
  release: "ALeRCE ZTF alerts, ATLAS difference photometry, VLASS Quick Look v1 and LoTSS DR3"
  usage_rules: >-
    Derived measurements and search summaries only. Original data remain subject to provider terms.
    This work uses ZTF observations at Palomar (NSF AST-1440341 and AST-2034437, Bellm et al. 2019,
    Masci et al. 2019) via ALeRCE (Förster et al. 2021) and ATLAS data (Tonry et al. 2018,
    Smith et al. 2020, Shingles et al. 2021). ATLAS is supported by the University of Hawaiʻi
    and NASA grants NN12AR55G, 80NSSC18K0284, 80NSSC18K1575, 80NSSC20K0624 and 80NSSC21K1572.
    NRAO is a facility of the National Science Foundation operated under cooperative agreement
    by Associated Universities, Inc. VLASS images (Lacy et al. 2020) were obtained via the
    Canadian Astronomy Data Centre. This research also used LOFAR (ASTRON), CDS VizieR,
    GLADE+, WISE×SuperCOSMOS, NASA/IPAC NED, TNS and NASA ADS.
    This work has made use of data from the ESA mission Gaia (https://www.cosmos.esa.int/gaia),
    processed by the Gaia Data Processing and Analysis Consortium (DPAC). Funding for DPAC
    has been provided by national institutions, in particular those participating in the
    Gaia Multilateral Agreement. See Gaia Collaboration (2016, A&A 595, A1) for the mission,
    Gaia Collaboration (2023, A&A 674, A1) for DR3 and Gaia Collaboration (2026,
    arXiv:2612.06191) for DR4.
known_check:
  date: "2026-12-15"
  sources:
    - >-
      Searches dated 2026-12-15 (US Eastern) unless specified. The centre below is
      300.547790°, +76.393208°. Skydex main 3e31ebf2de36 and then 68d7caad0461, including
      follow-ups, had no abmqecu, J200210/11/12 with 7623, J2002+7623 or nearby sexagesimal
      coordinate match. The latter scan covered 2,033 Markdown files and 1,005 numeric
      frontmatter position pairs. None within 60″. Also checked text companions for the same
      names and common numeric coordinate fields in JSON and delimited files containing
      300. and 76. without a match. A repeat scan of the four Markdown files changed through
      d5fa64aa32f1 found no name match or position within 60″ among three coordinate pairs.
      The six files changed between that revision and fc38019ad9bd contained no matching
      alias. The sole new finding lay outside the 60″ radius.
      Nonstandard fields, images and unmerged changes can escape these searches.
      GitHub search repo:macrogrants/skydex is:pr "ZTF21abmqecu" OR "J200211" OR "762335"
      returned no hits.
    - >-
      Web searches for "ZTF21abmqecu", the radio, 2MASX or WISEA names with radio transient,
      "300.54779" "76.393208" VLASS and an arxiv.org restriction on the ZTF or radio name
      returned no relevant result. arXiv API all-fields OR of "ZTF21abmqecu",
      "J200211.47+762335.5", "J20021166+7623415", "J200212.00+762341.0" and
      "300.547790 76.393208" gave zero metadata hits. The same OR on Zenodo returned
      HTTP 403 and OpenAlex HTTP 429. Retrying "ZTF21abmqecu" alone gave zero on Zenodo
      and HTTP 429 on OpenAlex. ExoFOP-TESS target lookup by the decimal pair returned
      no TIC object. This is a ground-based transient search.
    - >-
      NASA ADS full text (saved 2026-12-14, exact expressions in inputs.json) for the ZTF
      name and fragments, radio and galaxy aliases, wildcard variants and coordinates
      returned only 1977ApJS...33..269S for the colon-separated coordinates, predating
      both events. Saved positive controls returned 14 hits for ZTF19aapreis, 30 for
      J190132.9+145808 and 17 for Gaia BH1 (source ID 4373465352415301632). No live ADS query.
      The saved 2026-12-14 TNS 10″ cone returned only AT 2022gmz (ZTF22aaedsut), 8.09″ away
      on 2022-04-04. The 10″ control cone at 35.03349°, −22.7209° returned one match,
      TDE 2022lri (ATLAS22pnz), with HTTP 200. The repeat target search returned HTTP 429.
      ALeRCE light curve by ZTF21abmqecu on 2026-12-14 records the optical alerts.
      The forced endpoint reportedly returned HTTP 404.
    - >-
      NED (2026-12-14, 0.3 arcmin around 300.548584°, +76.394867°) listed WISEA
      J200212.00+762341.0 with redshift flag PUN. VizieR VII/291 at that centre
      within 5″ returned HTTP 404 at Strasbourg, then GLADE+ 246884 at the CfA mirror.
      The galaxy record identifies 2MASX J20021166+7623415. The earlier SIMBAD check
      reportedly found no object within 36″ of this galaxy centre. The 2MRS check was
      inconclusive. A CADC TAP observation-ID search for both tile names reportedly
      returned empty on 2026-12-14. Subsequent TAP queries timed out on 2026-12-15.
      Direct product reads succeeded.
    - >-
      Skydex checks centred on the radio position (extract in inputs.json) found
      ZTF21abmqecu, ZTF22aaedsut and ZTF21acdptif in ALeRCE within 15″, the WISEA galaxy
      in NED within 15″ and Gaia DR3 2288927714313021824 and 2288927714311551616 at
      13.3″ and 14.2″ in the 15″ cone. No matches in SIMBAD or the NASA Exoplanet Archive
      confirmed planet list within 30″, Gaia DR4 black hole candidates within 20″
      or Gaia DR3/DR4 NSS two-body orbits within 15″. The first two Gaia DR4 exoplanet
      searches within 15″ found no matches. The third timed out and the fourth found
      no matches. The first and fourth VSX searches within 20″ returned HTTP 404.
      Both intervening searches found no matches. A subsequent check found no VSX
      match and timed out on both Gaia NSS tables and the DR4 exoplanet table.
      The checker skipped its automatic literature lookup for these identifiers and
      SkyBoT for a stationary source.
  result: >-
    The optical alerts were already public. The successful checks through 2026-12-15
    located no prior report of the proposed association with the 2025 VLASS source.
    Coverage is incomplete, particularly for full text and unindexed catalogues.
reported_to: "not yet"
---

## Evidence

ZTF recorded the optical outburst in six exposures between 15 July and 4 August 2021. ATLAS independently detected the outburst in both optical bands at the radio search position. On the first ZTF night (MJD 59410), four ATLAS orange-band exposures gave a mean flux of **51.21 ± 6.27 µJy** above the reference image. All seven ATLAS nights that passed the stricter 5σ test fell between MJD 59408 and 59436.

On 27 September 2025, **4.20 years after the first ZTF alert**, VLASS detected a compact 3 GHz source. Its fitted peak rose by **1.488 ± 0.218 mJy/beam** from March 2023. The radio search position lies **0.30″ from the mean ZTF position** and 6.01″ from the centre of the nearby galaxy 2MASX J20021166+7623415. An axis-aligned Gaussian fit to the September source placed its centre about 0.037″ from the search point.

Nearby sources show little evidence of a common jump in flux scale. We divided each comparison peak by its four-epoch median. In the final epoch, the median ratios were 0.971 and 0.995 for the two tiles.

## Measured

**VLASS.** The plot and the first numerical column show the fitted peak at RA 300.547790°, Dec +76.393208° (ICRS) in each image of T29t08.J195424+763000. We used each image’s restoring beam and fitted the background. The middle numerical column gives the original logged forced estimates and signal-to-noise ratios. The last column gives the brightest of nine pixels around the search position. Flux densities are in mJy/beam.

| VLASS date (UTC) | Fixed beam fit ± local scatter | Original forced estimate (logged S/N) | 3 × 3 maximum ± pixel noise |
|---|---:|---:|---:|
| 2017-10-30 | −0.047 ± 0.133 | 0.039 (0.32) | 0.138 ± 0.122 |
| 2020-09-26 | 0.125 ± 0.152 | 0.123 (0.85) | 0.217 ± 0.140 |
| 2023-03-16 | 0.381 ± 0.145 | 0.243 (1.89) | 0.408 ± 0.129 |
| 2025-09-27 | 1.869 ± 0.162 | 1.604 (10.60) | 1.719 ± 0.141 |

In the 2025 image, the axis-aligned Gaussian fit gave a peak of 1.73 mJy/beam and widths of 2.67″ × 3.05″, comparable to the 3.15″ × 2.19″ restoring beam. The pixel maximum is 12.20 times the local pixel noise. The overlapping tile T29t08.J201056+763000 gives 1.729 ± 0.140 mJy/beam (12.33σ).

**ZTF.** Seven positive alerts span MJD 59410.3684–59430.2689. Exposure ID 1661450672115 occurs twice. Counting it once gives two g measurements (20.48–20.67 mag), four r measurements (19.97–20.30 mag) and an unweighted mean position of 300.548073°, +76.393260°. The mean lies 0.3046″ from the radio position. Retaining the duplicate gives 0.3069″. Individual magnitude errors are in `alerts.csv`.

**ATLAS.** The difference light curve contains 4,320 measurements over MJD 57305–61387. Both selections require a zero error flag, positive flux uncertainty and χ/N below 5. Within each integer MJD and filter we use inverse-variance weights. The formal error on each nightly mean is the inverse square root of the total weight.

| Selection | Flux error and limiting magnitude | Rows | Night–filter bins | ≥5σ / ≤−5σ | MJD 59414 in orange |
|---|---|---:|---:|---:|---|
| Loose | <150 µJy and >17.5 mag | 4,079 | 928 | 8 / 0 | 59.34 ± 11.42 µJy (5.20σ, 19.47 AB) |
| Strict | <100 µJy and >18.5 mag | 3,460 | 820 | 7 / 0 | 60.94 ± 12.60 µJy (4.84σ) |

Only MJD 59414 changes detection status between selections. The strict detections are cyan on 59408 and 59412 and orange on 59410, 59422, 59424, 59426 and 59436.

## Inferred

The measured optical outburst spans several weeks and is consistent with a supernova. If the radio source is a late counterpart, the emission could arise as ejecta encounter surrounding gas.

GLADE+ lists a WISE×SuperCOSMOS photometric redshift of 0.066645 ± 0.015 for the proposed host. NED gives the same redshift at a WISEA centre 5.80″ from the radio position.

## Confidence

**Optical outburst.** Confidence in the outburst is high because ZTF and ATLAS recorded it independently on overlapping dates. These data contain no classification spectrum. A foreground stellar outburst, such as a dwarf nova, could mimic a supernova in the optical data. That interpretation would leave the measured brightening intact.

**ATLAS photometry.** The formal ATLAS errors understate the observed scatter. Outside MJD 59395–59470, the 788 strict nightly signal-to-noise ratios have a sample standard deviation of 1.24. Within that window the orange bin on MJD 59398 reaches −4.85σ. Residuals from reference-image subtraction can affect marginal bins. The larger strict orange-band flux on 59420 comes from one exposure at 2.54σ and does not establish a peak date.

**Radio brightening.** VLASS alone detects the radio brightening. Both tiles in the final epoch sample **one observation**. Their timestamps differ by 17.1 seconds, and the source lies just 10 pixels from the edge of the overlapping tile. The overlapping tiles and alternative estimators reuse the same data. The sparse radio sampling leaves the onset and any subsequent fading unconstrained.

The fixed-position fit reaches 11.53σ in 2025. Its change from 2023 is 6.83σ assuming independent local errors. The March 2023 fit is marginal at 2.62σ. Selecting the brightest pixel raises that to 3.16σ before trials. The 2023 3σ pixel threshold of 0.387 mJy/beam does not bound the true flux. Local scatter excludes absolute calibration, beam changes and survey-wide selection effects. The search itself selected the radio position.

The flux comparisons involve only two and three neighbours. The brightest listed peak within 30′ is 134.743 mJy/beam on the overlapping tile. A sidelobe would need 1.28% of that peak to match the 1.719 mJy/beam pixel maximum, or 1.39% to match the 1.869 mJy/beam fixed fit. These checks cannot exclude an imaging artefact. A demonstrated artefact would invalidate the radio detection.

Scintillation of an unrelated compact source or changes in how the interferometer samples steady extended emission could mimic a rise.

**Counterpart and host.** The ZTF offset is smaller than the VLASS beam. ATLAS forced photometry samples the specified position and supplies no independent centroid. We measured angular offsets from catalogue centres without astrometric registration between surveys. Host membership and distance remain uncertain. We have no calibrated probability for a chance alignment. Host emission, activity from a galactic nucleus and chance superposition can also mimic a physical link.

## Left out

**ZTF and host.** We excluded all nondetections, including 20 upper limits before the first ZTF alert, because they provide neither a measured transient magnitude nor a centroid. The first detection does not establish when the outburst began.

The ALeRCE stamp classifier’s supernova score of 0.62 is author-reported, unverified and excluded from the interpretation. The ALeRCE forced-photometry request returned HTTP 404 according to the observing record. IRSA ZFPS requires registration and was not run. The proposed host was reportedly too faint for the 2MRS check to establish a spectroscopic redshift.

**ATLAS.** The loose cuts rejected 241 rows and the strict cuts rejected another 619. No exposure falls on the VLASS date (MJD 60945). The nearest nights are 60942 and 60948. No ATLAS night meets the strict 5σ threshold around the radio detection.

Combining both bands after strict cuts in 30-day intervals starting at MJD 60676 gives −1.95 ± 2.60 µJy in the interval beginning 60916, which contains the VLASS observation. The largest absolute significance across 21 populated intervals is 3.43σ, in the earlier interval starting 60886.

For each band we estimated the baseline from the inverse-variance weighted mean for 2023–2026, excluding the interval starting 60886. The excess in that interval was 1.53σ in cyan and 2.81σ in orange, combining the interval and baseline errors in quadrature. Holding those same baselines fixed and subtracting them before combining the bands gave residuals from −2.0σ to +3.2σ across all 21 intervals. These broad bins can dilute brief or colour-dependent signals.

**Radio comparisons.** All four VLASS epochs enter the fit. The original extraction code was unavailable for an independent rerun of the logged forced estimates. We paired the 2023 and 2025 beam fits at corresponding grid offsets. None of the 892 absolute changes reached the target’s 1.488 mJy/beam rise. The largest was 0.746 mJy/beam.

A separate historical check compared each target maximum with 3,761 overlapping off-centre 3 × 3 maxima. The fractions at least as high as the target were 0.5110, 0.2311, 0.0048 and 0.0000 in 2017, 2020, 2023 and 2025, respectively. The historical noise estimate gave 3.18σ in 2023. Neither local comparison measures a survey-wide false-alarm probability or the likelihood of an optical association. ASKAP lacks coverage at this declination.

We remeasured the [LoTSS DR3](https://arxiv.org/abs/2602.15949) maps at 144 MHz and found no secure counterpart. In the 6″ map the 3 × 3 maximum is 0.243 ± 0.104 mJy/beam (2.33σ). The nominal 3σ threshold of 0.312 mJy/beam is a sensitivity estimate. The 20″ map gives 0.763 ± 0.189 mJy/beam in a beam that includes the galaxy centre. Neither peak enters the rise measurement. The pointing dates of 16 July to 7 September 2023 are author-reported, unverified. The original log is missing.

## Open questions

Does the 2025 source survive independent imaging of the same observation? Recalibrate and image the 27 September VLA visibilities with a comparable restoring beam, then fit at the stated radio position. If nearby comparison peaks agree within 10% and local rms is at most 0.16 mJy/beam, a fitted peak below 0.5 mJy/beam would challenge the radio detection itself.

## Reproduce

From the repository root, run the standard-library check with Python 3.10 or later.

```bash
python3 -I -B findings/code/ztf21abmqecu-radio-counterpart/verify.py
```

- For each epoch we subtract the mean of the model beam in a 13 × 13 pixel box. We divide its dot product with the image by its squared norm to estimate the source amplitude. The fit error is 1.4826 times the median absolute deviation of 892 identical fits on a 10″ grid at radii 60–180″. The pixel noise uses the same robust statistic on the pixels in that annulus. Difference errors add in quadrature.
- Add `--images` to fetch the [VLASS (Lacy et al. 2020)](https://arxiv.org/abs/1907.01981) and LoTSS data and repeat the fixed fits and peak checks. The SHA-256 digests in `inputs.json` cover each padded CADC header followed by rows 1320–1699 inclusive (zero-based), or each complete LoTSS cutout. LoTSS noise annuli are 30–120″ and 60–240″ for the 6″ and 20″ maps. The image checks use data retrieved on 2026-12-15 and do not extract LoTSS pointing dates.
- The original search, historical local comparisons, free Gaussian fits and neighbour selection are logged inputs. In `vlass_epochs_both_tiles.csv`, `fit_dx_arcsec` and `fit_dy_arcsec` use the centre of the pixel nearest to (`x`, `y`) as their origin, with positive directions along −x and +y. At 1″ per pixel the 2025 primary-tile centroid is 0.597″ from that centre and about 0.037″ from the subpixel search point. Neither distance measures positional uncertainty.
- Request [ATLAS](https://fallingstar-data.com/forcedphot/) difference photometry at the stated position from MJD 57000 through 2026-12-14. The original CSV has SHA-256 `e0f35e3d12d92a65d8b636afec751f927854d61505eaf876d198b665c18383ef`. Add `--atlas FILE.csv` to rebuild the disjoint strict, loose-only and rejected subsets. The bundled table retains counts and sums of weight and weighted flux. The AB zero point is 3631 Jy.
- The [ALeRCE light curve](https://api.alerce.online/ztf/v1/objects/ZTF21abmqecu/lightcurve) supplied positive ZTF detections on retrieval in December 2026. Offsets are in milliarcseconds east and north of the radio position. The verifier groups by exposure ID and uses the spherical separation of the mean position. It also compares [AT 2022gmz](https://www.wis-tns.org/object/2022gmz) and the [GLADE+](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=VII/291) and NED centres. Live literature searches are separate.

## Corrections

None at initial submission.
