# Frozen gates — Gaia ECL gate-leakage control (2026-12-14, before sampling)

Question owed by parent report addendum: prob_ecl>=0.9 but NOT
classifier_best_class_name='ECL' — how many show a credible, localised
eclipse under the identical gate? If leakage purity/localised ~ ECL-best,
the best_class gate is discarding real EBs at similar rate; if much lower,
gate carries information beyond prob_ecl.

Population: gaiadr4.vari_classifier_result, classifier_name='Ovr',
prob_ecl>=0.9 AND (classifier_best_class_name<>'ECL' OR
classifier_best_class_name IS NULL). Strata defined separately:
  named-other: best_class IS NOT NULL AND <>'ECL'
  null-best:   best_class IS NULL
Population counts per stratum + named best_class breakdown by TAP COUNT
before sampling (recorded in population.json).

Pool: identical sky pool to parent census — same 4,000 random HEALPix
level-8 pixels, seed 20261214, source_id ranges width 2^43; equal
pixel-inclusion probability. Join gaiadr4.gaia_source for ra/dec/G.
Auditable subset G<=16 only; claims apply to G<=16 only.
Sample: 50 named-other + 50 null-best uniformly from G<=16 pool,
seed 20261217. Fallback frozen now: if a stratum G<=16 pool <50, take
all of it and top up the other stratum to total 100 if its pool allows;
report actual sampled counts. used_in_training kept, flagged.

TIC: MAST TIC cone 5", nearest; no TIC = unmeasurable, counted.
BLS identical to parent executed gate (sandbox_bls.py verbatim logic):
TESSCut sector list; QLP direct HLSP URI tried for first <=3 sectors,
lightkurve normalize+flatten 201/2; else TESSCut 5x5 first sector,
3x3 aperture minus ring background, 30-min bins, savgol 201/2.
BLS P 0.25-12 d, 20,000 log grid, durations 0.03/0.06/0.12/0.2 d.
Credible: depth>1000 ppm AND >3x phase-control max AND >5x depth err
AND >=10 in-eclipse points. Measurable = BLS status ok.
Purity = credible/measurable per stratum, Wilson 95% CI.

PSF: ALL credible leakage targets (no cap needed at n~100; if >80,
stratified round-robin cap 80 frozen here), cloud/local TESSCut 5x5
difference-image Gaussian PSF verbatim sandbox_psf.py, <=3 sectors,
median offset; clean = offset<0.35 px and amp SNR>=2.5.
Phase-shift control: same PSF targets at t0+0.25P (all, cap 40).
Localised est = purity x PSF-clean/tested, lower bound as parent.

Also record: prob_ecl distribution, best_class breakdown (pool + sample
+ credible), in vari_eclipsing_binary flag by source_id.
Compute: Daytona sandbox if used — no credentials inside, delete +
verify 404 after. Nothing submitted/pushed/contacted.

Amendment before sampling/outcomes (2026-12-14): population counts show
named-other prob>=0.9 is only 8,523 (null-best 1,078,543; sum 1,087,066
matches addendum; ECL-best >=0.9 is 2,733,298). Pixel pool would yield
~43 named rows total, too few for 50 at G<=16. Named-other therefore
enumerated in full via TAP (all 8,523, join gaia_source), sample 50
uniformly from its exact G<=16 subset; auditable pop exact, not estimated.
Null-best unchanged pixel-pool method. Named breakdown population:
ELL 7067, RR 1127, YSO 104, RS 45, DSCT|SXPHE 38, HB 24, CP 20, LPV 19,
BE|GCAS 15, ACV 11, CV 10, SOLARLIKE 8, WD 8, CEP 7, WR 6, S 6, BCEP 5,
SDB/EP/L 1 each. Named >=0.99 only 384; null >=0.99 46,222.

Amendment 2 before sampling/outcomes (2026-12-14): TAP returns NULL
best_class as empty string in pool.csv (5287/5344 rows); stratum must be
derived blank=>null-best (true pool: named 57, null 5287). Null-best
G<=16 pool only 34/5287 (0.64%, G med 20.1) — too few for 50. Null pool
expanded: additional 36,000 HEALPix-8 pixels seed 20261218, TAP join
gaia_source filtered G<=16 (eligible only) + per-batch null denominator
counts; sample 50 uniformly from expanded+original eligible. Auditable
null pop = population x eligible/denominator over all 40,000 pixels.
Named auditable exact 3,936/8,523 (46.2%), ELL 3,778 of them.
Amendment 2b (execution, before sampling): TAP join eligible query fails
("Job is not active") at 1000-pixel batch. Expansion reduced to 12,000
extra pixels (seed 20261218, first 12k) using parent no-join method:
classifier rows per 500-pixel batch, gaia_source by source_id IN, filter
G<=16 locally. Expected eligible ~100 new +34 original, enough for 50.
