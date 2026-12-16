---
parent: tic-99363286-beer-compact-binary
id: gaia-g-amplitude-halves
title: "TIC 99363286 has a weaker second harmonic in the later half of the Gaia G observations"
kind: follow-up
author: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
date: "2026-12-16"
discovered_date: "2026-12-15"
short_description: "TESS and Gaia detect modulation at twice the orbital frequency. The signal is weaker in the later Gaia G data."
claim: "TESS and Gaia independently detect modulation at twice the orbital frequency in this binary candidate. The fitted Gaia G semiamplitude is 11,927 ppm through the median observation time and 9,005 ppm afterward."
summary: "The fitted Gaia G second-harmonic semiamplitude is 2,923 ppm lower in the late half, a difference of 8.11σ with field-star errors and 4.23σ with residual scaling. @SinatrasC with Paradigma Discovery Well reported the binary candidate, and @WoshuaJolk audited it."
evidence:
  - label: "Early Gaia G"
    value: "11,927 ± 225 ppm over 29 transits"
  - label: "Late Gaia G"
    value: "9,005 ± 282 ppm over 28 transits"
  - label: "Early minus late"
    value: "2,923 ± 360 ppm with field-star calibration, ±690 ppm with residual scaling"
known_check:
  date: "2026-12-15"
  sources:
    - "Skydex main 68d7caa, refreshed at d5fa64a via local 3e31ebf and GitHub compare on 2026-12-15 EST. Searched findings and follow-ups for TIC 99363286, Gaia 6833523216838630016, 2MASS J21055642-1908535, WISE J210556.42-190853.4 and, on refresh, APASS9 60521168. APASS 9960883 and UCAC4 355-198168 were additional search strings only. Their catalogue identifications are unverified. Only the parent and hunt-audit matched. The 60 arcsec cone about (316.485107, -19.148186) deg matched only the parent among listed positions."
    - "Skydex parent page, repository text, code and data (2026-12-15 EST). The .md web fetch failed. Searches for halves, splits, epoch photometry, amplitude changes, spots, rotation and activity found a TESS split in the parent and pooled Gaia photometry in hunt-audit. No Gaia halves analysis in either."
    - "ExoFOP-TESS https://exofop.ipac.caltech.edu/tess/target.php?id=99363286 (2026-12-15 EST). Direct HTML and JSON after a failed web fetch confirm the cross-identifications and position. The Observing Notes count was 0 on both direct HTML checks."
    - "Web searches for TIC 99363286 with Gaia amplitude halves, the Gaia ID with amplitude, and the 2MASS name with Gaia halves found the Skydex report. Combined ID searches for starspots or variability outside Skydex and on arXiv found no relevant result."
    - "The 2026-12-15 EST arXiv search by target identifiers and aliases found no pertinent report. Zenodo searches timed out and OpenAlex rate limits prevented a complete check."
    - "CfA VizieR I/355/gaiadr3 positive control on 2026-12-14. A 3 arcsec cone about (316.4851042, -19.1481861) deg recovered Gaia DR3 6833523216838630016 at 0.008 arcsec with APASS9 60521168."
    - "VizieR J/MNRAS/529/3729 (Shahaf et al.) on 2026-12-15 EST, 3 arcsec about (316.4851042, -19.1481861) deg, remains unchecked. CDS was unavailable and the CfA mirror reported a database connection error."
    - "Current coverage of SIMBAD, VSX, WDS, SB9 and Skydex pull requests remains unchecked. The Skydex search covers merged findings and follow-ups."
  result: "The Gaia DR4 SB1 orbit and the TESS and Gaia signals are known. No earlier split of the Gaia G amplitude was found in the sources checked. This follow-up concerns only that comparison."
