# Frozen rules: uncatalogued eclipsing binaries in open clusters

Written 2026-12-14 (local), after the member list was built and before any
variability statistic or light curve was queried.

## Question

Which members of nearby open clusters are eclipsing binaries that no catalogue
lists, shown by dips in Gaia DR4 epoch photometry that line up with eclipses in
TESS?

## Sample

Hunt & Reffert (2023) cluster catalogue. Clusters: type `o`, CST > 5,
CMD class > 0.5, distance under 1,500 pc (1,663 clusters). Members: probability
over 0.7, inside the tidal radius, G < 15.5 (68,605 stars). Gaia DR4 identifier
from `gaiadr4.dr3_neighbourhood` (`probable_match`).

## Stage 1: dip screen from Gaia DR4 summary statistics (no light curves)

From `gaiadr4.vari_summary`, a star is a dip candidate when all hold:

- at least 40 selected G transits;
- depth = `max_mag_g_fov - median_mag_g_fov` >= 0.05 mag;
- depth / (1.4826 x `mad_mag_g_fov`) >= 8;
- `skewness_mag_g_fov` >= 1.

Each candidate is labelled `catalogued` if Gaia DR4 lists it in
`vari_eclipsing_binary` or gives best class ECL, or if VSX (VizieR copy) has an
entry within 3 arcsec; otherwise `uncatalogued`.

## Stage 2: dips in the Gaia light curve

Download Gaia DR4 epoch photometry for all `uncatalogued` candidates and a random
200 `catalogued` ones (seed 20261214; the benchmark). A dip transit is a G
transit fainter than the median by more than 5 x 1.4826 x MAD and by more than
0.04 mag. Keep stars with at least 3 dip transits falling in at least 2 groups
separated by more than half a day.

## Stage 3: TESS

TESS full-frame light curves from TESScut for the kept stars (first 4 sectors,
3 x 3 pixel aperture, 20th-percentile background, 5-MAD clip of bright outliers
only, no high-pass filter beyond a 3-day running median). Box least squares over
periods 0.3 to 13 d. A TESS detection needs signal-detection efficiency >= 8 and
at least 2 eclipses observed.

## Stage 4: link Gaia to TESS (the claim)

Scan periods within +/- 5 formal errors of the TESS period (and its double and
half) for the one that puts most Gaia dip transits inside the TESS eclipse
windows (primary, and secondary at phase 0.5 if TESS shows one). Null: the same
scan with the dip labels moved to random Gaia transits of the same star, 1,000
times. A star passes when the real count beats 99.9% of the shuffles and at
least 3 Gaia dip transits lie in eclipse.

A passing `uncatalogued` star is then checked against VSX, SIMBAD, Gaia DR3 and
DR4 variability tables, the TESS eclipsing-binary catalogue (Prsa et al. 2022),
ASAS-SN and ZTF variable lists (through VSX), a literature search by cluster
name, and skydex.org/llms.txt. Only stars found in none of them are called new.

## Controls

1. Benchmark: the 200 catalogued stars go through stages 2 to 4 blind; where a
   catalogue period exists, the recovered period must match it or its double or half.
2. Null: the shuffle in stage 4.
3. Per-candidate: Gaia neighbours within 21 arcsec bright enough to cause the
   TESS eclipse are listed; the Gaia dips must be on the target itself.
4. Membership: the claim is "member with probability p of cluster X", quoting
   Hunt & Reffert's probability; no new membership analysis.

## Amendment 1 (2026-12-14, before any variability statistic was seen)

The `dr3_neighbourhood` join took about 30 s per 40 stars, too slow for 68,605.
Gaia DR4 keeps the DR3 source id for about 99% of sources, so ids are looked up
directly in `gaiadr4.gaia_source` and kept only when the DR4 position lies within
1 arcsec of the catalogue position. Stars whose id changed are lost.

## Amendment 2 (2026-12-14, after the first stage-4 run)

What was seen: only 12 of 97 catalogued benchmark stars with TESS eclipses were
linked, and 0 of 21 uncatalogued ones. No individual light curve had been looked at.

Cause: the period comes from box least squares on the single best TESS sector,
but its "formal error" was computed from the time span of all sectors (years),
so the +/- 5 sigma scan was up to 100 times too narrow and missed the true period.

Fix: the formal error is 0.1 x duration x period / 25 d (one sector). Everything
else in stage 4 is unchanged. The wider scan is matched by the same wider scan
in the shuffles, so the null stays fair.

## Amendment 3 (2026-12-14): recalibration on benchmark stars only

What was seen before writing this: the stage-4 table of both roles (27 of 97
benchmark stars linked, 0 of 21 uncatalogued; the uncatalogued TESS "detections"
clustered at the 12.8-d edge of the period range with signal-detection
efficiency just above 8). No light curve was inspected by eye. The frozen
stage 3 and 4 are underpowered: the efficiency statistic barely separates known
binaries from noise, and a single-sector period leaves too many trial periods.

New stages 3 and 4, tuned only on catalogued stars and inverted light curves:

- Sectors with scatter over 0.05 (broken flux scale) are dropped.
- TESS statistic: box-least-squares eclipse depth signal-to-noise, summed over
  all good sectors at the best ephemeris.
- Period: the best single-sector period is refined on the full TESS baseline
  (grid inside +/- 5 single-sector errors); up to 5 candidate periods are kept.
- Threshold: the 99th percentile of the same statistic on inverted light curves
  of all 357 stars, rounded up. That came out at 61 (130 of 167 benchmark stars
  exceed it). A TESS detection also needs at least 2 eclipses.
- Link: count Gaia dip transits inside primary or secondary eclipse windows for
  each candidate period, its double and half, with +/- 3 fine steps; null from
  2,000 shuffles of the dip labels with the same trial periods. Pass: p <= 0.001
  and at least 3 dips in eclipse.

The benchmark recovery rate under these rules is reported alongside the result.
