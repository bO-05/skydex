---
id: pm-1-23-orbital-period-decrease
name: PM 1-23
short_description: A binary star inside a planetary nebula whose orbit is shrinking by about one second a year
subtitle: PN G222.8-04.2 · [WC7] central binary · timing of 58 central binaries over 11 years
claim: 'The 1.2628-day binary central star of the planetary nebula PM 1-23 shows a decreasing period: its light-curve timing over 2015-2026 curves at 17 sigma (orbital period change -3.2e-08 days per day, about 1.0 s per year), and its period in 2000-2009 ASAS data was longer than today''s. A third body is an alternative reading. This is a candidate.'
claim_type: new discovery
status: candidate
kind: period-change-in-binary-central-star
moving: false
discoverer: '@joce, with Claude (Anthropic)'
discovered_date: '2026-12-14'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  blink_surveys: [ps1, dss2]
coords: {ra_deg: 103.555981, dec_deg: -10.76063, epoch_mjd: null}
identifiers: [PM 1-23, PN G222.8-04.2, Gaia DR4 3049278041153797760]
summary_rows:
- {label: timing curvature (frozen rule), value: -2.24 ± 0.13 min/yr² (17 sigma), dim: '20 epochs, 11 years; F-test p = 1e-10; shuffle p = 0.0005'}
- {label: orbital period change, value: -3.17e-08 ± 1.1e-09 d/d (-1.00 s/yr), dim: timescale P/|dP/dt| about 109 thousand years}
- {label: each survey alone (min/yr²), value: TESS -2.40 ± 0.21; ZTF g -2.18 ± 0.77; ZTF r -2.29 ± 1.42; Gaia -6.0 ± 4.6, dim: same sign in all four}
- {label: 'ASAS-3, 2000-2009 (not used above)', value: photometric period 0.631532 ± 0.000011 d against 0.631397 d today, dim: 12 sigma longer than today}
- {label: other 52 central binaries, value: no period change; median 1-sigma limit 5.2e-10 d/d, dim: injected drifts recovered at 97-100% of their size}
viewer_data:
  plot:
    mode: timeseries
    x_label: Year
    y_label: PM 1-23 timing residual, O-C (minutes)
    y_ref: 0
    series:
    - label: Gaia DR4 G
      color: '#1d4ed8'
      style: points
      points:
      - [2015.883, -142.63, 24.72]
      - [2017.401, -88.26, 27.26]
      - [2019.516, -2.55, 18.54]
    - label: ZTF g
      color: '#15803d'
      style: points
      points:
      - [2018.933, -41.34, 18.17]
      - [2019.948, -5.44, 27.62]
      - [2021.018, -7.46, 17.45]
      - [2022.888, 11.52, 24.72]
      - [2023.939, 10.19, 29.44]
      - [2024.981, 10.23, 26.17]
    - label: ZTF r
      color: '#b45309'
      style: points
      points:
      - [2018.934, -47.13, 18.17]
      - [2019.918, -36.25, 14.54]
      - [2020.989, -7.47, 15.27]
      - [2022.957, 19.69, 21.81]
      - [2023.95, 57.64, 22.17]
      - [2024.995, 14.07, 25.08]
    - label: TESS
      color: '#b91c1c'
      style: points
      points:
      - [2018.987, -37.85, 4.36]
      - [2019.054, -26.54, 4.0]
      - [2021.0, -3.93, 2.18]
      - [2025.002, 3.33, 1.09]
      - [2026.868, -17.49, 1.09]
    - label: best parabola (steady period decrease)
      color: '#111827'
      style: line
      points:
      - [2015.883, -117.46]
      - [2016.069, -111.26]
      - [2016.255, -105.21]
      - [2016.441, -99.32]
      - [2016.627, -93.58]
      - [2016.814, -88.0]
      - [2017.0, -82.57]
      - [2017.186, -77.3]
      - [2017.372, -72.19]
      - [2017.558, -67.23]
      - [2017.744, -62.43]
      - [2017.931, -57.78]
      - [2018.117, -53.28]
      - [2018.303, -48.95]
      - [2018.489, -44.77]
      - [2018.675, -40.74]
      - [2018.862, -36.87]
      - [2019.048, -33.15]
      - [2019.234, -29.59]
      - [2019.42, -26.19]
      - [2019.606, -22.94]
      - [2019.793, -19.85]
      - [2019.979, -16.91]
      - [2020.165, -14.13]
      - [2020.351, -11.51]
      - [2020.537, -9.03]
      - [2020.724, -6.72]
      - [2020.91, -4.56]
      - [2021.096, -2.56]
      - [2021.282, -0.71]
      - [2021.468, 0.98]
      - [2021.655, 2.52]
      - [2021.841, 3.9]
      - [2022.027, 5.13]
      - [2022.213, 6.2]
      - [2022.399, 7.11]
      - [2022.585, 7.87]
      - [2022.772, 8.48]
      - [2022.958, 8.92]
      - [2023.144, 9.22]
      - [2023.33, 9.35]
      - [2023.516, 9.34]
      - [2023.703, 9.16]
      - [2023.889, 8.83]
      - [2024.075, 8.35]
      - [2024.261, 7.71]
      - [2024.447, 6.91]
      - [2024.634, 5.96]
      - [2024.82, 4.85]
      - [2025.006, 3.59]
      - [2025.192, 2.17]
      - [2025.378, 0.59]
      - [2025.565, -1.14]
      - [2025.751, -3.02]
      - [2025.937, -5.06]
      - [2026.123, -7.26]
      - [2026.309, -9.61]
      - [2026.496, -12.12]
      - [2026.682, -14.78]
      - [2026.868, -17.6]
