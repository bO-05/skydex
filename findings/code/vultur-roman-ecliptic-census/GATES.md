# Detection and classification gates — Roman 1083 ecliptic census

Written 2026-12-13 as the exact record of gates applied. Honest status:
**not preregistered**. Gates transferred unchanged from the 1018/M13
classification; thresholds below are exact.

## Inputs
- Program 1083 ecliptic stare RA 303.12 Dec -19.93, 13.8 h,
  F146 x24 + F106 x48 + F158 x48 sequential blocks, 294 s exposures,
  all 18 detectors, kron mag <= 22.5, match within 0.5 arcsec/epoch.
- 106,715 star-detector-filters; 87,579 pass MAD sigma < 5% and
  >=80% epochs. Median MAD scatter 0.5-1.1% at mag 19-22.

## Dip detection
Box widths 6/12/18/24 epochs (0.52/1.03/1.55/2.07 h), clipped-z
statistic S, gates S >= 20 and mean box depth >= 2%. Statistic caps
S at 8*sqrt(width), so 0.52 h dips cannot pass; effective >=1 h.
Controls: inverted 15, scrambled 14 in the shipped draw (audit: 20
scrambled draws, mean 10.7, sd 2.0; summary_controls.csv), real 23
dip events.

## Variability gate
Per filter: MAD sigma > 4x 0.5-mag-bin median AND p95-p5 amplitude
> 5%, not extended, >=80% epochs; grouped within 1 arcsec across
filters, dip stars excluded. Amplitude > 100% or sigma > 20%
regraded artifact-suspect (25).

## Classification order
1. Dropout: median in-dip depth < 0.3x box-mean.
2. Neighbour-copy: nb_ratio > 0.8.
3. Centroid-shift: local-ensemble shift > 0.5 pix (refs mag <= 21
   within 60 arcsec). Blend-suspect, per 1018 known-EB flag rate.
4. Aperture-mismatch: aper ratio outside [0.5, 2].
5. Single-transit-like: depth < 3%, flat, sec_ratio < 0.3, single.
   Zero found.
6. EB-like: sec_ratio > 0.3, repeat event, or depth >= 5%.
   Else single-dip-ambiguous (zero found).
Secondary untestable for 2.07 h dips in 4.04 h block (sec_ratio NaN);
those classify on depth/repeat only. No period claimed except the
ECL-0005 three-block alias pair (about 0.19/0.38 d).
Audit demotion 2026-12-13: 52 unknown variable gate passers grade
5 A periodic-like / 7 B / 18 C / 22 D-suspect; headline is the 6
pixel-localised catalogue-unknown EB-like dips only (batch_count 6).
All 52 unknown variables are disclosed unclaimed (12 A/B
audit-credible plus 40 C/D), flagged disclosed_unclaimed in the
ledger; headline_6 flags the EB6 only. EB6 centroid shifts are at
most 0.01744 pix (ECL-0001). Corrected
injection recomputes sigma on dip-containing curves (1 h recovery
1.1% at 3% depth, 22.2% at 5%, 64.5% at 10%); earlier grid superseded.
