---
id: vultur-sb1-eclipsing-candidates
name: "21 Eclipsing Gaia DR4 SB1 Systems from 3,000 Fresh Systems (Project VULTUR)"
batch_count: 21
short_description: "21 catalogue-unknown eclipsing SB1 systems, PSF-localised, from 3,000 fresh Gaia DR4 orbits"
claim: "Twenty-one Gaia DR4 NSS single-lined spectroscopic binaries (SB1) from five fresh tranches totalling 3,000 systems (ranks 601-3600 by R/a in a 59,770-system pool) show eclipses at the Gaia orbital period in TESS QLP light curves, localised to the target by per-sector sky-frame PSF difference imaging, with no eclipsing-binary identity in Prsa et al. 2022, the Villanova TESS EB catalog, IJspeert et al. 2024, VSX, ASAS-SN, Gaia DR3 position-mapped variability tables, or Gaia DR4 vari_eb/classifier tables checked 2026-12-14 to 2026-12-15. Periods 2.281-16.328 d. Primary depths are pipeline-absorbed KSPSAP/DET values 1,073-37,486 ppm; SAP depths at the same window are 8,527-69,680 ppm and include ellipsoidal signal, so the pair is reported, never SAP alone. Non-EB variable tags are disclosed per system; none is an EB-class catalogue entry. TIC 73094369 (capable neighbour 2.08 arcsec) and TIC 119170373 (2.73 arcsec, sky offset 8.49 arcsec) are disclosed blend risks PSF cannot fully separate. SB1 inclination is unknown; no edge-on claim. These are eclipsing-system candidates, not spectroscopically confirmed eclipsing binaries."
claim_type: new discovery
status: candidate
kind: eclipsing-binary candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-15"
viewer: figure
images:
  figure: "findings/assets/vultur-sb1-eclipsing-candidates/headline9_folds.png"
  figure_caption: "New headline 9 (ranks 1801-3600) folded at the Gaia DR4 NSS period, drift-corrected, phase relative to the primary conjunction (solid red; dashed red is the other conjunction). Blue KSPSAP/DET (pipeline-absorbed eclipse), gold SAP (includes ellipsoidal variation). Depths in panel titles are the KSPSAP/DET primary depth and the SAP depth at the same window."
coords:
  ra_deg: 196.845941
  dec_deg: -65.312933
  epoch_mjd: null
identifiers:
  - "TIC 208591627"
  - "TIC 440606996"
  - "TIC 275612322"
  - "TIC 398980580"
  - "TIC 398464458"
  - "TIC 73094369"
  - "TIC 186398867"
  - "TIC 258878153"
  - "TIC 323571406"
  - "TIC 119170373"
  - "TIC 54228807"
  - "TIC 458982644"
  - "TIC 239836575"
  - "TIC 417269353"
  - "TIC 77512770"
  - "TIC 145027870"
  - "TIC 347301717"
  - "TIC 111993560"
  - "TIC 153855511"
  - "TIC 332110299"
  - "TIC 288019211"
summary_rows:
  - label: source sample
    value: "Gaia DR4 NSS SB1 pool 59,770 (P 2-100 d, G < 12.5, R 0.5-10 Rsun) sorted by R/a; fresh ranks 601-3600, denominator 3,000 (five 600-system tranches)"
  - label: headline
    value: "21 eclipsing candidates passing measurement, catalogue, PSF, robustness and novelty gates; FLAG systems disclosed in ledger, not counted"
  - label: periods
    value: "2.281-16.328 d (Gaia orbital periods; tranche tables below)"
  - label: localisation
    value: "per-sector sky-frame PSF median offsets 0.079-0.462 px; blend neighbours TIC 73094369 2.08 arcsec, TIC 119170373 2.73 arcsec disclosed"
  - label: status
    value: "candidates - no eclipse spectroscopy; SB1 inclination unknown"
