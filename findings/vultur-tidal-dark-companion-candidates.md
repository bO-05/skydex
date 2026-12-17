---
id: vultur-tidal-dark-companion-candidates
name: "28 tidally distorted giant + dark-companion candidates from Gaia DR4 SB1 giants rejected by the VCC cuts (Project VULTUR)"
batch_count: 28
short_description: "28 SB1 giants, M2_min 1.20-4.07 Msun, TESS ellipsoidal phase-locked; SED test inconclusive, impostor channel open"
claim: "Twenty-eight Gaia DR4 NSS single-lined spectroscopic binary giants outside the vari_compact_companion (VCC), bh_two_body_orbit and vari_eclipsing_binary tables, drawn from the side of the VCC cuts that rejects red giants, show TESS QLP SAP ellipsoidal double-waves phase-locked to the Gaia conjunction (A2 9,988-552,068 ppm, conjunction distance 0.002-0.096 cycle, A2>=1.2*A1, shuffle A2<0.33*A2, narrow dip <=3*A2) with minimum companion masses M2_min 1.20-4.07 Msun from the mass function and ap_xp primary masses. Top system Gaia DR4 5867731646316305536 (TIC 210071950): P 29.445 d, f(M) 1.587 Msun, M2_min 4.07 Msun, above the frozen BH-claim gate, A2 552,068 ppm, 6/6 sectors; its folded curve is extreme and messy (obs/proxy 17.2 vs 0.28-2.26 for the other next-40 systems), so stripped-giant impostor risk is highest exactly there. Next systems 505042597305538944 (M2_min 2.74, catalogue-empty within 21 arcsec) and 537833573089452416 (2.37). Funnel: 7,563 SB1 with f>=0.30, 6,971 after VCC/BH/VEB removal, 1,805 frozen pool, top-80 by predicted ellipsoidal proxy TESS-measured under identical frozen gates (74 with QLP sectors), 36 pass TESS gates, 8 killed as catalogue EB, 28 headline (12 top-40 + 16 ranks 41-80); canary 5262470153293287040 reproduced A2=64,847 ppm exactly. A frozen-gate SED blue-excess test of all 28 (Gaia/2MASS/WISE colours vs a 583 field-giant locus, GALEX AIS UV) flags zero impostors and zero dark-consistent: verdicts 14 J-Ks outside locus, 12 control-unproven, 2 inconclusive; GALEX field coverage 5/28 with two detections, both intermediate or low-SNR contaminated; the stripped-impostor positive controls do not pass the frozen optical flag, so dark claims are barred. These are candidates, not confirmed neutron stars or black holes: the stripped-giant plus luminous accretor impostor channel (V723 Mon class) cannot be closed with Gaia+TESS+SED colours alone and is stated for every system. One UV measurement or a blue spectrum per system, starting 5867731646316305536, then 505042597305538944 and 537833573089452416, is the flip test."
claim_type: candidate
status: candidate
kind: tidally distorted star compact companion candidate
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-17"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 126
  survey: auto
  blink_surveys: []
  scale_label: null
  cutouts:
    - src: findings/assets/vultur-tidal-dark-companion-candidates/headline6_folded.webp
      label: "Top 6 by M2_min: TESS SAP folds at Gaia period, ellipsoidal double-wave"
    - src: findings/assets/vultur-tidal-dark-companion-candidates/sed_figure.webp
      label: "SED locus test: first 12 candidates vs prior-7 and field-giant locus"
    - src: findings/assets/vultur-tidal-dark-companion-candidates/headline6_next40_folded.webp
      label: "Next-40 top 6 by M2_min: TESS SAP folds, incl. extreme 5867731646316305536"
    - src: findings/assets/vultur-tidal-dark-companion-candidates/sed_figure_new16.webp
      label: "SED locus test: new 16 candidates vs prior-7 and field-giant locus"
  figure: findings/assets/vultur-tidal-dark-companion-candidates/headline6_folded.webp
  figure_caption: "Ellipsoidal double-waves phase-locked to Gaia conjunction; candidates, impostor channel open"
coords:
  ra_deg: 211.4566551560594
  dec_deg: -59.382862367652
  epoch_mjd: null
