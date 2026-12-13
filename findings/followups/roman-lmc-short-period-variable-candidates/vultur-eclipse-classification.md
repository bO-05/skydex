---
parent: roman-lmc-short-period-variable-candidates
id: vultur-eclipse-classification
title: "Classification of the 2,074 eclipse-event stars: 1,764 EB-like, 306 artifacts, 2 single-transit-like"
kind: follow-up
author: "Gilang Adam (@bO-05)"
date: "2026-12-13"
summary: "All 2,074 unclassified eclipse-event stars classified: 1,764 EB-like (1,556 uncatalogued), 306 artifacts, 2 single-transit-like, 127 shallow-clean graded; deep-EB list, blind to transit depths."
reproduce:
  command: "python3 findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/reproduce.py"
  files:
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/ledger_2074.csv
      label: "2,074 eclipse-event stars with class, depths, gates and novelty verdict"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/shallow127.csv
      label: "127 shallow-clean objects: pre-pixel grade, grade_after_pixel (incl. HST demotion of RLMCE 01-010306), pixel verdict, hst_note"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/injection.csv
      label: "Injection recovery grid"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/m13_control_ledger.csv
      label: "M13 control-field ledger, same gates"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/analyse.py
      label: "Classification pipeline (paths scrubbed)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/GATES.md
      label: "Exact classification gates as applied (not preregistered; stated plainly)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/summary_classes.csv
      label: "Class summary table"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/summary_shallow_grades.csv
      label: "Shallow-subset pre-pixel grade summary, with after-pixel+HST split in TOTAL row"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/summary_controls.csv
      label: "Control results summary"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/extract.py
      label: "L4 range-read extraction (paths scrubbed)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/common.py
      label: "Shared helpers (paths scrubbed)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/analyse_shallow.py
      label: "Shallow-subset deep vetting (paths scrubbed)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/grade_periods.py
      label: "Shallow grading and period status (paths scrubbed)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/pixel_ab42.csv
      label: "L2 pixel localisation verdicts for 42 shallow pre-pixel grade A/B objects; pixel_confirmed=yes only for the 15 localised-on-target"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/summary_pixel.csv
      label: "Pixel localisation summary with fake-window and artifact controls"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/pixel_forced_phot.py
      label: "Multi-source forced PSF photometry on L2 cutouts (paths scrubbed)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/pixel_diff_centroid.py
      label: "Difference-image centroid test (paths scrubbed)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/pixel_finalise.py
      label: "Pixel verdict assignment (paths scrubbed)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/injection_shallow.csv
      label: "Shallow-depth injection grid (1.4-4.5% depth, S20/S10 recovery)"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/injection_periodic.csv
      label: "Periodic injection recovery by period and depth"
    - path: findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/reproduce.py
      label: "One-command headline recount from the attached CSVs"
  data_inputs: "Roman WFI program 1018 commissioning L4 catalogues (range-read columns) and L2 cutouts for the 42-object pixel subset, public bucket s3://stpubdata/roman/public/"
images:
  cutouts:
    - src: findings/followups/roman-lmc-short-period-variable-candidates/assets/vultur-eclipse-classification/classification_and_depths.png
      label: "Left: class counts for all 2,074 eclipse-event stars. Right: EB-like measured-depth distribution, median 13.8%, 5% shallow cut marked."
    - src: findings/followups/roman-lmc-short-period-variable-candidates/assets/vultur-eclipse-classification/injection_recovery.png
      label: "Injection recovery vs depth, full sample and shallow-depth grid. Recovery is 0.3% at 0.5-1% depth and 50% at 5%: a deep-EB list, blind to transit depths."
    - src: findings/followups/roman-lmc-short-period-variable-candidates/assets/vultur-eclipse-classification/centroid_shift_by_class.png
      label: "Local-ensemble centroid shift by class. EB-like median 0.013 pix; centroid-shift class median 1.68 pix; 0.5 pix gate marked."
    - src: findings/followups/roman-lmc-short-period-variable-candidates/assets/vultur-eclipse-classification/pixel_localisation_ab42.png
      label: "L2 pixel localisation of 42 shallow pre-pixel grade A/B objects: catalogue depth vs forced-photometry pixel dip by verdict. Only the 15 localised-on-target are pixel-confirmed; RLMCE 13-011631 is inconclusive."
  crosshair: false
