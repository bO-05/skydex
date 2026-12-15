# Frozen rules: close binaries among hot subdwarf candidates

Written 2026-12-14 (local), before any variability statistic or light curve of
this sample was queried.

## Question

Which hot subdwarf candidates show the same photometric period in Gaia DR4 epoch
photometry and in a second survey (ZTF, or TESS in the south), and are not
already listed as variable?

## Sample

Culpan et al. (2022, A&A 662, A40) `hotsd` table: 61,585 hot subluminous star
candidates from Gaia EDR3. Gaia DR4 ids by direct lookup of the same source id,
kept when the DR4 position is within 1 arcsec.

## Stage 1: preselection (summary statistics only)

From `gaiadr4.vari_summary`: at least 30 selected G transits, and
`std_dev_over_rms_err_mag_g_fov` in the top 15% of the sample. The cut is a
quantile so that it cannot be tuned to results.

## Stage 2: two-survey period test (identical to the planetary-nebula search)

Gaia DR4 epoch photometry and ZTF light curves (SNAD mirror) for every stage-1
star. Cleaning, Lomb-Scargle search (1/30 to 24 cycles/day), top-3 peaks, the
frequency-match rule, the false-alarm limits and the 1,000-shuffle test are
those of `pn-binaries/PREREGISTRATION.md` (Tier A), using the same code
(`pnlib.py`, `06_peaks.py`, `08_match.py`, `09_permutation.py`) unchanged.

Stars with no usable ZTF data and a Gaia top peak with Baluev FAP < 1e-6 go to
the TESS test of that document's Amendments 3 and 4, unchanged.

## Controls

1. Blind benchmark: sample stars with a period in VSX. Recovery = the Tier A
   period within 1% of the VSX period, or its double or half.
2. Shuffled-pair null from `08_match.py` (10 shuffles).
3. Per-candidate checks before any claim: Gaia neighbours, scan angle, split
   halves, a second period method.

## Novelty rule

A passing star is new only if absent from VSX (VizieR copy, 3 arcsec), the Gaia
DR3 and DR4 variability tables with a period, the hot-subdwarf binary
literature found by search, and skydex.org/llms.txt (several single hot
subdwarf binaries were posted there in December 2026 and are credited if recovered).
Gaia DR4 classes without a period are recorded and credited.

## Amendment 1 (2026-12-15, before any shuffle-test result of this sample was used)

Reason: 1,000 shuffles for each of 188 stars would take about four hours.
Change, for compute only: each series first gets 100 shuffles. If none beats the
real peak and that peak's Baluev FAP is below 1e-8, the series is accepted as
passing the 1% shuffle criterion. Every other series gets the full 1,000 shuffles
as before. Sixty catalogued stars (random, seed 20261215) go through the same
test as a benchmark; the other catalogued stars are not shuffle-tested.

Also recorded: ESA's light-curve server began returning HTTP 500 during the
downloads, so 1,560 of the 1,850 stage-1 stars with ZTF data (84%) were analysed.
Stars south of the ZTF footprint are not analysed yet.
