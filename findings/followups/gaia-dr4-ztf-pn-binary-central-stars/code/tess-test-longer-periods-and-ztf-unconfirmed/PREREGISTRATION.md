# Frozen search rules: close-binary central stars of planetary nebulae

Written 2026-12-14, before any periodogram was run on the sample.
At the time of writing only the catalogues and raw light-curve downloads existed.

## Question

Which catalogued central stars of planetary nebulae (CSPNe) show a periodic
brightness change, at the same period, in two independent surveys
(Gaia DR4 epoch photometry and ZTF), and are not already listed as binaries?

## Sample

- Parent list: Chornay & Walton (2021, A&A 656, A110) Table A1, 2,117 rows.
- Gaia DR4 identifier from `gaiadr4.dr3_neighbourhood` with `probable_match = true`.
- Primary sample: reliability `Rel >= 0.8`. Rows with `Rel < 0.8` are run too,
  but reported apart and labelled "uncertain central-star identification".

## Data and cleaning

- Gaia DR4 `EPOCH_PHOTOMETRY` (DataLink), G field-of-view transits. Keep finite
  fluxes with `g_flux_over_error >= 5`. Magnitude errors from flux errors.
- ZTF public light curves (IRSA), 1.5 arcsec match radius, `catflags == 0`.
  Each ZTF object id with >= 20 points has its median removed; ids are then
  merged per band (g, r).
- One pass of clipping at 5 x 1.4826 x MAD about the median, per series.
- A series is used only if it keeps >= 30 points (Gaia G) or >= 50 points (ZTF band).

## Period search

- Generalised Lomb-Scargle (floating mean, weighted), frequencies 1/30 to 24 cycles/day,
  10 samples per 1/T.
- For each series keep the top 3 peaks, at least 0.01 cycles/day apart,
  with the Baluev false-alarm probability (FAP) of each.

## Detection rule (Tier A, the only tier claimed as a candidate)

A star passes when a Gaia G top-3 peak and a ZTF g or r top-3 peak satisfy all of:

1. frequencies agree, `|f_Gaia - k f_ZTF| < 0.001 x max(1, k)` cycles/day for k in {1, 2, 1/2};
2. both peaks have Baluev FAP < 1e-2;
3. at least one of the two has Baluev FAP < 1e-4;
4. after the screen, a permutation test (1,000 shuffles of magnitudes over the
   same time stamps, full frequency range) gives FAP < 1e-2 for both series.

Tier B (not claimed, listed for follow-up only): one survey alone with Baluev
FAP < 1e-6, where the other survey has no usable data.

## Controls

1. **Blind benchmark.** The known close binaries in D. Jones's public list
   (drdjones.net/bcspn, main table, 138 rows) go through the same code with
   their periods hidden. Recovery = a Tier A match within 1% of the published
   frequency or its 2:1 or 1:2 harmonic. The recovery rate is reported for
   those with usable data in both surveys.
2. **Shuffled-pair null.** Each star's Gaia peaks are matched against the ZTF
   peaks of a different, randomly chosen star (10 random pairings of the whole
   sample). The Tier A pass rate of these false pairs is the chance-match rate.
3. **Field-star null.** For each target, the nearest Gaia DR4 star between
   20 and 120 arcsec away with G within 0.5 mag goes through the same code.
   Its Tier A pass rate is the rate for ordinary field stars (true field
   variables plus survey artefacts).
4. **Per-candidate checks** (kill tests): neighbour within 3 arcsec in Gaia DR4
   that could carry the signal; nearby ZTF sources showing the same period;
   period within 1% of 1 day, 1/2 day, 1/3 day or a sidereal-day alias;
   Gaia scan-law periods (63 d precession harmonics, 6 h spin);
   wrong central-star identification (colour, position in the nebula).

## Novelty rule

A passing star is called new only if all of these come back empty:
D. Jones's list (all tables), AAVSO VSX (period entries), SIMBAD object type
and bibliography, Gaia DR3 and DR4 variability tables (membership is recorded
and credited, not hidden), NASA ADS / arXiv / OpenAlex search by nebula name,
and skydex.org/llms.txt. Stars already published are reported as recoveries.

## Trials

Trials factor = number of stars with usable data in both surveys, times the
harmonic and top-3 pairings. The shuffled-pair null measures it directly.

## Amendment 1 (2026-12-14, before any periodogram was run)

The IRSA light-curve service hung on many positions, so ZTF data-release light
curves are read through the SNAD mirror (`db.ztf.snad.space`, `latest` release)
instead. SNAD serves only observations with `catflags == 0`, the same cut as
above. Times are converted from MJD to barycentric dates. Nothing else changes.

## Amendment 2 (2026-12-14, written before any second-survey data were pulled for Tier B stars)

