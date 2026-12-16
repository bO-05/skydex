---
id: sn-2021lan-late-radio-brightening
name: "SN 2021lan · candidate late radio brightening"
short_description: "VLASS measured a threefold rise in radio flux near SN 2021lan. ASKAP independently detected emission there."
claim: >-
  In VLASS, the 3 GHz flux density of a candidate radio counterpart of SN 2021lan rose
  from 1.38 mJy in January 2023 to 4.07 mJy in October 2025.
  ASKAP independently detected 855 MHz emission at the fitted position in April 2026.
claim_type: new discovery
kind: radio-brightening-candidate
status: candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
coords:
  ra_deg: 178.448703
  dec_deg: 13.726770
  epoch_mjd: null
identifiers: ["SN 2021lan", "AT 2021lan", "ATLAS21nur", "Gaia21chc"]
summary_rows:
  - label: "VLASS · 3 GHz"
    value: "1.376 ± 0.153 → 4.067 ± 0.158 mJy"
    dim: "Fixed-position beam fits on days 624 and 1631 after optical discovery"
  - label: "Change at 3 GHz"
    value: "+2.69 ± 0.22 mJy"
    dim: "1007 days apart, uncertainty from local noise only"
  - label: "ASKAP FLASH · 855 MHz"
    value: "0.667 ± 0.127 mJy"
    dim: "2026-04-04, local S/N 5.23"
  - label: "ASKAP RACS · 1367 MHz"
    value: "0.858 ± 0.216 mJy"
    dim: "2024-10-30, supporting measurement at local S/N 3.97"
viewer_data:
  plot:
    mode: timeseries
    title: "Radio measurements at the VLASS position"
    x_label: "Days since optical discovery (2021-05-03)"
    y_label: "Fitted point-source flux density (mJy)"
    y_ref: 0
    series:
      - label: "VLASS · 3 GHz"
        color: "#2879c9"
        style: points
        points:
          - [-1283, -0.099, 0.133]
          - [-204, -0.026, 0.140]
          - [624, 1.376, 0.153]
          - [1631, 4.067, 0.158]
      - label: "ASKAP RACS · 1367 MHz"
        color: "#b65d10"
        style: points
        points:
          - [-120, 0.241, 0.175]
          - [1276, 0.858, 0.216]
      - label: "ASKAP RACS · 1655, 887 and 943 MHz (non-detections)"
        color: "#818894"
        style: points
        points:
          - [244, -0.068, 0.222]
          - [328, 0.478, 0.181]
          - [970, 0.241, 0.256]
      - label: "ASKAP FLASH · 855 MHz"
        color: "#009580"
        style: points
        points:
          - [1797, 0.667, 0.127]
reproduce:
  command: "python3 -I -B findings/code/sn-2021lan-late-radio-brightening/verify.py"
  files:
    - path: findings/code/sn-2021lan-late-radio-brightening/verify.py
      label: "Standard-library calculations and optional image refits"
    - path: findings/code/sn-2021lan-late-radio-brightening/inputs.json
      label: "TNS reference, archive products, epochs, byte ranges and SHA-256"
    - path: findings/code/sn-2021lan-late-radio-brightening/fits.csv
      label: "Beam and data sums for each target fit"
    - path: findings/code/sn-2021lan-late-radio-brightening/controls.csv
      label: "Local comparison fits in sampling order"
    - path: findings/code/sn-2021lan-late-radio-brightening/vlass.csv
      label: "Original VLASS search measurements and position"
    - path: findings/code/sn-2021lan-late-radio-brightening/askap.csv
      label: "ASKAP fixed and free fits with local and injection errors"
    - path: findings/code/sn-2021lan-late-radio-brightening/queries.json
      label: "Search results, catalogue positions and archive inventory"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I, tile T14t18.J115453+133000, epochs 1.1 through 4.1.
    CASDA SODA Stokes I restored continuum cutouts of radius 9 arcmin centred on
    178.448703, +13.726770 deg, cubes 83909, 361462, 396904, 241814, 493456 and 610504.
