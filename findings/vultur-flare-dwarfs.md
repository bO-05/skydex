---
id: vultur-flare-dwarfs
name: "1 Clean + 3 Flagged TESS Flare Candidates, Not Red Dwarfs (Project VULTUR, corrected)"
batch_count: 4
short_description: "Not red dwarfs: wrong Gaia counterparts corrected; 1 clean PSF pass, 3 flagged; 26 of 30 withdrawn"
claim: "Corrected batch, second correction 2026-12-14: the 4 standing members are not red dwarfs and are not 4 PSF-confirmed on-target flare stars. The Gaia counterparts used for the dwarf claim were faint neighbours 4.3-7.2 arcsec away; the true counterparts lie 0.02-0.15 arcsec away at G 12.86-13.81, agree with the TIC catalogue GAIA ids, and have true M_G 0.73 (TIC 294549967, bp_rp 2.364, Gaia DR4 LPV class p=0.121), 2.10 (TIC 446725988, bp_rp 0.844), 1.81 (TIC 454132399, bp_rp 2.007) and -1.80 (TIC 262822999, bp_rp 1.858), from parallax with no extinction correction on reddened sightlines, so intrinsic M_G is brighter still. None meets M_G >= 6. Standing count is 1 clean + 3 flagged candidates: TIC 294549967 is the only clean strict PSF pass (0.178 px vs the out-of-flare centroid, 0.283 px vs the target, SNR 24.3, 208 events/6 sectors, peak 156,037 ppm); TIC 446725988 is flagged reference-dependent (0.107 px vs the blended out-of-flare centroid but 0.556 px vs the target, outside the 0.5 px gate, consistently NW); TIC 454132399 fails the strict PSF gate (stack 0.325 px vs out by cancellation of opposite sector offsets, sigma at bound); TIC 262822999 is single-sector flagged (0.637 px vs out, 0.816 px vs target, null reproduces the offset). No member has a VSX, ASAS-SN, Prsa, Villanova, IJspeert or Kostov match exact or within 21 arcsec; ZTF/ATLAS were not checked and SIMBAD was not re-audited in this correction. This replaces the original 21-member headline plus 9 phase-3 additions: of the combined 30, 20 are neighbour-flare blends and 6 are localisation-inconclusive, all withdrawn below. Root causes: the original centroiding used a narrow 5x5-pixel window that truncated neighbour difference signal 25-80 arcsec away, and the dwarf-sample Gaia join was filtered by dwarf criteria, which excluded the bright true counterparts and selected faint red neighbours instead. The counterpart mismatch rate in the full 3,000-star sample has not been measured and is owed before any sample-level claim is reused."
claim_type: new discovery
status: candidate
kind: flare candidates
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-11"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: "findings/assets/vultur-flare-dwarfs/cutout-294549967.webp"
      label: "DSS2 Red - TIC 294549967, only clean PSF pass (N up, E left)"
    - src: "findings/assets/vultur-flare-dwarfs/cutout-454132399.webp"
      label: "DSS2 Red - TIC 454132399, flagged, strict PSF fail (N up, E left)"
  cutout_label: null
  fov_arcsec: 216
  survey: auto
  blink_surveys: []
  scale_label: "216 arcsec field"
  figure: findings/assets/vultur-flare-dwarfs/flare_correction.png
  figure_caption: "Correction: claimed vs true M_G for all 4 (none a red dwarf) and sky-frame PSF offsets; 1 clean + 3 flagged"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "TIC 294549967"
  - "TIC 454132399"
  - "TIC 446725988"
  - "TIC 262822999"
