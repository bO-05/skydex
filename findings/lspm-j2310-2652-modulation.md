---
id: lspm-j2310-2652-modulation
name: "LSPM J2310+2652 (TIC 2053969695)"
short_description: "ZTF and TESS detect a candidate 8.647-minute brightness cycle near the known white dwarf LSPM J2310+2652."
claim: >-
  ZTF detects a candidate 8.647-minute brightness modulation in g, r and i
  near LSPM J2310+2652. TESS detects the modulation in two sectors.
claim_type: new discovery
kind: white-dwarf-variable-candidate
status: candidate
moving: false
known_host: true
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  survey: ps1
  fov_arcsec: 60
  blink_surveys: ["ps1", "legacy"]
  scale_label: "Field centred on Gaia DR3 at J2016.0"
coords:
  ra_deg: 347.68283357018
  dec_deg: 26.87231864243
  epoch_mjd: null
identifiers:
  - "TIC 2053969695"
  - "Gaia DR3 2845218578639288576"
  - "LSPM J2310+2652"
  - "SDSS J231043.50+265219.3"
  - "USNO-B1.0 1168-00611176"
summary_rows:
  - label: "ZTF light period"
    value: "8.64705 min"
    dim: "1,628 measurements on 538 nights constrain the period through 2021-12-02"
  - label: "ZTF semi-amplitude"
    value: "g 24.9 ± 1.4, r 16.5 ± 1.1, i 12.7 ± 2.1 mmag"
    dim: "Single sinusoid per filter at the joint frequency"
  - label: "TESS semi-amplitude"
    value: "1.09 ± 0.15% and 1.11 ± 0.14%"
    dim: "Single sinusoid per sector (56, 83) in crowding-corrected flux"
viewer_data:
  plot:
    mode: scatter
    title: "LSPM J2310+2652 · ZTF brightness over one cycle"
    x_label: "ZTF phase at 166.53073233 cycles/day"
    y_label: "Brightness above baseline (mmag)"
    x_min: 0
    x_max: 1
    y_ref: 0
    series:
      - label: "ZTF g"
        color: "#0f9270"
        style: points
        points: [[0.03125, 13.36], [0.09375, 2.87], [0.15625, -10.07], [0.21875, -18.11], [0.28125, -12.3], [0.34375, -23.35], [0.40625, -16.31], [0.46875, -18.12], [0.53125, -21.47], [0.59375, -19.26], [0.65625, 4.86], [0.71875, 11.03], [0.78125, 18.7], [0.84375, 29.7], [0.90625, 27.79], [0.96875, 29.48]]
      - label: "ZTF r"
        color: "#dc5644"
        style: points
        points: [[0.03125, 10.39], [0.09375, 5.12], [0.15625, -8.4], [0.21875, -14.77], [0.28125, -12.01], [0.34375, -15.14], [0.40625, -8.63], [0.46875, -16.49], [0.53125, -8.87], [0.59375, -11.52], [0.65625, -3.63], [0.71875, 10.02], [0.78125, 11.66], [0.84375, 22.93], [0.90625, 14.14], [0.96875, 14.56]]
      - label: "ZTF i"
        color: "#7354bb"
        style: points
        points: [[0.03125, 8.89], [0.09375, 5.31], [0.15625, -19.61], [0.21875, -12.28], [0.28125, -5.64], [0.34375, 0.84], [0.40625, -10.08], [0.46875, -22.31], [0.53125, -11.79], [0.59375, -17.72], [0.65625, 8.79], [0.71875, 3.4], [0.78125, 11.71], [0.84375, 15.43], [0.90625, 8.6], [0.96875, 11.02]]
