---
id: vultur-roman-ecliptic-census
name: "Roman 1083 ecliptic stare: 6 catalogue-unknown EB-like dips (Project VULTUR)"
batch_count: 6
short_description: "6 pixel-localised catalogue-unknown EB-like dips from the 13.8 h Roman ecliptic stare"
claim: "Headline 6: 6 catalogue-unknown EB-like dips, all 6 pixel-localised on target in L2 forced photometry. A stationary-source census of the Roman program 1083 ecliptic stare (13.8 h, F146/F106/F158 sequential blocks, all 18 detectors, mag <= 22.5) finds 23 dip events and 80 grouped variable candidates; classification gates leave 10 EB-like dips (1 catalogue-known eclipsing binary recovered blind, 3 flagged extended, 6 non-extended catalogue-unknown with centroid shifts at most 0.01744 pix) and 55 variable candidates (3 catalogue-known, 52 unknown gate passers at 1.5 arcsec, all 52 disclosed unclaimed: 12 audit-credible, 5 periodic-like and 7 plausible, plus 40 others). Zero single-transit-like and zero shallow-clean; corrected injection shows the census is blind to transit depths."
claim_type: new discovery (candidates)
status: candidate
kind: eclipsing binary and variable star candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-13"
viewer: sky-cutout
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
  cutouts:
    - src: findings/assets/vultur-roman-ecliptic-census/classes_and_injection.png
      label: "Left: census class counts (103 events/candidates). Right: injection recovery range for >=1 h dips, F106/F158."
    - src: findings/assets/vultur-roman-ecliptic-census/depth_vs_centroid.png
      label: "Dip events by class: measured depth vs local-ensemble centroid shift, 0.5 pix gate marked. Non-extended EB-like shifts are at most 0.01744 pix."
    - src: findings/assets/vultur-roman-ecliptic-census/pixel_localisation_eb6.png
      label: "L2 pixel localisation of the 6 unknown EB-like dips: catalogue depth vs forced-photometry pixel dip. All 6 localised on target, offsets <=0.14 pix."
  figure: findings/assets/vultur-roman-ecliptic-census/lead_lightcurve.png
  figure_caption: "Lead EB-like dip ECL-0005 light curve across F146/F106/F158 blocks (eclipses in all three, period about 0.19 or 0.38 d alias), PSF flux over block median"
coords:
  ra_deg: 303.051583
  dec_deg: -19.814377
  epoch_mjd: null
identifiers: []
summary_rows:
  - label: field
    value: "program 1083 ecliptic stare, RA 303.12 Dec -19.93, 13.8 h, three sequential filter blocks"
  - label: result
    value: "headline 6 unknown EB-like, all pixel-localised; 55 variable gate passers (52 unknown, all disclosed unclaimed incl. 12 audit-credible), 13 dip artifacts, 25 artifact-suspect variables"
  - label: control
    value: "inverted 15 and scrambled 14 dip events (shipped draw; audit 20 scrambled draws mean 10.7, sd 2.0) vs 23 real; mirrored inverted classification yields zero non-extended EB-like passers"
  - label: status
    value: "candidates only; single night, one period alias pair (ECL-0005); 6 EB-like pixel-localised on target, 52 unknown variables disclosed unclaimed and not pixel-tested"