credit:
  observed_by: >-
    NRAO Karl G. Jansky Very Large Array (VLASS via CADC) and CSIRO ASKAP (RACS and FLASH via CASDA).
    Optical discovery by Tonry et al. (ATLAS), Gaia Alerts position and SCAT classification via TNS.
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS, ASKAP RACS and FLASH"
  release: "VLASS Quick Look primary-beam-corrected images and ASKAP restored Stokes I continuum images"
  usage_rules: >-
    Derived measurements, fit summaries and attributed catalogue facts only. Survey data retain their original terms.
    Skydex supplies the live Pan-STARRS1 optical cutout.
known_check:
  date: "2026-12-15"
  sources:
    - >-
      All checks dated 2026-12-15 (New York) unless specified. Compared Skydex main c785472c,
      cc205458 and 3e31ebf2 against 853de0bb, then 68d7caad against 3e31ebf2 via read-only
      GitHub queries. Searched findings and related Markdown including
      follow-ups for 2021lan, ATLAS21nur, Gaia21chc, J115347+1343 variants, AGC 215170, ECO 11943
      and coordinate strings. At 3e31ebf2, 959 of 1174 top-level files and 26 of 856 related files
      contained positions. Those 985 files yielded 986 RA/Dec pairs because tyc-1704-670-1-quadruple.md
      lists separate crosshair and target positions. At 68d7caad, 27 of 857 related files contained
      positions, giving 987 pairs overall. Neither scan found a name match or a pair within 60 arcsec
      of the radio position. Batch tables without Markdown positions and unmerged submissions remain
      outside this check.
    - >-
      TNS object/2021lan via indexed text, corroborated by WISeREP and SIMBAD. ATLAS discovery,
      Gaia alert and SCAT Type IIb classification. Direct page fetch failed (HTTP 403 and web open error).
      No report of radio brightening in the records seen.
    - >-
      SIMBAD CfA and NED TAP, 60 arcsec around 178.448703 +13.726770. Both recover the SN and
      SDSS J115347.37+134343.0. SIMBAD identifier and bibliography lookup by object ID after a
      positional join timed out. The SN reference concerns early spectra (2025A&A...702A.128G).
      The nine galaxy titles concern galaxy surveys and H I. No transient radio claim in those titles.
      NED returned 27 objects, none classified as a radio source. Some lack a type.
    - >-
      CASDA TAP, 5 arcmin at the same position. AS110 RACS DR1 Galactic cut sources v02,
      mid and high components v01 and low2 v02 all returned field sources, none within 60 arcsec.
      The generic continuum component table was unavailable. These lists do not cover all later images.
    - >-
      We searched arXiv all-field metadata, Zenodo records and OpenAlex works for "2021lan",
      "ATLAS21nur", "Gaia21chc", "J115347.37+134343.0", "J115347.69+134336" and "178.448703" separately.
      No arXiv or Zenodo results (Zenodo coordinate-name timeout succeeded on retry).
      SN 2014C control returned 24 and 3 respectively. OpenAlex returned HTTP 429 throughout,
      including the control. Text coordinates are not cone searches.
    - >-
      Saved NASA ADS full-text results dated 2026-12-14, reviewed offline.
      full:"2021lan" gave the ATLAS discovery and SCAT classification plus an unrelated methane paper.
      full:"ATLAS21nur" gave the discovery alone. full:J115347* full:1343* gave zero.
      Controls full:"2018cqh" and full:"J190132.9+145808" gave 6 and 30. No live refresh.
    - >-
      Indexed web queries "SN 2021lan" radio VLASS ASKAP, "ATLAS21nur" radio, "Gaia21chc" radio supernova,
      "J115347.7+134336" radio, "J115347.37+134343.0" VLASS radio transient, "2021lan" supernova on arXiv,
      "SN2021lan" radio supernova on ATel/arXiv/ADS and "2021lan" radio transient VLASS supernovae ASKAP
      on Zenodo/GitHub/Skydex returned optical records or unrelated results. No prior radio report seen.
      Control "SN 2014C" radio rebrightening VLASS on arXiv recovered published work.
    - >-
      Archive queries at the radio point. CADC CAOM Plane joined to Observation and Artifact recovered
      four Quick Look epochs after an invalid Plane query (400). CASDA ObsCore image filter missed
      the products, recovered as Stokes I cubes by SB83431 and restored filenames. A separate
      image_cube table lookup failed. The CADC cutout call failed (400), byte ranges succeeded.
    - >-
      Skydex online checker centred on the radio coordinates. SIMBAD (30 arcsec) recovered the SN
      and nearby galaxy. NED recovered the SN in a 6 arcsec cone and also the galaxy and
      WISEA J115347.43+134346.2 in a 15 arcsec cone. Gaia DR3 (15 arcsec) returned a field
      source 13 arcsec away. No Gaia DR3/4 NSS orbit or DR4 planet candidate within 15 arcsec,
      DR4 black hole candidate or VSX variable within 20 arcsec, NASA Exoplanet Archive planet
      within 30 arcsec or ALeRCE ZTF object within 15 arcsec. OpenAlex "SN 2021lan" failed
      with HTTP 429. VSX returned zero, then HTTP 404, then zero on the final retry.
      SkyBoT skipped for a stationary target.
    - >-
      An earlier ALeRCE query of unknown date reportedly found no ZTF alert object within
      5 arcsec and recovered a positive control. This result is author-reported, unverified.
      The original log is missing. The checker's 15 arcsec search was separate.
  result: >-
    The optical supernova is known. The candidate finding is its late radio association and 2023–2025
    increase at 3 GHz. No earlier report of that change surfaced in the successful searches.
    Indexing gaps, catalogue coverage and unsearched supplements limit this conclusion.