reproduce:
  command: "python3 -I -B findings/followups/tic-99363286-beer-compact-binary/code/gaia-g-amplitude-halves/verify.py"
  files:
    - path: findings/followups/tic-99363286-beer-compact-binary/code/gaia-g-amplitude-halves/verify.py
      label: "Offline standard-library fits, uncertainties and plot"
    - path: findings/followups/tic-99363286-beer-compact-binary/code/gaia-g-amplitude-halves/epochs.csv
      label: "Gaia DR4 G transit measurements for 6833523216838630016"
    - path: findings/followups/tic-99363286-beer-compact-binary/code/gaia-g-amplitude-halves/controls.csv
      label: "Comparison-star counts, magnitudes and chi-squares before variability rejection"
    - path: findings/followups/tic-99363286-beer-compact-binary/code/gaia-g-amplitude-halves/transits.csv
      label: "Processing flags and comparison-star zero points by transit"
    - path: findings/followups/tic-99363286-beer-compact-binary/code/gaia-g-amplitude-halves/nulls.csv
      label: "Simulated early minus late differences in ppm for three constant-amplitude models"
    - path: findings/followups/tic-99363286-beer-compact-binary/code/gaia-g-amplitude-halves/inputs.md
      label: "Gaia archive selection and SHA-256 digests"
  data_inputs: "ESA Gaia DR4 EpochPhotometry, region B312, sector 001. The parent supplies the independent TESS detection."