summary_rows:
  - label: source sample
    value: "3,000 stars selected as Gaia red dwarfs (M_G >= 6, bp_rp >= 1.5), one QLP sector each, plus phase-1 and single-event re-screens across all sectors; the Gaia join was wrong for all 4 standing members and the full-sample mismatch rate is unmeasured"
  - label: this batch
    value: "1 clean + 3 flagged flare candidates, none a red dwarf on the true Gaia counterpart; 26 of the original 30 withdrawn (20 neighbour blends, 6 inconclusive)"
  - label: events / amplitudes
    value: "all-sector post-veto totals: 208 / 43 / 4 / 2 events; peak amplitudes 18,265-156,037 ppm; sector-38 subset for TIC 294549967 is 29 flares"
  - label: status
    value: "candidates - flare nature from light-curve shape and localisation; no spectroscopy; 3 of 4 localisation-flagged"
viewer_data:
  plot:
    mode: scatter
    x_label: "Flare peak time (BTJD)"
    y_label: "Peak amplitude (ppm)"
    series:
      - label: "TIC 294549967 - 29 flares, QLP sector 38"
        points: [[2334.723, 66457.0, 6310.0], [2334.883, 51827.0, 6310.0], [2335.049, 46091.0, 6310.0], [2335.473, 38745.0, 6310.0], [2336.056, 35979.0, 6310.0], [2336.209, 32077.0, 6310.0], [2336.515, 35106.0, 6310.0], [2336.674, 41712.0, 6310.0], [2336.834, 36618.0, 6310.0], [2343.397, 33383.0, 6310.0], [2347.966, 156037.0, 6310.0], [2348.001, 126713.0, 6310.0], [2348.057, 147245.0, 6310.0], [2348.216, 52323.0, 6310.0], [2348.355, 69547.0, 6310.0], [2348.522, 50894.0, 6310.0], [2348.807, 55766.0, 6310.0], [2348.959, 63613.0, 6310.0], [2349.098, 44636.0, 6310.0], [2349.126, 32400.0, 6310.0], [2349.543, 32695.0, 6310.0], [2350.161, 32650.0, 6310.0], [2350.439, 34823.0, 6310.0], [2355.383, 36602.0, 6310.0], [2355.515, 37911.0, 6310.0], [2357.584, 33447.0, 6310.0], [2357.73, 33404.0, 6310.0], [2357.869, 32246.0, 6310.0], [2358.036, 32768.0, 6310.0]]
reproduce:
  command: null
  files:
    - path: findings/code/vultur-flare-dwarfs/flare_ledger.csv
      label: "2026-12-14 correction ledger: all-sector events, rotation verdicts, target-referenced PSF offsets, true vs claimed M_G, standing (1 clean + 3 flagged)"
    - path: findings/code/vultur-flare-dwarfs/flare_catalogues_ledger.csv
      label: "Catalogue ledger, 6 TICs x 7 catalogues, exact and 21 arcsec positional (VSX/ASAS-SN/Prsa/Villanova/IJspeert/Kostov/Gaia vari)"
    - path: findings/code/vultur-flare-dwarfs/flare_psf_ledger.csv
      label: "Strict sky-frame PSF ledger: offsets vs out-of-flare centroid and vs target, direction tests, nulls, neighbour capability"
    - path: findings/code/vultur-flare-dwarfs/flare_periods_ledger.csv
      label: "Event recount and rotation-period ledger, all sectors, with SAP support and verdicts"
    - path: findings/code/vultur-flare-dwarfs/flare_events_recount.csv
      label: "All-sector event recount, 348 events including controls, with known systematic-veto status"
    - path: findings/code/vultur-flare-dwarfs/flare_periods_per_sector_recount.csv
      label: "Per-sector event recount behind the all-sector totals and table-scope correction"
    - path: findings/code/vultur-flare-dwarfs/flare_periods_diagnostics.csv
      label: "Rotation-period diagnostics per TIC and control"
    - path: findings/code/vultur-flare-dwarfs/flare_psf_per_sector_sky.csv
      label: "Per-sector sky-frame PSF vectors behind the target-referenced offsets and direction tests"
    - path: findings/code/vultur-flare-dwarfs/flare_psf_null_multi_table.csv
      label: "Multi-sector phase-shift null summary"
    - path: findings/code/vultur-flare-dwarfs/flare_psf_null_multi_per_sector.csv
      label: "Multi-sector phase-shift null, per sector"
    - path: findings/code/vultur-flare-dwarfs/flare_gaia_dr4_vari_raw.csv
      label: "Raw Gaia DR4 variability classifier rows, exact ids and 21 arcsec cones"
    - path: findings/code/vultur-flare-dwarfs/stacked_table_flare30.csv
      label: "Wide-grid stacked centroid recheck of all 30 claimed members: verdicts, offsets, neighbour candidates, dispositions"
    - path: findings/code/vultur-flare-dwarfs/shortlist.csv
      label: "56 multi-event candidates with layers and original centroid verdicts (superseded localisation and superseded Gaia dwarf parameters)"
    - path: findings/code/vultur-flare-dwarfs/flares.csv
      label: "All detected flare events in the screen (amplitude, duration, equivalent duration)"
  repo: "https://github.com/bO-05/project-vultur-remeasurement"
  data_inputs: "NASA TESS QLP light curves and TESSCut cutouts via MAST; Gaia DR4 true counterparts via TIC catalogue GAIA ids and nearest-source match"
