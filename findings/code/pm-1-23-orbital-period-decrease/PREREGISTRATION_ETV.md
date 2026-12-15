# Frozen rules: timing of binary central stars of planetary nebulae

Written 2026-12-14 (local), before any timing measurement was made. The light
curves of these systems were inspected earlier, but only folded on a constant
period; no per-epoch phase had been computed for any of them.

## Question

Do any binary central stars of planetary nebulae show a changing period, or a
cyclic timing signal from a third body, over the 11 years covered by
Gaia DR4 (2014-2020), ZTF (2018-2024) and TESS (2018-2026)?

## Sample

Every system that passed one of the earlier frozen tests with a secure period:
Tier A (Gaia+ZTF), Tier A2 (Gaia+Pan-STARRS1), Tier A3 and A4 (Gaia+TESS).
Three groups, fixed now:

- `binary`: known or candidate close binaries (the science sample).
- `rotator`: WeBo 1, Pa 27, K 1-6, where the period is the spin of a cool star.
  Spots drift, so these should show timing wander. They are the positive control.
- `other`: H 1-29 (a Cepheid) and BRAN 229 (eclipsing binary, link to nebula unclear).

## Data

- Gaia DR4 G epoch photometry (times converted from TCB to TDB).
- ZTF g and r (SNAD mirror), barycentric times.
- TESS full-frame light curves from TESScut, every available sector, made as in
  `21_tess.py` (3 x 3 pixel aperture, 20th-percentile background, running-median
  high-pass of 2 d for periods under 0.8 d and 2.5 x period otherwise).
- Pan-STARRS1 is not used (too few points per epoch).

## Timing epochs

- Gaia: consecutive chunks of equal size, `min(4, N // 15)` chunks.
- TESS: one epoch per sector (at least 300 points).
- ZTF: per band, per observing season (gaps over 60 d split seasons), at least 25 points.

## Timing measurement

1. Start from the published or Gaia period. Per survey and band, fit a
   two-harmonic template to all of that survey's data.
2. In each epoch fit `m = c + s * T(phase + delta)`, scanning delta over
   +/- 0.25 cycles; c and s free. The epoch's phase shift is the delta of lowest
   chi2; its error is the half-width at delta-chi2 = 1 after scaling errors to
   reduced chi2 = 1 in that epoch.
3. An epoch is kept if its error is under 0.03 cycles and its fitted scale s is
   between 0.3 and 3.
4. Fit a linear ephemeris to all kept epochs with one free offset per survey
   and band, update the period, and repeat steps 1 to 3 once.

A system is analysed if it keeps at least 6 epochs spanning at least 5 years.

## Models and detection rule

- M0: one offset per survey and band, plus a common linear trend (a period correction).
- M1: M0 plus a common quadratic term (a steady period change).
- Errors are multiplied by sqrt(reduced chi2 of M1) when that exceeds 1.

**Period-change detection** needs all of:

1. F-test of M1 against M0: p < 1e-3;
2. quadratic coefficient at least 4 sigma from zero;
3. shuffle test: O-C values permuted among epochs within each survey and band,
   2,000 times; fewer than 1% of shuffles reach the observed delta-chi2;
4. the survey with the longest baseline, fitted alone (if it has 5 or more epochs),
   gives a quadratic term of the same sign.

**Cyclic signal** (exploratory, reported apart, needs at least 12 epochs): M1
plus one sinusoid with period between 1 and 12 years must beat M1 with F-test
p < 1e-3 and the same shuffle test.

## Controls

1. **Injection.** For 10 systems, a known quadratic timing drift is added by
   shifting the time stamps before the whole pipeline is run; recovered against
   injected coefficients are reported, and the smallest drift detected sets the
   sensitivity.
2. **Positive control.** The three rotators.
3. **Null.** The shuffle test above, and a split-sample check: epochs of even
   and odd rank fitted apart must give quadratic terms of the same sign for any
   claimed detection.
4. **Benchmark.** Published timing results for sample members (DS 1 / KV Vel and
   any other found in the literature) are looked up only after the run.

## Trials

About 55 systems, one test each for the period change: expected false
detections at p < 1e-3 are about 0.06.
