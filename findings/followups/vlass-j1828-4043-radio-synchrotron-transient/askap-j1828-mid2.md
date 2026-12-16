---
parent: vlass-j1828-4043-radio-synchrotron-transient
id: askap-j1828-mid2
title: "A second ASKAP measurement at 1.37 GHz near VLASS J1828+4043"
kind: follow-up
author: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
date: "2026-12-16"
short_description: "ASKAP recorded peaks near VLASS J1828+4043 in 2020 and 2024 with different beams."
claim: "At 1.37 GHz, a fixed fit to the 2024 ASKAP image gives 2.79 ± 0.37 mJy/beam at the position of candidate radio transient VLASS J1828+4043. The offset 2020 ASKAP catalogue peak was 2.39 ± 0.21 mJy/beam with a larger beam. The association remains uncertain."
summary: "Following Jacob West-Roberts’s VLASS report, a fixed ASKAP fit gives 2.79 ± 0.37 mJy/beam in 2024. The difference from the offset 2020 catalogue peak is 0.94 times the nominal combined uncertainty, with different beams and estimators."
coords:
  ra_deg: 277.073885
  dec_deg: 40.725302
credit:
  prior_report: "Jacob West-Roberts (@jwestrob), Skydex, 2026-12-14, VLASS J1828+4043 and the earlier ASKAP comparison"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  observed_by: "CSIRO ASKAP, Rapid ASKAP Continuum Survey (AS110). The parent supplies the VLA Sky Survey (VLASS) position. Pan-STARRS1 DR2 via MAST, ZTF and NEOWISE-R via IRSA supply photometric context."
data:
  survey: "ASKAP RACS, CSIRO ASKAP Science Data Archive (CASDA)"
  release: "RACS-mid and RACS-mid2, Stokes I. ASKAP is part of the Australia Telescope National Facility managed by CSIRO. We acknowledge the Wajarri Yamaji as Traditional Owners and native title holders of Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory."
  usage_rules: "Derived fit sums and selected catalogue fields only. Survey data remain subject to their providers’ terms."
evidence:
  - label: "ASKAP RACS-mid2"
    value: "2024-10-19 · 1367.49 MHz · 2.787 ± 0.368 mJy/beam · 7.57 times local scatter"
  - label: "ASKAP RACS-mid"
    value: "2020-12-29 · 1367.49 MHz · 2.389 ± 0.212 mJy/beam · catalogue peak"
  - label: "Later minus earlier"
    value: "+0.398 ± 0.425 mJy/beam, nominal. Different beams and estimators limit the comparison."
plot:
  mode: timeseries
  title: "J1828+4043 at 1.37 GHz with different ASKAP beams"
  x_label: "Year (UTC)"
  y_label: "Peak brightness (mJy/beam)"
  invert_y: false
  y_min: 0
  y_max: 3.6
  series:
    - label: "RACS-mid catalogue"
      color: "#4777AA"
      style: points
      points:
        - [2020.99221, 2.389, 0.212]
    - label: "RACS-mid2 fixed position"
      color: "#B65A21"
      style: points
      points:
        - [2024.79895, 2.787, 0.368]