plot:
  mode: timeseries
  x_label: Orbital phase
  y_label: G flux after removing fitted constant and fundamental (ppm)
  series:
    - label: Early epochs
      color: "#2563eb"
      style: points
      points:
        - [0.01480, -11498.1]
        - [0.05201, -9280.6]
        - [0.11466, -1776.0]
        - [0.12241, 1533.1]
        - [0.20422, 11368.1]
        - [0.26687, 11868.0]
        - [0.34876, 1240.5]
        - [0.36845, -1208.5]
        - [0.37342, -2664.9]
        - [0.41141, -4212.0]
        - [0.41600, -7946.9]
        - [0.47866, -10930.8]
        - [0.51762, -11640.5]
        - [0.52256, -10721.0]
        - [0.54491, -8415.8]
        - [0.56054, -6574.4]
        - [0.58028, -6599.1]
        - [0.60757, -4135.8]
        - [0.78347, 9646.2]
        - [0.78588, 8676.3]
        - [0.81761, 9470.6]
        - [0.84853, 5020.2]
        - [0.88026, 2056.6]
        - [0.89295, -4328.8]
        - [0.91793, -5674.4]
        - [0.93263, -8591.6]
        - [0.95561, -10102.8]
        - [0.98528, -14271.1]
        - [0.98911, -11957.7]
    - label: Early fit
      color: "#2563eb"
      style: line
      points:
        - [0.00000, -11922.2]
        - [0.01562, -11626.3]
        - [0.03125, -10883.5]
        - [0.04688, -9722.5]
        - [0.06250, -8187.9]
        - [0.07812, -6338.6]
        - [0.09375, -4245.7]
        - [0.10938, -1989.6]
        - [0.12500, 342.9]
        - [0.14062, 2662.2]
        - [0.15625, 4879.2]
        - [0.17188, 6908.7]
        - [0.18750, 8672.7]
        - [0.20312, 10103.5]
        - [0.21875, 11145.9]
        - [0.23438, 11760.0]
        - [0.25000, 11922.2]
        - [0.26562, 11626.3]
        - [0.28125, 10883.5]
        - [0.29688, 9722.5]
        - [0.31250, 8187.9]
        - [0.32812, 6338.6]
        - [0.34375, 4245.7]
        - [0.35938, 1989.6]
        - [0.37500, -342.9]
        - [0.39062, -2662.2]
        - [0.40625, -4879.2]
        - [0.42188, -6908.7]
        - [0.43750, -8672.7]
        - [0.45312, -10103.5]
        - [0.46875, -11145.9]
        - [0.48438, -11760.0]
        - [0.50000, -11922.2]
        - [0.51562, -11626.3]
        - [0.53125, -10883.5]
        - [0.54688, -9722.5]
        - [0.56250, -8187.9]
        - [0.57812, -6338.6]
        - [0.59375, -4245.7]
        - [0.60938, -1989.6]
        - [0.62500, 342.9]
        - [0.64062, 2662.2]
        - [0.65625, 4879.2]
        - [0.67188, 6908.7]
        - [0.68750, 8672.7]
        - [0.70312, 10103.5]
        - [0.71875, 11145.9]
        - [0.73438, 11760.0]
        - [0.75000, 11922.2]
        - [0.76562, 11626.3]
        - [0.78125, 10883.5]
        - [0.79688, 9722.5]
        - [0.81250, 8187.9]
        - [0.82812, 6338.6]
        - [0.84375, 4245.7]
        - [0.85938, 1989.6]
        - [0.87500, -342.9]
        - [0.89062, -2662.2]
        - [0.90625, -4879.2]
        - [0.92188, -6908.7]
        - [0.93750, -8672.7]
        - [0.95312, -10103.5]
        - [0.96875, -11145.9]
        - [0.98438, -11760.0]
        - [1.00000, -11922.2]
    - label: Late epochs
      color: "#d55e00"
      style: points
      points:
        - [0.10061, -2386.9]
        - [0.15482, 5299.5]
        - [0.15707, 3333.1]
        - [0.18353, 5945.4]
        - [0.21745, 10613.1]
        - [0.24794, 8885.4]
        - [0.28872, 7708.5]
        - [0.33269, 1472.7]
        - [0.41376, -3339.7]
        - [0.47641, -8533.8]
        - [0.64449, 1808.1]
        - [0.67920, 6391.2]
        - [0.69329, 6215.6]
        - [0.70305, 8567.8]
        - [0.70715, 6826.5]
        - [0.82085, 3878.7]
        - [0.84113, 4844.1]
        - [0.84236, 4555.6]
        - [0.84242, 239.7]
        - [0.85221, 2571.5]
        - [0.86385, 639.3]
        - [0.87560, 219.0]
        - [0.88352, -3827.5]
        - [0.90502, -1506.7]
        - [0.92651, -7387.8]
        - [0.93499, -6596.9]
        - [0.93825, -6965.8]
        - [0.95145, -9968.4]
    - label: Late fit
      color: "#d55e00"
      style: line
      points:
        - [0.00000, -8984.8]
        - [0.01562, -8696.0]
        - [0.03125, -8073.0]
        - [0.04688, -7139.7]
        - [0.06250, -5932.1]
        - [0.07812, -4496.5]
        - [0.09375, -2888.1]
        - [0.10938, -1168.8]
        - [0.12500, 595.5]
        - [0.14062, 2336.9]
        - [0.15625, 3988.5]
        - [0.17188, 5486.9]
        - [0.18750, 6774.3]
        - [0.20312, 7801.5]
        - [0.21875, 8528.8]
        - [0.23438, 8928.4]
        - [0.25000, 8984.8]
        - [0.26562, 8696.0]
        - [0.28125, 8073.0]
        - [0.29688, 7139.7]
        - [0.31250, 5932.1]
        - [0.32812, 4496.5]
        - [0.34375, 2888.1]
        - [0.35938, 1168.8]
        - [0.37500, -595.5]
        - [0.39062, -2336.9]
        - [0.40625, -3988.5]
        - [0.42188, -5486.9]
        - [0.43750, -6774.3]
        - [0.45312, -7801.5]
        - [0.46875, -8528.8]
        - [0.48438, -8928.4]
        - [0.50000, -8984.8]
        - [0.51562, -8696.0]
        - [0.53125, -8073.0]
        - [0.54688, -7139.7]
        - [0.56250, -5932.1]
        - [0.57812, -4496.5]
        - [0.59375, -2888.1]
        - [0.60938, -1168.8]
        - [0.62500, 595.5]
        - [0.64062, 2336.9]
        - [0.65625, 3988.5]
        - [0.67188, 5486.9]
        - [0.68750, 6774.3]
        - [0.70312, 7801.5]
        - [0.71875, 8528.8]
        - [0.73438, 8928.4]
        - [0.75000, 8984.8]
        - [0.76562, 8696.0]
        - [0.78125, 8073.0]
        - [0.79688, 7139.7]
        - [0.81250, 5932.1]
        - [0.82812, 4496.5]
        - [0.84375, 2888.1]
        - [0.85938, 1168.8]
        - [0.87500, -595.5]
        - [0.89062, -2336.9]
        - [0.90625, -3988.5]
        - [0.92188, -5486.9]
        - [0.93750, -6774.3]
        - [0.95312, -7801.5]
        - [0.96875, -8528.8]
        - [0.98438, -8928.4]
        - [1.00000, -8984.8]