viewer_data: {}
reproduce:
  command: "python3 findings/code/vultur-sb1-eclipsing-candidates/reproduce.py"
  files:
    - path: findings/code/vultur-sb1-eclipsing-candidates/reproduce.py
      label: "Recounts the 3,000-system funnel and headline 21 from the attached ledger"
    - path: findings/code/vultur-sb1-eclipsing-candidates/ledger_3000.csv
      label: "3,000-row ledger: measurement, catalogue tags, PSF, novelty, disposition"
    - path: findings/code/vultur-sb1-eclipsing-candidates/headline21.csv
      label: "Headline 21 with sectors, robustness and PSF detail"
    - path: findings/code/vultur-sb1-eclipsing-candidates/catalogues_ledger.csv
      label: "Non-Gaia catalogue layers, ranks 601-1800 candidates incl. canaries (later tranches in ledger_3000 known_tags)"
    - path: findings/code/vultur-sb1-eclipsing-candidates/gaia_alt_ledger.csv
      label: "Gaia DR3 position-mapped + DR4 vari_eb/classifier alt-route ledger, ranks 601-1800 (later tranches in ledger_3000 known_tags)"
    - path: findings/code/vultur-sb1-eclipsing-candidates/novelty_ledger.csv
      label: "Skydex live novelty check, ranks 601-1800 candidates plus headline 9 summary rows"
    - path: findings/code/vultur-sb1-eclipsing-candidates/zenodo_ledger.csv
      label: "Zenodo prior-report sweep summary ranks 601-1800 plus headline 9 adjudication rows"
  repo: "https://github.com/bO-05/project-vultur-remeasurement"
  data_inputs: "Gaia DR4 NSS SB1 orbits; NASA TESS QLP light curves via MAST; TESSCut pixels"
credit:
  observed_by: "ESA Gaia DR4 (public archive); NASA TESS (public archive)"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "Gaia DR4 NSS + NASA TESS"
  release: "DR4 NSS SB1 solutions; QLP FFI light curves"
  usage_rules: "Public archive data; no proprietary restrictions"
known_check:
  date: "2026-12-15"
  sources:
    - "Prsa et al. 2022 TESS EBs, exact TIC + 21 arcsec positional"
    - "Villanova TESS EB catalog, exact TIC"
    - "IJspeert et al. 2024, exact TIC"
    - "AAVSO VSX, cone 21 arcsec, EB types kill, other types tags"
    - "ASAS-SN, cone 21 arcsec, EB types kill, other types tags"
    - "Gaia DR3 position-mapped via VizieR I/355 cone + I/358 veb/vclassre (DR4 ids never queried in DR3; canaries TIC 63951404 and 179738283 recovered)"
    - "Gaia DR4 vari_eb/classifier via ESA CDN parquet tiles, exact source_id (Gaia TAP down on both servers all run; alt route canary-verified)"
    - "Zenodo prior-report sweep, ID + position < 21 arcsec, per tranche: ranks 601-1800, 314 records each incl. OBAF record 20123193 streamed (OBAF_EB, OBAF_full, 979/982 zip members); ranks 1801-2400, 314 records all ok, OBAF_EB searched zero hits, OBAF_full and mass grid NOT searched for this pair (caps, not-done is not absence); ranks 2401-3600, discovery redone complete paging, 327 records swept ok plus OBAF streamed (OBAF_EB 0 hits, OBAF_full searched, 981/982 zip members), canary8 8/8, four records created 2026-12-15 swept zero hits"
    - "Skydex live: 2026-12-14 tranches 1-2 (985-997 primaries, 151-171 open PRs); 2026-12-15 ranks 1801-2400 code search TIC/source_id/coords + 195 open PRs zero hits (code-search depth only, no full cone parse for this pair); ranks 2401-3000 clone HEAD 8e87a6e 1073 primaries/196 open PRs clean; ranks 3001-3600 HEAD 7ef9015 1110 primaries/195 open PRs clean. Submission-hour recheck owed"
  result: "None of the 6 has an EB identity in any layer. Non-EB tags: 208591627 VSX VAR, 440606996 VSX DSCT|GDOR|SXPHE, 275612322 VSX RS, 398980580 VSX/ASAS-SN ROT, 398464458 VSX MISC + ASAS-SN ROT, 73094369 none. Gaia DR4 prob_ecl 0.007-0.072 for the 6, no vari_eb row. TIC 208591627 and 440606996 appear in the OBAF parent sample (OBAF_full.csv, Vrancken et al. 2026) but not in its EB subset (OBAF_EB.csv, 0 hits for all targets incl. known-EB control TIC 63951404, itself in OBAF_full only); parent-sample presence is not an EB identification. Tranche 2: none of its 6 has an EB identity either; tags 54228807 VSX ACV|roAm|roAp|SXARI, 119170373 VSX DSCT|GDOR|SXPHE, 323571406 VSX/ASAS-SN ROT, others none; Gaia DR4 prob_ecl 0.013-0.121 where classified, no vari_eb row; TIC 119170373 and 258878153 in OBAF parent sample only, absent OBAF_EB. Catalogue absence is supporting evidence only; the claim rests on eclipse at the Gaia period plus PSF localisation."