viewer_data: {}
reproduce:
  command: "python3 findings/code/vultur-roman-ecliptic-census/reproduce.py"
  files:
    - path: findings/code/vultur-roman-ecliptic-census/ledger_103.csv
      label: "103 events/candidates, full features plus audit grade/flags, extended flag, headline_6 and disclosed_unclaimed flags, catalogue separations"
    - path: findings/code/vultur-roman-ecliptic-census/injection.csv
      label: "Injection recovery grid"
    - path: findings/code/vultur-roman-ecliptic-census/detect.py
      label: "Dip/variable detection (paths scrubbed)"
    - path: findings/code/vultur-roman-ecliptic-census/group_classify.py
      label: "Grouping and classification gates (paths scrubbed)"
    - path: findings/code/vultur-roman-ecliptic-census/GATES.md
      label: "Exact detection/classification gates as applied (not preregistered; stated plainly)"
    - path: findings/code/vultur-roman-ecliptic-census/summary_classes.csv
      label: "Class summary with control counts"
    - path: findings/code/vultur-roman-ecliptic-census/summary_controls.csv
      label: "Control results summary"
    - path: findings/code/vultur-roman-ecliptic-census/extract.py
      label: "L4 range-read extraction (paths scrubbed)"
    - path: findings/code/vultur-roman-ecliptic-census/common.py
      label: "Shared helpers (paths scrubbed)"
    - path: findings/code/vultur-roman-ecliptic-census/injection.py
      label: "Injection grid (paths scrubbed)"
    - path: findings/code/vultur-roman-ecliptic-census/novelty_catalogue.py
      label: "Catalogue and Skydex novelty check (paths scrubbed)"
    - path: findings/code/vultur-roman-ecliptic-census/lightcurves_headline6_and_disclosed12.csv
      label: "Per-epoch PSF flux ratios for the 6 headline EB-like dips plus 12 disclosed-unclaimed audit-credible variables, all filter blocks"
    - path: findings/code/vultur-roman-ecliptic-census/injection_corrected.csv
      label: "Corrected injection recovery (sigma recomputed on dip-containing curves)"
    - path: findings/code/vultur-roman-ecliptic-census/reproduce.py
      label: "One-command headline recount from the attached ledger"
    - path: findings/code/vultur-roman-ecliptic-census/knowncheck_simbad_dr4_vsx.csv
      label: "Canaried SIMBAD / Gaia DR4 vari / VSX check for headline 6 plus 12 disclosed-unclaimed audit-credible variables"
    - path: findings/code/vultur-roman-ecliptic-census/pixel_eb6.csv
      label: "L2 pixel localisation for ECL-0000 to ECL-0005; all 6 localised-on-target, pixel_confirmed=yes"
    - path: findings/code/vultur-roman-ecliptic-census/summary_pixel.csv
      label: "Pixel localisation summary with fake-window and artifact controls"
    - path: findings/code/vultur-roman-ecliptic-census/pixel_forced_phot.py
      label: "Multi-source forced PSF photometry on L2 cutouts (paths scrubbed)"
    - path: findings/code/vultur-roman-ecliptic-census/pixel_diff_centroid.py
      label: "Difference-image centroid test (paths scrubbed)"
    - path: findings/code/vultur-roman-ecliptic-census/pixel_finalise.py
      label: "Pixel verdict assignment (paths scrubbed)"
  repo: null
  data_inputs: "Roman WFI program 1083 commissioning L4 catalogues (range-read columns) and L2 cutouts for the 6 EB-like pixel subset, public bucket s3://stpubdata/roman/public/"
credit:
  observed_by: "Roman Space Telescope WFI commissioning (program 1083)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "Roman WFI commissioning"
  release: "program 1083 ecliptic stare"
  usage_rules: "public, no proprietary period"
known_check:
  date: "2026-12-13"
  sources: ["VSX", "Gaia DR3 EB/RR/LPV and variable classification", "ASAS-SN II/366", "SIMBAD variable otypes 2 arcsec (canaried 4/4 ecliptic knowns)", "Gaia DR4 vari classifier 1.5 arcsec", "VSX 5 arcsec", "Skydex roman entries (225 roman top-level on main 4f64cd3 at 2026-12-13 16:22 WIB submission-hour re-check; 824 top-level; position dedup 0 hits within 5 arcsec for headline 6 vs 651 stationary primaries with coords)"]
  result: "headline 6 clean in canaried SIMBAD/DR4/VSX check 2026-12-13 (SIMBAD 0/6 within 2 arcsec, VSX 0/6 within 5 arcsec, DR4 source 1/6, ECL-0004, not vari-classified; canaries 4/4; the same check on the 12 disclosed-unclaimed audit-credible variables gives SIMBAD 0/12, VSX 0/12, DR4 source 1/12, ECL-0033, not vari-classified); 14 Skydex entries touch program 1083, all movers/TNOs/asteroids/rotation/tracklets; no stationary EB/variable census of this stare; no candidate within 1.5 arcsec of an entry primary position"
reported_to: "not yet"
---