credit:
  observed_by: "NASA TESS (public archive)"
  measured_by: "Gilang Adam"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "NASA TESS"
  release: "QLP FFI light curves"
  usage_rules: "Public archive data (MAST); no proprietary restrictions"
known_check:
  date: "2026-12-14"
  sources:
    - "AAVSO VSX via VizieR B/vsx/vsx cone, exact and 21 arcsec"
    - "ASAS-SN via VizieR II/366 cone, exact and 21 arcsec"
    - "Prsa 2022 TESS eclipsing binaries via VizieR J/ApJS/258/16/tess-ebs cone"
    - "Villanova TESS eclipsing-binary rolling catalogue, live scrape of 4,578 TICs"
    - "IJspeert 2024 via VizieR J/A+A/691/A242/obaf-eb1 cone"
    - "Kostov 2025 via VizieR J/ApJS/279/50 table2 and table3 cones"
    - "Gaia DR4 variability classifier, exact id and 21 arcsec cone"
  result: "None of the 4 has a VSX, ASAS-SN, Prsa, Villanova, IJspeert or Kostov match exact or within 21 arcsec, with positive controls recovered through the same cone machinery. TIC 294549967 does carry a Gaia DR4 LPV class at p=0.121, so the earlier no-Gaia-class statement is withdrawn; TIC 454132399 has a classed neighbour (L, p=0.807, 8.0 arcsec away), which is not an identity. ZTF/ATLAS flare catalogues were not checked, SIMBAD was not re-audited in this correction, and Gaia variability sub-tables beyond the classifier were not queried; absence is stated only for the sources listed."
reported_to: "not yet"
---

## Evidence

Project VULTUR screened for fast-rise brightenings in TESS QLP light curves. Phase 2 screened
3,000 stars selected as Gaia red dwarfs (M_G >= 6, bp_rp >= 1.5), one sector each: 1,053 flare
events, 200 tier A/B flare stars, 143 uncatalogued after VSX/SIMBAD/Gaia-variability layers, 56
multi-event. Phase 3 re-screened 87 single-event objects across all sectors and added 9
multi-event candidates. With the phase-1 survivor TIC 436998130, the claimed pool was 30. Those
sample counts describe the screen as run; the Gaia parameters behind the dwarf selection were
wrong for every standing member (below), so no sample-level red-dwarf claim stands until the
full-sample counterpart mismatch rate is measured.

FIRST MAJOR CORRECTION (2026-12-11, PSF resolution 2026-12-12): wide-grid difference-image
centroiding of all 30 claimed members, then multi-sector PSF-fit localisation of the
survivors, left 4 standing and withdrew 26 (20 neighbour blends, 6 localisation-inconclusive,
listed below). Root cause: the original centroid measurement used a narrow 5x5-pixel window.
Neighbour difference signal 25-80 arcsec from the target fell outside the window, so the
truncated centroid sat on the target and neighbour flares passed as on-target. Wide-grid
centroiding is now the permanent pipeline standard.

