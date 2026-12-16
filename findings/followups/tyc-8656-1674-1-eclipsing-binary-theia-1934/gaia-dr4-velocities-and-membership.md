---
parent: tyc-8656-1674-1-eclipsing-binary-theia-1934
id: gaia-dr4-velocities-and-membership
title: 'Gaia DR4 velocities: motion matches Theia 1934; the orbit is not seen in 42 noisy radial velocities'
kind: follow-up
author: '@joce, with Claude (Anthropic)'
date: '2026-12-15'
summary: Proper motion matches the group mean to 0.05 mas/yr and the mean velocity (-15 ± 5 km/s) agrees with it. Gaia's 42 per-visit velocities (errors near 30 km/s) do not show the orbit.
reproduce:
  command: python3 findings/followups/tyc-8656-1674-1-eclipsing-binary-theia-1934/code/gaia-dr4-velocities-and-membership/o10_rv.py
  files:
  - {path: findings/followups/tyc-8656-1674-1-eclipsing-binary-theia-1934/code/gaia-dr4-velocities-and-membership/o10_rv.py, label: Fold Gaia DR4 per-transit velocities on the eclipse ephemeris}
  - {path: findings/followups/tyc-8656-1674-1-eclipsing-binary-theia-1934/code/gaia-dr4-velocities-and-membership/rv_check.json, label: 'Velocities, phases and fit results'}
  data_inputs: Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE (ESA DataLink); gaiadr4.gaia_source; Hunt & Reffert (2023) cluster table.
plot:
  mode: phase
  x_label: Orbital phase (0 = primary eclipse)
  y_label: Gaia DR4 radial velocity (km/s)
  series:
  - label: Gaia DR4 per-visit radial velocity
    color: '#1d4ed8'
    style: points
    points:
    - [0.004, -34.2, 35.6]
    - [0.01, -75.5, 29.4]
    - [0.02, -5.9, 23.5]
    - [0.027, -0.3, 23.3]
    - [0.046, -34.8, 10.2]
    - [0.05, -31.9, 24.9]
    - [0.052, -40.6, 21.0]
    - [0.058, -8.1, 7.8]
    - [0.106, -48.2, 30.3]
    - [0.112, -76.4, 24.1]
    - [0.134, -31.6, 6.8]
    - [0.159, 14.5, 31.3]
    - [0.175, 16.6, 11.2]
    - [0.181, -17.2, 32.7]
    - [0.188, 34.4, 33.9]
    - [0.196, -34.3, 26.7]
    - [0.27, -34.7, 11.7]
    - [0.271, 12.7, 29.9]
    - [0.292, 3.6, 21.4]
    - [0.307, -42.1, 41.3]
    - [0.314, 24.4, 22.9]
    - [0.325, 92.8, 12.9]
    - [0.336, -72.6, 28.7]
    - [0.368, -16.6, 24.3]
    - [0.375, -44.7, 50.6]
    - [0.397, -49.8, 29.9]
    - [0.401, -58.7, 32.1]
    - [0.408, 53.2, 30.4]
    - [0.423, -27.6, 31.5]
    - [0.428, -116.4, 143.1]
    - [0.481, 14.4, 42.7]
    - [0.509, -117.1, 32.2]
    - [0.661, -0.1, 32.4]
    - [0.705, -0.7, 29.8]
    - [0.747, -30.2, 15.5]
    - [0.777, -60.0, 34.3]
    - [0.814, -27.5, 37.0]
    - [0.82, -22.5, 28.5]
    - [0.848, 72.1, 140.6]
    - [0.854, -42.4, 32.0]
    - [0.927, 112.4, 89.1]
    - [0.96, 27.3, 26.5]
coords: {ra_deg: 195.537844, dec_deg: -57.297079}
evidence:
- {label: Proper motion, value: 'star (-6.28, -0.90) mas/yr; Theia 1934 mean (-6.28, -0.85) mas/yr'}
- {label: Parallax, value: star 0.808 ± 0.007 mas; group mean 0.846 mas}
- {label: Systemic velocity, value: '-15.3 ± 4.7 km/s from 42 Gaia visits; group mean -3.6 ± 3.7 km/s (22 members, scatter 17 km/s)'}
- {label: Orbit in the velocities, value: 'semi-amplitude 18 ± 5 km/s at the fixed ephemeris; 1096 of 2,000 random periods fit as well, so no detection'}
- {label: Line broadening, value: 'Gaia vbroad = 267 km/s: a fast rotator, or two blended sets of lines'}
---

## Findings

Two open questions of the parent entry can be partly answered from Gaia DR4 alone.

**Membership.** The star's Gaia DR4 proper motion, (-6.28, -0.90) mas/yr, matches the Theia 1934 mean of Hunt & Reffert (2023), (-6.28, -0.85) mas/yr, to 0.05 mas/yr. Its parallax (0.808 ± 0.007 mas) puts it about 5% farther than the group mean (0.846 mas), inside the group's depth. The mean of its 42 Gaia radial velocities, -15.3 ± 4.7 km/s, agrees with the group's -3.6 ± 3.7 km/s given the group's 17 km/s scatter. Nothing argues against membership.

**The orbit in velocities.** Gaia DR4 gives 42 per-visit radial velocities with a median error of 30 km/s; the star is hot and its lines are broad (vbroad = 267 km/s). Folded on the eclipse ephemeris, a sinusoid of semi-amplitude 18 ± 5 km/s fits no better than chance: 1096 of 2,000 random periods do as well. The velocities scatter more than their errors (chi-square 147 for 41 degrees of freedom), which fits a double-lined binary whose blended lines Gaia cannot separate, but that is a guess. Ground-based spectra are still needed for masses.