reproduce:
  command: "python3 -I -B findings/code/lspm-j2310-2652-modulation/verify.py"
  files:
    - path: findings/code/lspm-j2310-2652-modulation/verify.py
      label: "Offline fits, cuts, controls and viewer check"
    - path: findings/code/lspm-j2310-2652-modulation/derive.py
      label: "Optional reduction from checksum-matched originals"
    - path: findings/code/lspm-j2310-2652-modulation/ztf.csv
      label: "ZTF residual magnitudes, errors, times, offsets and flags"
    - path: findings/code/lspm-j2310-2652-modulation/s56.csv
      label: "TESS sector 56 relative flux and rejected rows"
    - path: findings/code/lspm-j2310-2652-modulation/s83.csv
      label: "TESS sector 83 relative flux and rejected rows"
    - path: findings/code/lspm-j2310-2652-modulation/field.json
      label: "Gaia and transient records, SPOC metadata and historical search summaries"
  data_inputs: >-
    IRSA ZTF nph_light_curves, POS=CIRCLE 347.682583 26.872278 0.0008055555555556
    (degrees), all bands. The 2.9 arcsec cone selects object IDs around the
    MASTER position. Keep their full light curves without an epoch cone cut.
    MAST SPOC TIC 2053969695 sectors 56 and 83, 120 s s_lc.fits products.
    Exact keys in field.json and SHA-256 in derive.py.
credit:
  observed_by: >-
    Palomar Zwicky Transient Facility (ZTF), NASA TESS (Ricker et al. 2015),
    SPOC (Jenkins et al. 2016), GI programs G05115 and G06028 (Robert Aloisi),
    G05084 and G06049 (Andrew Vanderburg). Field and historical context from
    ESA Gaia/DPAC, MASTER-Amur (Podvorotny et al. 2012) and the Catalina
    Real-time Transient Survey (Drake et al. 2009).
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "ZTF and TESS"
  release: >-
    IRSA public ZTF light curves retrieved 2026-12-14 (release number unrecorded),
    TESS SPOC two-minute light curves retrieved 2026-12-15,
    Gaia DR3 via CDS VizieR I/355, Gaia DR4 via ESA TAP and Catalina CSDR2.
  usage_rules: >-
    Reduced measurements and cited catalogue values. Original products remain
    subject to their providers' terms. ZTF observations at Palomar Observatory
    (Samuel Oschin Telescope, NSF AST-1440341 and AST-2034437, Bellm et al. 2019,
    Masci et al. 2019) via the NASA/IPAC Infrared Science Archive, operated by
    Caltech with NASA funding. NASA's Explorer Program funded TESS. STScI
    operates MAST through AURA under NASA contract NAS 5-26555. Gaia data
    processed by DPAC with national funding including the Gaia Multilateral
    Agreement (Gaia Collaboration 2016, 2023). For the prior variability flag
    and classification we credit the Gaia Collaboration (DR4, arXiv:2612.06191),
    Gavras et al. (general variability detection, arXiv:2612.05842) and
    Chornay et al. (classification, arXiv:2612.02893). CDS SIMBAD and VizieR,
    AAVSO VSX and ExoFOP-TESS supplied catalogue checks.
