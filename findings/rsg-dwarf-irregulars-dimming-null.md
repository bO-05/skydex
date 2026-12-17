---
id: rsg-dwarf-irregulars-dimming-null
name: 'No Betelgeuse-like dimmings in 411 red supergiants of 8 metal-poor dwarf galaxies'
short_description: 'Search of 411 red supergiants in 8 small, metal-poor galaxies finds no Betelgeuse-like dimming; limits stated'
claim: 'A pre-registered Gaia DR4 + ZTF search of 411 red supergiants in NGC 6822, IC 1613, WLM, Sextans A/B, Leo A, Pegasus dIrr and IC 10 (2014-2025) finds no qualifying episodic dimming; for ~1 mag events the 95% upper limit is 3.4e-3 per RSG per year (ZTF), with stated completeness.'
claim_type: null-result
kind: rsg-episodic-dimming-search-limits
uat: ["Red supergiant stars", "Variable stars", "Dwarf irregular galaxies", "Local Group"]
hunt: episodic-mass-ejections-massive-stars
moving: false
discoverer: 'Bradley Scheve (@bradleyscheve)'
discovered_date: '2026-12-17'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 900
  survey: legacy
coords:
  ra_deg: 296.2406
  dec_deg: -14.8034
  epoch_mjd: null
identifiers: ["NGC 6822", "IC 1613", "WLM", "Sextans A", "Sextans B", "Leo A", "Pegasus dIrr", "IC 10"]
summary_rows:
- label: Red supergiants searched
  value: '411 (NGC 6822 266; IC 1613 80; WLM 27; Sextans A 14; IC 10 9; Leo A 7; Sextans B 5; Pegasus 3)'
- label: Qualifying dimmings
  value: '0'
  dim: 'Gaia: 4 NGC 6822 + 1 IC 1613 rule passes, all rejected by eye; ZTF: 0 passes'
- label: 95% upper limit (~1 mag events)
  value: '3.4e-3 per RSG per year (ZTF 2018-2025)'
  dim: '7.1e-3 (Gaia DR4, NGC 6822 only, 2014-2020)'
- label: Completeness, NGC 6822 (ZTF / Gaia)
  value: '15% / 13% for 0.5 mag (HV 11423-like); 49% / 38% for ~1 mag'
- label: False alarms
  value: 'ZTF 0/460 field stars; Gaia 14/200 decoy RSGs (7%)'
viewer_data:
  export_pill: 'No qualifying dimming in 411 dwarf-galaxy red supergiants; completeness stated'
  plot:
    mode: scatter
    x_label: 'Injected dimming depth (mag)'
    y_label: 'Fraction recovered (NGC 6822 red supergiants)'
    series:
    - label: 'ZTF r/g (253 RSGs)'
      color: '#257de0'
      points: [[0.36, 0.087], [0.5, 0.154], [0.72, 0.443], [1.0, 0.49]]
    - label: 'Gaia DR4 G (265 RSGs)'
      color: '#f47230'
      points: [[0.36, 0.10], [0.5, 0.13], [1.0, 0.38], [1.5, 0.53]]
credit:
  observed_by: 'ESA Gaia (DR4 epoch photometry); Zwicky Transient Facility (DR23 light curves, IRSA)'
  measured_by: 'Bradley Scheve (@bradleyscheve), analysis by an AI agent (Hermes, Claude) on public data'
  found_by: 'Bradley Scheve (@bradleyscheve)'
data:
  survey: 'Gaia DR4 epoch photometry; ZTF DR23'
  release: 'Gaia DR4 (2026); ZTF DR23'
  usage_rules: 'Public data; cite Gaia Collaboration and ZTF (Bellm et al. 2019; Masci et al. 2019)'
known_check:
  date: '2026-12-15'
  sources: 'For the one noted star (Gaia DR4 4182450113602058240): VSX, ATLAS variables, Gaia DR4 vari tables and science_alerts, SIMBAD, TNS (with control), OpenAlex, arXiv. Not checked: Spitzer DUSTiNGS and two NGC 6822 variability catalogues (query failures).'
  result: 'Star is a known irregular variable (VSX type L; ATLAS P~506 d); not claimed.'
reported_to: 'not yet'
reproduce:
  command: 'Limits in null_limits.json: 95% UL = 3.0 / sum(N_stars x (baseline - 465 d) x injection completeness)'
  files:
  - path: findings/code/rsg-dwarf-irregulars-dimming-null/null_limits.json
    label: 'Controls, false-alarm rates, injection completeness, exposures and rate limits'
  - path: findings/code/rsg-dwarf-irregulars-dimming-null/CHANGES.md
    label: 'Every rule change made after the freeze, with reason and what had been seen'
  data_inputs: 'Gaia DR4 epoch photometry per source (ESA archive DataLink); ZTF DR23 HATS light-curve parquet (IRSA AWS) within 0.08-0.3 deg of each galaxy'
---

## Plain-language summary
Betelgeuse dimmed sharply in 2019-20 when it puffed out a dust cloud. We looked for the same kind of event in 411 red supergiants in eight small, metal-poor galaxies near the Milky Way, and found none that passed our pre-set rules.

## Introduction
Episodic dimmings are now measured in the Milky Way, Magellanic Clouds, M31 and M33 (e.g. rsg-five-galaxy-episodic-dimmings). No search had covered the low-metallicity dwarf irregulars, where weaker winds might change how often such events occur.

## Methods
Rules were frozen before any target light curve was viewed (depth, per-point significance, duration, reddening, neighbour and second-band checks). Gaia DR4 (2014-2020) and ZTF (2018-2025) were searched separately. Known dimmers HV 11423 and [W60] B90 were recovered blind; VY CMa was missed (bright-star limit). We injected real dip profiles into the target light curves to measure completeness, and ran field stars, decoy supergiants and time-shuffled light curves as false-alarm controls. Six rule changes were made after seeing controls only; all are logged in CHANGES.md.

## Results
ZTF: 0 of 394 supergiants pass, with 0/460 false alarms in field stars. Gaia: 5 supergiants pass, and all 5 were rejected by eye as ordinary pulsation or semi-regular variability. One NGC 6822 star (Gaia DR4 4182450113602058240) showed two dips of 0.55 and 0.9 mag in 2015 and 2020-21, but it is a known irregular variable and the second dip was grey; we note it and do not claim it. For ~1 mag events, the 95% upper limit is 3.4e-3 per RSG per year (ZTF, 870 effective RSG-years).

## Discussion
The limit is of the same order as rates reported for the Magellanic Clouds, so it cannot yet show a metallicity trend. Sensitivity is low for shallow (<0.5 mag) events, because crowded Gaia BP-RP colours are noisy at G 18-20, and the Gaia rules alone pass 7% of normal supergiants. Deeper, longer monitoring (Rubin) of these galaxies is the decisive next test.
