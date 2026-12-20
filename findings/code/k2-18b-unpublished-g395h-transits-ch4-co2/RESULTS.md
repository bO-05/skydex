# K2-18 b: the two unpublished NIRSpec G395H transits (GO 2372 o005, o006)

Status as of 2026-12-18: analysis complete per FROZEN.md, with deviations 1–5 logged there. Nothing has been published or pushed.

## Verdict (FROZEN decision rules)
- **CO2: inconclusive, with a bound.** Not confirmed: ΔlnZ = +1.21 ± 0.32 on the new visits and +0.94 on all four, below the threshold of 3. The Hu+2025 abundance is **not** disfavoured, because injections at their median are recovered at ≥3σ in only 3–9% of trials, far below the 95% the rule requires.
- **CH4: independently re-detected in two visits no one has analysed.** Dropping CH4 costs ΔlnZ = +35.1 on o005+o006 alone. The band index is +74 ± 11 ppm (formal), which is 7.0σ formally and 4.0σ against the empirical k=2 null. The two tools agree, and the result holds across every nuisance variant.
- **CO: no evidence.** The band index is +7 ± 23 ppm on the new visits. ΔlnZ(CO) = +1.19 is below the threshold and is not supported by the band index.
- **DMS: not tested.** petitRADTRANS has no correlated-k opacity for it (deviation 4).

## Validation
| Check | Result |
|---|---|
| Blind benchmark, WASP-39 b CO2 | +832 ± 55 ppm (15.0σ) Eureka!, +823 ± 55 (14.9σ) box: PASS |
| Blind re-reduction of o004 and o007 vs Hu+2025 published spectra | r = 0.82–0.92, rms difference 19–51 ppm, identical errors: PASS |
| Light-curve injection, CO2 in o005+o006 raw light curves | recovered index equals expectation within 1 ppm at all 5 abundances: PASS |
| Empirical null, visit differences slid in wavelength | k=2: CO2 σ 24.8, CH4 18.5, CO 19.0 ppm; k=4: 18.1 / 13.4 / 13.6 ppm |

## Band indices (ppm; Eureka!, with box in brackets)
| Set | CO2 | CH4 | CO |
|---|---|---|---|
| o004 | +2 (−6) | +40 (+33) | −34 (−48) |
| o007 | +45 (+45) | +34 (+40) | −20 (−17) |
| **o005** | +54 (+58) | +64 (+66) | +21 (+17) |
| **o006** | +7 (+8) | +84 (+90) | −7 (−17) |
| benchmark (o004+o007) | +23 ± 19 | +37 ± 11 | −27 ± 23 |
| **new (o005+o006)** | **+30 ± 19** | **+74 ± 11** | **+7 ± 23** |
| all four | +26 ± 14 | +55 ± 7 | −10 ± 16 |

Empirical significance, using the formal error inflated by the null σ, for the new pair: CO2 1.2σ, CH4 4.0σ. For all four (k=4): CO2 1.4σ, CH4 4.1σ.

Nuisance grid, new pair (quadratic baseline / trim 30 min / u1 free):
- CO2: −4 / +29 / +29 ppm. **The CO2 hint vanishes with a quadratic baseline.**
- CH4: +68 / +74 / +76 ppm.

## Retrievals (petitRADTRANS, dynesty, nlive 250)
| Spectrum | ΔlnZ(CO2) | ΔlnZ(CH4) | ΔlnZ(CO) | log CH4 (median, 68%) | log CO2, 97.5% upper limit |
|---|---|---|---|---|---|
| benchmark | +0.06 | – | – | (degenerate, −4.6) | −4.4 |
| new | +1.21 | **+35.1** | +1.19 | −1.85 [−2.60, −1.43] | −2.6 |
| all four | +0.94 | – | – | −2.05 [−4.16, −1.36] | −2.4 |

The Hu+2025 baseline values are log CO2 = −3.36 to −2.83 and log CH4 = −1.14 to −0.99. Our CO2 upper limit does not exclude theirs, and our CH4 is consistent with theirs at about 1σ.

## Sensitivity (spectrum-level MC, 500 trials, Hu background with CH4 −1.14, T 250 K, cloud tuned on the benchmark)
| log CO2 injected | new pair: median z, fraction ≥3σ | all four: median z, fraction ≥3σ |
|---|---|---|
| −4 | 0.6, 0.6% | 0.8, 1.6% |
| −3 | 1.1, 3.4% | 1.6, 9.2% |
| −2.5 | 1.6, 8.0% | 2.2, 24% |
| −2 | 1.9, 11% | 2.6, 31% |

Even 1% CO2 adds only about 45 ppm to the band index in a cloudy, CH4-rich atmosphere. **G395H alone cannot test the Hu CO2 claim, even with four visits.** About 5–10 more G395H visits would be needed at the Hu median, or the G235H 2.0/2.7 µm CO2 bands.

## Abiotic reading
- CH4-rich, with no detectable CO and weak or uncertain CO2. This fits a reduced, H2-dominated atmosphere or a gas-rich mini-Neptune as well as a Hycean world.
- Nothing here needs biology, and nothing here bears on DMS.

## Caveats
- The injection background is tuned on the benchmark visits (deviation 5).
- The o007 box-tool channel at 4.93 µm is bad; it lies outside all windows.
- The retrieval has no stellar-contamination term. Hu+2025 found heterogeneity matters little at G395H.
- The kill-check covers the arXiv API (the 40 most recent K2-18 papers) and the Hu+2025 revision. ADS full text, the NEA spectra table and Zenodo should be re-checked before any submission.