known_check:
  date: "2026-12-15"
  sources:
    - >-
      Checks dated 2026-12-15 Eastern unless stated. GitHub macrogrants/skydex main
      8b0dadca refreshed through c40710cf to 22d2b3b2. Searched findings including follow-ups,
      2,026 Markdown files and associated CSV, TSV, PSV, TXT and JSON (8,407 files
      total), for the TIC, all four field Gaia IDs, 2310+2652, J231043 with 2652,
      USNO suffix, five ZTF object IDs and both alert names below. No match. No position within
      60 arcsec of the Gaia DR3 coordinates among 193,380 pairs from ra_deg
      and dec_deg keys and common decimal table columns. Repeating the search
      at cc205458 across 8,439 files (2,031 Markdown) and 193,517 positions
      again gave no identifier or position match. Other formats and unmerged
      submissions could be missed.
    - >-
      SIMBAD CfA TAP basic and ids within 60 arcsec of 347.68283357 +26.87231864
      returned LSPM J2310+2652 (WD*), MASTER OT J231043.82+265220.2 (SN?)
      and SDSS J231044.01+265228.7 (galaxy). The white dwarf's SIMBAD row
      links the Gaia DR3, SDSS and USNO identifiers above. The ten reference
      titles for Gaia DR3 2845218578639288576 include Lépine & Shara
      (2005, AJ 129, 1483) and Gentile Fusillo et al. (2021, MNRAS 508, 3877).
      No period identified from titles. VSX via CfA VizieR B/vsx/vsx,
      same cone, no rows. Control 47.0422 +40.9556 recovered bet Per.
    - >-
      ExoFOP-TESS https://exofop.ipac.caltech.edu/tess/target.php?id=2053969695
      links the Gaia source and shows zero Observing Notes. The table at
      https://exofop.ipac.caltech.edu/tess/edit_obsnotes.php?id=2053969695
      was empty. download_nearbytarget.php by TIC with output=csv identified
      the other three Gaia sources in the field extract. download_obsnotes.php
      by tid for the target and TIC 90883172, 2053969694 and 2053969711 returned
      headers only. Control TIC 261136679 returned three notes.
    - >-
      HEASARC TESS target_lists/sector056_targets_lists/GI_S056.csv and
      sector083_targets_lists/GI_S083.csv list TIC 2053969695 under
      G05115 and G05084 in sector 56, G06049 and G06028 in sector 83.
      HEASARC approved-programs.html links those codes to the investigators
      credited above. Target selection supplies no period. MAST stpubdata
      prefix tess/public/tid/s{0056,0083}/0000/0020/5396/9695/ contains
      both two-minute and fast products in each sector.
    - >-
      VizieR I/355/gaiadr3 at the MASTER position (30 arcsec) gives
      VarFlag NOT_AVAILABLE for source 2845218578639288576. ESA Gaia DR4
      TAP for that source_id gives gaia_source.phot_variable_flag VARIABLE,
      an empty classifier_best_class_name in vari_classifier_result and
      no vari_short_timescale row. The prior flag supplies no period.
    - >-
      arXiv API all fields, OpenAlex works search and Zenodo records q, each
      with two sets of quoted terms joined by OR. Set one used 2053969695,
      2845218578639288576 and LSPM J2310+2652. Set two used J231043, WDJ231043,
      347.68283357 and 23:10:43.88. Both sets gave zero results on all three.
      Control WD 1856+534 gave 15, 103 and 6 respectively. The first Zenodo
      control timed out and the smaller response succeeded. These are text
      searches with incomplete table coverage. No fresh ADS search.
    - >-
      The 2026-12-14 ADS full-text search by Gaia ID, TIC, LSPM name and
      J231043 variants reportedly found ATel 4387. The 2026-12-15 arXiv
      table search reportedly found no match. Both are author-reported,
      unverified. The query and table-search logs are unavailable.
    - >-
      The indexed web searches and results are author-reported, unverified.
      No dated result extract is available. Search terms included the TIC,
      Gaia ID, LSPM name, J2310+2652, WDJ231043 with 265219 and 231043.50+265219,
      combined with period, rotation, variability, ZTF, TESS or 8.647.
      The author found no independent period report and located the Bright
      Supernovae 2012 index using J231043.82+265220.2 with MASTER ATel 4387.
    - >-
      The telegram web preview failed. Direct retrieval of
      https://www.astronomerstelegram.org/?read=4387 confirmed the transient
      report and no periodicity claim.
    - >-
      Skydex online checker at the listed coordinates. SIMBAD returned the
      same three objects and Gaia DR3 the target and closest listed neighbour.
      ALeRCE returned ZTF19abnbmmu and ZTF20acuaytc. NED returned the MASTER
      alert and GALEXASC J231043.56+265219.8. These nearby alert and galaxy
      matches establish neither target aliases nor periods.
    - >-
      A draft VSX request returned HTTP 404, then the final draft check found
      zero variables within 20 arcsec. Both checks during the first revision
      returned HTTP 404. An isolated 20 arcsec retry succeeded with zero
      matches, consistent with the separate 60 arcsec query.
    - >-
      Successful checks found no Gaia DR3/DR4 NSS orbit within 15 arcsec,
      Gaia DR4 black hole candidate within 20 arcsec, Gaia DR4 planet candidate
      within 15 arcsec or NASA confirmed planet within 30 arcsec. OpenAlex
      returned no exact-phrase hit for TIC 2053969695 or Gaia DR3 2845218578639288576.
      We skipped SkyBoT for a stellar target.
    - >-
      Later repeats included a VSX HTTP 404 followed by an isolated 20 arcsec
      query with zero matches. The DR4 and DR3 NSS queries timed out on
      different runs, each succeeding with zero matches on the other run.
      OpenAlex returned HTTP 429 on repeats of the TIC query.
    - >-
      IRSA ZTF repeat of the listed cone with FORMAT=csv timed out twice
      (30 and 90 seconds). The IRSA DR24 documentation request returned
      HTTP 404. The release of the checksum-matched 2026-12-14 snapshot
      remains unknown.
  result: >-
    The star, generic variability and a nearby transient alert are known.
    Successful searches through 2026-12-15 found no earlier independent report
    of this particular light period. Priority remains uncertain.