evidence:
  - label: Data checked
    value: "All 2,074 parent eclipse-event stars, 18 detectors, range-read L4 columns"
  - label: Key measurement
    value: "1,764 EB-like (1,556 uncatalogued), 306 artifacts, 2 single-transit-like, 127 shallow-clean graded"
  - label: Relation to dip-star period search
    value: "roman-lmc-dip-star-period-search-limits: 0/2,307 frozen BLS passers. Our 15/127 shallow repeaters meet none of its passer rules; no period claimed here either"
  - label: Pixel localisation
    value: "42 shallow pre-pixel A/B tested on L2: 15 localised-on-target (pixel-confirmed named subset only), 10 probably, 5 ambiguous, 12 inconclusive; pre-pixel grade A only 2/5 localised"
  - label: Novelty re-check
    value: "Live tree 2026-12-13 16:22 WIB main 4f64cd3: 824 top-level findings, 225 roman top-level; slugs absent, shallow-127 and pixel-15 position dedup 0 hits within 5 arcsec vs 651 stationary primaries with coords"
---

## What was done

The parent entry listed 2,074 eclipse-event stars without classification.
We classified every one, all 18 detectors, from range-read L4 catalogue
columns (379 of 865 epochs per detector, 228 s effective cadence on
date B): measured/inner/aperture depths, secondary box search,
neighbour-copy test within 2 arcsec, and centroid shift against a local
reference ensemble (non-target stars within 60 arcsec). The local
ensemble matters: a global control-median subtraction produced spurious
~1.9 pix median shifts on detectors 9 and 18; the local version gives
0.012-0.019 pix median shift on every detector.

Data quality, stated once: program 1018 is STScI curated dataset M
(Nov 17-30, guided, none before final focus), the cleanest of the
three datasets in this package. L4 detection was still tuned on
pre-launch simulations, which is one reason centroid classes here are
labelled blend-suspect rather than proven.

## Result

| Class | Total | Known counterpart | Uncatalogued |
|---|---:|---:|---:|
| EB-like | 1,764 | 208 | 1,556 |
| Artifact, neighbour copy | 159 | 3 | 156 |
| Artifact, centroid shift | 129 | 21 | 108 |
| Artifact, aperture mismatch | 18 | 0 | 18 |
| Single-transit-like | 2 | 0 | 2 |
| Inconclusive | 2 | 0 | 2 |

Median EB-like measured depth is 13.8%. Artifact fraction among
uncatalogued stars is 282/1,842 = 15.3%. Known-counterpart stars
artifact-flag at 24/232 = 10.3%, mostly centroid-shift, so that class
is blend-suspect rather than proven artifact. Measured vs published
depth correlation is 0.978, median ratio 1.22.

## Shallow subset

127 objects are shallow-clean (depth <5%, uncatalogued, passing
neighbour/centroid/aperture gates; 125 EB-like + 2 single-transit-like).
Deep vetting (second-dip search, BLS, Lomb-Scargle, EB suite, neighbour
capability, program-1006 colour, VSX refresh) grades them, pre-pixel,
5 A-transit-priority, 37 B-ambiguous, 74 C-EB-leaning, 11 D-suspect.
After pixel localisation and the HST check below the split is
5 A, 35 B, 75 C-EB-leaning (including the HST demotion), 1
C-pixel-inconclusive, 11 D; the pre-pixel grades are kept in the
ledger `grade` column and the updated grades in `grade_after_pixel`.
15/127 repeat; seven give period candidates P ~ 0.49-0.72 d or a
submultiple, eight repeat between epochs 12.28-12.99 d apart with
unresolved alias combs. No period is confirmed. Positive controls warn
against over-reading non-repeats: only 29% of 80 known deep EBs pass
the same second-dip cut.

The two single-transit-like objects are RLMCE 09-008781 (1.90% depth,
3.28 h, pre-pixel grade A, centroid shift 0.002 pix, brightest neighbour 0.35x
its flux) and RLMCE 13-011631 (1.40%, pre-pixel grade B, V-leaning shape, a
26.6x brighter neighbour at 1.23 arcsec). Neither is a transit claim.
An eclipsing-binary interpretation remains more likely for every shallow
object at these depths and durations in this field.