## Evidence

106,715 star-detector-filters searched, 87,579 passing scatter and
epoch gates. Dip search (box widths 0.52-2.07 h, effectively >=1 h
because the clipped statistic caps significance) passes 23 events on
22 stars; an excess-scatter gate passes 80 grouped variable
candidates. Classification with the same gates used on the LMC and M13
fields: 10 EB-like, 9 centroid-shift artifacts, 3 aperture-mismatch,
1 neighbour-copy, 0 single-transit-like, 0 shallow-clean; 55 variable
candidates and 25 artifact-suspect variables.

Controls are close to the dip count (inverted 15, scrambled 14 in
the shipped draw, audit scrambled mean 10.7 sd 2.0 over 20 draws,
vs 23 real), so the artifact classes carry the background. The EB-like set
is credible because the 7 non-extended objects have centroid shifts
at most 0.01744 pix with aperture ratios 0.988-1.008, and one is a known Gaia
DR3 / VSX eclipsing binary (period 0.726 d) recovered blind. The
variable gate likewise recovers 3 catalogue-known variables (two Gaia
eclipsing binaries, one RRab).

Pixel localisation (L2, 2026-12-13): all 6 unknown EB-like dips
(ECL-0000 to ECL-0005) are localised on target by per-epoch
multi-source forced PSF photometry plus difference-image centroid.
Pixel dips match catalogue depths (31.0/31.8, 17.7/17.2, 20.3/20.1,
15.2/14.8, 8.6/8.4, 14.3/13.8 percent), SNR 4.7-18.2, difference
offsets <= 0.14 pix, no neighbour within 2 arcsec. The 6 are
pixel-confirmed as a named set; the 52 disclosed-unclaimed unknown
variables and the extended objects were not pixel-tested and carry
no pixel claim.

## Measured

EB-like depths 8.4-42.1% (headline 6: 8.4-31.8%). The 3 extended
EB-like objects (centroid shifts 0.048-0.397 pix) may be galaxy or AGN dropouts and are not
stellar claims. 9 of 55 variable candidates appear in at least two
filter blocks. No periods: single night, sequential filters, secondary
depth untestable for 2.07 h dips in a 4.04 h block.

Corrected injection recovery (sigma recomputed on the dip-containing
curve, as the real search does; an earlier grid that kept the original
sigma overstated recovery and is superseded): at 1 h duration 1.1% at
3% depth, 22.2% at 5%, 64.5% at 10%; at 2 h and 10% depth 7.3%.
The census is blind to transit depths and short eclipses by
construction.

## Inferred

EB-like is a photometric class; ECL-0005 eclipses in all three blocks
(period about 0.19 or 0.38 d alias), the other five are single dips.
The 6 unknown non-extended EB-like objects are the headline
eclipsing-binary candidates. All 52 unknown variable gate passers are
disclosed unclaimed in the ledger with audit grades: 12 audit-credible
(5 periodic-like P about 0.049-0.086 d, 7 plausible) plus 40 others.
Unknown means absent from VSX and Gaia variable tables at 1.5 arcsec,
not new.

## Confidence

Moderate for the 6 EB-like candidates as a set (centroid shifts at
most 0.01744 pix, all 6 pixel-localised on target, known-EB control
recovered, novelty checked against all 225 roman top-level Skydex
entries live on 2026-12-13 16:22 WIB submission-hour re-check).
No confidence claim for the 52 disclosed-unclaimed variables; low for
individual variable classifications. Catalogue centroid is PSF position with
local-ensemble correction; L2 pixel localisation covers the
6 EB-like dips only (all localised on target).

## Left out

Orion tiling visits of program 1083 (not mined), sources fainter than
mag 22.5, dips shorter than about 1 h, the F146 block injection
(too short for placement margin; no dip events were found there), and
any period claim. Data are pre-final-focus commissioning.

## Funnel