reported_to: "not yet"
---

## Evidence

ZTF photometry from 2018–2021 gives a light period of 8.64705 min near LSPM J2310+2652. TESS detects the signal at the ZTF frequency in both sectors. With phase fitted separately in each sector, the TESS semi-amplitudes are 1.09 ± 0.15% in sector 56 and 1.11 ± 0.14% in sector 83.

**Position.** The white dwarf’s proper motion is +443.215 mas/yr east and +82.111 mas/yr north. The 1,620 ZTF measurements within 0.5 arcsec of its linearly propagated position give Δχ² = 798.5 at the joint frequency. This supports an association with the moving source. At J2016.0 the nearest neighbour listed in Gaia DR3, source 2845218952300029184, was 12.08 arcsec away.

**ZTF filters.** All three filters reach minimum light at similar phases. The semi-amplitude is largest in g.

| ZTF filter | Retained | Constrain period | Semi-amplitude (mmag) | Phase of minimum light | Separate local peak (cycles/day) |
|---|---:|---:|---:|---:|---:|
| g | 626 | 625 | 24.9 ± 1.4 | 0.390 | 166.53075 |
| r | 824 | 823 | 16.5 ± 1.1 | 0.386 | 166.53073 |
| i | 180 | 180 | 12.7 ± 2.1 | 0.386 | 166.53062 |

**Recurrence.** At the joint frequency, the 462 measurements from the first two ZTF seasons give a semi-amplitude of 17.2 ± 1.6 mmag. The remaining 1,166 measurements that constrain the period through 2021 give 19.6 ± 0.9 mmag. Fitting the frequency separately in each subset gives periods of 8.647062 and 8.647058 min, respectively. These fits support recurrence within the sampled seasons.

## Measured

Unless otherwise specified, we fitted a single sinusoid to individual measurements at the common frequency to estimate amplitudes and phases.

**ZTF.** We retained 1,630 measurements on 540 nights defined by integer MJD from 2018-05-08 to 2022-10-08. The joint model uses a common sine and cosine and weights each measurement by the inverse square of its magnitude error. We fitted 18 intercepts, one for each observed combination of object ID and season, with season defined as floor((MJD − 58150)/365.25).

Each 2022 measurement (April 17 in r and October 8 in g) has its own intercept and therefore zero residual at every frequency. Omitting these measurements leaves Δχ² unchanged. Only 1,628 measurements on 538 nights through 2021-12-02 constrain the period.

We scanned 801 frequencies across ±0.01 cycles/day around the earlier ZTF trial of 8.64717 min. The improvement over intercepts alone is Δχ² = 85.8 at that trial, 807.7 at the best grid point and 808.2 after refinement to f = 166.53073233 cycles/day (8.647053 min). The trial and fit diverge by 2.95 cycles across the informative span and 3.65 across the file endpoints.

The viewer folds the 1,628 measurements that constrain the period at the full fitted frequency (166.53073233 cycles/day to eight decimal places). Phase zero is ZTF HJD 2459000.5. We subtracted the weighted mean magnitude for each object ID and season, then calculated the inverse-variance weighted mean in each of 16 phase bins per filter. Positive values indicate greater brightness.

**Waveform.** Adding a second harmonic at 2f and refitting both terms at fixed f improves χ² by 34.36. The harmonic has a semi-amplitude of 3.935 ± 0.760 mmag with errors grouped by night. The joint model’s minimum light shifts from phase 0.389 to 0.442. Adding f/2 and 1.5f separately to the single sinusoid gives inconclusive improvements of 4.67 and 1.43, respectively.

**TESS.** We divided the two-minute SPOC PDCSAP fluxes by the sector median and refitted them with equal weights and a separate offset per half day of BTJD (BJD TDB − 2457000). We fitted the semi-amplitudes at the ZTF frequency and located the peaks in the final column by varying the frequency within ±0.10 cycles/day of the earlier ZTF trial.