SECOND MAJOR CORRECTION (2026-12-14): the 4 survivors are not red dwarfs, and only 1 of the 4
passes strict PSF localisation cleanly. The local Gaia join had attached each TIC to a faint
G 19.2-20.9 neighbour 4.3-7.2 arcsec away. The true counterparts, 0.02-0.15 arcsec away at
G 12.86-13.81 and consistent with Tmag 12.2-12.7, agree with the TIC catalogue GAIA ids.
Root cause: the dwarf-sample cone was filtered by dwarf criteria, so the bright true
counterpart was excluded and a faint red neighbour passed the filter. The same wrong join
affected both localisation controls (TIC 448331621 true M_G 3.54, claimed 9.32;
TIC 301866247 true M_G 0.03, claimed 9.62). Whether the full 3,000-star sample carries the
same mismatch rate was not measured; that audit is owed before any sample-level claim from
this screen is reused. "Uncatalogued red dwarf" does not stand for any member, and
"no Gaia DR4 variability class" does not stand for TIC 294549967 (LPV, p=0.121).

True Gaia DR4 counterparts (M_G from parallax, no extinction correction; these are reddened
sightlines, for example TIC 294549967 E(B-V)=2.07 and distance about 4.2 kpc in the TIC
catalogue, so intrinsic M_G is brighter still):

| TIC | Gaia DR4 id | G | bp_rp | Parallax (mas) | True M_G | Previously claimed M_G | Gaia vari |
|---|---|---|---|---|---|---|---|
| TIC 294549967 | 5878203433728020864 | 13.81 | 2.364 | 0.242 | 0.73 | 9.91 | LPV p=0.121 |
| TIC 446725988 | 5848258509440253696 | 12.86 | 0.844 | 0.706 | 2.10 | 8.34 | none |
| TIC 454132399 | 5876437476307400448 | 13.46 | 2.007 | 0.467 | 1.81 | 12.57 | none |
| TIC 262822999 | 5795494625728326912 | 13.13 | 1.858 | 0.103 | -1.80 | 10.11 | none |

None meets M_G >= 6, and TIC 446725988 also fails bp_rp >= 1.5. TIC effective temperatures
where present (TIC 454132399 5143 K, TIC 262822999 4006 K) also do not describe red dwarfs.

Strict PSF re-audit (2026-12-14, per-sector sky frame, gate offset < 0.5 px and SNR >= 2.5,
offsets quoted both vs the out-of-flare light centroid and vs the target; the vs-out number
alone is not blend-sensitive because the out centroid is pulled toward bright neighbours, as
the blend control shows: 1.944 px vs out but 2.897 px vs target, directions aligned NW):

- TIC 294549967, PASS, the only clean pass: stack 0.178 px vs out, 0.283 px vs target,
  SNR 24.3, per-sector angles vs target scatter (Rayleigh R=0.23, p=0.74), so the small stack
  offset is averaging of noise, not cancellation. A capable red neighbour exists (G 15.57,
  21.9 arcsec NW) but the PSF position is not toward it.
- TIC 446725988, flagged, reference-dependent: 0.107 px vs the blended out-of-flare centroid
  is the number previously quoted as on-target; vs the target the stack sits 0.556 px away,
  outside the 0.5 px gate, with per-sector positions consistently NW (weighted Rayleigh
  Rw=0.92, pw=0.041), coinciding with the neighbour-pulled out centroid. The nearest Gaia
  source to the PSF centre (G 17.31, 1.8 arcsec away) would need about 210% median intrinsic
  brightening under a crude dilution model, implausible as the sole source but not excluded.
  Only 5 raw events in 4 sectors (4 post-veto). Not PSF-confirmed on-target.