| Stage | Count |
|---|---:|
| Star-detector-filters | 106,715 |
| Passing scatter/epoch gates | 87,579 |
| Dip events S >= 20, depth >= 2% | 23 on 22 stars |
| Inverted / scrambled dip controls | 15 / 14 shipped draw (audit scrambled mean 10.7, sd 2.0, 20 draws) |
| EB-like | 10 (1 known, 3 extended, 6 unknown non-extended) |
| Dip artifacts (centroid / aperture / neighbour) | 9 / 3 / 1 |
| Single-transit-like / shallow-clean | 0 / 0 |
| Variable candidates | 55 (3 known, 52 unknown gate passers) |
| Headline | 6 EB-like, all pixel-localised |
| Disclosed unclaimed | 52 unknown variable gate passers (12 audit-credible + 40 others) |
| Pixel-tested (L2) | 6 EB-like, 6 localised-on-target |
| Artifact-suspect variables | 25 |
| Variables in >=2 filter blocks | 9 |

## Curated-dataset framing (STScI commissioning collection)

The ecliptic stare is STScI curated dataset K (CAR-916.1 to .3,
Sep 30-Oct 1, F106/F146/F158, guided, all before final focus; 9.8 h
exposure inside the 13.8 h wall-clock stare). STScI warns
commissioning quality does not improve monotonically (guiding, focus,
detector ice, thermal state vary), L3/L4 are prompt single-visit
products, and L4 source detection was tuned on pre-launch simulations,
not yet optimised for in-flight data. Catalogue centroids here are
therefore a screen; pixel localisation was done separately on L2
for the 6 EB-like dips. Candidates only; claim
type is stated as new discovery (candidates) with status candidate.

## Relation to other 1083 entries

Live tree 2026-12-13 16:22 WIB (main 4f64cd3): 824 top-level, 225 roman top-level entries; our slugs absent, parent follow-up slot free, headline-6 position dedup 0 hits within 5 arcsec vs 651 stationary primaries with parseable coords.
Entries touching program 1083/ecliptic/Orion are movers, TNOs,
asteroids (133 candidates), rotation (18), and Orion tracklets;
roman-ecliptic-stare-rotation is a single-object rotation study
with preregistration and injection, a standard this census does
not meet on preregistration (GATES.md records gates as applied,
transferred from 1018/M13). Pixel localisation now covers the
6 EB-like dips (all on target); the rotation entry remains stronger
on preregistration. No stationary
EB/variable census of this stare exists in the tree, and no
candidate here is within 1.5 arcsec of an entry primary position.
Position-level dedup done 2026-12-13: zero of our 103 ledger rows
within 5 arcsec of any roman primary position, and zero within
5 arcsec of any roman-ecliptic-stare-asteroids catalogue position
(first or last epoch, 188 movers). The rotation catalogue carries
no coordinates to match. Mover tables remain the contamination
source the artifact-suspect variable class (amplitude > 100% or
sigma > 20%) exists to absorb. Re-check at submission hour.

## Why the EB-like set is credible and where it stops

Controls are close to the dip count (15 inverted, 14 scrambled in
the shipped draw with audit scrambled mean 10.7 sd 2.0 over 20 draws,
23 real), so the dip list alone proves little; the artifact
classes carry that background. The 7 non-extended EB-like objects
have centroid shifts at most 0.01744 pix and aperture ratios 0.988-1.008,
far inside the 0.5 pix gate, and one (ECL-0011, mag 17.28,
depth 21.6%) is the known Gaia DR3 / VSX eclipsing binary
6866366449500643840, period 0.72631 d, recovered blind. The
variable gate recovers 3 catalogue-known variables (Gaia EBs at
0.460/0.244 d, RRab at 0.510 d). Depths run 8.4-42.1%; the
3 extended EB-like objects (shifts 0.048-0.397 pix) may be galaxy
or AGN dropouts and are not stellar claims. Corrected injection
recovery at 1 h is 1.1% at 3% depth, 22.2% at 5%, 64.5% at 10%
(sigma recomputed; earlier grid superseded). Zero shallow-clean is therefore a
statement about sensitivity, not about the field: this census
cannot see transit depths or short eclipses, and says so.

## Method detail

