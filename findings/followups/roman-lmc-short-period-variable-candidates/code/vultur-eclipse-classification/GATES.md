# Classification gates — Roman 1018 eclipse-event audit

Written 2026-12-13 as the exact record of gates applied. Honest status:
these gates were **not preregistered/frozen before looking**, unlike
roman-lmc-dip-star-period-search-limits (RULES.md frozen 2026-12-12).
They were fixed in the 2-detector pilot, then applied unchanged to all
18 detectors, with one forced change (centroid reference, below).
Threshold sensitivity is stated in the entry; artifact fraction is
gate-dependent.

## Inputs
- Parent list: 2,074 eclipse-event stars, roman-lmc-short-period-variable-candidates.
- L4 catalogue columns range-read, 379 of 865 epochs/detector
  (55 date A + 324 date B; 228 s effective cadence date B).
- Targets + neighbours within 2 arcsec + 500 controls/detector.
- Target match median 0.015-0.023 arcsec.

## Features per star
Measured depth, inner/outer (flat_ratio), aperture depth ratio
(aper_ratio), secondary box ratio (sec_ratio), neighbour-copy ratio
(nb_ratio: deepest neighbour dip within 2 arcsec relative to target),
centroid shift (in-dip vs out, catalogue PSF positions corrected by
local reference ensemble: non-target stars within 60 arcsec).

## Gate order / thresholds
1. Neighbour-copy artifact: nb_ratio > 0.8.
2. Centroid-shift artifact (blend-suspect): shift > 0.5 pix.
   Pilot used global control-median subtraction; spurious ~1.9 pix
   median shifts on detectors 9/18 forced the local-ensemble version
   (median 0.012-0.019 pix every detector). Pilot EB-like 238 -> 222
   under final method. Known EBs flag at 10.3%, so this class is
   blend-suspect, not proven artifact.
3. Aperture-mismatch artifact: aper_ratio outside [0.5, 2].
4. Single-transit-like: depth < 3%, flat shape, sec_ratio < 0.3,
   single event. Two objects; neither is a transit claim.
5. EB-like: remaining dip stars (secondary/repeat/depth evidence or
   deep single eclipse). Photometric class only; no period implied.
6. Inconclusive: features insufficient/contradictory (2 stars).

## Shallow subset and grading
Shallow-clean: measured depth < 5%, uncatalogued, passes gates 1-3
(127 = 125 EB-like + 2 single-transit-like).
Second-dip repeat: box S > 9 and depth > 40% of primary, outside
primary +/-1.5 durations (693 controls: median max S 2.5, 95th pct 8.0;
80 known deep EBs: 29% pass).
Pre-pixel grades: A no EB signature found (5), B ambiguous (37), C EB-leaning
(74), D suspect (11: nb_ratio > 0.5, centroid > 0.2 pix, or aperture
extreme). Pre-pixel grades sort follow-up priority only; after pixel+HST
the split is A5 B35 C-EB-leaning75 C-pixel-inconclusive1 D11
(13-011631 pixel-demoted, 01-010306 HST-demoted; see shallow127.csv
grade_after_pixel / hst_note).

## Period language rule
No period is claimed for any object. 15/127 shallow objects repeat
(7 inside date B, P candidates 0.49-0.72 d or submultiple; 8 A-B
alias combs). This does not contradict the dip-star entry's
0/2,307 frozen passers: its passer requires >=2 confirmed cycles,
no contradicted cycle, folded SNR >= 10 and alias uniqueness on
0.25-12 d BLS; a repeat dip at S > 9 meets none of that by itself.