- TIC 454132399, flagged, strict FAIL: stack 0.325 px vs out passes only by cancellation.
  Neither event sector is on-target (sector 12 offset 0.67 px vs out, sector 38 offset
  1.31 px vs out and 1.94 px vs target, near-opposite directions), the fit sigma sits at the
  2.5 px bound, and a capable bright red neighbour (G 13.10, bp_rp 2.42, 32 arcsec east)
  exists. Any claim of multi-sector same-direction on-target localisation is false here.
- TIC 262822999, flagged, single sector: 0.637 px vs out, 0.816 px vs target in sector 12
  only, and a +2.37 d phase-shift null in the same sector returns 0.710 px at nearly the
  same position, so the offset carries no localisation either way. No multi-sector test is
  possible.

Event recount (2026-12-14, all sectors, corrected QLP column) reproduces the earlier event
list exactly: 348 events including both controls, identical peak times and amplitudes, and
the per-star maxima below are exact. The earlier Measured table mixed scopes without labels:
the TIC 294549967 row (29 events, equivalent duration 3,134 s) was sector 38 only against
208 events and 14,811 s all-sector; the TIC 454132399 row (6 events, 2,090 s) was sector 12
only against 43 events and 6,160 s all-sector; the TIC 446725988 equivalent duration of
196 s excluded the sector-11 event against 305 s post-veto all-sector. The table below uses
all-sector post-veto totals throughout.

Rotation-period candidates (new information; the earlier entry claimed no period). Periods
are measured in the TESS aperture, and an aperture period does not by itself prove the signal
is on the target: the withdrawn blend control TIC 448331621 shows a clean aperture period at
0.42967 d, top short-period peak in both SAP and corrected columns. Each candidate below
inherits the PSF verdict for its star.

- TIC 454132399: strong aperture candidate P = 0.15229 d (3.65 h), per-sector peaks at
  0.15225-0.15234 d in all 7 sectors, shuffle FAP 0.002, SAP support at the candidate,
  semi-amplitude decaying from 23,271 ppm (sector 38) to 613 ppm (sector 101). Because the
  strict PSF gate fails for this star, this is a period in the aperture, not a rotation
  period established on the target.
- TIC 294549967: multi-periodic, not one period. Sectors 38/65 peak at 0.14632 d
  (semi-amplitude about 7,700-8,500 ppm), sectors 99/100/102 at 0.1377 d, sector 101 at
  0.1569 d, with the same trio in SAP. Quoting a single rotation period would hide the
  structure; differential rotation and spot-latitude migration are not separated here.
- TIC 446725988: weak 0.529-0.532 d peak without SAP support; not claimed.
- TIC 262822999: no period.

Catalogue layer (2026-12-14, exact and 21 arcsec positional, positive controls recovered):
VSX, ASAS-SN, Prsa, Villanova, IJspeert and Kostov all return zero for the 4 members and
both controls, which closes the ASAS-SN gap the earlier entry stated. Gaia DR4 classifier:
TIC 294549967 LPV p=0.121; the other three have no class. Not done: ZTF/ATLAS flare
catalogues, SIMBAD re-audit, Gaia variability sub-tables beyond the classifier, and the
full-sample counterpart mismatch rate. Absence is claimed only where checked.

Detector: QLP det_flux/kspsap_flux, rolling-median detrend, peak >= max(5 sigma, 1,000 ppm),
>= 2 cadences above 3 sigma, duration < 1 d, fast rise, return to baseline, 0.3 d segment-edge
exclusion, systematic veto removing events shared by 10+ stars in a time bin. Controls: known
VSX/SIMBAD UV-type flare stars recovered 7/19 in a single sector; quiet blue field stars 1/20
false alarm, traced to a sector-12 systematic.

## Measured

Standing batch, 1 clean + 3 flagged. Events, amplitudes and equivalent durations are
all-sector post-veto totals; PSF offsets are stack values vs the out-of-flare centroid and
vs the target (gate < 0.5 px vs target, SNR >= 2.5):