| Sector | First retained day | Cadences | Semi-amplitude | CROWDSAP | Local peak (cycles/day) |
|---|---|---:|---:|---:|---:|
| 56 | 2022-09-02 | 16,445 | 1.09 ± 0.15% | 0.368 | 166.5298 |
| 83 | 2024-09-05 | 17,330 | 1.11 ± 0.14% | 0.405 | 166.5256 |

The offsets of both TESS peaks from the ZTF frequency are small compared with the inverse sector spans (0.036 and 0.040 cycles/day). These scales describe the sampling.

## Inferred

The position and proper motion make the white dwarf a plausible source of the modulation. If surface structure produces one or two brightness cycles per turn, the spin period could be P or 2P, where P is the measured light period.

## Confidence

**Recurrence and timing.** The repeated ZTF and TESS detections give us high confidence that the signal recurs. Both ZTF subsets contributed to the choice of joint frequency. Gaia DR4 already flags variability but supplies no period here.

Refitting the local TESS peak after omitting each half-day in turn gives jackknife standard errors of 0.00293 and 0.00237 cycles/day for sectors 56 and 83. The sector 83 peak lies 0.00509 cycles/day below the joint ZTF frequency, about 2.15 local standard errors. Noise, phase drift or beating between nearby modes could account for the sector 83 offset. The stability of the period and the cycle count across gaps remain uncertain.