reported_to: "not yet"
---

## Evidence

Gaia DR4 NSS gives orbital periods, eccentricities and periastron arguments
for single-lined spectroscopic binaries, but not inclinations. If a system
is close enough to edge-on, TESS should show an eclipse at one or both
conjunctions predicted by the orbit. Project VULTUR measured a fresh
tranche of 600 SB1 systems (ranks 601-1200 by R/a in a 59,770-system pool
with P 2-100 d, period error < 1% P, e < 0.85, G < 12.5, R 0.5-10 Rsun),
disjoint from every tranche measured before. Gates were frozen before
measuring.

Measurement: QLP light curves, all sectors, QUALITY == 0, primary flux
KSPSAP else DET else SAP, raw per-sector median normalisation, no SavGol.
Both conjunctions searched with a drift fit (dP within 4 sigma of the Gaia
period error), centre scan, trimmed-box depth, rescanned phase-shift
controls at identical scan freedom, and a harmonic-retention check. SAP
depth at the same window is reported beside the primary depth because the
pipeline absorbs part of the eclipse and SAP carries the ellipsoidal
signal; neither number alone is the eclipse depth. Grades: S 55, W 12,
C_weak 51, C_spot_suspect 17, null 452, no_LC 13. Injection into 24 null
hosts: W-or-better recovery 62/75/96/100% at 500/1000/3000/10000 ppm,
S-only 0/38/92/100%; the lane is incomplete below ~1000 ppm.

Catalogues: 158 S/W/SAP-only candidates entered the catalogue stack.
Prsa/Villanova/IJspeert/VSX/ASAS-SN identified 63 known EBs. Gaia TAP was
down on both servers for the whole run, so the Gaia layers used an
alternative primary route: VizieR I/355/gaiadr3 cone plus I/358 veb and
vclassre for DR3 position-mapped IDs (a DR4 source_id is never queried in
DR3 tables), and ESA CDN parquet tiles for DR4 vari_eb/classifier exact
matches. Canaries TIC 63951404 and 179738283 were both recovered through
the mapped route. Gaia layers on the 97 remaining candidates found 6
further known EBs. Catalogue-unknown: S 11, W 6. No layer error was
counted as clean.

PSF localisation: the 17 catalogue-unknown S/W systems got per-sector
sky-frame PSF difference imaging (PC matrix applied before any median;
median pixel vectors are banned in this pipeline after they cancelled real
offsets). PASS 7 S, FLAG 8, OFFSET 2 W. One PSF-PASS S system
(TIC 229012892) is single-sector, so leave-one-sector-out is impossible
and it stays FLAG, not headline. Direction was checked against capable
Gaia neighbours within 63 arcsec: headline nearest capable neighbours sit
at 8.0-36.0 arcsec, except TIC 73094369 at 2.08 arcsec, disclosed as a
blend risk in the claim, table and confidence.

