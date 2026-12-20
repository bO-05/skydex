---
id: isolated-lg-dwarfs-satellite-search-null
name: 'No new satellites brighter than M_V -8 around five isolated Local Group dwarfs'
short_description: 'Search for faint companion galaxies around 6 nearby dwarf galaxies finds none; limits stated'
claim: 'A pre-registered resolved red-giant matched-filter search of DESI Legacy Survey DR10 (and DELVE DR2 for NGC 6822) within ~100 kpc of IC 1613, WLM, Leo A, Sextans A and the Pegasus dIrr finds no new dwarf galaxy; completeness is ~100% for M_V <= -8 (r_h <= 150 pc) over 405 deg2. NGC 6822 was effectively not searched (7 deg2 usable).'
claim_type: null-result
kind: dwarf-satellite-search-limits
uat: ["Dwarf galaxies", "Local Group", "Galaxy satellites"]
hunt: nearby-ultrafaint-resolved-galaxies
moving: false
discoverer: 'Bradley Scheve (@bradleyscheve)'
discovered_date: '2026-12-17'
viewer: data-plot
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: ["IC 1613", "WLM", "Leo A", "Sextans A", "Pegasus dIrr", "NGC 6822"]
summary_rows:
- label: Area searched (coverage >= 0.9)
  value: '405 deg2: IC 1613 109, Pegasus 88, WLM 87, Leo A 72, Sextans A 48; NGC 6822 7'
- label: New dwarfs
  value: '0'
  dim: '7 leads at TS >= 100: 1 = background galaxy group of elliptical NGC 533 (X-ray cluster BAX 021.3807+01.7591); 6 = DELVE coverage/Milky Way field artefacts near NGC 6822'
- label: Completeness (injected, r_h 150 pc)
  value: '100% at M_V -8 and -9 (5 hosts); 0-100% at -7; 0% at -6'
- label: Blind recovery of known dwarfs (LVDB)
  value: '9/12 with M_V < -7 (75%; pre-registered target 80%)'
- label: False alarms (50 random fields)
  value: '~0.02 per deg2 at TS >= 100'
viewer_data:
  export_pill: 'No new dwarf satellites brighter than M_V -8 around 5 isolated Local Group dwarfs'
  plot:
    mode: scatter
    x_label: 'Injected dwarf absolute magnitude M_V (r_h = 150 pc)'
    y_label: 'Fraction recovered'
    series:
    - label: IC 1613
      color: '#257de0'
      points: [[-9, 1.0], [-8, 1.0], [-7, 1.0], [-6, 0.0], [-5, 0.0]]
    - label: WLM
      color: '#f47230'
      points: [[-9, 1.0], [-8, 1.0], [-7, 0.375], [-6, 0.0], [-5, 0.0]]
    - label: Leo A
      color: '#2ca02c'
      points: [[-9, 1.0], [-8, 1.0], [-7, 0.25], [-6, 0.0], [-5, 0.0]]
    - label: Sextans A
      color: '#9467bd'
      points: [[-9, 1.0], [-8, 1.0], [-7, 0.125], [-6, 0.0], [-5, 0.0]]
    - label: Pegasus dIrr
      color: '#8c564b'
      points: [[-9, 1.0], [-8, 1.0], [-7, 0.0], [-6, 0.0], [-5, 0.0]]
    - label: NGC 6822 (DELVE, 7 deg2)
      color: '#7f7f7f'
      points: [[-9, 0.125], [-8, 0.25], [-7, 0.0], [-6, 0.0], [-5, 0.0]]
credit:
  observed_by: 'DESI Legacy Imaging Surveys DR10 (DECam); DELVE DR2; served by NOIRLab Astro Data Lab'
  measured_by: 'Bradley Scheve (@bradleyscheve), analysis by an AI agent (Hermes, Claude) on public data'
  found_by: 'Bradley Scheve (@bradleyscheve)'
data:
  survey: 'DESI Legacy Surveys DR10 Tractor catalogue; DELVE DR2 objects'
  release: 'LS DR10; DELVE DR2'
  usage_rules: 'Public data; cite Dey et al. 2019 (Legacy Surveys) and Drlica-Wagner et al. 2022 (DELVE DR2)'
known_check:
  date: '2026-12-17'
  sources: 'Local Volume Database v1.1.3 (Pace 2024; comb_all.csv); Skydex hunts.txt and existing entries; image check of each lead in Legacy Survey DR10'
  result: 'No lead survived to the prior-claim stage; the IC 1613-field lead lies 0.7 arcmin from the X-ray galaxy group BAX 021.3807+01.7591 (brightest member NGC 533, ~75 Mpc)'
reported_to: 'not yet'
reproduce:
  command: 'See findings/code/isolated-lg-dwarfs-satellite-search-null/ (frozen rules, change log, controls and null tables)'
  files:
  - path: findings/code/isolated-lg-dwarfs-satellite-search-null/PREREG_v1.md
    label: 'Frozen pre-registration'
  - path: findings/code/isolated-lg-dwarfs-satellite-search-null/CHANGES.md
    label: 'Rule changes after freezing (ratio veto; TS 25 -> 100), with reasons'
  - path: findings/code/isolated-lg-dwarfs-satellite-search-null/controls_result.csv
    label: 'Blind recovery of 18 LVDB known dwarfs'
  - path: findings/code/isolated-lg-dwarfs-satellite-search-null/null_hits.csv
    label: 'False alarms in 50 random fields'
  data_inputs: 'NOIRLab Data Lab SQL: ls_dr10.tractor and delve_dr2.objects in 1x1 deg cells within 6 deg (4 deg for Sextans A) of each host'
---

## Plain-language summary
Small galaxies like the Milky Way's neighbours should have even smaller companion galaxies of their own. We searched public sky surveys around six isolated nearby dwarf galaxies and found no new companions down to about 1/10,000 of the Milky Way's brightness.

## Introduction
Cold dark matter models predict that dwarfs of LMC to SMC mass host a few faint satellites. Wide-area censuses (ELVES, DELVE-DEEP, MADCASH) cover massive hosts and a few Magellanic analogues, but not these isolated Local Group dwarfs out to ~100 kpc.

## Methods
We select stars on the metal-poor red-giant branch at each host's distance and smooth their density with Plummer kernels (r_h 0.5-2 arcmin). Detections need a Plummer likelihood TS >= 100, an excess larger than in off-colour and galaxy samples, full coverage and low extinction. Controls: blind recovery of 18 known dwarfs from LVDB, 50 random empty fields for false alarms, and synthetic dwarfs injected into the real host fields. Two rule changes were made after seeing controls only (logged): ratio vetoes, and a TS threshold raised from 25 to 100 when the null fields gave 0.25-0.58 false passes per deg2.

## Results
Seven leads passed; none is a dwarf. One is the background galaxy group around the elliptical NGC 533 (~75 Mpc), whose compact members and globular clusters look like stars; six are DELVE coverage and Milky Way field artefacts near NGC 6822 at low Galactic latitude. Around IC 1613, WLM, Leo A, Sextans A and Pegasus, injected dwarfs with M_V <= -8 and r_h <= 150 pc are recovered 100% of the time over 405 deg2.

## Discussion
Control recovery (9/12 bright known dwarfs) is below the 80% we pre-registered, so the limit is weaker than the injections alone suggest. NGC 6822 needs deeper, uniform data. Fainter satellites (M_V > -7) need Euclid, HSC or Rubin depth; massive background ellipticals should be masked in future runs.
