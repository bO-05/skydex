---
id: vultur-kostov-eb-candidates
name: "4 Localisation-Confirmed Eclipsing-Binary Candidates from the Kostov Unvetted List (Project VULTUR)"
batch_count: 4
short_description: "4 bright EB candidates, PSF-localised, secondary eclipse at phase 0.5, catalogue-clean"
claim: "Four bright stars (Tmag 8.07-8.90) from the Kostov et al. 2025 unvetted eclipse-like list show repeating eclipses in TESS QLP light curves at periods 1.112585-3.918470 d, each localised to the target by sky-frame PSF-fit difference imaging (offsets 0.083-0.142 px), each with a secondary eclipse at phase 0.5 (secondary/primary 0.111-0.722) that rules out the 2P period alias, and none with a catalogue identity in ASAS-SN, VSX, Prsa et al. 2022, the Villanova TESS EB catalog, Gaia DR3 position-mapped variability tables, or Zenodo metadata checked 2026-12-14. Seven further localised, catalogue-clean members of the same shortlist are disclosed below but not counted because their period alias is unresolved. None is spectroscopically confirmed. Candidate list credit: Kostov et al. 2025."
claim_type: new discovery
status: candidate
kind: eclipsing-binary candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: "findings/assets/vultur-kostov-eb-candidates/cutout-135422623.webp"
  cutout_label: "DSS2 Red - TIC 135422623, flagship (N up, E left)"
  fov_arcsec: 216
  survey: auto
  blink_surveys: []
  scale_label: "216 arcsec field"
  figure: "findings/assets/vultur-kostov-eb-candidates/headline4_folds.webp"
  figure_caption: "Headline 4 folded over two adopted-period cycles (QLP SAP, per-sector aligned). Primary eclipse at phase 0 and 1, secondary at phase 0.5 and 1.5; equal odd/even primaries plus the phase-0.5 secondary rule out 2P. TIC 313731250 is single-sector, period provisional."
coords:
  ra_deg: 187.061824
  dec_deg: -41.659164
  epoch_mjd: null
identifiers:
  - "TIC 313731250"
  - "TIC 135422623"
  - "TIC 220597483"
  - "TIC 381608968"
summary_rows:
  - label: source sample
    value: "Kostov et al. 2025 unvetted eclipse-like list (~900k, NN score > 0.9); 2,633 identity-filtered bright targets BLS-screened"
  - label: headline
    value: "4 EB candidates passing PSF localisation, catalogue, and alias gates; 7 alias-open members disclosed, not counted"
  - label: periods
    value: "1.112585 d (provisional, 1 sector), 1.450022 d, 1.288625 d, 3.918470 d"
  - label: localisation
    value: "sky-frame PSF-fit offsets 0.083-0.142 px vs target, SNR 6.0-59.0; blend control FAILs at 2.015 px, clean control PASSes at 0.065 px"
  - label: status
    value: "candidates - no spectroscopy"
viewer_data: {}
reproduce:
  command: "python3 findings/code/vultur-kostov-eb-candidates/reproduce.py"
  files:
    - path: findings/code/vultur-kostov-eb-candidates/reproduce.py
      label: "Recounts headline 4 + 7 disclosed from the attached ledgers"
    - path: findings/code/vultur-kostov-eb-candidates/ledger_11.csv
      label: "11-row ledger: PSF, catalogue, alias verdicts and disposition"
    - path: findings/code/vultur-kostov-eb-candidates/psf_ledger.csv
      label: "Sky-frame PSF-fit localisation per target"
    - path: findings/code/vultur-kostov-eb-candidates/psf_controls.csv
      label: "PSF controls: known blend FAIL, clean target PASS"
    - path: findings/code/vultur-kostov-eb-candidates/catalogues_ledger.csv
      label: "Catalogue layers per target, all done, zero not-done"
    - path: findings/code/vultur-kostov-eb-candidates/alias_ledger.csv
      label: "Alias tests: odd/even, secondary/primary, verdicts incl. controls"
  repo: "https://github.com/bO-05/project-vultur-remeasurement"
  data_inputs: "Kostov et al. 2025 VizieR J/ApJS/279/50/table2; NASA TESS QLP light curves via MAST"
credit:
  observed_by: "NASA TESS (public archive); candidate list Kostov et al. 2025"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "NASA TESS"
  release: "QLP FFI light curves"
  usage_rules: "Public archive data (MAST); no proprietary restrictions"
known_check:
  date: "2026-12-14"
  sources:
    - "ASAS-SN VizieR II/366 merged all-sky table, cone 60 arcsec, canaries both hemispheres"
    - "AAVSO VSX VizieR B/vsx/vsx, cone 60 arcsec"
    - "Prsa et al. 2022 TESS EBs VizieR J/ApJS/258/16, positional cone 60 arcsec"
    - "Villanova live TESS EB catalog, positional box +/-60 arcsec plus TIC-id search"
    - "Gaia DR3 position-mapped I/358 veb, vclassre, varisum (no DR4 ids used)"
    - "Zenodo API metadata search by TIC id (file contents not searched, stated limit)"
    - "Earlier layers 2026-12-11: NEA/TOI, Kostov vetted, IJspeert et al. 2024, SIMBAD-variable, ZTF, ATLAS with coverage limits stated in entry"
  result: "None of the 11 shortlist members (headline 4 plus 7 disclosed) has a catalogue identity within 21 arcsec in any layer done 2026-12-14, and no capable neighbour within 60 arcsec; ASAS-SN has no entry within 60 arcsec for 11/11. Zero layers not-done. Bright-star catalogue absence is supporting evidence only: VSX catches only 14% of known bright Kostov vetted EBs at Tmag <= 12 in our control, so the claim rests on localisation plus secondary eclipse, not absence alone."
