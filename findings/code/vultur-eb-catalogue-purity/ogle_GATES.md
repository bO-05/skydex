# OGLE EB purity/localisation audit — FROZEN GATES (2026-12-14, before sampling/outcomes)

Catalogue: OGLE Collection eclipsing binaries toward Galactic bulge
(Soszynski et al. 2016, VizieR J/AcA/66/405, tables ecl+ident;
425,193 ECL systems; ellipsoidal ELL table excluded, stated).
Question: same measurement as kostov/ijspeert/asassn/vsx/gaia-ecl/
prsa purity audits — checked in TESS, how pure is the list, and
does the eclipse localise on the named star? OGLE is the
ground-based, crowded-field, faint catalogue in the series; TESS
21-arcsec pixels in bulge fields are the stress test.

Population (auditable subset, stated as such): ECL rows joined
ecl x ident on Star, Porb in [0.25, 12] d (BLS comparability
window), Imag <= 16 (TESS-auditable brightness, matching VSX
MagMax<=16 / Gaia G<=16 cuts in this series). Fraction of the
full catalogue this represents is reported; no claim beyond it.
Strata: Type {C, NC} (contact / non-contact, ident table) x
Imag {<14, 14-15, 15-16} = 6 cells. Sample 50 random/cell,
seed 20261214 (300 sampled; a cell smaller than 50 is taken
whole and stated before outcomes). Controls: 30 Prsa et al.
2022 TESS EBs (Per 0.25-12 d, seed+1) identical pipeline.

Light curve: TESSCut 5x5 at catalogue RA/Dec, first listed
sector, 3x3 aperture minus outer-ring background, QUALITY==0,
30-min bins, savgol 201/2 detrend (identical to asassn_purity).
Measurable = LC obtained with >=500 binned points.

Two credible gates, BOTH predeclared (lesson from asassn/vsx/
prsa: the blind gate rejects contact systems by construction):
1. Blind gate (identical to kostov/ijspeert): BLS P 0.25-12 d,
   20,000 log grid, durations 0.03/0.06/0.12/0.2 d; credible =
   depth >1,000 ppm AND >3x phase-control max AND >5x depth
   error AND n_in >=10. Catalogue period not used.
2. Period-anchored gate (primary headline; asassn period_gate2
   logic): phase scan at catalogue Porb x{0.5,1,2}, duration
   fractions {0.04,0.08,0.16}; credible = depth >1,000 ppm,
   >5x depth error, n_in >=10, AND (blind BLS period within 1%
   of catalogue alias OR catalogue-scan depth >1.5x max
   shuffle-period scan depth at x1.37/x0.71).
Period recovery flag: BLS period within 1% of Porb, Porb/2, 2Porb.
Purity = credible/measurable per stratum, Wilson 95% CI,
population-weighted over auditable strata. Both gates reported;
headline = period-anchored (morphology-fair), blind alongside.

Catalogue stack: VSX cone 21" + shuffle (+1 deg RA) control;
ASAS-SN II/366 cone 21". Prsa positional 21" (3" flagged).

PSF localisation: ALL period-anchored-credible rows + credible
Prsa controls, cloud TESSCut 5x5 difference-image Gaussian PSF,
first <=3 sectors, median offset/SNR (identical machinery).
Clean: offset <0.35 px AND amp SNR >=2.5. Offset-flag:
offset >=0.35 AND SNR >=2.5. Else inconclusive/no-result.
Negative control: same targets at t0+0.25P. Localised purity
per stratum = purity x PSF-clean fraction among credible
tested; population-weighted. PSF-clean is a lower bound;
Prsa control clean rate calibrates the ceiling.

Injection: 36 sample LCs (6/cell, first measurable), depths
0.3/1/3%, P uniform 0.5-8 d, dur 0.1 d, blind gate, seed
20261215. Sensitivity only, not headline.

Essential bar (predeclared): YES only if the measurement adds
a catalogue class not already in the five-catalogue purity
package (crowded-field ground-based) with controls behaving
(Prsa credible recovery and PSF ceiling reproduced, shuffle/
phase-shift floors low) and novelty clean live. Standalone PR
only if headline is surprising vs ASAS-SN/VSX curated lists;
otherwise fold-in panel. Nothing submitted/pushed/contacted.
Novelty: live Skydex check (ogle slug/filename, open PRs).

## Amendment (2026-12-14, after first run, disclosed)
Frozen extraction failed measurably in crowded bulge fields:
100/300 OGLE rows unmeasurable (71 zero-size, 27 too-few,
2 no-sector) vs 0/30 Prsa controls. Cause: outer-ring
background x9 exceeds the 3x3 aperture sum for faint targets
among bright neighbours, so ap-bg <= 0 and the y>0 filter
empties the LC. Amended extraction, applied to ALL rows
(sample + controls, full rerun): fractional flux
y = 1 + (ap-bg)/median(ap), i.e. eclipse depth relative to
total aperture flux (dilution included, as in TESS aperture
photometry); all other steps/gates unchanged. Frozen-
extraction results kept as bls_v1.csv sensitivity; headline
uses amended extraction. Amendment triggered by measurable
rate, not by credible outcomes.