reproduce:
  command: 'uv run python -I findings/code/pm-1-23-orbital-period-decrease/scripts/e04_models.py   # after the steps in README.md'
  files:
  - {path: findings/code/pm-1-23-orbital-period-decrease/README.md, label: Step-by-step rebuild commands}
  - {path: findings/code/pm-1-23-orbital-period-decrease/PREREGISTRATION_ETV.md, label: 'Timing rules, frozen before any timing was measured'}
  - {path: findings/code/pm-1-23-orbital-period-decrease/timing_results_58_systems.csv, label: Period-change test and limits for all 58 analysed systems}
  - {path: findings/code/pm-1-23-orbital-period-decrease/timing_epochs.csv, label: 'All 952 per-epoch timings (system, survey, time, O-C, error)'}
  - {path: findings/code/pm-1-23-orbital-period-decrease/injection_test.csv, label: 'Injection test: injected against recovered drifts'}
  - {path: findings/code/pm-1-23-orbital-period-decrease/pm1-23_orbital_period_recheck_epochs.csv, label: PM 1-23 re-timed on the orbital period (robustness check)}
  - {path: findings/code/pm-1-23-orbital-period-decrease/summary.json, label: Every number quoted on this page}
  - {path: findings/code/pm-1-23-orbital-period-decrease/scripts/e03_timing.py, label: Per-epoch template timing}
  - {path: findings/code/pm-1-23-orbital-period-decrease/scripts/e04_models.py, label: 'Detection rule, shuffle test, cyclic search'}
  - {path: findings/code/pm-1-23-orbital-period-decrease/scripts/e07_asas.py, label: ASAS-3 period test}
  repo: null
  data_inputs: Gaia DR4 EPOCH_PHOTOMETRY (ESA DataLink); ZTF data-release light curves (db.ztf.snad.space); TESS full-frame cutouts (MAST TESScut); ASAS-3 photometry (astrouw.edu.pl/asas).
