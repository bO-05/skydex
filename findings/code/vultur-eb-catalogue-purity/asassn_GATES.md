# Frozen gates — written before sampling/outcomes, 2026-12-14

Question: ASAS-SN Variable Stars catalogue (VizieR II/366, Jayasinghe
et al.) eclipsing types EA/EB/EW — how pure is the list when checked
in TESS, and does the eclipse localise on the named star? Same
measurement as kostov_purity / ijspeert_purity / purity_psf.

Population: full II/366 pull by Type (EA 50,095; EB 25,932;
EW 78,503; total 154,530), columns ASASSN-V, RAJ2000, DEJ2000, Type,
Per, Vmag, Prob. Eligible: Per in [0.25, 12] d (BLS comparability
window; population-weighted results are for the eligible subset,
stated as such). No Vmag cut.

Strata: Type {EA, EB, EW} x Prob {<0.9, 0.9-0.99, >0.99} = 9 cells.
Sample 40 random/cell, seed 20261214 (360 sampled).
Controls: 30 Prsa et al. 2022 TESS EBs (prsa2022.csv, Per 0.25-12 d,
random seed+1) through the identical pipeline; shuffle positions
+1 deg RA for the VSX catalogue control; PSF phase-shift +0.25P
negative control on every PSF target.

Light curve: TESSCut 5x5 at catalogue RA/Dec, first listed sector,
3x3 aperture minus outer-ring background, QUALITY==0, 30-min bins,
savgol 201/2 detrend (identical to kostov process_tesscut).
BLS P 0.25-12 d, 20,000 log grid, durations 0.03/0.06/0.12/0.2 d.
Credible eclipse (identical gate): depth >1,000 ppm AND
depth >3x phase-control max AND depth >5x depth error AND
n_in >=10. Purity = credible / measurable per stratum, Wilson 95% CI,
population-weighted over eligible strata.
Period-match flag (secondary, not in credible gate): BLS period
within 1% of catalogue Per, Per/2, or 2*Per.

Catalogue stack: VSX cone 21" + shuffle cone; Prsa positional
match 21" (bulk local catalogue, 3" flagged).

PSF localisation: ALL credible rows (no subsampling) + credible
Prsa controls, cloud TESSCut 5x5 difference-image Gaussian PSF,
first <=3 sectors, median offset/SNR (identical to purity_psf
sandbox_psf.py). Clean: offset <0.35 px AND amp SNR >=2.5.
Offset-flag: offset >=0.35 AND SNR >=2.5. Else inconclusive/no-result.
Localised purity per stratum = credible purity x PSF-clean fraction
among credible PSF-tested in stratum; population-weighted.
PSF-clean is a lower bound; Prsa control clean rate calibrates.
Phase-shift control clean verdicts = false-localisation rate.

Injection: 36 sample LCs (4/cell, first measurable), depths
0.3/1/3%, P uniform 0.5-8 d, dur 0.1 d, same credible gate
(BLS 8,000 grid), seed 20261215. Sensitivity only, not headline.

No headline change after seeing results; all verdicts reported.
Novelty: Skydex live check before report (filename:asassn,
filename:purity, open PRs).

## Amendment (2026-12-14, after frozen-gate run, disclosed)
Frozen identical gate is mechanically invalid for EB/EW: phase-control
max includes secondary eclipse; fixed durations exceed half period for
short EW (NaN depths). Amended credible gate (period_gate2.py):
phase scan at catalogue period x{0.5,1,2}, duration fractions
{0.04,0.08,0.16}, depth>1000ppm, >5x derr, n_in>=10, AND
(BLS period within 1% of catalogue alias OR catalogue-scan depth
>1.5x max shuffle-period scan depth x1.37/x0.71).
Frozen-gate results reported alongside. PSF targets = amended credible.