Pixel localisation (L2, 2026-12-13) tested all 42 pre-pixel grade A/B objects:
per-epoch multi-source forced PSF photometry (target plus neighbours
within 2.5 arcsec fitted simultaneously, 12 in-dip + 12 out-of-dip
epochs) plus a difference-image centroid. Verdicts: 15
localised-on-target, 10 probably-on-target, 5 ambiguous-pixel, 12
inconclusive-pixel. Pixel-confirmed means localised-on-target only
(pixel dip SNR >= 3, difference offset <= 1.0 pix), and the confirmed
subset is named, not a class: RLMCE 09-008781, 13-010677, 11-010654, 07-010063, 12-019468, 12-019939, 16-010923, 18-013836, 08-018903, 17-011247, 13-012735, 14-037480, 13-019094, 10-018490, 12-020356.
Pre-pixel grade A is only 2/5 localised (09-008781: pixel dip 2.32% +- 0.32%,
SNR 7.2, offset 0.30 pix; 13-010677), so no grade-A class claim is
made. RLMCE 13-011631 is inconclusive at pixel level (pixel dip
1.55% +- 5.06%, SNR 0.3, offset 1.2 pix, 26.6x neighbour at
1.23 arcsec) and is demoted in the ledger from B-ambiguous to
C-pixel-inconclusive and flagged: it must not be quoted as
pixel-confirmed or as a shallow-clean headline object. Fake-window
controls (42 shifted windows) give median pixel dip -0.44% and
0/42 SNR > 3. Neighbour-copy and centroid-shift controls also dip at
the target position, so this test confirms a dip at the target
position and does not by itself exclude a close-neighbour origin;
the catalogue neighbour-copy/centroid gates remain load-bearing.

HST archival check (2026-12-13, catalogue photometry only) demotes
one shallow object. RLMCE 01-010306 (pre-pixel B-ambiguous,
pixel-inconclusive, Roman dip 3.87%) has HST F606W magnitudes
18.484 (2006), 19.169 (faint state, 2017) and 18.475 (2025): range
0.694 mag, bright state repeating to 0.009 mag 19 years apart. A
0.69-mag faint state does not match the 3.87% Roman dip as a simple
transit; an EB / long-term variable is the better reading, so it is
demoted in `grade_after_pixel` to C-EB-leaning (demoted from
B-ambiguous, HST), with the full note in the new `hst_note` column,
and must not be quoted as transit-priority. Caveat, stated plainly:
Flags=5 at both HSC epochs and Flags=4 in 2025 are
deblend/saturation-class flags at mag 18.5, so a photometric
artefact at the faint epoch is not fully excluded. The demotion
changes no headline count: the object stays EB-like and
uncatalogued (HST variability supports that class, it does not make
it an artifact or a catalogued counterpart), so 1,764 EB-like,
1,556 uncatalogued and the 1,518 novelty subset (1,556 - 12 exact
parent-table - 2 exact other-entry - 24 neighbour-only, 9
catalogue-neighbour rows included; see Novelty check) are unchanged,
and the pixel denominator stays 42 tested (15/10/5/12 verdicts
unchanged; only the after-pixel grade split moves, B 36 to 35).
For contrast, pre-pixel grade-A RLMCE 01-015122 is HST-stable in
F606W (8 epochs, 2006-2026, median 19.304, MAD 0.012, range
0.082 mag), which supports its grade; it remains a single Roman
dip with no period and is not pixel-confirmed (ambiguous-pixel).

## Controls and completeness

Injection into control light curves, recovery at the parent selection
threshold: 0.3% at 0.5-1% depth, 5.4% at 2%, 50% at 5%, 89% at 10%,
98% at 20%. At shallow depths specifically: 1.2% at 1.4%, 4.2% at
1.9%, 11% at 2.5%, 29% at 3.5%, 50% at 4.5% (attached: injection_shallow.csv; periodic grid: injection_periodic.csv). This is a deep-eclipsing-
binary list. It is blind to transit depths, and the shallow subset is
the bright/long tail of a much larger undetected population.

The same gates applied to the program 1055 M13 field (122 dip events)
classify 110 as artifacts and 12 as EB-like, 10 of those already in
Skydex M13 tables, with zero shallow-clean. Inverted and scrambled
controls there pass 143 events each, concentrated in the crowded core.
That is the background the artifact classes exist to absorb, and it is
why the LMC artifact fraction should be read as gate-dependent.

## Novelty check

