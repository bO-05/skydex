---
id: at-2022czy-radio-brightening
name: Candidate radio brightening near AT 2022czy
short_description: "Candidate 3 GHz brightening near AT 2022czy with nearby ASKAP emission."
claim: >-
  VLASS shows a candidate 3 GHz brightening at the position of AT 2022czy from
  0.035 ± 0.120 mJy/beam in November 2021 to 6.272 ± 0.122 mJy/beam in June 2024,
  and ASKAP detected nearby emission at 1367 MHz on October 24, 2024.
claim_type: new discovery
kind: radio-brightening-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: legacy
  blink_surveys: ["ps1", "legacy"]
coords:
  ra_deg: 185.5047083333333
  dec_deg: 16.99556111111111
  epoch_mjd: null
identifiers:
  - AT 2022czy
  - SN 2022czy
  - ATLAS22gtw
  - PS22bvf
  - PSST 22bvf
summary_rows:
  - label: "VLASS at the optical position"
    value: "6.272 ± 0.122 mJy/beam"
    dim: "2024-06-01 · one detection epoch at 3 GHz"
  - label: "Earlier VLASS sensitivity"
    value: "0.360 mJy/beam"
    dim: "2021-11-20 · three times the local rms"
  - label: "ASKAP at the radio position"
    value: "1.960 ± 0.346 mJy"
    dim: "2024-10-24 · 5.669σ · the October 21 fit falls below 5σ"
  - label: "Association"
    value: "Open"
    dim: "A variable galactic nucleus could mimic a flare from the tidal disruption event."
viewer_data:
  export_pill: "AT 2022czy · candidate radio brightening"
  plot:
    mode: timeseries
    title: "Radio measurements near AT 2022czy, including subthreshold fits"
    x_label: "Days from optical discovery (observer frame)"
    y_label: "VLASS pixel (mJy/beam) or ASKAP point source (mJy)"
    y_ref: 0
    y_min: -0.6
    y_max: 7.2
    series:
      - label: "VLASS 3 GHz"
        color: "#2476ce"
        style: points
        points:
          - [-1069, -0.059372, 0.137008]
          - [-94, 0.034750, 0.120131]
          - [830, 6.271669, 0.121582]
      - label: "ASKAP 943 MHz · below threshold"
        color: "#7c8799"
        style: points
        points:
          - [673, 0.669637, 0.306633]
      - label: "ASKAP 1367 MHz · only day 975 passes"
        color: "#df7026"
        style: points
        points:
          - [972, 1.680784, 0.346955]
          - [975, 1.959839, 0.345733]
reproduce:
  command: "python3 -I -B findings/code/at-2022czy-radio-brightening/verify.py"
  files:
    - path: findings/code/at-2022czy-radio-brightening/verify.py
      label: "Offline calculations and optional image remeasurement"
    - path: findings/code/at-2022czy-radio-brightening/inputs.json
      label: "Positions, image measurements, hashes, historical noise, catalogue checks and published limits"
    - path: findings/code/at-2022czy-radio-brightening/controls-260206.csv
      label: "ASKAP 2023-12-27 control fits in draw order"
    - path: findings/code/at-2022czy-radio-brightening/controls-489840.csv
      label: "ASKAP 2024-10-21 control fits in draw order"
    - path: findings/code/at-2022czy-radio-brightening/controls-492916.csv
      label: "ASKAP 2024-10-24 control fits in draw order"
  data_inputs: >-
    CADC VLASS Quick Look tt0 subimages for the two overlapping T15t17 tiles,
    named in inputs.json. CASDA project AS110, Stokes I, 5 arcmin radius
    at 185.50466 +16.99556 deg, image cubes 260206, 489840 and 492916.