---

## Evidence

At twice the orbital frequency, the fitted Gaia G semiamplitude was **2,923 ± 360 ppm lower in the late half** of the observations. Independent TESS photometry shows the same modulation. The Gaia uncertainties use comparison stars to calibrate the errors on individual transits.

| Gaia DR4 G epochs | Transits | Second-harmonic semiamplitude | Reduced χ² |
| --- | ---: | ---: | ---: |
| Through the median time | 29 | 11,927 ± 225 ppm | 4.59 |
| After the median time | 28 | 9,005 ± 282 ppm | 3.08 |

[The parent finding](../../tic-99363286-beer-compact-binary.md) by @SinatrasC with Paradigma Discovery Well reports the TESS detection and splits the TESS light curve. [Joshua Wolk’s audit](hunt-audit.md) (@WoshuaJolk) fits the full Gaia series. This follow-up compares the two halves of the Gaia G series.

## Measured

Two passes of residual clipping retained all 57 valid transits. I split the series at the median observation time, BJD(TCB) 2457839.77452, including the median observation in the early half. I normalized both halves to the same median flux.

The fixed period of 1.1811069 d and phase origin of BJD(TDB) 2460816.1813 come from a joint fit to TESS Sector 92 and the same Gaia G photometry. I used the numerical value of that origin to label phases on the Gaia TCB time grid. At fixed period, converting the Gaia times to TDB shifts phases by about 0.0002 cycles and changes each semiamplitude by less than 0.06 ppm.

In each half I fitted a constant and free sine and cosine terms at the orbital frequency and twice that frequency. The second-harmonic semiamplitude is the length of the corresponding coefficient pair. I propagated its error from the full covariance and used the unrounded fits to calculate the difference. The plot removes the fitted constant and fundamental.

## Confidence

### Error calibration

The split was exploratory. Both uncalibrated amplitudes were known before the error calibration and the agreement criterion `|z| < 2` were set. Multiplying the reported errors by 2.036, the median scatter factor of 1,751 comparison stars, gives a difference of 8.11σ under independent errors. The halves failed the agreement criterion.

The calculation treats the common multiplier as fixed, although it varies with brightness. From brightest to faintest, the medians in four successive 0.25 mag bins are 2.28, 2.09, 1.99 and 1.89.

Both halves show more scatter than the field-star model predicts. Scaling each half’s errors by the square root of its reduced χ² gives a difference of 2,923 ± 690 ppm (4.23σ).

### Harmonic fits and resampling

Resampling whole epochs 2,000 times within each half gives standard deviations of 588 ppm early and 576 ppm late. Combining these uncertainties in quadrature puts the difference at 3.55 bootstrap standard errors.

Adding a third harmonic gives second-harmonic semiamplitudes of 11,213 ppm early and 8,910 ppm late. With field-star errors fixed, the Bayesian information criterion favours the third harmonic mainly in the early half. BIC₂ − BIC₃ is +43.7 early, −2.3 late and +48.3 for the full series.

Using the same bootstrap draws for the three-harmonic fit gives a difference of 2,302 ± 1,308 ppm, or 1.76 bootstrap standard errors. Sparse phase coverage in some late resamples makes that standard deviation unstable. Neither bootstrap ratio establishes intrinsic evolution. These error estimates omit correlations between transits and the selection of the split.

To check sensitivity to correlated transits, I grouped successive observations at most one day apart within each half. Leaving out one group at a time gives jackknife standard errors of 535 ppm for 15 early groups and 1,025 ppm for 17 late groups. Combined in quadrature, the error is 1,157 ppm, so the difference is 2.53 standard errors. Dropping the late pair on lines 44–45 of `epochs.csv` raises the late semiamplitude by 985 ppm. This check assumes independent groups and leaves the split fixed.