| TIC | Events (all sectors, post-veto) | Max amplitude (ppm) | Total equiv. duration (s) | True M_G | bp_rp | PSF vs out (px) | PSF vs target (px) | Standing |
|---|---|---|---|---|---|---|---|---|
| TIC 294549967 | 208 (6 sectors) | 156,037 | 14,811 | 0.73 | 2.364 | 0.178 | 0.283 | clean PASS |
| TIC 446725988 | 4 (4 event sectors; 5 raw) | 21,638 | 305 | 2.10 | 0.844 | 0.107 | 0.556 | flagged, reference-dependent |
| TIC 454132399 | 43 (2 event sectors of 7) | 111,852 | 6,160 | 1.81 | 2.007 | 0.325 (cancellation) | 0.465 (sigma at bound) | flagged, strict FAIL |
| TIC 262822999 | 2 (sector 12 only; 3 raw) | 18,265 | 265 | -1.80 | 1.858 | 0.637 | 0.816 | flagged, single sector |

Withdrawn (20 neighbour blends, 6 inconclusive; neighbour = brightest aligned TIC candidate
within 90 arcsec, not a proven source):

| TIC | Group | Verdict | Offset (px) | Offset sigma | Neighbour candidate |
|---|---|---|---|---|---|
| TIC 448331621 | phase2-headline | PSF-offset (multi-sector) | 0.67 | 6.3 | Gaia 5847041384428074368 (35.5 arcsec NW, G 9.74) |
| TIC 301866247 | phase2-headline | localisation-inconclusive (downgraded) | 0.69 | - | 5 events/2 sectors, PSF 1.39 px |
| TIC 363088790 | phase3-new | centroid-offset | 1.17 | 113.2 | TIC 363088783 (69 arcsec, Tmag 15.1) |
| TIC 262156170 | phase2-headline | centroid-offset | 0.89 | 101.0 | TIC 262156203 (80 arcsec, Tmag 12.1) |
| TIC 449464120 | phase3-new | centroid-offset | 0.75 | 88.5 | TIC 449463980 (55 arcsec, Tmag 13.0) |
| TIC 220736891 | phase2-headline | centroid-offset | 0.96 | 85.0 | TIC 220737074 (88 arcsec, Tmag 12.5) |
| TIC 43341089 | phase2-headline | centroid-offset | 0.99 | 63.0 | TIC 43341269 (65 arcsec, Tmag 12.6) |
| TIC 392734823 | phase3-new | centroid-offset | 1.00 | 56.7 | TIC 364661208 (62 arcsec, Tmag 14.0) |
| TIC 221971019 | phase3-new | centroid-offset | 0.94 | 56.2 | TIC 221970937 (66 arcsec, Tmag 12.6) |
| TIC 456423132 | phase3-new | centroid-offset | 0.92 | 55.7 | TIC 456423122 (32 arcsec, Tmag 13.6) |
| TIC 317247383 | phase2-headline | centroid-offset | 0.78 | 41.8 | TIC 317247380 (71 arcsec, Tmag 16.4) |
| TIC 222120643 | phase2-headline | centroid-offset | 1.16 | 34.4 | TIC 222120714 (49 arcsec, Tmag 14.2) |
| TIC 312572770 | phase2-headline | centroid-offset | 1.23 | 27.9 | TIC 312572898 (78 arcsec, Tmag 15.5) |
| TIC 466276260 | phase2-headline | centroid-offset | 0.93 | 24.2 | query failed RemoteServiceError |
| TIC 341219407 | phase3-new | centroid-offset | 0.95 | 22.1 | TIC 341219428 (24 arcsec, Tmag 12.9) |
| TIC 436998130 | phase2-headline | centroid-offset | 0.78 | 7.9 | TIC 437007117 (49 arcsec, Tmag 11.9) |
| TIC 447327467 | phase3-new | centroid-offset | 0.91 | 7.9 | TIC 447327471 (11 arcsec, Tmag 14.0) |
| TIC 296278372 | phase2-headline | centroid-offset | 1.02 | 7.9 | TIC 296278533 (89 arcsec, Tmag 14.9) |
| TIC 342206823 | phase3-new | centroid-offset | 0.67 | 7.7 | TIC 342206838 (87 arcsec, Tmag 14.9) |
| TIC 457312397 | phase2-headline | centroid-offset | 0.86 | 4.7 | TIC 457312395 (68 arcsec, Tmag 13.9) |
| TIC 261501706 | phase2-headline | centroid-offset | 1.17 | 4.5 | TIC 261501700 (87 arcsec, Tmag 13.6) |
| TIC 70966655 | phase2-headline | centroid-inconclusive | 1.05 | 2.6 | TIC 70975060 (72 arcsec, Tmag 14.1) |
| TIC 257721827 | phase2-headline | centroid-inconclusive | 0.65 | 1.7 | TIC 257721816 (68 arcsec, Tmag 16.9) |
| TIC 341230231 | phase2-headline | centroid-inconclusive | 0.87 | 1.6 | TIC 341230239 (47 arcsec, Tmag 16.4) |
| TIC 90428053 | phase2-headline | centroid-inconclusive | 0.59 | 1.1 | TIC 90432984 (38 arcsec, Tmag 12.4) |
| TIC 306134115 | phase2-headline | centroid-inconclusive | 0.55 | 1.1 | TIC 306134200 (81 arcsec, Tmag 8.1) |

