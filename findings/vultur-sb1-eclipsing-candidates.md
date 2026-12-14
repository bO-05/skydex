---
id: vultur-sb1-eclipsing-candidates
name: "6 Eclipsing Gaia DR4 SB1 Systems from a Fresh 600-System Tranche (Project VULTUR)"
batch_count: 6
short_description: "6 catalogue-unknown eclipsing SB1 systems, PSF-localised, from 600 fresh Gaia DR4 orbits"
claim: "Six Gaia DR4 NSS single-lined spectroscopic binaries (SB1) from a fresh tranche of 600 systems (ranks 601-1200 by R/a in a 59,770-system pool, never measured before) show eclipses at the Gaia orbital period in TESS QLP light curves, localised to the target by per-sector sky-frame PSF difference imaging (median offsets 0.147-0.366 px), with no eclipsing-binary identity in Prsa et al. 2022, the Villanova TESS EB catalog, IJspeert et al. 2024, VSX, ASAS-SN, Gaia DR3 position-mapped variability tables, or Gaia DR4 vari_eb/classifier tables checked 2026-12-14. Periods 2.638-16.328 d. Primary depths are pipeline-absorbed KSPSAP/DET values 1,159-16,649 ppm; SAP depths at the same window are 21,281-37,924 ppm and include ellipsoidal signal, so the pair is reported, never SAP alone. Five carry non-EB variable tags (VAR, DSCT|GDOR|SXPHE, RS, ROT, MISC); none is an EB-class catalogue entry. TIC 73094369 has a capable neighbour at 2.08 arcsec that PSF cannot fully separate, disclosed as a blend risk. SB1 inclination is unknown; no edge-on claim. These are eclipsing-system candidates, not spectroscopically confirmed eclipsing binaries."
claim_type: new discovery
status: candidate
kind: eclipsing-binary candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-14"
viewer: figure
images:
  figure: "findings/assets/vultur-sb1-eclipsing-candidates/headline6_folds.png"
  figure_caption: "Headline 6 folded at the Gaia DR4 NSS period, drift-corrected, phase relative to the primary conjunction (solid red; dashed red is the other conjunction). Blue KSPSAP/DET (pipeline-absorbed eclipse), gold SAP (includes ellipsoidal variation). Depths in panel titles are the KSPSAP/DET primary depth and the SAP depth at the same window."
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
summary_rows:
  - label: source sample
    value: "Gaia DR4 NSS SB1 pool 59,770 (P 2-100 d, G < 12.5, R 0.5-10 Rsun) sorted by R/a; fresh ranks 601-1200, denominator 600"
  - label: headline
    value: "6 eclipsing candidates passing measurement, catalogue, PSF, robustness and novelty gates; 11 FLAG disclosed in ledger, not counted"
  - label: periods
    value: "2.638, 3.836, 2.875, 9.363, 16.328, 2.733 d (Gaia orbital periods)"
  - label: localisation
    value: "per-sector sky-frame PSF median offsets 0.147-0.366 px (2.1-4.3 arcsec); TIC 73094369 blend neighbour at 2.08 arcsec disclosed"
  - label: status
    value: "candidates - no eclipse spectroscopy; SB1 inclination unknown"
viewer_data: {}
reproduce:
  command: "python3 findings/code/vultur-sb1-eclipsing-candidates/reproduce.py"
  files:
    - path: findings/code/vultur-sb1-eclipsing-candidates/reproduce.py
      label: "Recounts the 600-system funnel and headline 6 from the attached ledger"
    - path: findings/code/vultur-sb1-eclipsing-candidates/ledger_600.csv
      label: "600-row ledger: measurement, catalogue tags, PSF, novelty, disposition"
    - path: findings/code/vultur-sb1-eclipsing-candidates/headline6.csv
      label: "Headline 6 with sectors, robustness and PSF detail"
    - path: findings/code/vultur-sb1-eclipsing-candidates/catalogues_ledger.csv
      label: "Non-Gaia catalogue layers for 160 candidates incl. canaries"
    - path: findings/code/vultur-sb1-eclipsing-candidates/gaia_alt_ledger.csv
      label: "Gaia DR3 position-mapped + DR4 vari_eb/classifier alt-route ledger, 97 candidates"
    - path: findings/code/vultur-sb1-eclipsing-candidates/novelty_ledger.csv
      label: "Skydex live novelty check, 17 catalogue-unknown S/W candidates"
    - path: findings/code/vultur-sb1-eclipsing-candidates/zenodo_ledger.csv
      label: "Zenodo prior-report sweep summary per record set, with hit adjudication"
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
  date: "2026-12-14"
  sources:
    - "Prsa et al. 2022 TESS EBs, exact TIC + 21 arcsec positional"
    - "Villanova TESS EB catalog, exact TIC"
    - "IJspeert et al. 2024, exact TIC"
    - "AAVSO VSX, cone 21 arcsec, EB types kill, other types tags"
    - "ASAS-SN, cone 21 arcsec, EB types kill, other types tags"
    - "Gaia DR3 position-mapped via VizieR I/355 cone + I/358 veb/vclassre (DR4 ids never queried in DR3; canaries TIC 63951404 and 179738283 recovered)"
    - "Gaia DR4 vari_eb/classifier via ESA CDN parquet tiles, exact source_id (Gaia TAP down on both servers all run; alt route canary-verified)"
    - "Zenodo prior-report sweep: 314 unique records (known-17 + 297 fresh candidate), ID + position < 21 arcsec, incl. large-record stream completion (record 20123193 OBAF catalog: OBAF_EB.csv, OBAF_full.csv 723 MB, 979/982 zip members)"
    - "Skydex live 2026-12-14: 985 primaries, 420 followups, 151 open PRs, position/TIC/source_id"
  result: "None of the 6 has an EB identity in any layer. Non-EB tags: 208591627 VSX VAR, 440606996 VSX DSCT|GDOR|SXPHE, 275612322 VSX RS, 398980580 VSX/ASAS-SN ROT, 398464458 VSX MISC + ASAS-SN ROT, 73094369 none. Gaia DR4 prob_ecl 0.007-0.072 for the 6, no vari_eb row. TIC 208591627 and 440606996 appear in the OBAF parent sample (OBAF_full.csv, Vrancken et al. 2026) but not in its EB subset (OBAF_EB.csv, 0 hits for all targets incl. known-EB control TIC 63951404, itself in OBAF_full only); parent-sample presence is not an EB identification. Catalogue absence is supporting evidence only; the claim rests on eclipse at the Gaia period plus PSF localisation."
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
not measured here. TIC 73094369's capable neighbour at 2.08 arcsec cannot
be fully separated by TESS PSF imaging; its eclipse could in principle
sit on the neighbour, and it is the weakest headline member. Catalogue
absence is weak evidence on its own for bright stars; it supports, and
does not carry, the claim. No spectroscopy of the eclipse exists yet.

## Next

Ground-based eclipse photometry of TIC 440606996 and TIC 73094369 first
(deepest primary depths; 73094369 also resolves the blend question at
2.08 arcsec), then radial-velocity or double-line spectroscopy at
conjunction for the six. A submission-hour novelty recheck is owed
before any public claim beyond this entry.
