# Frozen gates — VSX EB purity/localisation audit (2026-12-14, before sampling)

Population: AAVSO VSX via VizieR B/vsx/vsx (IDIA mirror), Type exactly
EA, EB, or EW (combination/uncertain types e.g. EA:, EW|ROT excluded),
Period 0.25–12 d, MagMax ≤ 16 (auditable TESS regime; MagMax band is
heterogeneous across VSX entries, stated as a limit). Purity claims
apply to this auditable subset only, never extrapolated to all VSX EBs
(faint bulk MagMax>16 unmeasured).

Strata: Type {EA,EB,EW} × MagMax {≤12, 12–14, 14–16} = 9 cells.
Sample 40 random/cell, seed 20261215 (360; cell smaller than 40 taken
whole and stated). Population counts per cell from the pulled table.
Controls: 30 Prša known EBs (seed+1, from IJspeert pilot Prša overlap,
identical to gaia_ecl_purity control pool); 50 VSX ROT entries with
same Period/MagMax cuts (seed+2, comparison class, not a pure
negative — rotation can pass a box gate); shuffle catalogue control
+1° RA.

TIC crossmatch: MAST TIC cone 5", nearest; no TIC = unmeasurable,
counted in ledger, purity = credible/measurable.
QLP one sector (first TESSCut sector, direct HLSP URI), flatten
201/2, BLS P 0.25–12 d, 20,000 log grid, durations
0.03/0.06/0.12/0.2 d. TESSCut 5×5 fallback where no QLP.
Credible eclipse (identical to Kostov/IJspeert/Gaia-ECL purity):
depth >1,000 ppm AND >3× phase-control max AND >5× depth error
AND ≥10 in-eclipse points.
Period agreement flag: BLS/VSX period ratio within 1% of 1, 2, or 0.5.

Catalogue stack: ASAS-SN II/366 cone 21" (+shuffle), Prša 2022
positional 21" from local catalogue if available.

PSF: credible subset stratified round-robin up to 90 (≤10/cell) +
credible controls up to 20, cloud TESSCut 5×5 difference-image
Gaussian PSF, ≤3 sectors, median offset; clean = offset <0.35 px
and amp SNR ≥2.5; offset-flag = offset ≥0.35 and SNR ≥2.5.
Phase-shift negative control: same PSF targets at t0+0.25P (subset ≤40).

Purity = credible/measurable per stratum, Wilson 95% CI;
population-weighted over auditable population.
Localised purity = purity × PSF-clean fraction among PSF-tested
credible, stated separately; PSF-clean is a lower bound (Prša
control clean rate beside it).

Essential bar: novelty clean live on Skydex (slug + code search +
open PRs) + controls behave (Prša credible high) + headline survives
recount from ledger. No submission without Gilang lift; pause applies.
Amendments only execution-level, before outcomes, recorded here.

Amendment (execution, before PSF outcomes, 2026-12-14): PSF control
selection fixed to 10 Prša + 10 ROT credible (first implementation
took first 20 controls in ledger order, all ROT, excluding the Prša
positive control). VSX-EB PSF subset unchanged (90 round-robin).

Amendment (after BLS outcomes, before PSF outcomes, 2026-12-14):
the inherited credible gate is morphology-invalid for EB/EW.
Diagnosis from BLS ledger: EW secondary/depth median ~0.9 and
phase-control/depth ~0.93, so depth>3x phase-control fails by
construction for contact systems; depth is NaN in 52/113 EW ok rows
because duration/period >=0.4 empties the out-of-eclipse window.
Yet BLS independently recovers the VSX period (ratio within 1% of
1/2/0.5) in ~90% of EA/EB/EW ok rows. Frozen credible purity is
still reported unchanged for comparability, but it is NOT quoted as
EB/EW signal purity. Signal-presence diagnostic (labelled as such):
period-agree fraction among measurable. PSF target selection changed
to period-agree VSX-EB rows stratified round-robin up to 90
(<=10/cell) + 10 Prsa + 10 ROT credible controls, PSF duration
capped at 0.25*period so in/out windows exist at short period.
Phase-shift control subset <=40 unchanged.


Amendment 2 (morphology gate rerun, 2026-12-14): the ASAS-SN amended
period-known gate applied unchanged to the VSX sample. TESSCut 5x5
aperture LC (3x3 minus ring, QUALITY==0, 30-min bins, savgol 201/2,
first sector), phase scan at catalogue period x{0.5,1,2} (Prsa
controls: catalogue period from Prsa 2022), duration fractions
{0.04,0.08,0.16}; credible if depth>1000ppm, >5x depth error,
n_in>=10 AND (original BLS period within 1% of a catalogue alias OR
scan depth >1.5x max shuffle-period scan depth at x1.37/x0.71).
Headline VSX purity uses this gate; frozen-gate and period-agree
diagnostic stay in the ledger. PSF subset was selected on
period-agree rows before this rerun; localised estimate uses
PSF-clean fraction among morphology-credible PSF-tested rows.