Novelty: Skydex live on 2026-12-14 (985 primaries, 420 followups, 151
open PRs) gave no position, TIC, source_id or open-PR hit for any of the
17. Zenodo prior-report records were swept by TIC/source_id and position
< 21 arcsec across the known-17 set and 232 fresh candidate records,
including completion of the one large-record stream that a runtime
restart had interrupted: record 20123193 (OBAF Eclipsing Binary Catalog,
Vrancken et al. 2026), OBAF_EB.csv and OBAF_full.csv (723 MB) searched by
ID and position, plus 979 of 982 mass_magnitude_grid.zip members (0 hits).
OBAF_EB.csv, the EB subset, has 0 hits for every target. OBAF_full.csv,
the parent OBAF sample, contains TIC 208591627 and 440606996 from the
headline, three FLAG-tier systems, and the known-EB control TIC 63951404;
presence in the parent sample is not an EB identification, as the control
shows. No headline system has a prior EB report in the sweep; the
attached Zenodo ledger records the adjudication.

Funnel over the 600: headline_PASS 6, FLAG 11, SAP_only_FLAG 72,
known_EB_recovery 63, known_EB_gaia 6, C_weak 31, C_spot_suspect 10,
null 388, no_LC 13. The same method on the earlier top-600 tranche gave
S 32 / W 11; this fresh tranche yields more S at lower total R/a, which
fits smaller radii and less giant/ellipsoidal dilution. That comparison
is context, not part of the claim.

## Measured

Headline 6, counted. Primary depth is the KSPSAP/DET trimmed box; SAP is
the depth at the same window. Other-conjunction depth is the best box at
the opposite conjunction. All six pass robustness: |dP| <= 3 sigma, centre
not at scan edge, cycle empirical SNR >= 5, >= 60% of cycles positive,
leave-one-out minimum depth > 0, harmonic retained 1.00-1.40.

| TIC | Rank | P (d) | Primary (ppm) | SAP (ppm) | Other conj. (ppm) | PSF px / arcsec | Nearest capable neighbour |
|---|---|---|---|---|---|---|---|
| TIC 208591627 | 604 | 2.638 | 3,630 | 21,474 | 909 | 0.366 / 2.09 | 8.0 arcsec, req. frac. 0.114 |
| TIC 440606996 | 654 | 3.836 | 16,649 | 37,924 | 10,371 | 0.162 / 2.94 | 26.5 arcsec, req. frac. 0.218 |
| TIC 275612322 | 860 | 2.875 | 6,461 | 34,336 | 4,327 | 0.147 / 2.61 | 13.6 arcsec, req. frac. 0.896 |
| TIC 398980580 | 901 | 9.363 | 1,159 | 36,731 | 1,147 | 0.237 / 2.69 | 33.1 arcsec, req. frac. 0.008 |
| TIC 398464458 | 1059 | 16.328 | 2,771 | 21,281 | 1,225 | 0.309 / 3.31 | 36.0 arcsec, req. frac. 0.580 |
| TIC 73094369 | 1100 | 2.733 | 12,240 | 23,031 | 9,242 | 0.205 / 4.31 | 2.08 arcsec, req. frac. 0.153, blend disclosed |

Identity tags, none an EB kill: TIC 208591627 VSX VAR; TIC 440606996 VSX
DSCT|GDOR|SXPHE; TIC 275612322 VSX RS; TIC 398980580 VSX/ASAS-SN ROT;
TIC 398464458 VSX MISC + ASAS-SN ROT; TIC 73094369 none. Gaia DR4
prob_ecl for the six is 0.007-0.072 with no vari_eb row, so Gaia's own
classifier does not call these eclipsing; the eclipse is the TESS
measurement at the Gaia period.

Disclosed, not counted: 11 FLAG systems in the attached ledger
(229012892 PSF-PASS but single-sector; 305934869 and 344978219 PSF
OFFSET; the rest PSF FLAG), plus 72 SAP-only FLAG systems whose signal
appears in SAP but not at S/W grade in the primary flux. None of those is
claimed here.

## Second tranche (ranks 1201-1800)

