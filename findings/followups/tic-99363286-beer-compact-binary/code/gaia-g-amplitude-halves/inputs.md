# Gaia G input notes

Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)

Data from the European Space Agency (ESA) mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

## Archive selection

On 2026-12-15 EST, I listed the [DR4 EpochPhotometry region](https://gaia-dr4.eu-1.cdn77-storage.com/?prefix=Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/) and downloaded each path below relative to `https://cdn.gea.esac.esa.int/`. The per-source DataLink request for 6833523216838630016 returned HTTP 500. The bulk files supplied both target and controls. SHA-256 digests refer to the entire downloads.

```text
135c524e7071db8d31a52873ddcc43d7cd8d0b1587d9cd2ae72aeabfe8f3a643  Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/sector_001/EpochPhotometry_B312_001_001.parquet
58e7c6ea5c95786bf634a6ade3225d430bef3ef5407d6edefe08c1423b366180  Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/sector_001/EpochPhotometry_B312_001_002.parquet
2002623b8cd02980ba734d9d91ccadac8ca7f305c53aece28032f950d31edf06  Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/sector_001/EpochPhotometry_B312_001_003.parquet
fa4a48adc22c1c821ccea4db101d6d969a76de43a6eefe95364db74944546369  Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/sector_001/EpochPhotometry_B312_001_004.parquet
7342e0044d58c0d36f61dc5a2abf776a6747e35cbd4b6ff81c2996fe3c306784  Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/sector_001/EpochPhotometry_B312_001_005.parquet
7d06966a49fefee41feb04f4cd8744d332c59af0e76108082ae1e2107c93116d  Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/sector_001/EpochPhotometry_B312_001_006.parquet
c998a6b42a07b7b105c26741b791c3aafc704f461171791d2e3ffdbc45cbf752  Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/sector_001/EpochPhotometry_B312_001_007.parquet
5b63e05cede3a9f33a340324daca2088f14b45f6a88f20446b11410256c63dc8  Gaia/gdr4/Photometry/EpochPhotometry/data/region=B312/sector_001/EpochPhotometry_B312_001_008.parquet
```

## Tables

Select finite G time, flux and flux error, requiring positive flux and error. Combine by source ID across file boundaries. Apply no additional flag cuts.

- `epochs.csv` contains every valid target row in time order from file 005. Keep source and transit IDs as integers or strings. The time column is BJD(TCB) − 2455197.5 in days, flux and error are in electrons per second, and G is in magnitudes.
- `controls.csv` contains the other sources with at least 40 valid rows and mean G within 0.8 mag of the target median. For each, keep fluxes within 5 × max(1.4826 × median absolute deviation, 1e-12) of the median flux in one pass. Record the retained count and sum of squared deviations from the inverse-variance weighted mean divided individually by the reported variances. The magnitude columns use all valid rows before clipping.
- The verifier starts from those per-star statistics. Require at least 40 retained rows and median G within 0.5 mag of the target. Compute the square root of chi-square divided by degrees of freedom for each star. Reject values above three times their median, then take the median of the survivors. This is a common error multiplier. Its uncertainty is omitted.
- For the magnitude check, divide the surviving stars into four bins of width 0.25 mag starting 0.5 mag brighter than the target median. Each bin includes its brighter edge. The medians use the same global rejection cut.

## Fit conventions

The joint TESS Sector 92 and Gaia DR4 G photometric fit supplies the fixed period (1.1811069 d) and origin (BJD(TDB) 2460816.1813). It uses the same G observations as the split. The fit and plot use the fractional part of (BJD(TCB) − 2460816.1813) / 1.1811069 as a numerical phase convention. The zero has no precise conjunction interpretation on this grid. The timing check converts the Gaia dates to TDB using [IAU 2006 Resolution B3](https://www.iau.org/static/resolutions/IAU2006_Resol3.pdf) and holds the period fixed. The alternative period comes from `gaia_dr4_sb1.period_d` in the [parent data](../../../../code/tic-99363286-beer-compact-binary/bundle.json). No period search enters the comparison.

For the full target series, fit in fractional flux by inverse variance. Twice, recompute residuals for every epoch and retain absolute residuals below four times the larger of the median formal error and 1.4826 times the median absolute deviation of currently retained residuals. Fit the two groups separately after clipping. The phase plot subtracts the fitted offset and fundamental in each group, preserving the measured scatter.

The sensitivity calculation draws 2,000 samples with replacement per half using Python's random generator seeded with 99. Each draw keeps time, flux and error together and uses the same rows for the two- and three-harmonic fits. Each bootstrap comparison divides the original difference by the quadrature sum of the two population standard deviations. With field-calibrated errors fixed, BIC₂ − BIC₃ equals the decrease in χ² minus 2 ln(n) for the two extra coefficients, where n counts transits in the fitted sample.

For the phase check, take atan2(−s, −c) / (4π) for the second-harmonic cosine and sine coefficients c and s. Wrap the late minus early difference to [−0.25, 0.25) cycles. The phase origin cancels. The verifier refits the minima and combines the logged early and late bootstrap errors in quadrature. These inputs are 0.0041 and 0.0041 cycles at the photometric period and 0.0041 and 0.0043 at the SB1 period. They come from 400 whole-transit draws with replacement per sample, using NumPy `default_rng(7)` in time order, first at the photometric period, then at the SB1 period. Each period uses the full series, then the early and late halves in sequence.

## Calibration and sampling checks

For the group jackknife, start a new group at each gap longer than one day within a half. Omit each group in turn and refit the two harmonics. For m groups, the standard error is √(m − 1) times the population standard deviation of the m refitted semiamplitudes. Combine the two halves’ errors in quadrature.

For the matched phase comparison, divide the orbit into ten equal intervals starting at phase zero. Keep only intervals populated in both halves. First fit with the original weights. Then divide each inverse variance by the sum of the inverse variances in that half and interval. The resulting fits give equal weight to each shared interval. Only the point estimates use these normalized weights.

`transits.csv` pairs each target transit with its Gaia transit and CCD processing flags from file 005. For each of the retained comparison stars, divide each valid G flux by that star’s median and subtract one. Discard absolute deviations of 0.05 or more. Take the median remaining deviation within 60 s of each target time, requiring at least five measurements. The table gives their count and this zero point in ppm. Divide the normalized target flux by one plus the fractional zero point, keeping the original fit weights. Rebuilding these medians requires the archive data.

`nulls.csv` contains 4,000 simulated early minus late differences per column in ppm. Each simulation adds independent Gaussian noise at the actual transit times to one waveform fitted to the full series. Both halves are always refitted with two harmonics.

- `field` uses a two-harmonic waveform with field-calibrated errors.
- `residual` uses that waveform and multiplies the errors by the square root of the full fit’s reduced χ².
- `three_to_two` uses a three-harmonic waveform and its own residual scaling. The initial field multiplier here was rounded to 2.036.

The default standard-library run verifies the table digest and computes means, standard deviations and tail counts against the unrounded observed difference. It counts absolute differences in the first two columns and positive differences at least as large as observed in the third. Appending `--replay-nulls` regenerates all draws and compares them to the table. Only this optional replay needs NumPy to reproduce the exact random stream. The first two columns use successive draws from `default_rng(99)` after advancing past 2,000 bootstrap index arrays per half, early first. The third uses `default_rng(7)`.

## Other bands

`other_bands()` uses input semiamplitudes and errors in ppm and divides each early minus late difference by the errors added in quadrature. The offline run starts from fit summaries for these checks.

For BP and RP, select finite times, positive finite fluxes and errors in file 005. Normalize each band by its median, clip once on unweighted two-harmonic residuals using the same four-sigma rule, split at the G median time and fit by inverse variance. BP retains 26 early and 28 late transits. RP retains 22 early and 20 late. Bootstrap errors use 2,000 draws per half with NumPy `default_rng(11)` in archive row order, processing G, BP and RP in sequence, early first.

The separate 2025 TESS Sector 92 aperture analysis excludes nonfinite times, any nonfinite pixel fluxes and nonzero quality flags. The background is the median flux of pixels at least five pixels from the cutout centre. Exclude cadences at or above the 90th percentile of the remaining backgrounds. Sum the background-subtracted flux within 1.5 pixels of the centre. The logged fits split the light curve at its largest time gap and use free conjunction phase and residual block-bootstrap errors. They differ from the parent’s QLP reduction. The TESS light curve is outside this bundle.