credit:
  observed_by: "Very Large Array Sky Survey (VLASS) and CSIRO ASKAP (RACS). ATLAS discovered the optical transient and YSE reclassified it."
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS and ASKAP RACS"
  release: "VLASS 1.2, 2.2 and 3.2 Quick Look v1 via CADC. Released ASKAP AS110 continuum cubes via CASDA."
  usage_rules: >-
    Derived measurements only. Retrieve images from their archives under the respective survey terms.
    Credit NRAO and the Canadian Astronomy Data Centre. NRAO is a facility of the US National Science Foundation
    operated under cooperative agreement by Associated Universities, Inc. ASKAP is part of the Australia
    Telescope National Facility managed by CSIRO. We acknowledge the Wajarri Yamaji People as Traditional Owners
    and native title holders of Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.
    We used archived data from the CSIRO ASKAP Science Data Archive.
    Survey references are Lacy et al. (2020) for VLASS and McConnell et al. (2020)
    and Hale et al. (2021) for the Rapid ASKAP Continuum Survey (RACS).
known_check:
  date: "2026-12-15"
  sources:
    - >-
      Skydex findings on macrogrants/skydex main c3bec998adee, 911f610cb9e2 and 22d2b3b27cea, including follow-ups.
      Searched Markdown for 2022czy (AT, SN, TDE and compact forms), 22bvf, 22gtw,
      J122201 +16594 prefixes and Gaia DR3 3946468087621428224. No hit.
      The latest scan found no paired ra_deg/dec_deg within 60 arcsec of either
      185.504658 +16.995547 or the optical position.
      GitHub pull request search for 2022czy OR 22bvf OR 22gtw OR J122201 OR 3946468087621428224
      found no match. Coverage is incomplete for pull request diffs, ancillary files and prose coordinates.
    - >-
      SIMBAD CfA TAP within 60 arcsec of the radio position returned AT 2022czy and SDSS J122200.41+165947.6.
      The event's identifiers include PSST 22bvf, ATLAS 22gtw and SN 2022czy. Its references include
      the Type I superluminous supernova catalogue of Gomez et al. (2024), the pre-explosion search
      of Gkini et al. (2026) and Anumarlapudi et al. (2024). The latter's Table A2 lists limits only.
    - >-
      TNS 2022czy direct retrieval failed (HTTP 403 and inaccessible page in web search).
      Indexed TNS results for 2022czy with ATLAS22gtw and YSE give the discovery observation,
      the initial superluminous supernova interpretation and Blanchard et al.'s TDE classification.
      Web queries for 2022czy with radio, VLASS, ASKAP, tidal disruption and TNS AstroNote 2022-101,
      and PS22bvf OR ATLAS22gtw OR J122201.13+165943.9 with radio transient,
      located the prior upper limits and no matching radio detection in the results inspected.
    - >-
      arXiv metadata, Zenodo and OpenAlex searched for 2022czy and separately the OR of PS22bvf,
      ATLAS22gtw, J122201.13+165943.9, 3946468087621428224 and 185.50466.
      arXiv and Zenodo returned no hits for either query. OpenAlex title screening found the X-ray
      comparison by Mondal et al. (2026), Gomez et al. (2024) and the OTTER catalogue of Franz et al.
      (2026) for the name, and only Gomez et al. for the OR query. The AT2018hyz control returned
      8 arXiv, 4 Zenodo and 134 OpenAlex hits. Text searches miss some tables and coordinate matches.
    - >-
      The 2026-12-14 ADS results file is missing from the current record. The historical counts
      are author-reported, unverified. The full-text search for transient aliases and host J-names
      returned 9 hits, narrowed to 1 incidental hit with radio terms and 0 with “GHz”.
      Coordinate wildcards returned 0 hits with or without radio terms. The controls returned
      81 hits for AT2018hyz with radio terms, 169 for SN 2014C with radio terms and 30 for J190132.9+145808.
    - >-
      A separate cross-match against 23 published samples recorded 22 nonmatches and one name
      match in the Anumarlapudi et al. (2024) table of RACS upper limits. ADS reportedly missed
      that separate table file. Two searches covered only arXiv subsets (Necker et al. and Gordon et al.).
    - >-
      On 2026-12-14 CASDA TAP returned no RACS low1, low2, mid or high catalogue component
      within 15″ of 185.504658 +16.995547. At the candidate galaxy position, the archived
      NED search identified SDSS J122201.13+165943.9. GLADE+ via VizieR and the SDSS DR18
      spectrum lookup yielded no secure host redshift. The earlier ALeRCE search reported no
      ZTF object within 3″. FIRST, NVSS, AllWISE and LoTSS checks have incomplete records.
    - >-
      CADC TAP level 2 VLASS coverage at 185.50466 +16.99555 yielded the six Quick Look images used here.
      The cutout route failed (404, invalid DataLink ID and 500). A full download timed out.
      Direct byte ranges succeeded for all six. CASDA cutouts were checked against their recorded hashes.
    - >-
      Separate Skydex checks at the optical coordinates on 2026-12-15 recovered AT 2022czy and
      SDSS J122201.13+165943.9 in NED (6″ and 15″). The wider query also returned WISEA
      J122200.42+165947.5. SIMBAD (30″) repeated the event and neighbouring galaxy.
      Gaia DR3 (15″) returned 3946468087621428224 at the event and 3946468087621147264 nearby.
      The checker found no ALeRCE/ZTF alert object, Gaia NSS orbit or DR4 planet candidate
      within 15″ and no confirmed NASA Exoplanet Archive planet within 30″.
      A VSX query found no variable within 20″. A repeat failed with HTTP 404.
      The Gaia DR4 black hole search within 20″ returned no match on successful runs.
      One repeat failed with a DNS error. OpenAlex searches for AT 2022czy and SN 2022czy
      returned titles from the groups above.
  result: >-
    AT 2022czy was already known optically. Anumarlapudi et al. published radio upper limits.
    The successful searches above through 2026-12-15 found no earlier report of this specific
    2024 brightening. Bibliographic coverage is incomplete and no priority is claimed.