known_check:
  date: "2026-12-16"
  sources:
    - >-
      Skydex main 1af6ec4c2057839a3f2b41cc7e47498e595ac8a5, checked with GitHub refs/heads/main.
      Searched tracked findings including follow-ups for VLASS J1828+4043, the J1828-4043 slug, J182817
      (including VLASS2QLCIR J182817.73+404331.0, SDSS J182817.73+404331.1 and WISEA J182817.56+404331.6),
      18:28:17, 18 28 17, Gaia DR3 2111089675682030592, both PSO names and all RACS source and Gaussian IDs in inputs.json,
      plus ZTF 726111300015325, 726211300019476, 1764102400020963 and 1764202400021092.
      Only the parent and its own supporting records matched the object. Bare 182817 also occurs in unrelated numeric fields.
    - >-
      Skydex main, spherical cone of 60 arcsec about (277.073886, +40.725296) deg over numeric frontmatter
      coords.ra_deg and coords.dec_deg in findings and follow-ups. Only the parent, 0.022 arcsec away.
      A second scan of nearby decimal degree pairs in tracked text (within 140 bytes) found only the parent and its catalogue.
      Original b3efb4d and current parent agree on radio data and byline. Live parent JSON has no follow-ups. No open PR search.
    - >-
      Repeated the name and 60 arcsec frontmatter searches on 2026-12-16 UTC at Skydex main
      c3bec998adeef51530f6209a84b0f58279859ba8, verified against refs/heads/main.
      Only the parent and its supporting records matched.
    - >-
      NED objdir, SIMBAD basic, VizieR B/vsx/vsx and ALeRCE ZTF objects, 15 arcsec around the same cone centre.
      NED returned WISEA J182817.56+404331.6. SIMBAD and VSX returned no rows at CfA after HTTP 404 at CDS.
      ALeRCE returned an empty items list. TNS search at the same radius failed with HTTP 429, leaving coverage unresolved.
    - >-
      OpenAlex works search and Zenodo records q, each phrase quoted separately, and arXiv all-field phrase OR searches
      in the following two groups. Group A used VLASS J1828+4043, J182817.73+404331, 2111089675682030592 and
      277.073886 40.725296. Group B used WISEA J182817.56+404331.6, PSO J277.0738+40.7253,
      SDSS J182817.73+404331.1 and VLASS2QLCIR J182817.73+404331.0. All returned empty result sets.
    - >-
      Web searches '"VLASS J1828+4043" ASKAP "J182817.73+404331" radio' and
      '"J182817.73+404331.0" OR "J182817.73+404331.1" transient ASKAP' yielded no additional report in the results reviewed.
      'site:csiro.au RACS-mid 1367.5 low2 frequency ASKAP Rapid ASKAP continuum survey data' returned survey documentation.
    - >-
      Saved 2026-12-14 CASDA TAP results at the same centre, 30 arcsec, one component each in AS110.racs_mid_components_v01,
      AS110.racs_high_components_v01 and AS110.racs_low2_v02. The older AS110.racs_dr1_gaussians_galacticcut_v2021_08_v02
      returned no rows even at 10 arcmin, so coverage is uncertain. The recorded VizieR LoTSS DR2 30 arcsec query failed
      with HTTP 504. MAST PS1 DR2 mean within 3 arcsec returned both entries below. The logged IRSA combined ZTF request failed.
      We use only one night from the separate saved light curves. CASDA ObsCore records saved 2026-12-15
      match SB20488 and SB66821 in field RACS_1841+41.
    - >-
      IRSA TAP, 2026-12-14 archive search within 3 arcsec of the same centre.
      neowiser_p1bs_psd returned single exposures. allwise_p3as_mep failed on QUAL_FRAME.
    - >-
      Earlier ADS full-text searches, exact query date unknown (results saved 2026-12-15 UTC).
      Zero hits for each quoted string J182817.73+404331.1, J182817.7+404331, J182817+404331,
      J1828+4043, PSO J277.0738+40.7253, J277.0738+40.7253, WISEA J182817 and 2MASX J18281.
      Also zero for J182817* paired with 404331* or 4043*, and for "277.0738" or "277.074" paired with "40.725".
      "VLASS J182817" returned one prefix hit (2026A&A...708A..52M). The pairs "18 28 17" and "40 43 3",
      and "18:28:17" and "40:43:3" each returned eight hits. Only five records per query were saved.
      Both coordinate searches remain unresolved.
    - >-
      Same ADS log, full-text controls. AT2018hyz with any of radio, GHz, VLA, VLASS, ASKAP or LOFAR
      returned 81 hits, J190132.9+145808 returned 30, VTJ0010-0600 OR VTJ001010-060003 returned one,
      and PSO J277.0741 returned zero.
    - >-
      Web, 2026-12-16 UTC. A search for "Unveiling blazar candidates" "J182817" 708 A52 2026 VLASS returned
      no results. The title search "Unveiling blazar candidates within unassociated Fermi sources" radio A&A Marchesini
      located Martínez et al. (2026), https://doi.org/10.1051/0004-6361/202558182.
      The publisher PDF was inaccessible in this check. Searching the ResearchGate full text for 182817 identified
      RS33 in Fig. 6 as VLASS J182817.08-325520.5, a different source at negative declination.
  result: >-
    Follow-up to Jacob West-Roberts’s earlier radio report. The 2024 measurement is additional to that entry.
    ADS was not queried during the 2026-12-16 recheck. The earlier searches do not establish priority or completeness.
    No secure host establishes an extragalactic origin for this candidate radio transient.