L4 per-exposure catalogues were range-read in 256 KB chunks
(ra_psf, dec_psf, psf_flux, aper02_flux, x_psf, y_psf);
reference-epoch sources at kron mag <= 22.5 were matched within
0.5 arcsec per epoch. Median MAD scatter is 0.5-1.1% at
mag 19-22. Dip search ran per filter block at box widths
6/12/18/24 epochs; no dip events were found in the 24-exposure
F146 block, and injection was run on F106/F158 only because the
F146 block is too short for placement margin. Secondary depth is
untestable for 2.07 h dips inside a 4.04 h block, so those
objects classify on depth and repeat only; a secondary eclipse
is neither seen nor excluded for them. Data are pre-final-focus
commissioning (curated set K caveat), single night, three
sequential filter blocks: colour and time are confounded, which
is why no period search is attempted and variable classes mix
pulsators, rotators, and residual mover/deblend contamination.
Orion tiling visits of program 1083 (40 visits, 3 exposures each)
were not mined; a separate pilot there was shuffle-dominated
and produced no claimable census, so it is left out rather than
padded in.

## What would confirm or kill the EB-like set

A second epoch separated by days and colour-consistent period
search. Pixel-level localisation on L2 images is now done for the
6 unknown non-extended EB-like objects: all 6 localised on target
(pixel dips match catalogue depths, offsets <= 0.14 pix). They
remain eclipsing-binary candidates, not confirmed binaries. All 52
unknown variable gate passers (12 audit-credible plus 40 others) are
disclosed unclaimed with audit grades in the ledger. Unknown means absent from VSX and Gaia variable
tables at 1.5 arcsec, not new.

## Independent audit 2026-12-13

Re-derivation reproduced 106,715 searched, 87,579 gated, 23 dips and
classes 101/103. All 6 unknown EB-like grade A: PSF/aperture
correlation at least 0.999, centroid shift at most 0.01744 pix
(ECL-0001, ledger centroid_shift_pix), no neighbour
within 2 arcsec; mirrored inverted controls produce zero
non-extended EB-like passers. ECL-0005 eclipses in all three filter
blocks (depths 19.5/15.6/20.8%), centres spaced about 0.19 d:
period about 0.19 or 0.38 d alias, best lead object. The 52 unknown
variable gate passers audit to 5 periodic-like, 7 further credible,
18 suspect and 22 artefact-suspect; none is headline. All 52 are
disclosed unclaimed (12 audit-credible plus 40 others); headline is
the 6 EB-like dips only. Corrected injection
(sigma recomputed on dip-containing curves) recovery at 1 h is
1.1% at 3% depth, 22.2% at 5%, 64.5% at 10%; earlier grid
overstated recovery and is superseded. ASAS-SN adds no match within
79 arcsec; Gaia source coverage is sparse at mag 21-22.5, so
unknown is weak there.

## SIMBAD / Gaia DR4 known-check (canaried, 2026-12-13)

Headline 6 plus the 12 disclosed-unclaimed audit-credible variables
queried (18 rows in the attached table): for the headline 6, SIMBAD
variable otypes within 2 arcsec 0/6, VSX within 5 arcsec 0/6, Gaia
DR4 source within 1.5 arcsec 1/6 (ECL-0004), not vari-classified; for
the 12 disclosed variables the same counts are 0/12, 0/12 and 1/12
(ECL-0033), not vari-classified. Canaries (ECL-0011
known EB plus 3 known variables) hit 4/4 on SIMBAD and VSX, so the
zeros are real absences at those radii, with the standing caveat that
ground/DR4 classifier coverage is sparse at mag 21-22.5. Table
attached (knowncheck_simbad_dr4_vsx.csv).

## Open questions

A second epoch and colour-consistent period search would confirm
or kill the EB-like set; pixel localisation is done (6/6 on target). The extended objects
need image inspection before any interpretation.

## Reproduce

Full ledger (feature columns plus audit grade/flags, extended,
headline_6 and disclosed_unclaimed flags), corrected injection grid,
and per-epoch light curves for the 6 headline EB-like dips plus the
12 disclosed-unclaimed audit-credible variables attached under
findings/code/vultur-roman-ecliptic-census/. One-command recount:
python3 findings/code/vultur-roman-ecliptic-census/reproduce.py
Inputs are public Roman program 1083 L4 catalogues, range-read by
column from the public bucket.

## Corrections

None yet.