credit: {observed_by: 'ESA Gaia (DPAC); NASA TESS (MIT, MAST); Zwicky Transient Facility; ASAS (Pojmanski, Warsaw University Observatory)', measured_by: Survey pipelines; timing analysis by the submitter, found_by: '@joce, with Claude (Anthropic). Binarity and period: Hajduk, Zijlstra & Gesicki (2010); Manick, Miszalski & McBride (2015)'}
data: {survey: Gaia DR4 epoch photometry x TESS full-frame images x ZTF x ASAS-3, release: 'Gaia DR4; TESS sectors 6, 7, 33, 87, 110; ZTF via SNAD (data to 2025); ASAS-3 (2000-2009)', usage_rules: 'All public. Cite Gaia DPAC, TESS/MAST, ZTF and ASAS.'}
known_check:
  date: '2026-12-14'
  sources: ['Hajduk, Zijlstra & Gesicki 2010 (MNRAS 406, 626) and Manick et al. 2015, via abstracts and later citations', 'ZTF central-star surveys: arXiv 2410.03589 and 2501.06056 (full text)', D. Jones list of binary central stars (drdjones.net/bcspn), 'Qian et al. 2024 (arXiv:2409.02480) for the KV Vel benchmark', web search for a period change in PM 1-23 / PN G222.8-04.2, skydex.org/llms.txt]
  result: PM 1-23 is a known binary (period 0.63 d in 2010, corrected to 1.26 d in 2015). I found no earlier report of a period change. I could not read the full text of the 2010 and 2015 papers; ADS full-text search was not available.
reported_to: not yet
---

## Evidence