identifiers: ["Gaia DR4 5867731646316305536", "TIC 210071950", "Gaia DR4 505042597305538944", "TIC 445557487", "Gaia DR4 5834384803087158144", "TIC 77392161", "Gaia DR4 537833573089452416", "TIC 407424333", "Gaia DR4 2012091405364776576", "TIC 444240916", "Gaia DR4 3356997707582630656", "TIC 307129037", "Gaia DR4 2175993439058578560", "TIC 316717567", "Gaia DR4 5939515741176469760", "TIC 235417057", "Gaia DR4 281712406800236416", "TIC 321680728", "Gaia DR4 5596599333122845440", "TIC 144631173", "Gaia DR4 5253045174019339520", "TIC 378413483", "Gaia DR4 2010823496662909056", "TIC 319080174", "Gaia DR4 4055067366503517952", "TIC 105442084", "Gaia DR4 5880902940982272768", "TIC 413221826", "Gaia DR4 5876574468584250112", "TIC 39411493", "Gaia DR4 5335309942483241088", "TIC 304158706", "Gaia DR4 5926029509515346816", "TIC 212651500", "Gaia DR4 5851262684494603008", "TIC 327748649", "Gaia DR4 2061375330473497984", "TIC 12248288", "Gaia DR4 3099477756350259840", "TIC 123546246", "Gaia DR4 5639218534110612352", "TIC 186055149", "Gaia DR4 6132401829045472256", "TIC 398982226", "Gaia DR4 3155317755733917952", "TIC 264692528", "Gaia DR4 4097122341930020224", "TIC 204346184", "Gaia DR4 5512392891500765184", "TIC 60374011", "Gaia DR4 4199385616330509440", "TIC 123000033", "Gaia DR4 5909427944741017984", "TIC 380833520", "Gaia DR4 6065622268792453760", "TIC 261214911"]
summary_rows:
  - label: Sample
    value: "Gaia DR4 SB1 giants f>=0.30, not VCC/BH/VEB; frozen pool 1,805, top-80 TESS-measured"
  - label: Headline
    value: "28 candidates M2_min 1.20-4.07 Msun, A2 9,988-552,068 ppm phase-locked"
  - label: Top system
    value: "5867731646316305536 / TIC 210071950, M2_min 4.07, extreme curve, impostor risk highest"
  - label: SED test
    value: "0 impostor flags, 0 dark-consistent; GALEX field 5/28, controls unproven"
  - label: Status
    value: "Candidates only; stripped-giant impostor channel open for all 28"
viewer_data: {}
reproduce:
  command: "python3 findings/code/vultur-tidal-dark-companion-candidates/reproduce.py"
  files:
    - path: findings/code/vultur-tidal-dark-companion-candidates/reproduce.py
      label: Ledger check
    - path: findings/code/vultur-tidal-dark-companion-candidates/ledger.csv
      label: 12 candidates with SED verdicts
    - path: findings/code/vultur-tidal-dark-companion-candidates/GATES.md
      label: Frozen hunt gates
    - path: findings/code/vultur-tidal-dark-companion-candidates/SED_GATES.md
      label: Frozen SED gates
  repo: null
  data_inputs: "Gaia DR4 NSS/VCC/BH/VEB via ESA TAP; TESS QLP SAP; VSX/ASAS-SN local bulk; Gaia DR3/2MASS/WISE/GALEX positional cones"
credit:
  observed_by: "Gaia, TESS, GALEX, 2MASS, WISE archives"
  measured_by: "Gilang Adam (@bO-05), Project VULTUR"
  found_by: "This entry"
data:
  survey: "Gaia DR4, TESS QLP, GALEX AIS, 2MASS, AllWISE"
  release: "DR4 NSS; QLP sectors per ledger"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-17"
  sources: ["VSX local bulk 2026-12-11 positional 21 arcsec, canary recovered; live cone not-done (VizieR 404, HEASARC timeout)", "ASAS-SN south bulk local", "Zenodo API ID search 0 hits all 16 TESS passers", "web ID search no candidate report", "Skydex local clone grep 0 hits; open-PR/merged delta not-done, submission-hour recheck owed"]
  result: "Novelty-clean in checked sources; ROT/RS/VAR tags at P/2 disclosed, not EB kills. Two possible triples disclosed in body."
reported_to: "not yet"
---

## Evidence
Gaia VCC cuts reject red giants, so SB1 giants with high mass function sit outside the compact-companion catalogue by construction, and below the Jayasinghe DR3 evolved threshold. This lane measured that rejected side in TESS under gates frozen before measurement (attached GATES.md). Ellipsoidal amplitude phase-locked to conjunction tests tidal distortion by the unseen companion; the mass function sets M2_min.