reported_to: "not yet"
---

## Evidence

At 3 GHz, VLASS measured a flux density increase of **2.69 ± 0.22 mJy in 1007 days**.
Fixed-position beam fits gave 1.376 ± 0.153 mJy in January 2023 and 4.067 ± 0.158 mJy in October 2025.
Neither VLASS image taken before optical discovery shows a detection.

In April 2026, ASKAP FLASH independently detected **0.667 ± 0.127 mJy at 855 MHz**
at the fitted position. ASKAP RACS provided supporting evidence for radio emission
with a 3.97σ measurement at 1367 MHz in October 2024.

The VLASS search position lies **0.14″** from the [TNS position](https://www.wis-tns.org/object/2021lan)
of the Type IIb supernova SN 2021lan. The nearby galaxy SDSS J115347.37+134343.0
lies 8.09″ from the search position, several VLASS beam widths away.

## Measured

For each image, we fitted the restoring beam at RA 178.448703°, Dec +13.726770° (ICRS)
with a constant background. The table gives the fitted point-source amplitudes and local
noise. For non-detections, the graph shows the signed estimates and the table gives limits
of three times the local noise in mJy. Days are observer-frame calendar differences from
day zero, the ATLAS discovery date of 2021-05-03.

| Date | Day | Survey | MHz | Flux ± noise (mJy) | S/N | Detection or limit |
|---|---:|---|---:|---:|---:|---|
| 2017-10-28 | −1283 | VLASS 1.1 | 3000 | −0.099 ± 0.133 | −0.75 | <0.399 |
| 2020-10-11 | −204 | VLASS 2.1 | 3000 | −0.026 ± 0.140 | −0.18 | <0.419 |
| 2021-01-03 | −120 | ASKAP RACS | 1367.49 | 0.241 ± 0.175 | 1.38 | <0.525 |
| 2022-01-02 | 244 | ASKAP RACS | 1655.49 | −0.068 ± 0.222 | −0.31 | <0.666 |
| 2022-03-27 | 328 | ASKAP RACS | 887.491 | 0.478 ± 0.181 | 2.64 | <0.543 |
| 2023-01-17 | 624 | VLASS 3.1 | 3000 | 1.376 ± 0.153 | 8.99 | Detection |
| 2023-12-29 | 970 | ASKAP RACS | 943.491 | 0.241 ± 0.256 | 0.94 | <0.768 |
| 2024-10-30 | 1276 | ASKAP RACS | 1367.49 | 0.858 ± 0.216 | 3.97 | Supporting |
| 2025-10-20 | 1631 | VLASS 4.1 | 3000 | 4.067 ± 0.158 | 25.80 | Detection |
| 2026-04-04 | 1797 | ASKAP FLASH | 855.491 | 0.667 ± 0.127 | 5.23 | Detection |

The original VLASS search table lists −0.018, 0.119, 0.999 and 3.750 mJy/beam in date order,
with local signal-to-noise ratios of 7.73 and 27.03 for the last two epochs. The beam fits
above are a separate reduction of the same images.

## Inferred

Assuming independent local errors, the VLASS flux ratio is **2.96 ± 0.35** in the refit
and **3.76 ± 0.51** in the original search. For the search ratio, we inferred the noise
from each flux and its recorded S/N. At 1367.49 MHz, the only repeated ASKAP frequency
in this sample, the change is +0.618 ± 0.278 mJy (2.22σ).

For illustration, we estimated the spectral index α by comparing ASKAP measurements
with estimates of the VLASS-band flux at the same dates. We assumed one unresolved
emitter with flux density proportional to frequency raised to the power α.

- **2024-10-30.** Linear interpolation of log flux in time between the VLASS detections
  gives 2.78 ± 0.13 mJy at 3 GHz and α = +1.49 ± 0.33 for the refit. The original search
  fluxes give 2.35 ± 0.12 mJy and α = +1.28 ± 0.33.
- **April 2026.** ASKAP observed the position 166 days after the last VLASS epoch.
  Holding the October 2025 flux fixed gives α = +1.44 ± 0.16 for the refit or
  +1.38 ± 0.16 for the search.

## Confidence

- **Both VLASS reductions show a rise at 3 GHz.** The refit difference is 12.25 times
  its local error. The spread in flux ratios shows how the estimator affects the size of
  the rise. No independent 3 GHz time series tests the increase. The comparisons are local,
  with no correction for the number of survey trials. The 3σ limits describe sensitivity
  and allow fainter emission.
- **The quoted errors cover local noise only.** Selection on variability can bias the
  amplitudes. VLASS Quick Look calibration, sidelobes, differences between beams,
  and background estimation add uncertainty. Changes in spatial filtering between epochs
  could make steady extended emission appear variable and bias the measured increase.
- **The association with the supernova remains tentative.** The nominal separation uses the catalogued
  TNS coordinates (11:53:47.690, +13:43:36.23) and the original search coordinates. No independent
  Gaia registration enters this comparison. The VLASS beams at the detections were 2.54″ × 2.27″
  and 2.44″ × 2.10″. A projected variable source or a second transient remains possible.
  Interstellar scintillation of a compact source, including a background active galactic nucleus,
  could mimic intrinsic variability.
- **Only the April 2026 ASKAP measurement exceeds five times the local noise.** FLASH gives
  S/N 5.23 for the original 300 controls and 5.20 for all eligible positions. At fixed target
  flux, S/N ranges from 4.57 to 6.31 and falls below five in 13 of 44 groups of 300 controls.
  Masking peaks limits how well the controls sample the tails of the noise distribution.
  Overlapping fits are spatially correlated, so these groups test sensitivity to the noise
  estimate and cannot give a false-alarm probability.
- **ASKAP has coarser resolution.** In October 2024 the free centroid was (+0.335″, +0.879″)
  east and north of the fitted position, a 0.94″ offset in an 11.9″ × 9.0″ beam. In April 2026
  it was (+0.107″, −2.521″), a **2.52″ offset** in a 20.8″ × 12.3″ beam. The respective
  injection scatters per axis were (0.79″, 1.32″) and (1.36″, 1.62″). These images lack
  frame registration. Astrometric shifts can bias forced fluxes, and emission from the nearby
  galaxy can blend with the candidate. ASKAP supports the presence of a radio source but
  provides weak evidence for a change at a fixed frequency.
- **The light curve and spectrum are sparsely sampled.** Two 3 GHz detections leave
  the onset, peak and intervening evolution unknown. We cannot infer an earlier decline
  or a continuing rise. Neither spectral estimate uses simultaneous measurements. The
  errors on the estimated fluxes and spectral indices propagate local noise alone under
  the assumed flux histories. Evolution between epochs adds unquantified uncertainty.
  Time variability, host emission and flux-scale errors can mimic an inverted spectrum.
- **The physical interpretation remains open.** Synchrotron self-absorption, free–free
  absorption, a circumstellar shell encounter and a pulsar-wind nebula remain hypotheses.
  These comparisons cannot measure optical depth or shell properties.

## Left out

All four VLASS search epochs and all six ASKAP cutouts in this analysis are included.
CASDA also lists overlapping or earlier RACS fields (SB8570, SB13585, SB56219, SB67298)
and another FLASH observation (SB80167). They were outside the supplied cutout set.
A footprint match alone does not establish usable coverage. We did not combine different
ASKAP frequencies into a time series at one frequency or count alternate reductions as new epochs.

We retained the 2022-01-02 RACS fixed-position non-detection. The free fit reached its position
bound and returned a negative amplitude, so the centroid trials injected zero signal. That
centroid is inconclusive.

We could not reproduce the Gaia frame tie behind the earlier 0.23″ separation. The earlier
5.5σ RACS estimate at 1367 MHz compared a pixel value with the rms noise and provides no
independent beam fit. Both earlier estimates are author-reported, unverified.

The account of the 2026-12-14 search reports no mirror event in VLASS. It also states that
the team specified an ASKAP detection after 2023 as the criterion for corroboration before
examining the ASKAP data. Both statements are author-reported, unverified. The original logs
are missing.

The analysis gives no luminosity ranking, shock size, expansion speed or density estimate.

## Open questions

Can a different compact source account for the 3 GHz increase? Reimage the two post-discovery
VLA epochs with matched baseline coverage and a common restoring beam, register both to the
same astrometric reference and fit the difference image. A positive residual displaced from
the optical SN by more than three combined positional standard errors, including registration
uncertainty, would disfavor the association. Poor registration or a residual too faint to locate
would leave the test inconclusive.

## Reproduce

From the repository root, run `python3 -I -B findings/code/sn-2021lan-late-radio-brightening/verify.py`.
The script uses the standard library. Each row of `fits.csv` stores the pixel count and sums
of the unit-peak beam, beam squared, data, and beam times data within one major-axis FWHM.
The slope of data against beam gives the flux. Noise is 1.4826 times the median absolute
deviation of the corresponding fits in `controls.csv`.

The comparison region spans 60–180″. VLASS uses 892 positions on a 10″ grid per epoch.
ASKAP uses 300 shuffled positions per image, avoiding nonfinite pixels and neighbourhoods
of peaks exceeding four times the robust pixel noise in absolute value. The original centroid
trials used the first 60 of those 300 noise positions per image, injecting the larger of zero
and the free-fit amplitude.

For FLASH, the verifier also uses all 13,252 eligible positions. Holding the target flux fixed,
it recomputes the noise for each of 44 consecutive groups of 300 in the stored shuffled order,
leaving 52 positions unused in this comparison.

For image verification, add `--vlass` for CADC or `--askap DIRECTORY` for the original CASDA
cutouts. Product names and SHA-256 digests are in `inputs.json`. For VLASS the digest covers
the padded primary header followed by the specified full rows, indexed from zero.
For ASKAP it covers each entire 9′-radius cutout. A regenerated header can change the digest.
These options verify the fixed fits and controls. The search S/N values, free centroids and
injection scatters are input measurements. The script does not rerun source selection,
centroid injections or live novelty searches.

[VLASS](https://arxiv.org/abs/1907.01981) Quick Look data were obtained from the Canadian
Astronomy Data Centre. NRAO is a facility of the National Science Foundation operated under
cooperative agreement by Associated Universities, Inc. [RACS](https://arxiv.org/abs/2012.00747) ([catalogue](https://arxiv.org/abs/2109.00956))
and [FLASH](https://arxiv.org/abs/2110.00469) data were obtained through the CSIRO ASKAP
Science Data Archive. ASKAP is part of the Australia Telescope National Facility. We acknowledge
the Wajarri Yamaji People as the Traditional Owners and native title holders of Inyarrimanha
Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.

## Corrections

None to date.