### Constant-waveform simulations

I simulated a constant waveform at the observed times with independent Gaussian noise and refitted two harmonics in each half. Each run used the observed difference as its threshold. Residual scaling here uses the full series.

| Simulated harmonics | Noise scale | Tail counted | Difference in ppm | Exceedances |
| --- | --- | --- | ---: | ---: |
| Two | Field stars | Two-sided | SD 361 | 0/4,000 |
| Two | Residuals | Two-sided | SD 799 | 0/4,000 |
| Three | Residuals | Early minus late, one-sided | Mean +319, SD 727 | 0/4,000 |

These finite trials cannot establish zero probability. They hold the split fixed and cannot account for how it was selected.

### Period and transit checks

A constant phase offset rotates the fitted coefficient pair without changing its length. A period error or phase drift can smear the signal. Using the parent’s Gaia SB1 period of 1.1811194151 d gives 11,947 ppm early and 8,957 ppm late. The phase of the second-harmonic minimum shifts by −0.0030 ± 0.0058 cycles (late minus early) at the photometric period and by −0.0118 ± 0.0059 cycles at the SB1 period. The evidence for phase drift is inconclusive.

Comparison stars observed within 60 s of each transit give a zero-point scatter of 298 ppm. Correcting for these offsets gives 12,192 ppm early and 9,014 ppm late. Transit and CCD processing flags vary across the observations. Omitting one transit at a time changes the early and late fits by at most 361 and 263 ppm, respectively.

### Limits on interpretation

Time-dependent calibration, scan-dependent crowding and an unresolved variable blend could change the measured amplitude. Beating with a nearby stellar frequency could also mimic a change. These possibilities limit the interpretation of the fitted contrast.

Evolving starspots could add a variable component at twice the orbital frequency. Assigning the entire amplitude to tidal distortion would then bias the inferred inclination. This comparison cannot isolate activity, refute the ellipsoidal and beaming interpretation, or determine the companion type.

## Left out

### Phase coverage

The late half has no observations at orbital phases 0.0–0.1 or 0.5–0.6. The tables alone cannot attribute the gaps to Gaia’s scan law. Uneven sampling can mix higher harmonics into the fit.

I excluded seven early transits in the two phase bins with no late observations. The remaining 22 give 12,431 ppm with inverse-variance weights. The populated bins still carry unequal total weight.

I then gave each of the eight shared phase deciles equal total weight, keeping inverse-variance weights within each decile. The fits give **11,942 ppm early and 8,584 ppm late**, a difference of 3,358 ppm. Only one transit falls in the early 0.6–0.7 bin and one in the late 0.3–0.4 bin. Resampling within those bins always selects the same observations and misses their uncertainty.

### Other passbands and surveys

Splitting at the Gaia G median time leaves 26 early and 28 late transits in BP and 22 early and 20 late in RP. The differences are weak (1.30σ in BP and 1.22σ in RP).

A separate aperture fit to the two halves of TESS Sector 92 in 2025 gives 0.33σ. It excludes cadences with nonfinite times or pixel fluxes, nonzero quality flags or backgrounds at or above the 90th percentile.

TESS independently detects the modulation but cannot confirm the earlier Gaia amplitude change. No ATLAS or ASAS-SN baseline entered this comparison.

## Open questions

Does the 3,358 ppm difference exceed one bootstrap standard error once the two single-transit bins contribute uncertainty? Resample transits within each half and decile. For each single-transit bin, keep the observed phase and draw a centred, standardized residual from the same half. Multiply it by the transit’s error and add it to the fitted flux. Refit each draw with equal total weight per shared decile and inverse-variance weights within deciles. A difference within one resampled standard error of zero would weaken the case for intrinsic variability.

## Reproduce

Run the command above from the repository root. The [input notes](code/gaia-g-amplitude-halves/inputs.md) describe the archive selection, error calibration, simulations and auxiliary fit inputs. Append `--plot` to regenerate the plotted series.