Position dedup against the 217 roman top-level primary positions
fetched live at that 2026-12-13 check (parent excluded; the count
had risen to 220 by a later check the same day, see evidence row)
finds 4 eclipse stars
within 5 arcsec of another entry: RLMCE 09-105385 and
RLMCE 09-033360 are exact matches (0.02 and 0.15 arcsec) to the
individual entries roman-lmc-j052043-691331 and
roman-lmc-j052034-691001, RLMCE 11-044419 lies 3.0 arcsec from
roman-lmc-j052019-693654, and artifact-class RLMCE 01-074225 lies
1.9 arcsec from roman-lmc-j052139-692629. All four are flagged in
the ledger and excluded from any novelty claim here; the earlier
2026-12-12 index predated those individual entries. The field adds
entries daily (183 to 225 roman top-level between checks on
2026-12-13). Submission-hour re-check 2026-12-13 16:22 WIB
(main 4f64cd3, 824 top-level): our slugs absent, parent has no
follow-ups yet, and shallow-127 plus pixel-confirmed-15 position
dedup gives 0 hits within 5 arcsec vs 651 stationary primaries
with parseable coords.
12 further uncatalogued stars are exact rows in the parent group's
later Skydex tables (9 WISE dimming-null, 2 flare survivors, 1
brightening candidate), also flagged and excluded. The novelty
subset is therefore 1,518 = 1,556 uncatalogued EB-like
- 12 exact rows in the parent group's later tables (parent-table
exact) - 2 exact matches to other individual Skydex entries
(exact other-entry) - 24 neighbour-only rows (a Skydex primary
position within 5 arcsec but no exact match). Precisely: those
1,518 include 9 rows whose verdict is a catalogue-neighbour hit at
the parent radius (no Skydex position within 5 arcsec), so 1,518
means no Skydex primary position within 5 arcsec and no exact
table/entry row, not catalogue-clean at every radius. Catalogue refresh: known controls
reproduce 228/232 exact; new hits 11/1,842 at chance level. VSX
re-queried 2026-12-13: 0/127 shallow objects within 1 arcsec.

## Limits

Epoch subsampling coarsens ingress; shape ratios are indicative.
Neighbour-copy (0.8x) and centroid (0.5 pix) gates are choices, and
the artifact fraction moves with them. Centroid is catalogue PSF
position with local-ensemble correction for the full list. L2 pixel
localisation now covers the 42 pre-pixel grade A/B shallow objects only
(15 pixel-confirmed named subset; see Shallow subset); the other
85 shallow objects and the full 2,074 list are not pixel-tested.
The PSF template is analytic two-Gaussian, not an empirical Roman
PSF, epochs are subsampled 12+12, and crowded-field verdicts with a
bright neighbour are inconclusive rather than negative. Classification inherits the
parent list's selection; shallow or short dips are absent by
construction. EB-like is a photometric class, and no period is
measured for single-event objects. "Uncatalogued" means absent from
the catalogues checked at the stated radii, not new.

## Relation to the dip-star period-search entry

roman-lmc-dip-star-period-search-limits (same group, 2026-12-12)
period-searched these stars plus 233 date-A-only dips: 2,307 total,
frozen BLS grid 0.25-12 d, durations 0.96-3.84 h, rules frozen
2026-12-12 before searching. Result: 0 real passers, scrambled and
inverted controls 0, exclusion fractions by period bin (95% excluded
at 0.25-0.5 d falling to 0% at 8-12 d), 480 injections recovering
the precise period in at most 53% of trials (P=0.3 d, 8% depth) and
0% at P >= 2.5 d, and 0/226 OGLE-IV periods agreeing with the BLS
best period within 2%.

That entry answers the period question. This follow-up answers a
different one: what are the 2,074 date-B dip stars photometrically,
and how many are artifacts of crowding? Classification
(EB-like / neighbour-copy / centroid-shift / aperture-mismatch /
single-transit-like), the shallow-clean subset, and its grades are
not in either parent-group entry.

Reconciliation of the repeater counts, stated plainly: we find
15/127 shallow-clean objects with a second dip (box S > 9, depth
> 40% of primary; 7 inside date B with period candidates
0.49-0.72 d or a submultiple, 8 between dates with alias combs).
The dip-star entry finds 0/2,307 frozen passers. Both can be true
because the tests differ. A second dip at S > 9 is not two
independently confirmed eclipse cycles with no contradicted cycle,
folded SNR >= 10, and alias uniqueness against non-harmonic
competitors; the 8 A-B repeaters are alias combs by construction,
and the 7 date-B repeaters were not required to survive a
contradiction test at every covered predicted cycle. Our own
periodic injection agrees with their limit: BLS recovers the true
period within 1% in only 34% (P=0.3 d, 2% depth) down to 0%
(P=0.8 d) at shallow depths. No period in this follow-up should be
read as contradicting, or as passing, their frozen rules. Where
their entry is stronger, we say so: frozen rules, full-cadence
detrended residuals (646 date-B exposures vs our 324 subsampled),
and quantified period exclusions. Where this follow-up adds
information: per-star artifact classification with neighbour and
centroid tests, the 127-object shallow subset graded, and the
known-counterpart flag rate that calibrates the centroid gate.