For ZTF we used the supplied HJD values. [IRSA documents mid-exposure HJD for ZTF DR6](https://irsa.ipac.caltech.edu/data/ZTF/docs/releases/dr06/src/dr06.html). The clock standard and exposure reference for this unversioned snapshot remain unknown. Phases are survey-relative. We kept HJD and BTJD separate and did not align phases across surveys or bridge the TESS gap.

**Source and mechanism.** The source and physical cause remain uncertain. The ZTF centroid cut cannot exclude unresolved light. Seeing changes could alter how much neighbouring light enters the ZTF measurements. Aperture losses and background subtraction could also produce apparent changes.

In the crowded TESS aperture, SPOC estimates that the white dwarf contributes only about 37% and 41% of the raw light in sectors 56 and 83. The PDCSAP correction assumes a source location, so its amplitude cannot identify the variable star. A blended background variable or eclipsing binary could contribute the cycle.

The harmonic establishes neither a rotation nor an orbital period of 2P. Pulsation, a variable companion and orbital modulation in an unresolved pair remain possible. The data do not uniquely identify the host, spin, magnetism or a merger origin.

**Fit uncertainties.** The single sinusoid fitted to the ZTF data averages over filter differences and leaves χ² = 2,200.27 for 1,610 residual degrees of freedom at fixed f. A local unit drop in Δχ² gives a period interval of 8.6470517–8.6470535 min. This interval assumes a stationary waveform and independent Gaussian errors with the quoted variances. The excess scatter, correlated noise, aliases and waveform uncertainty limit that interval.

The semi-amplitude errors are fixed-frequency linearized sandwich estimates grouped by MJD night for ZTF and by half day for TESS. They allow correlations within a block and ignore correlations across blocks. The phase values are descriptive.

**Search controls.** The TESS signal guided the narrow ZTF frequency search. We flipped the signs of the ZTF offset-model residuals by night across all filters and rescanned the same 801 frequencies. The earlier run on the same data (seed 20261214) recorded 0/5,000 maxima reaching 807.7, with a maximum of 76.19. The new run (seed 20261215) gave 0/199, maximum 61.42 and a plus-one estimate of 0.005 under night-wise sign symmetry. These are separate local controls. Neither accounts for TESS target selection or wider searches.

Equal weights, a single offset per object ID and separate fits to the most sampled g and r IDs all give local peaks near 166.531 cycles/day. On every other grid point shifted by −2, −1, +1 and +2 times 1.002738 cycles/day, daily alias maxima were 483.7, 522.4, 502.1 and 440.1. A separate 5–400 cycles/day Lomb–Scargle scan of ZTF residuals after offset subtraction also found the peak in each filter. The offline verifier covers the local fits only. Other aliases and common calibration errors remain possible.

**Earlier alert.** [Podvorotny et al., ATel 4387](https://www.astronomerstelegram.org/?read=4387) reported MASTER OT J231043.82+265220.2 at unfiltered magnitude 16.4 on 2012-09-17. The position is about 0.67 arcsec from the white dwarf propagated to that date, ignoring parallax. In Catalina frames 0.80–0.81 day later, the three measurements with separate galaxy entries were 17.24 ± 0.09, 17.10 ± 0.09 and 17.02 ± 0.08 mag. The intervening 16.39 ± 0.07 mag measurement lacks a separate galaxy entry. Blending is plausible. Different passbands and the time gap leave the original alert uncorroborated here and a short flare possible.

## Left out

- We rejected 175 of 1,805 ZTF rows for nonzero catflags. A fixed object search can miss IDs as the star moves. Coverage after the last retained date is untested. We have no resolved comparison-star or local-sky test for blending, aperture losses or background errors.
- TESS quality flags excluded 3,634 of 20,079 rows in sector 56 and 618 of 17,967 in sector 83. We dropped 19 more nonfinite rows in sector 83. Crowding, detrending and finite exposures can change amplitudes.
- The earlier fast-cadence records cover only sector 83. The fit used the frequency f corresponding to 8.6471631 min and tested four additional terms at f/2, 1.5f, 2f and 3f. All four tests were inconclusive, with recorded S/N below 2. The ratio of f to a separate 0.46051 cycles/day peak rounds to 362. The leakage check considered only multiples 2–15, so it returned `leak=False` without testing the 362nd multiple. The original fast time series and record of accepted cadences are missing, so both sectors use the same two-minute product here.
- The earlier TESS permutation control on 91 hosts is author-reported, unverified. Its log is missing. This control was separate from both sets of ZTF night-sign trials.
- The earlier pixel maps label five sources, while the Gaia extract lists four. Without the original pixels and matching source list we cannot verify the centroid or quadrature tests. No spectrum is supplied.
- Only the Catalina frames on the night after MASTER have a frame-by-frame blend check here. We excluded the wider CRTS, PTF and PS1 comparisons because the underlying time series and source separations cannot be checked from the supplied extracts. Neither the alert nor catalogue flags enter the period fit.
- The historical Gaia BH1 and J190132 ADS controls tested literature lookup only. No blind recovery of a known variable is documented. The lookup and original search-calibration logs are missing, including the failed first eclipse search, which the method notes attribute to outliers and a coarse period grid. No survey-wide false-alarm probability follows.

## Open questions

Does the modulation follow the white dwarf? Obtain one two-hour sequence of resolved g-band photometry at ≤30 s cadence, measuring the proper-motion-corrected target and its neighbours simultaneously. A signal at 166.53073233 cycles/day detected at ≥5σ on a neighbour with a 95% upper limit below 5 mmag on the white dwarf would contradict a persistent white-dwarf origin.

## Reproduce

From the repository root run

```sh
python3 -I -B findings/code/lspm-j2310-2652-modulation/verify.py
```

The standard-library verifier (tested with Python 3.13.1) checks input hashes, repeats the local fits, ZTF harmonic tests and TESS half-day jackknife, checks the viewer points and runs 199 night flips offline. It reads the earlier 5,000-trial summary and sector 83 fast-cadence peaks, S/N values and leakage flag from `field.json` without rerunning those searches. ZTF offsets use the J2016.0 tangent plane. TESS times are in units of 10⁻⁸ day and flux deviations in whole ppm. Rejected rows preserve the exclusion reason.

For an optional reduction from originals, query the [IRSA ZTF light-curve service](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves) with the MASTER-centred cone above and FORMAT=csv. [IRSA selects objects by position](https://irsa.ipac.caltech.edu/docs/program_interface/ztf_lightcurve_api.html) and retrieves light curves by ID. The five IDs are 646110400001426, 646210400002900, 646310400002729, 1690101200007725 and 1690201200011638. Do not impose the cone on individual epochs. Of the retained positions, 1,082 lie outside 2.9 arcsec, reaching 3.87 arcsec. Archive updates or row ordering can change the checksum.

For TESS append each file key in `field.json` to `https://stpubdata.s3.amazonaws.com/`. From an empty scratch directory run `python3 -I -B path/to/derive.py ztf_lc.csv 0056.fits 0083.fits` using the original bytes. The reducer requires the three SHA-256 values in its source. The field file gives the Gaia and Catalina queries and the telegram citation.

## Corrections

None at initial drafting.