reported_to: "not yet"
---

## Evidence

**Read these limits first**

- The June VLASS detection comes from one observation. Both overlapping images could share an imaging artefact.
- Only the October 24 ASKAP image clears 5σ. Its wider beam could include steady host emission
  or emission from the neighbouring galaxy SDSS J122200.41+165947.6. A steady host remains possible.
- The radio source could be a variable active galactic nucleus or an unrelated blend. The data leave its connection to the optical event open.

The clearest evidence for variability comes from comparing **the same sky position at the same frequency**.
At 3 GHz the measured brightness changed by **6.237 ± 0.171 mJy/beam** between November 2021 and June 2024
on the reference tile. The other tile gives a similar change. Earlier images show no significant signal.
The uncertainty combines the local noise of the two dates in quadrature. It omits flux calibration,
image reconstruction and registration errors.

The October 21 and 24 ASKAP fits give **4.844σ and 5.669σ** with reproducible draws of
control positions for each image. A later check using every eligible control gives
**4.860σ and 6.002σ** in the same order. Only October 24 passes in both calculations.
With the October 21 flux held fixed, its S/N fell below 5 in **200 of 300 trials**
using 300 control fits per trial (PCG64 seeds 0–299). This measures sensitivity to control choice.

## Measured

**VLASS Quick Look at 3 GHz.** We sampled the SIMBAD optical position of AT 2022czy
(185.50470833°, +16.99556111°, ICRS) in both images by bilinear interpolation.
We plot the tile with the complete noise annulus. Values are mJy/beam with noise from
1.4826 times the median absolute deviation (MAD)
of finite pixels at radii over 12 through 50 pixels, clipped at the image boundary.

| UTC date | T15t17.J122253+163000 (plotted) | T15t17.J122300+173000 |
|---|---:|---:|
| 2019-03-21 | −0.059 ± 0.137 | −0.076 ± 0.143 |
| 2021-11-20 | +0.035 ± 0.120 | +0.036 ± 0.120 |
| 2024-06-01 | 6.272 ± 0.122 | 6.455 ± 0.123 |