## Measured
| source_id | TIC | P d | f Msun | M2_min | A2 ppm | conj | SED verdict |
|---|---|---|---|---|---|---|---|
| 5867731646316305536 | 210071950 | 29.445 | 1.587 | 4.07 | 552,068 | 0.054 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 505042597305538944 | 445557487 | 22.42 | 0.726 | 2.74 | 66,918 | 0.018 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 5834384803087158144 | 77392161 | 37.96 | 1.1 | 2.42 | 57,478 | 0.038 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 537833573089452416 | 407424333 | 41.619 | 0.976 | 2.37 | 77,988 | 0.009 | INCONCLUSIVE |
| 2012091405364776576 | 444240916 | 22.854 | 1.101 | 2.32 | 50,884 | 0.005 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 3356997707582630656 | 307129037 | 8.597 | 1.001 | 2.27 | 54,379 | 0.058 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 2175993439058578560 | 316717567 | 30.61 | 0.487 | 2.24 | 61,173 | 0.013 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 5939515741176469760 | 235417057 | 12.288 | 0.923 | 2.06 | 59,409 | 0.068 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 281712406800236416 | 321680728 | 30.92 | 0.92 | 2.05 | 41,559 | 0.014 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 5596599333122845440 | 144631173 | 21.579 | 0.788 | 2.02 | 53,150 | 0.096 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 5253045174019339520 | 378413483 | 60.594 | 0.823 | 1.98 | 54,783 | 0.027 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 2010823496662909056 | 319080174 | 28.974 | 0.936 | 1.93 | 58,338 | 0.037 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 4055067366503517952 | 105442084 | 29.493 | 0.366 | 1.85 | 34,026 | 0.005 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 5880902940982272768 | 413221826 | 20.119 | 0.704 | 1.69 | 104,837 | 0.063 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 5876574468584250112 | 39411493 | 19.318 | 0.618 | 1.67 | 49,678 | 0.048 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 5335309942483241088 | 304158706 | 25.173 | 0.656 | 1.64 | 62,493 | 0.034 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 5926029509515346816 | 212651500 | 24.556 | 0.604 | 1.62 | 50,584 | 0.016 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 5851262684494603008 | 327748649 | 29.542 | 0.41 | 1.53 | 28,577 | 0.074 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 2061375330473497984 | 12248288 | 14.083 | 0.434 | 1.52 | 57,148 | 0.009 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 3099477756350259840 | 123546246 | 29.115 | 0.394 | 1.48 | 54,474 | 0.027 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 5639218534110612352 | 186055149 | 24.783 | 0.518 | 1.47 | 33,765 | 0.014 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 6132401829045472256 | 398982226 | 17.342 | 0.464 | 1.47 | 37,920 | 0.008 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 3155317755733917952 | 264692528 | 20.63 | 0.413 | 1.4 | 41,845 | 0.002 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 4097122341930020224 | 204346184 | 38.227 | 0.315 | 1.35 | 9,988 | 0.012 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 5512392891500765184 | 60374011 | 15.108 | 0.381 | 1.29 | 29,156 | 0.04 | INCONCLUSIVE_CONTROL_UNPROVEN |
| 4199385616330509440 | 123000033 | 26.185 | 0.362 | 1.23 | 41,615 | 0.047 | INCONCLUSIVE_JK_OUTSIDE_LOCUS |
| 5909427944741017984 | 380833520 | 7.269 | 0.385 | 1.22 | 28,389 | 0.015 | INCONCLUSIVE |
| 6065622268792453760 | 261214911 | 8.999 | 0.384 | 1.2 | 53,056 | 0.021 | INCONCLUSIVE_CONTROL_UNPROVEN |

All 28: A2>=1.2*A1, at least 60% of sectors conjunction distance <0.12, shuffle A2<0.33*A2, narrow dip <=3*A2. Ranks 41-80 measured under identical frozen gates, no retuning; yield did not drop with rank (existence claim, not completeness). Three systems carry long-period Orbital NSS solutions (5834384803087158144 P1990 d, 5880902940982272768 P1102 d, 4055067366503517952 P40.61 d), possible triples, inner SB1 unchanged. Two E-type neighbours at 12.76/14.83 arcsec with unrelated 0.44/0.50 d periods are disclosed in the lane ledger, not kills. SED test under frozen gates (SED_GATES.md) on all 28: 0 impostor flags, 0 dark-consistent; new-16 in-locus residuals -0.089 to +0.035 mag, none reaches the -0.25 mag flag depth; top system 5867731646316305536 J-Ks 0.495 just outside locus, residual +0.146 mag redward, no GALEX coverage, so its impostor channel stays open; 537833573089452416 GALEX NUV-G 9.16 is low-SNR (e_nuv 0.46) and contaminated, settles nothing; 5909427944741017984 NUV-G 7.46 intermediate.

## Inferred
Each giant is tidally distorted by a companion of at least the stated minimum mass if the ap_xp primary mass holds. No neutron-star or black-hole identity is inferred; a stripped giant with a luminous accretor produces the same ellipsoidal signal.

## Confidence
TESS phase-lock plus shuffle controls and exact canary reproduction support the ellipsoidal measurement. M2_min inherits unreliable ap_xp giant masses. SED colours neither flag nor clear any system; that limit is in the claim.

## Left out
Pool beyond the top-80 TESS cap (1,121 sane systems) not measured; existence claim, not completeness. Pool A system 6761776097414511488 not-done (eclipsing identity, no QLP fetched). PS1, GALEX MIS, spectra not-done. Live VSX/ASAS-SN cone not-done, local bulk used.

## Open questions
One UV measurement (GALEX MIS, Swift UVOT) or blue spectrum per system flips impostor vs dark-consistent, priority 5867731646316305536 (M2_min 4.07, extreme curve), then 505042597305538944, 537833573089452416 and 2175993439058578560. Secondary lines in high-resolution spectra would kill; their absence with vsini/abundances would strengthen.

## Reproduce
Attached reproduce.py checks the ledger (28 rows, M2_min range, SED verdict counts, top system). Raw sector measurements and fetch scripts are in the Project VULTUR lane record; archive routes are named in data_inputs.

## Corrections
None yet.