Same frozen gates, disjoint fresh 600. Grades S 73, W 15, C_weak 55,
C_spot_suspect 12, null 430, no_LC 15. Injection W-or-better
67/92/100/100% at 500/1000/3000/10000 ppm. Catalogues: 190 candidates,
65 known EB non-Gaia, Gaia alt route (TAP down, canaries recovered)
7 further known EB; catalogue-unknown S 17, W 12. PSF PASS 13
(10 S + 3 W), FLAG 12, OFFSET 4. Novelty live HEAD 28c6f0a
(997 primaries, 420 followups, 171 open PRs): headline 6 clean.
Zenodo 314 unique records, headline clear; OBAF parent-only presence
for TIC 119170373 and 258878153, absent from OBAF_EB, not an EB claim.
Funnel tranche 2: headline_PASS 6, headline_PASS_pending_novelty 1,
FLAG_prior_zenodo 1, FLAG 21, SAP_only_FLAG 89, known_EB_recovery 65,
known_EB_gaia 7, C_weak 34, C_spot_suspect 6, null 355, no_LC 15.
Combined funnel 1,200 is in the attached ledger and reproduce script.
First-tranche folds figure: findings/assets/vultur-sb1-eclipsing-candidates/headline6_folds.png

| TIC | Rank | P (d) | Primary (ppm) | SAP (ppm) | Other conj. (ppm) | PSF px / arcsec | Nearest capable neighbour |
|---|---|---|---|---|---|---|---|
| TIC 186398867 | 1289 | 3.889 | 6,189 | 30,930 | 1,220 | 0.089 / 0.98 | 25.0 arcsec, req. frac. 0.881 |
| TIC 458982644 | 1390 | 4.989 | 9,688 | 18,381 | 7,439 | 0.144 / 3.05 | 4.4 arcsec, req. frac. 0.420 |
| TIC 54228807 | 1477 | 4.032 | 9,465 | 15,625 | 112 | 0.181 / 1.78 | 27.8 arcsec, req. frac. 0.727 |
| TIC 119170373 | 1511 | 3.233 | 1,073 | 11,511 | 108 | 0.462 / 8.49 | 2.73 arcsec, req. frac. 0.317, blend disclosed |
| TIC 323571406 | 1611 | 10.118 | 5,259 | 43,798 | 858 | 0.391 / 1.73 | 40.0 arcsec, req. frac. 0.073 |
| TIC 258878153 | 1690 | 3.024 | 10,949 | 21,818 | 395 | 0.201 / 1.26 | none capable within 63 arcsec |

Disclosed, not counted: TIC 281423013 prior-reported EB candidate
(Zenodo 20481440, 23303750), FLAG_prior_zenodo. TIC 97739271 passes
measurement and PSF (0.082 px) but is not novelty-clean under the
frozen gate: it sits in our own vultur-variable-candidates
ledger_480.csv table (row 104, half-period 1.287 d alias, excluded
then for a Kostov unvetted-list flag, never claimed or headlined).
Disclosure does not cure a frozen novelty gate, so it stays
headline_PASS_pending_novelty, not counted in batch_count.


## Tranches 3-5 (ranks 1801-3600): headline 9 more, batch 21

Same frozen gates, three disjoint fresh 600-system tranches.
Grades: ranks 1801-2400 S 64, W 13, C_weak 60, C_spot_suspect 11,
null 440, no_LC 12, injection W-or-better 67/71/92/96% at
500/1000/3000/10000 ppm, headline 2. Ranks 2401-3000 S 55, W 11,
C_weak 68, C_spot_suspect 11, null 446, no_LC 9, injection
50/79/88/96%, headline 4. Ranks 3001-3600 S 52, W 17, C_weak 64,
C_spot_suspect 9, null 453, no_LC 5, injection 46/75/96/100%,
headline 3. Combined funnel over 3,000 is in the attached ledger
and reproduce script: headline_PASS 21, FLAG 88, SAP_only_FLAG 449,
known_EB_recovery 333, known_EB_gaia 13, C_weak 171,
C_spot_suspect 32, null 1837, no_LC 54, FLAG_prior_zenodo 1,
headline_PASS_pending_novelty 1 (TIC 97739271, disclosed above,
still not counted). Earlier-tranche fold figures:
findings/assets/vultur-sb1-eclipsing-candidates/headline6_folds.png
and headline6b_folds.png; new 9 in headline9_folds.png.

