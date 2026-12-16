# Frozen gates — Chen et al. 2020 ZTF EB purity/localisation audit
Written 2026-12-14 before sampling outcomes were inspected.
Population: VizieR J/ApJS/249/18/table2 Type EA (49,943) + EW (369,707)
= 419,650. No EB type exists in the served table.

## Sampling
Strata Type {EA,EW} x rmag {<=14, 14-16, 16-18, >18}; 20 random/cell,
seed 20261214, total 160. Population-weighted estimates use cell
population fractions. Wilson 95% CI per cell/type.

## Independent-ish re-measurement (primary purity test)
ZTF DR light curves via IRSA LC API, r band, 5 arcsec circle,
BAD_CATFLAGS_MASK=32768. Choose oid nearest Chen position (<=5 arcsec);
if none, unmeasurable (reported, excluded from purity denominator,
counted in coverage). Clean epochs: catflags==0, 0<magerr<0.25,
mag within median +/-1.5 mag (outlier clip stated, applied identically
to controls).
Fold at Chen Per and T0 (MJD). Eclipse window: phase distance <0.05
(EW: also secondary window at phase 0.5, depth = mean of two minima
windows vs maxima windows at 0.25/0.75; EA: primary window vs
out-of-eclipse phase 0.15-0.85 excluding secondary 0.45-0.55).
Credible EB signal requires ALL:
- >=100 clean epochs, >=8 in-eclipse epochs (EA) / >=8 per minima
  window combined >=16 (EW), >=3 distinct eclipse nights;
- folded depth >=0.08 mag and >=5x depth error (error from epoch
  scatter/sqrt(N) in each window, added in quadrature);
- depth >=3x phase-shift control depth (same windows shifted +0.25
  in phase; if control depth <=0, pass this clause);
- odd/even primary depths ratio within 0.4-2.5 when both halves have
  >=4 epochs (else clause waived, flagged).
Period-alias check (secondary, not in credible gate): LS/BLS-free
fold depth at Per/2 and 2Per recorded; alias_flag if either depth
exceeds 1.5x depth at Per.
This is same-survey later-release reproducibility, NOT fully
independent discovery data; stated as such in report.

## Controls
- Shuffle-position catalogue control: sample positions offset +1 deg RA,
  same catalogue cones; match rate = false-association floor.
- Phase-shift control inside credible gate (above).
- Quiet/negative LC control: 20 random Chen SR (semiregular) variables
  rmag 14-17 through identical fold gate at their listed period;
  credible rate = gate false-positive floor on non-EB periodic variables.
- Positive catalogue control: Gaia DR3 vari_eclipsing_binary overlap
  reported separately, not used in credible gate.

## Catalogue stack (secondary purity / known fraction)
Cones via VizieR IDIA mirror, errors counted, never silently zero:
VSX B/vsx/vsx 5 arcsec; ASAS-SN II/366/catv2021 5 arcsec;
Gaia DR3 vari_eclipsing_binary I/358/veb 5 arcsec (verify table name
at runtime; if unavailable record error and use classifier table);
Gaia DR3 source I/355/gaiadr3 10 arcsec for neighbours/localisation.

## Localisation / blend audit
From Gaia DR3 10 arcsec cone: nearest source separation, number of
neighbours within 2/5/10 arcsec, brightest neighbour delta-G vs
nearest-source G, capable-neighbour flag: neighbour within 5 arcsec
(ZTF PSF ~2 arcsec, aperture/PSF-fit blend zone) with G <= G_nearest+2
(could produce >=~15% diluted eclipse). Localised-clean =
credible AND no capable neighbour within 5 arcsec AND nearest Gaia
source within 2 arcsec. This is blend-risk localisation, not pixel
PSF localisation; TESS PSF only if bright subset permits, reported
separately and never mixed into headline.
Duplicate audit: other Chen EA/EW entries within 5 arcsec in full
population (KD-tree), reported per sampled row.

## Headline definitions (no post-hoc change)
Signal purity = credible / measurable, per stratum, type, and
population-weighted. Localised purity = localised-clean / measurable
(population-weighted likewise). Essential verdict requires:
population-weighted signal purity measured with controls behaving
(negative control credible rate < sample rate), localisation layer
quantified, novelty clean live, and result materially informative
vs Kostov/IJspeert purity entries (i.e. not a repeat measurement).
All verdicts reported including unmeasurable/errors.

## Amendment 2026-12-14 (documented, after frozen run)
Literal nearest-oid rule failed on ZTF oid fragmentation (per
field/ccd/qid oids; 46/180 nearest oids <100 epochs while another oid
within 5 arcsec had >=100). Amended source definition: merge epochs
over all oids within 1.0 arcsec of Chen position, identical gate
otherwise. Both frozen-literal and amended rates reported; amended is
headline, frozen retained in ledger/table. SR control rate unchanged
(1/20 both), so amendment does not inflate false positives on controls.