The original search compared VLASS epochs. Its two radio positions lie
0.181″ and 0.139″ from the optical position and 0.320″ apart. These are angular separations
without a registration error model. Sampling the original radio positions gave slightly different
June values of 6.535 and 6.448 mJy/beam in the archived measurements. We use the optical
position throughout the VLASS comparison to avoid choosing the brightest nearby pixel.
The reference tile's 2021 three-rms sensitivity was 0.360 mJy/beam. It sets no strict bound on the rise.

**ASKAP fixed-position beam fits.** The target at 185.50466°, +16.99556° is 0.166″ from the optical position.
Each fit uses the restoring beam plus a constant background within one major-axis beam FWHM.
SDSS J122200.41+165947.6 lies 10.75″ from the target, inside all three fit radii.
Its radio brightness is unknown. Any contribution could bias the association with AT 2022czy
and the inferred α without changing the separate VLASS measurement of the 3 GHz brightening.
Flux errors come from the same estimator at control positions. The plot includes all fits.

| UTC date | CASDA cube | MHz | Beam (arcsec) | Flux ± noise (mJy) | Local S/N | Result |
|---|---:|---:|---:|---:|---:|---|
| 2023-12-27 | 260206 | 943.491 | 16.9 × 11.5 | 0.670 ± 0.307 | 2.184 | Below threshold |
| 2024-10-21 | 489840 | 1367.490 | 11.9 × 8.1 | 1.681 ± 0.347 | 4.844 | Below threshold |
| 2024-10-24 | 492916 | 1367.490 | 11.6 × 8.3 | 1.960 ± 0.346 | 5.669 | Detection |

In each image we retained finite centres 60–180″ from the target, excluding squares around
nonfinite pixels and peaks above four scaled MADs in absolute value. The square half-width
is the integer part of twice the beam major axis in pixels. We use 1.4826 × MAD of the
first 300 accepted fits in the saved random order. Overlapping fits share noise, and
excluding bright pixels removes extreme values. The controls therefore poorly constrain
the tails of the noise distribution and give no false-alarm probability.

We refit the centroid while holding the target aperture fixed. The October 24 offset is
1.20″ in a search constrained to one major-axis FWHM. That constraint prevents an independent
offset test. We require a fixed-position S/N of at least five and the index check below.