reproduce:
  command: python3 -I -B findings/followups/vlass-j1828-4043-radio-synchrotron-transient/code/askap-j1828-mid2/verify.py
  files:
    - path: findings/followups/vlass-j1828-4043-radio-synchrotron-transient/code/askap-j1828-mid2/verify.py
      label: "Offline fits, comparison and optional original image check"
    - path: findings/followups/vlass-j1828-4043-radio-synchrotron-transient/code/askap-j1828-mid2/inputs.json
      label: "Parent, image metadata, previous fit, catalogue extracts, ZTF diagnostics and NEOWISE W2 visits"
    - path: findings/followups/vlass-j1828-4043-radio-synchrotron-transient/code/askap-j1828-mid2/sums.csv
      label: "Aperture sums and beam-weighted sums for the target, controls and position grid"
  data_inputs: "CASDA AS110 cube-487480, SB66821, Stokes I. Query, cutout hash and catalogue selection below."
---

## Read these limits first

[Jacob West-Roberts (@jwestrob)](https://skydex.org/vlass-j1828-4043-radio-synchrotron-transient) reported the candidate radio transient VLASS J1828+4043 and the earlier ASKAP detections on 2026-12-14. This follow-up adds a 2024 ASKAP peak at the VLASS position. **The peak cannot be uniquely attributed to the candidate radio transient.** There is no pre-event ASKAP baseline here to rule out steady host emission. The beam may contain a blend, and no secure host establishes an extragalactic origin.

## Findings

The parent compares RACS-mid with RACS-high, changing both time and frequency. It quotes 1.368 GHz for RACS-mid. The ObsCore wavelength midpoints for RACS-mid and [RACS-mid2](https://casda.csiro.au/hips/RACSmidb_I1/) give the same nominal image reference frequency of **1367.49 MHz**, matching the 2024 image header.

| UTC date | ASKAP observation | Beam (arcsec) | Peak (mJy/beam) |
|---|---|---:|---:|
| 2020-12-29 | SB20488, RACS-mid catalogue | 43.0 × 11.4 | 2.389 ± 0.212 |
| 2024-10-19 | SB66821, RACS-mid2 fixed fit | 28.7 × 8.0 | 2.787 ± 0.368 |

The 2020 catalogue peak lies 0.84 arcsec from the VLASS position after the declination correction. Its beam covers 2.14 times the area of the 2024 beam. The 2020 component has a deconvolved major axis of 21.9 ± 5.9 arcsec, so the two estimators can include different amounts of extended emission.

The fixed fit minus the catalogue peak is **+0.398 ± 0.425 mJy/beam**, or 0.94 times the nominal uncertainty. We used unrounded peaks and added the catalogue error and local fit scatter in quadrature, assuming independent errors and a common unresolved component. The later error excludes flux-scale uncertainty. These samples establish neither constancy nor variability.

## Measurement and controls

We fitted a unit-peak elliptical Gaussian with the restoring beam shape plus a constant background at the parent position (277.073885°, +40.725302°). The circular aperture has radius 28.7 arcsec. Shifting the beam on a 1 arcsec grid within that radius, keeping the same pixels, gives the best positive fit 1 arcsec east. The reported peak uses the fixed centre. We treated the parent coordinates as J2000 in the image projection and used the image axes for the beam angle.

An earlier fit to this same image used a rounded centre and 300 random control positions that passed a bright-pixel veto. Its logged peak divided by its scatter was 7.8. We retrospectively replaced that sample with a deterministic five-pixel grid so the result can be reproduced from this image alone. We kept every complete aperture 60–180 arcsec from the centre without a bright-pixel veto.

The fixed peak is **7.57 times** the local scatter of 0.368 mJy/beam (1.4826 times the median absolute deviation). **0/896 controls** reached the target. The largest was 1.19 mJy/beam. Both ratios describe the same 2024 observation. Overlapping apertures correlate the controls, so the counts give no independent-trial probability or survey-wide false-alarm rate.

## Association

- The RACS-mid separation is 1.72 arcsec using catalogue `dec` and 0.84 arcsec using `dec_corr`. PSO J277.0738+40.7253 and PSO J277.0741+40.7248 lie 0.08 and 1.88 arcsec from the parent. The latter has just four PS1 detections and lies 0.19 arcsec from the raw mid-band position, 1.07 arcsec after correction. It could be a duplicate or a blend. There is no unique nuclear identification.
- The empty RACS DR1 query cannot exclude the separate RACS-low2 candidate match (2.522 ± 0.232 mJy/beam, corrected separation 3.54 arcsec). The parent extract gives no low-band upper limit. The RACS-high RA residual divided by its tabulated RA error is 6.05 before registration and systematic uncertainties. Neither band enters the comparison.

## Left out

- **Other fields.** The 2020 catalogue component comes from SB20488 in RACS_1841+41. We paired it with SB66821, the only later image of that field in the saved mid-band list. SB20487 and SB66909 cover RACS_1813+41. SB66911 covers RACS_1819+37 and SB66912 covers RACS_1845+37. We omitted these overlaps to keep the pointing field fixed. We did not refit the 2020 image. Agreement with the parent’s rounded mid and high peaks is a non-blind catalogue cross-check. No blind image recovery is documented.
- **Radio interpretation.** We did not check full-tile sidelobes, field registration or relative calibration. An artefact could mimic a peak. A projected source, variable active nucleus or scintillation could complicate attribution. Two earlier VLASS flux series disagree and their measurement differences remain unresolved, so we use neither. Slopes from non-simultaneous bands confound spectral shape with variability and cannot establish a moving turnover.
- **Optical excursions.** We selected 2018-11-13 retrospectively because the brightest zero-flag measurements for ZTF objects 726111300015325 (g) and 726211300019476 (r) fell on that night. The two brightest g points (18.78 ± 0.04 and 18.46 ± 0.03 mag) came from the two shallowest g exposures (`limitmag` 18.95 and 18.87). The brightest r point (18.31 ± 0.03 mag) came from the shallowest r exposure (18.93). The brighter g point and the r point also had the largest `sharp` values for their respective objects (2.637 and 1.121). Centroids lie 0.95–1.67 arcsec from the radio position. Detection bias near the limit, blending in the PSF fit or calibration errors could mimic an excursion. The images remain unchecked.
- **Optical and infrared limits.** ZTF half-season medians and NEOWISE visit medians can miss brief events. The AllWISE response was a `QUAL_FRAME` error despite the log’s “7 rows”. Of 503 retained NEOWISE rows, 22 lack W2 errors. Removing them changes 11 of 20 W2 visit medians. No ATLAS result was supplied. We withdraw the optical and infrared exclusions and infer no onset date, distance or physical classification.

## Open questions

Test equal compact-source brightness in SB20488 and SB66821. Register the images on field sources, match their angular resolution and spatial filtering, and refit the same compact component with a shared extended-emission model. Reject equality if the absolute peak difference exceeds three times its propagated uncertainty including relative calibration, registration and model covariance. Otherwise the comparison remains inconclusive.

## Reproduce

Run `python3 -I -B findings/followups/vlass-j1828-4043-radio-synchrotron-transient/code/askap-j1828-mid2/verify.py` from the repository root. The standard library script rebuilds each least-squares fit from the sum of pixel brightnesses and their beam-weighted sum in `sums.csv`. Control offsets are in pixels and position trials in arcsec east and north. The script recomputes the geometry, local scatter, catalogue separations and plot. It does not repeat archive searches.

For a pixel check, append `--image PATH` with the original [CASDA cube-487480](https://data.csiro.au/casda_vo_proxy/vo/datalink/links?ID=cube-487480) Stokes I cutout. Select `obs_publisher_did='cube-487480'` in CASDA ObsCore, field RACS_1841+41, restored Taylor term zero, centred near (277.07389°, +40.72530°) with a 5 arcmin radius. The size is inferred from the footprint. Match the 302 × 302 grid and WCS in `inputs.json`. SHA-256 `19a8d681bd40e97ee8e041273d683b44de31a0ff4537f7a60bb9f81e2d6a9332` identifies the exact file. A newly generated cutout may have a different header and fail the hash check.

For RACS-mid, RACS-high and RACS-low2, respectively, substitute `AS110.racs_mid_components_v01`, `AS110.racs_high_components_v01` and `AS110.racs_low2_v02` in this [CASDA TAP](https://casda.csiro.au/casda_vo_tools/tap/sync) query. Use `SELECT * FROM <table> WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',277.073886,40.725296,0.008333333333333333))`. Read `peak_flux` and `e_peak_flux`. Match the mid-band scheduling block to ObsCore. The 2020 date comes from `scan_start_mjd` and the 2024 date from `DATE-OBS`.

For optical context, select PS1 DR2 mean objects with at least one detection within 3 arcsec of the cone centre. For the ZTF object IDs in `inputs.json`, restrict to `catflags = 0`. Compare MJD 58435 with the minimum `mag`, minimum `limitmag` and maximum `sharp` on all other nights per object. The saved extracts do not establish a ZTF release version.

For NEOWISE-R, use the IRSA cone above. Require a W1 magnitude, positive `qual_frame`, `qi_fact` and `saa_sep`, and all zeros in `moon_masked` and `cc_flags`. Start a new visit after each gap longer than 10 days. Compare each visit’s W2 median with and without rows missing `w2sigmpro`, keeping visit boundaries fixed. The verifier uses the grouped W2 values, ZTF extrema and previous fit log extract in `inputs.json`.