## Confidence

Judgment call, not a computed probability. Aperture contamination is the demonstrated risk:
26 of 30 claimed members failed localisation, and of the 4 who remained, only TIC 294549967
passes strict target-referenced PSF localisation cleanly. TIC 446725988, TIC 454132399 and
TIC 262822999 are flagged candidates, not PSF-confirmed on-target flare stars, and none of
the 4 is a red dwarf on its true Gaia counterpart, so the physical reading of the flares
(large fractional amplitudes on luminous, reddened stars, or on an unresolved companion or
neighbour) is open. Amplitudes are QLP aperture values and run diluted. No spectroscopy;
flare energies in physical units are not claimed. Rotation periods are aperture candidates
with the caveat stated above, strongest for TIC 454132399 where localisation is weakest.

## Next

Measure the Gaia counterpart mismatch rate across the full 3,000-star sample before reusing
any sample-level claim from this screen. Further-sector and higher-resolution localisation
for the 3 flagged members, starting with TIC 454132399 (capable red neighbour 32 arcsec
east) and TIC 446725988 (consistent NW offset). Spectroscopy to establish what these stars
are. ZTF/ATLAS flare catalogue layer, SIMBAD re-audit, and Gaia variability sub-tables.
Ground-based photometry at Tmag 12.2-12.7 is feasible for the strongest members.

## Corrections

- 2026-12-11: batch 21 (plus 9 phase-3 additions, 30 claimed) corrected to 6 after wide-grid
  centroid recheck. 19 withdrawn as neighbour blends, 5 as localisation-inconclusive.
  Original narrow-window centroid verdicts are superseded in full; see Evidence.
- 2026-12-12: multi-sector PSF-fit resolution corrected 6 to 4. TIC 448331621 removed as a
  neighbour blend; TIC 301866247 downgraded inconclusive. Flagship TIC 294549967 confirmed.
- 2026-12-14: Gaia counterpart correction and strict PSF re-audit. The 4 standing members are
  not red dwarfs (true M_G 0.73 / 2.10 / 1.81 / -1.80 against claimed 9.91 / 8.34 / 12.57 /
  10.11; root cause a dwarf-filtered Gaia cone that excluded the bright true counterparts),
  TIC 294549967 carries a Gaia DR4 LPV class (p=0.121), and the standing count is restated
  as 1 clean + 3 flagged: TIC 446725988 flagged reference-dependent (0.556 px vs target, not
  0.11 px on-target), TIC 454132399 strict PSF fail by sector cancellation, TIC 262822999
  single-sector flagged with a reproducing null. Measured table restated in all-sector
  post-veto totals. ASAS-SN/Prsa/Villanova/IJspeert/Kostov layers added, all zero.
  Full-sample counterpart mismatch rate unmeasured and owed.