**The study.** I timed the 63 systems that passed the frozen period tests of [gaia-dr4-ztf-pn-binary-central-stars](https://skydex.org/gaia-dr4-ztf-pn-binary-central-stars): 58 close binaries, 3 spotted rotators (a positive control) and 2 others. The rules were written before any timing was measured (`PREREGISTRATION_ETV.md`). Each survey's light curve is cut into epochs (Gaia in up to four chunks, TESS by sector, ZTF by season); in each epoch a template of that survey's own light curve is slid in phase, giving 952 timings, 824 of them kept. A system is tested if it has at least 6 epochs over 5 years: 58 are. The test asks whether a parabola (a steady period change) beats a straight line, with one free offset per survey so that colour differences cannot fake a signal.

**Result.** 2 systems pass all four frozen conditions: PM 1-23, and BRAN 229 (a field eclipsing binary of doubtful link to its nebula; see Left out). No other central binary shows a period change.

**PM 1-23.** Timing residuals rise by about 150 minutes from late 2015 to 2023 and then turn over (plot). The curvature is -2.24 ± 0.13 min/yr² (17 sigma; F-test p = 1e-10; none of 2,000 shuffles does as well). TESS alone, the survey with the longest baseline, gives the same sign and size (-2.17 ± 0.17 min/yr²), and so do the even- and odd-ranked halves of the epochs.

**Robustness check (added after the run).** PM 1-23's light curve repeats every 1.2628 d with unequal alternate cycles, while the frozen run used the 0.6314-d photometric period. Re-timed on the orbital period with a four-harmonic template, every data set alone gives a negative curvature: TESS -2.40 ± 0.21, ZTF g -2.18 ± 0.77, ZTF r -2.29 ± 1.42, Gaia -6.0 ± 4.6 min/yr²; together -2.41 ± 0.08.

**Independent test with older data.** ASAS-3 V photometry from 2001 to 2010 (315 points, the data in which the period was first found) played no part above. Alone it gives a photometric period of 0.631532 ± 0.000011 d, against 0.631397 d for 2015-2026: longer by 12 sigma, as a shrinking orbit requires. A steady change at the modern rate predicts 0.631482 d, so the old period is 4.1 sigma longer still: the rate may not be constant.

**Injection test.** Known drifts were added to the time stamps of ten systems and the whole pipeline rerun. Recovered over injected: 0.97, 0.98, 1.00, 0.99 (medians at four levels), with the right sign. A drift a third the size of PM 1-23's (8.0e-04 cycles/yr²) was detected in 10 of 10 systems.

**Positive control.** The three rotators wander by 220, 670, 697 minutes rms, against a median of 3.7 minutes for the binaries: the method sees phase wander where it should, and the binaries keep time.

**Benchmark: KV Vel (DS 1).** Qian et al. (2024) fit a 29.55-year, 4.9-minute light-travel-time orbit to a century of maxima and infer a brown dwarf. My 12 epochs from 2015 to 2027 are flat (rms 0.6 min; curvature +0.011 ± 0.020 min/yr²). That fits their orbit only if periastron fell outside my window, which holds for 51% of possible periastron dates. I could not find their periastron date, so this neither confirms nor refutes the brown dwarf.

## Measured

- PM 1-23 = PN G222.8-04.2, Gaia DR4 3049278041153797760, RA 103.555981, Dec -10.760630 (ICRS), G = 13.88.
- Mean photometric period 2015-2026: 0.631397 d (orbital period 1.262794 d).
- Timing curvature: -0.00247 ± 0.00015 cycles/yr² on the photometric period, from 20 epochs over 11.0 years.
- ASAS-3 photometric period, mean epoch 2005.6: 0.631532 ± 0.000011 d.
- All 58 systems: `timing_results_58_systems.csv` (curvature, significance, period-change limit). Median timing error per epoch for the binaries: 2.6 min.

## Inferred

- **Orbital period change of PM 1-23:** dP/dt = -3.17e-08 ± 1.1e-09 days per day (-1.00 s per year), assuming the curvature is a steady change of the orbital period. The frozen run gives -2.95e-08 on the same assumption. The average rate from 2005 to 2021, from the ASAS period, is -4.67e-08. P/|dP/dt| is about 109 thousand years.
- **Cause: open.** Mass lost in the [WC7] star's wind would lengthen the period, not shorten it. A shrinking period needs angular momentum loss or mass transfer, or the curve is part of a longer cycle. A third body would have to move the binary by more than an hour of light-travel time (about 9 au), which takes a companion as massive as the binary itself on an orbit of roughly 50 years or more. That is not excluded. Eleven years cannot tell these apart.
- **Limits for the other 52 central binaries:** no period change, with a median 1-sigma error of 5.2e-10 d/d on the photometric period.

## Confidence

That PM 1-23's timing departs from a constant period: high. Four data sets agree, a shuffle test and an injection test back the method, and older ASAS data show a longer period. That this is a real change of the orbit, and not a slow change in the shape of the light curve (spots or wind structure moving in longitude): likely, a judgment call. The fitted amplitude stays within 25% of the template in every epoch, and the ASAS period does not depend on phase offsets, but TESS sectors a month apart differ by 10 minutes, so some timing jitter is real.

## Left out

- BRAN 229 (WRAY 15-327, P = 0.3064 d) also passes (27 sigma, TESS alone -0.0085 ± 0.0003 cycles/yr²). It is a known field eclipsing binary whose link to the nebula is unclear; period changes are common in such stars. It is recorded in the table and not pursued here.
- JaSt 2-4 comes closest among the rest (5.0 sigma, F-test p = 1.6e-03, above the 1e-3 threshold). Not claimed.
- The cyclic search was exploratory: 32 systems had the 12 epochs needed and 0 central binaries reached p < 1e-3.
- Five systems had too few epochs. Pan-STARRS1 and ASAS-SN were not used (ASAS-SN's public service returned nothing on the day; the Catalina archive address was dead).
- Epochs with timing errors over 0.03 cycles or badly fitted amplitudes were dropped (128 of 952).

## Open questions

- Times of minimum from the 2008-2009 SAAO and 2015 SALT runs, and from ASAS-SN and ATLAS, would fill 2009-2015 and show whether the curve is a parabola or a cycle.
- Radial velocities over a few years would show a third body directly.
- What does a 1.26-day orbit shrinking on a 100,000-year timescale mean for a [WC7] star that left the common envelope only thousands of years ago?

## Reproduce

Code and tables are in `findings/code/pm-1-23-orbital-period-decrease/`. `README.md` lists the commands; `summary.json` holds every number on this page.

## Corrections

None yet.