reported_to: "not yet"
---

## Evidence

Kostov et al. 2025 published ~900,000 unvetted eclipse-like TESS targets
(neural-network score > 0.9) alongside their vetted EB catalogue. Project
VULTUR identity-filtered that list, BLS-screened 2,633 bright targets in QLP
light curves, and difference-image vetted the shortlist. An 11-member batch
was staged earlier; a frozen-gate audit on 2026-12-14 cut it to the 4 members
below. The other 7 are localised and catalogue-clean but their period alias
is unresolved, so they are disclosed and not counted. Claiming 11 would
overstate what the data settle.

Gates were frozen before each lane ran. PSF localisation: sky-frame
difference-image PSF fit, offset vs target (not vs the neighbour-pulled
out-of-eclipse centroid), PASS below 0.5 px with per-sector consistency;
controls behave (known blend TIC 451513683 FAILs at 2.015 px, clean
TIC 31743416 PASSes at 0.065 px). All 11 pass, offsets 0.058-0.268 px.
Catalogues: every layer queried 2026-12-14 with canary controls in both
hemispheres, zero not-done, no identity and no capable neighbour.
Alias: odd/even eclipse depths with sector-scatter errors, secondary depth
at phase 0.5, harmonic tests; controls behave (TIC 260003467 confirmed 2P
at 13 sigma, TIC 31743416 ruled out). Only the 4 below have a secondary
eclipse at phase 0.5, which excludes 2P; secondary/primary ratios
0.111-0.722 also exclude P/2.

## Measured

Headline 4, counted:

| TIC | Tmag | Period (d) | PSF offset vs target | PSF SNR / sectors | Secondary/primary | Odd/even |
|---|---|---|---|---|---|---|
| TIC 313731250 | 8.07 | 1.112585 provisional | 0.083 px | 6.0 / 1 | 0.722 (141 sigma) | 0.999 |
| TIC 135422623 | 8.45 | 1.450022 | 0.095 px | 59.0 / 4 | 0.223 (5.8 sigma) | 1.002 |
| TIC 220597483 | 8.55 | 1.288625 | 0.141 px | 8.4 / 4 | 0.140 (10.0 sigma) | 0.987 |
| TIC 381608968 | 8.90 | 3.918470 | 0.142 px | 58.3 / 6 | 0.111 (12.8 sigma) | 1.001 |

TIC 313731250 rests on one QLP sector (81); its period is provisional and
its localisation has no direction test. It is the weakest headline member.
TIC 381608968 secondary/primary 0.111 crosses into EB-like territory; an
earlier staged draft called it watch/no-signature and that wording is
superseded here. BLS depths for the four: 4,671 / 18,834 / 5,797 / 11,722 ppm
in table order.

Disclosed, not counted (alias open; PSF PASS and catalogue-clean for all):

- TIC 241073479, P 0.872716 d: odd/even 0.941 (4.6 sigma), no phase-0.5
  eclipse, ellipsoidal curve favours true period 1.745432 d; below the
  5 sigma gate, 2P not claimed. Period refinement itself unresolved.
- TIC 368167318, P 2.616382 d: odd/even 1.043 (4.2 sigma, same sign 7/7
  sectors), no secondary; 5.232764 d favoured, not confirmed.
- TIC 359432517, P 2.051631 d: odd/even 0.885 (4.9 sigma, large sector
  scatter) favours 4.103261 d, harmonics favour the adopted period; mixed.
- TIC 205642095, P 1.572827 d: odd/even 1.136, sector scatter too large
  for a significance claim; 3.145653 d possible.
- TIC 10927974, P 2.189254 d: odd/even 1.210 (4.1 sigma, same sign 4/4),
  no secondary; 4.378508 d favoured, not confirmed.
- TIC 336947874, P 0.519817 d: odd/even agree, no secondary; an
  equal-eclipse binary at 1.039635 d is not excluded.
- TIC 250819781, P 3.592680 d, 2 sectors: odd/even agree, no secondary at
  gate level; equal-eclipse 7.185359 d not excluded.

## Confidence

Judgment call, not a computed probability. Each headline member needs all
three legs: eclipse light on the target within 0.15 px, a phase-0.5
secondary that fixes the period, and no catalogue identity. Catalogue
absence alone is weak for bright EBs (14% VSX recovery in our control), and
Zenodo file contents were not searched. Gaussian PSF on an interpolated
sky grid is not a PRF fit; a companion inside ~5 arcsec is not excluded by
localisation alone. No spectroscopy: these are EB candidates, and radial
velocities or double lines are the confirming test. Selection is
brightest-first, not a representative sample of the Kostov list.

## Next

Spectroscopy of TIC 135422623 and TIC 381608968 first (deepest, highest PSF
SNR); a second sector or ground-based eclipse timings for TIC 313731250;
detrended photometry or odd/even ground depths to settle the 7 disclosed
aliases.