One shared number cross-checks both: 232/2,074 carry a catalogue
counterpart in the parent table in both analyses, and 1,860/2,074
are single-event in the parent table, which is why most objects
here carry no period status at all.

## Funnel

| Stage | Count |
|---|---:|
| Parent eclipse-event stars (date B) | 2,074 |
| Known catalogue counterpart | 232 |
| Uncatalogued | 1,842 |
| EB-like | 1,764 (208 known, 1,556 uncatalogued) |
| Artifacts (neighbour-copy / centroid / aperture) | 159 / 129 / 18 |
| Single-transit-like | 2 |
| Inconclusive | 2 |
| Shallow-clean (<5%, uncatalogued, gates passed) | 127 |
| Shallow pre-pixel grades A / B / C / D | 5 / 37 / 74 / 11 |
| Shallow grades after pixel+HST A / B / C-EB / C-pixel-inc. / D | 5 / 35 / 75 / 1 / 11 |
| Shallow repeaters (second dip) | 15 (7 date B, 8 A-B) |
| Parent-table exact rows excluded from novelty | 12 |
| Exact/near matches to individual roman entries, excluded | 4 (2 exact EB-like) |
| Novelty subset: 1,556 - 12 exact parent-table - 2 exact other-entry - 24 neighbour-only (9 catalogue-neighbour rows included) | 1,518 |
| Shallow pre-pixel A/B pixel-tested (L2) | 42 (15 localised, 10 probably, 5 ambiguous, 12 inconclusive) |
| Pixel-confirmed named subset | 15 (localised-on-target only) |

## Gate sensitivity and what would change the counts

The neighbour-copy gate (nb_ratio > 0.8) and centroid gate
(0.5 pix) are choices, recorded in GATES.md. The pilot-to-full
change shows the size of the effect: adding the local-ensemble
centroid moved pilot EB-like 238 to 222 on two detectors and raised
the uncatalogued artifact fraction from the pilot estimate 9.9% to
15.3% full-sample. Known-counterpart stars artifact-flag at
24/232 = 10.3%, so roughly a tenth of real catalogued EBs in blends
land in the artifact classes; the 306 artifact count is therefore
an upper bound on true artifacts and the 1,764 EB-like count a
lower bound on true eclipsing systems in the list, by an amount
this catalogue-level analysis cannot separate. Pixel-level
localisation is the separator used by the strongest Roman entries
(parent pixel purity, completeness-vs-crowding empirical-PSF fits);
we now have it for the 42 pre-pixel grade A/B shallow objects (15 confirmed,
named above) and claim it for that subset only.

## Per-detector and depth structure

Median EB-like depth 13.8%; 23 of all 1,764 EB-like objects sit
below 3% measured depth and 130 below 5% (22 and 125 of those are
the uncatalogued subset; the shallow-clean 127 are the 125
uncatalogued EB-like below 5% passing gates plus 2 single-transit-like). Measured vs published depth correlation 0.978,
median ratio 1.22, so depths here run about a fifth deeper than
the parent table on the subsampled cadence; class boundaries at
3% and 5% inherit that offset. Centroid-shift artifacts have
median shift 1.68 pix against EB-like median 0.013 pix, a clean
separation that survives the gate choice. Neighbour-copy is the
largest artifact class (159) in a field where the median neighbour
is under an arcsecond away; both sub-2% pilot dips were neighbour
copies, which is why no shallow object is promoted on depth alone.

## What this does not show

No new period, no transit, no completeness-corrected population.
Injection recovery (0.3% at 0.5-1% depth, 5.4% at 2%, 50% at 5%,
89% at 10%, 98% at 20%) means the parent list, and therefore this
classification, is complete only for deep eclipses. The shallow
subset is the bright/long tail; a completeness correction would be
large, depth-dependent, and is not attempted. Colour from program
1006 (shallow median -0.57, between deep EB-like -0.27 and known
EB -0.78) does not separate grades and is reported per object only.

## Ledger

Full 2,074-row classification with per-object features and novelty
verdicts, the graded 127-row shallow table with pixel verdicts and
grade_after_pixel (13-011631 pixel-demoted, 01-010306 HST-demoted,
hst_note column), the 42-row pixel ledger with controls summary,
the injection, shallow-injection and periodic-injection grids, and
reproduce.py (one-command recount:
`python3 findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/reproduce.py`) are
attached under findings/followups/roman-lmc-short-period-variable-candidates/code/vultur-eclipse-classification/, with GATES.md, summary tables, figures, and path-scrubbed scripts (extract, common, analyse, analyse_shallow, grade_periods).