| TIC | Rank | P (d) | Primary (ppm) | SAP (ppm) | Other conj. (ppm) | PSF px / arcsec | Nearest capable neighbour |
|---|---|---|---|---|---|---|---|
| TIC 239836575 | 2016 | 2.281 | 3,976 | 8,527 | 4,146 | 0.381 / 4.17 | 9.4 arcsec, req. frac. 0.413 |
| TIC 417269353 | 2269 | 4.651 | 5,670 | 13,822 | 4,502 | 0.367 / 4.30 | 8.7 arcsec, req. frac. 0.875 |
| TIC 77512770 | 2470 | 3.457 | 8,103 | 16,129 | 1,370 | 0.185 / 2.66 | 23.5 arcsec, req. frac. 0.394 |
| TIC 145027870 | 2557 | 9.614 | 2,873 | 24,408 | 1,997 | 0.338 / 1.21 | 11.6 arcsec, req. frac. 0.053 |
| TIC 347301717 | 2774 | 2.493 | 30,423 | 32,615 | 2,984 | 0.100 / 0.67 | 23.1 arcsec, req. frac. 0.676 |
| TIC 111993560 | 2822 | 3.564 | 37,486 | 39,815 | 3,317 | 0.217 / 0.60 | 41.5 arcsec, req. frac. 0.967 |
| TIC 153855511 | 3422 | 16.056 | 11,332 | 69,680 | 2,383 | 0.245 / 2.69 | 7.9 arcsec, req. frac. 0.241 |
| TIC 332110299 | 3465 | 6.337 | 5,866 | 35,303 | 4,468 | 0.134 / 1.77 | none capable recorded |
| TIC 288019211 | 3511 | 3.787 | 21,913 | 24,702 | 1,353 | 0.079 / 0.85 | 26.8 arcsec, req. frac. 0.415 |

Identity tags, none an EB kill: TIC 239836575 VSX DSCT, Gaia DR4
prob_ecl 0.073; TIC 417269353 prob_ecl 0.154, no VSX tag;
TIC 77512770 VSX VAR; TIC 145027870 VSX ROT; TIC 347301717 none;
TIC 111993560 VSX RS; TIC 153855511 VSX VAR, prob_ecl 0.296;
TIC 332110299 VSX RS, prob_ecl 0.259; TIC 288019211 prob_ecl
0.420, no VSX tag. No vari_eb row for any headline system.
Novelty and Zenodo adjudication for these 9 is in known_check.

## Confidence

Judgment call, not a computed probability. Each headline system needs
three legs: an eclipse-shaped box at a Gaia-predicted conjunction that
survives rescanned controls and harmonic retention, PSF localisation to
the target in the sky frame, and no EB catalogue identity. The weakest
points are named plainly. SB1 inclination is unknown, so "eclipsing" is
inferred from the TESS dip at the orbital period, not from the orbit
alone, and the A/B conjunction identity may swap. Primary depths are
pipeline-absorbed lower values and SAP depths include ellipsoidal
signal, so the true eclipse depth sits between the reported pair and is
not measured here. TIC 73094369 (2.08 arcsec) and TIC 119170373 (2.73 arcsec, 8.49 arcsec sky offset) capable neighbours cannot be fully separated by TESS PSF imaging; its eclipse could in principle
sit on the neighbour, and it is the weakest headline member. Catalogue
absence is weak evidence on its own for bright stars; it supports, and
does not carry, the claim. No spectroscopy of the eclipse exists yet.

## Next

Ground-based eclipse photometry of TIC 440606996 and TIC 73094369 first
(deepest primary depths; 73094369 also resolves the blend question at
2.08 arcsec), then radial-velocity or double-line spectroscopy at
conjunction for the six. A submission-hour novelty recheck is owed
before any public claim beyond this entry.