Status when written: the main run is finished (33 Tier A stars, 4 of them new).
Pan-STARRS1 had been looked at only for those 4 new Tier A stars. No Tier B
light curve has been inspected.

Purpose: give stars with no usable ZTF data a second, independent survey.

- Sample: the Tier B list as defined above (Gaia G top peak, Baluev FAP < 1e-6, no usable ZTF).
- Second survey: Pan-STARRS1 DR2 detections within 1 arcsec (declination > -30 deg),
  `psfFlux > 0`, magnitude error < 0.3 after adding 0.03 mag in quadrature, filters
  with >= 5 points, >= 20 points in total. If the NOIRLab archive comes back, NSC DR2
  (DECam) single-epoch measurements go through the same test, reported apart.
- Statistic: chi2 of a model with one mean per filter plus one sinusoid (same amplitude
  and phase in all filters) at the Gaia top-peak frequency f1; f is allowed to move
  within +/- 1/T_Gaia of f1 and the lowest chi2 is kept.
- Null: the same statistic at 2,000 control frequencies drawn uniformly between 1/30 and
  24 cycles/day (seeded), each with the same +/- 1/T_Gaia freedom, excluding anything
  within 0.02 cycles/day of f1, f1/2, 2 f1 and their +/-1 and +/-2 cycles/day aliases.
  p = (1 + number of control frequencies with chi2 <= the real one) / 2001.
- Pass (Tier A2): p <= 0.002 and Gaia permutation FAP < 1e-2 (1,000 shuffles).
  Expected false passes = 0.002 x number of stars tested.
- Benchmark: known close binaries inside the Tier B list go through the same test blind.
- Passing stars then face the same per-candidate checks and novelty rule as Tier A.

## Amendment 3 (2026-12-14, written before TESS data were pulled for the Tier B list)

Status when written: TESS had been looked at for two Tier B stars only, NGC 6326 and
Hen 2-161 (both known binaries; see the period-correction entry). They are reported
apart and do not count as passes here. Amendment 2 found no new star.

Purpose: give southern Gaia-only periods an independent survey.

- Sample: Tier B stars whose Gaia top-peak period is under 1.2 d (the detrending below
  removes slower signals).
- Data: TESS full-frame images via TESScut, 13 x 13 pixels, at most the first 4 sectors
  available. Light curve exactly as in `21_tess.py`: 3 x 3 pixel aperture, background
  from the 20th percentile of the cutout, 2-day running-median high-pass, 5-MAD clip,
  first 0.5 d after each gap dropped.
- Statistic, per sector: Lomb-Scargle power at the Gaia frequency f1.
- Null, per sector: power at 1,000 control frequencies drawn uniformly (seeded) in
  [0.7 f1, 1.3 f1], excluding +/- 0.1 cycles/day around f1.
  p = (1 + number of controls with power >= the real one) / 1001.
- Pass (Tier A3): p <= 0.005 in at least two sectors, and in each of those sectors the
  TESS flux maximum lies within 0.1 cycles + 3 sigma (ephemeris drift and fit error) of
  the phase predicted by the Gaia-only ephemeris. Also Gaia permutation FAP < 1e-2.
- Expected false passes: under 0.1 for the whole list, before the phase cut.
- Benchmark: the known binaries in the Tier B list, run blind through the same test.
- Passing stars face the same per-candidate checks and novelty rule as Tier A.

## Amendment 4 (2026-12-14, written before any of these TESS data were pulled)

Status when written: Amendment 3 is finished and published (three new stars).
Two groups have had no second-survey test yet. No light curve of either group
has been inspected.

- Group a: Tier B stars with Gaia top-peak period from 1.2 d up to 4 d.
- Group b: stars with usable Gaia and ZTF data whose Gaia top peak has Baluev
  FAP < 1e-6 but which did not reach Tier A (ZTF did not confirm, often because
  nebular light swamps the star from the ground), period under 4 d.
- Data, statistic, null and pass rule: exactly as Amendment 3, with one change:
  the running-median high-pass window is 2 d for periods under 0.8 d and
  2.5 x period otherwise.
- Benchmark: known binaries inside both groups, run blind.
- Passing stars face the same per-candidate checks and novelty rule as before.

### Amendment 4, correction (2026-12-14, made after the first run hung and before any result existed)

The Amendment 3 null draws control frequencies in [0.7 f1, 1.3 f1] and excludes
+/- 0.1 cycles/day around f1. For f1 below 0.33 cycles/day nothing is left, and the
code looped without output. Rule for Amendment 4 from here on: when f1 is above
0.5 cycles/day the null is unchanged; when f1 is 0.5 cycles/day or below, controls
are drawn in [0.5 f1, 2 f1], excluding +/- 0.04 cycles/day around f1 (about one over
the length of a TESS sector).
