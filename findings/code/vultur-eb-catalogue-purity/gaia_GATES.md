# Frozen gates — Gaia DR4 ECL classifier purity census (2026-12-13, before sampling)

Population: `gaiadr4.vari_classifier_result`, `classifier_name='Ovr'`
(unique row per source; OvrCv is training-only, Multiclass preliminary),
`classifier_best_class_name='ECL'`. Live count 3,568,981.
prob_ecl bins (population): <0.5: 55,237; 0.5–0.8: 510,536;
0.8–0.95: 526,758; 0.95–0.99: 646,930; ≥0.99: 1,829,520.
used_in_training=true: 72,880 (2.0%) — kept in sample, flagged, not excluded.

Auditable subset: phot_g_mean_mag ≤ 16 (TESS QLP/TESSCut measurable regime).
G≤16 fraction per prob bin estimated from a 20,000-row pseudo-random pool
per bin (ORDER BY MOD(source_id,999983)); auditable population =
bin count × pool G≤16 fraction. Purity claims apply to G≤16 subset only;
all-G population counts stated separately, never extrapolated silently.

Sample: 75 random per prob bin {<0.8, 0.8–0.95, 0.95–0.99, ≥0.99}
from G≤16 pool, seed 20261214 (300). <0.8 merges <0.5+0.5–0.8 (pop-weighted
in table). Controls: 30 Prša known EBs (seed+1, from IJspeert pilot overlap),
50 negative controls best_class='SOLARLIKE' AND prob_ecl<0.01, G≤16,
same pool method (seed+2). Shuffle catalogue control +1° RA.

TIC crossmatch: MAST TIC cone 5", nearest; no TIC = unmeasurable, counted.
QLP one sector (first listed), flatten 201/2, BLS P 0.25–12 d, 20,000 log
grid, durations 0.03/0.06/0.12/0.2 d. TESSCut 5×5 fallback where no QLP.
Credible eclipse (identical to Kostov/IJspeert purity): depth >1,000 ppm
AND >3× phase-control max AND >5× depth error AND ≥10 in-eclipse points.
Period ceiling 12 d is a stated limit: long-period EBs score not-credible.

Catalogue stack: VSX + ASAS-SN II/366 cones 21" (+shuffle), Prša 2022
positional 21", in `vari_eclipsing_binary` flag + classification_score +
frequency by source_id.

PSF: credible subset stratified round-robin up to 80 + credible controls
up to 20, cloud TESSCut 5×5 difference-image Gaussian PSF, ≤3 sectors,
median offset; clean = offset <0.35 px and amp SNR ≥2.5.
Phase-shift negative control: same PSF targets at t0+0.25P (subset ≤40).

Purity = credible / measurable per stratum, Wilson 95% CI;
population-weighted over G≤16 auditable population.
Localised purity = purity × PSF-clean fraction among PSF-tested credible,
stated separately, PSF-clean is a lower bound (control clean rate beside it).

Essential bar: novelty clean live + controls behave (Prša credible high,
SOLARLIKE credible low) + headline survives recount. No submission without
Gilang lift; pause applies.

Amendment before sampling (2026-12-13): TAP rejects ORDER BY MOD/RAND and
gaia_source join+random_index times out. Pool = all ECL in 4,000 random
HEALPix level-8 pixels (seed 20261214, source_id ranges width 2^43);
each ECL has equal pixel-inclusion probability, sample uniformly from pool.
G≤16 fraction estimated from pool per prob bin. SOLARLIKE control pool =
same pixels, TOP 2000/batch.
Amendment (execution, before outcomes): MAST QLP search API failing/slow
locally and cloud; QLP obtained by direct HLSP URI for first TESSCut sector,
lightkurve flatten identical; TESSCut fallback where no QLP file.