**Prior observations.** [Anumarlapudi et al. (2024), Table A2](https://inspirehep.net/files/a7ab0e07bf1497396408827056c5ad7d#page=14)
give RACS 3σ upper limits of 0.9 and 0.7 mJy at their tabulated days −843 and +39.
These limits do not measure the earlier 3 GHz brightness.

## Inferred

[ATLAS observed AT 2022czy on 2022-02-22](https://www.wis-tns.org/object/2022czy).
TNS received the report on February 23. Blanchard et al. reclassified the optical transient
as a tidal disruption event (TDE) at redshift 0.109 (TNS AstroNote 2022-101).
The June observation was 830 calendar days after the ATLAS observation. If associated,
the dates alone allow 747.5–749.3 rest-frame days at fixed redshift, using (830 ± 1) / 1.109.
The 924-day gap between the last two VLASS observations spans the optical discovery.
The radio brightening could have started before it.

NED lists SDSS J122201.13+165943.9 near the transient. The 943 MHz image precedes the June
detection by 157 days. A steady host component could contribute at both frequencies.
For a steady, unresolved component with negligible peak loss and Sν ∝ ν^α, the June and
October 24 amplitudes give **α = +1.48 ± 0.23**, within the adopted range of −2 to +2.5.
We propagated independent local errors through the log flux ratio by dividing the quadrature
sum of fractional errors by the absolute log frequency ratio. This excludes calibration,
blending in different beams and variability over 145 days. The ratio alone cannot establish
a spectrum, self-absorption or an outflow.

Scintillation of a compact source or an unrelated radio transient could produce a real
brightness change without an intrinsic flare from the TDE.

## Confidence

The 3 GHz change is large compared with local noise. A hypothetical 10% flux-scale error
would shift the June value by 0.63 mJy/beam, compared with 0.122 mJy/beam of local noise.
A shared sidelobe or deconvolution artefact could invalidate the June detection on both tiles.
Changes in beam shape or spatial filtering could mimic variability in extended emission.
These possibilities remain open pending matched imaging. Local signal-to-noise ratios omit
survey selection trials. We assign no false-alarm or chance-association probability.

## Left out

The plot uses one VLASS tile to avoid double counting. We omit peak-selected values.
Outputs for the off-centre peak comparison, Gaussian fit, compact-neighbour flux-scale
check and bright-source check are missing from the current records. We have no matched-resolution
host subtraction or independent 3 GHz observation near June. Historical blind recoveries
and mirror tests are author-reported, unverified.

The original ASKAP analysis shared a random sequence across images, including images
omitted here. Its recorded noise estimates give October 21 and 24 signal-to-noise ratios
of 5.233 and 5.585. We cannot replay those draws. The fixed fluxes are unchanged, but the
reproducible per-image noise estimates leave only one detection.

RACS low1, low2, mid and high each have no catalogue component within 15″. Their sensitivity
estimates use noise at nearby components, and the high and low2 dates are approximate.
We therefore omit these estimates from the plot.

Earlier catalogue checks are **author-reported, unverified**. They found no FIRST or NVSS
counterpart and no AllWISE source within 3″. LoTSS DR2 and DR3 lacked coverage according to those records.
We have no ATLAS or ZTF forced-photometry light curve. The SDSS host-spectrum search was
inconclusive. None of these checks rules out an active galactic nucleus.

## Open questions

Does the June source survive independent imaging? Re-image the 2024-06-01 VLA visibilities
with independent calibration and a matched restoring beam. If the optical position falls
below three times the local rms at sensitivity at least as good as the reference image,
while nearby compact sources retain their flux scale, that would undermine the June detection.

## Reproduce

From the repository root run `python3 -I -B findings/code/at-2022czy-radio-brightening/verify.py`.
The standard-library calculation uses the bundled image measurements and control fits.
It checks the time intervals, offsets, noise estimates, flux changes and detection criteria.
For each October 21 trial it reshuffles the full annulus in row-major pixel order with a fresh
seed, keeps the first 300 positions with saved fits and recomputes the scaled MAD.
The optical metadata, published limits, catalogue summaries, search counts and historical
noise estimates are recorded inputs. Only the current noise draws can be replayed.

- Add `--vlass` to remeasure all six images. In [CADC TAP](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/)
  join caom2.Observation to Plane by obsID and Artifact by planeID. Select collection VLASS,
  calibrationLevel 2 and position_bounds intersecting the optical point. Use the v1 Quick Look
  files ending in `I.iter1.image.pbcor.tt0.subim.fits` named in `inputs.json`.
  Each SHA-256 covers the padded primary header followed by 101 full image rows at the
  recorded byte offset and length. The row block shifts inward at an edge.
- For [CASDA](https://data.csiro.au/domain/casdaObservation), request the AS110 Stokes I cutouts
  at 185.50466°, +16.99556° with 5′ radius for each cube listed in Measured. Save each as `cutout-imagecube-ID.fits` with its numeric cube ID.
  Add `--askap DIRECTORY` to check the full file hashes and repeat the photometry and control selection.
  The three CSVs give zero-based pixel centres and derived mJy fits in per-image PCG64 draw order.
  The initial generator states and hashes are in `inputs.json`. Fresh archive exports with changed
  headers can fail the byte comparison.

## Corrections

None. Initial submission.
