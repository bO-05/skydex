---
parent: gaia-dr4-hot-jupiter-outer-giant-companions
id: hg4-pma-26yr-census
kind: follow-up
author: Eric Sammons (@ericsammons)
date: 2026-12-18
title: "26-year Hipparcos-Gaia DR4 accelerations around hot Jupiters: 4.7x field excess, no new confirmed companion"
summary: "Hipparcos-to-Gaia DR4 proper-motion anomalies for 34 single-star hot-Jupiter hosts show a 4.7x excess over 340 matched field stars (p = 0.0017). The non-NSS survivors TOI-4603 and HD 149143 recover known signals; MASCARA-1 is tentative."
evidence:
  - label: Sample
    value: "750 NASA Exoplanet Archive hot-Jupiter hosts (P <= 10 d); 53 in Hipparcos-2; 34 clean single-star hosts (sy_snum = 1, G >= 5, Hipparcos 5-parameter solution)"
  - label: Matched control
    value: "SNR >= 3.5: 7/34 (20.6%) vs 15/340 (4.4%), 4.67x, one-sided Fisher p = 0.0017; SNR >= 4.0: 6/34 vs 12/340, 5.0x, p = 0.0030"
  - label: Non-NSS subset
    value: "27 hosts without a Gaia DR4 NSS solution: 3/27 vs 11/270 at SNR >= 3.5, p = 0.12 (not significant on its own)"
  - label: Non-NSS survivors
    value: "TOI-4603 6.90 sigma (dv = 335 +/- 55 m/s), HD 149143 5.88 sigma (79 +/- 14 m/s), MASCARA-1 3.60 sigma (97 +/- 27 m/s)"
  - label: DR4 epoch astrometry
    value: "No 5-yr curvature: 3-sigma upper limits 36.8, 14.2 and 53.3 m/s/yr; 0 multipeak and 0 blended CCDs"
images:
  figure: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/assets/hg4-pma-26yr-census/figure.webp
  figure_caption: "A: survival curves of the calibrated 26.25-yr Hipparcos-2 to Gaia DR4 proper-motion-anomaly SNR for 34 clean single-star hot-Jupiter hosts and 340 field stars matched in G, parallax and BP-RP. B: SNR versus distance, split by whether Gaia DR4 lists an NSS solution. C: for the three non-NSS survivors, the acceleration implied by the long-baseline anomaly if it were constant, compared with the 3-sigma upper limit on curvature from raw Gaia DR4 along-scan epochs."
  crosshair: false
reproduce:
  command: python3 findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/reproduce.py
  files:
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/reproduce.py
      label: Pure-stdlib calibration, HG4 PMa census, matched control, Fisher tests and epoch-astrometry fits
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/hj_hosts_astrometry.csv
      label: 53 Hipparcos hot-Jupiter hosts with Hipparcos-1/2 and Gaia DR4 astrometry and DR4 NSS flags
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/field_calibration_pool_part1.csv
      label: Hipparcos-2 x Gaia DR4 field-star pool, part 1 of 4
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/field_calibration_pool_part2.csv
      label: Hipparcos-2 x Gaia DR4 field-star pool, part 2 of 4
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/field_calibration_pool_part3.csv
      label: Hipparcos-2 x Gaia DR4 field-star pool, part 3 of 4
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/field_calibration_pool_part4.csv
      label: Hipparcos-2 x Gaia DR4 field-star pool, part 4 of 4
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/dr4_epoch_al_TOI-4603.csv
      label: Gaia DR4 DataLink along-scan epoch astrometry, TOI-4603
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/dr4_epoch_al_HD_149143.csv
      label: Gaia DR4 DataLink along-scan epoch astrometry, HD 149143
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/dr4_epoch_al_MASCARA-1.csv
      label: Gaia DR4 DataLink along-scan epoch astrometry, MASCARA-1
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/hg4_results.csv
      label: Output - HG4 PMa, SNR, tangential velocity anomaly and Hipparcos-1 cross-check for all 53 hosts
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/control_members.csv
      label: Output - the 340 matched control stars and their SNR
    - path: findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/summary.json
      label: Output - calibration constants, control statistics and epoch-fit results
  data_inputs: "NASA Exoplanet Archive (ps default_flag=1, pscomppars); ESA Gaia DR4 gaia_source, NSS tables and DataLink EPOCH_ASTROMETRY; Gaia DR3 hipparcos2_best_neighbour; Hipparcos-2 (van Leeuwen 2007) and Hipparcos (1997) catalogues"
---

## Findings

The parent census found a 3.0x excess of Gaia DR4 astrometric accelerations around hot Jupiters, using DR4's 5.5-year baseline. This follow-up extends the baseline to 26.25 years by comparing Gaia DR4 proper motions with the Hipparcos-to-Gaia positional difference, which is sensitive to companions on roughly 10-150 yr orbits that DR4 can absorb into a linear proper motion.

### Method

From 750 confirmed hot-Jupiter hosts in the NASA Exoplanet Archive (P <= 10 d), 53 are in Hipparcos-2 and have Gaia DR4 astrometry; 34 form the clean single-star sample (one star in the system, G >= 5, Hipparcos 5-parameter solution). The DR4 state was propagated back to J1991.25 on the sphere, and the frame rotation (wx, wy, wz = -0.0177, -0.0464, +0.0126 mas/yr) and error inflation (1.11 times formal errors plus a 0.0185 mas/yr floor) were calibrated on 4,051 distant, clean Hipparcos-DR4 field stars. Each host was matched 10:1, without replacement, to field stars in G, log parallax and BP-RP. Thresholds of 3.5 and 4.0 sigma were set before inspecting survivors.

### Results

| Test | Hot Jupiters | Matched field stars | Ratio | Fisher p |
| --- | ---: | ---: | ---: | ---: |
| SNR >= 3.5, clean sample | 7/34 | 15/340 | 4.67x | 0.0017 |
| SNR >= 4.0, clean sample | 6/34 | 12/340 | 5.0x | 0.0030 |
| SNR >= 3.5, non-NSS only | 3/27 | 11/270 | 3.1x | 0.12 |

Four of the seven clean-sample hosts above 3.5 sigma already have Gaia DR4 acceleration solutions: HD 68988 (8.46 sigma; known outer companion HD 68988 c), HD 63454 (7.59), HIP 91258 (6.24) and KELT-20 (4.09). Known outer companions with periods of 10-14 yr (HD 118203 c, HD 217107 c, HD 187123 c) fall at 2.3-3.1 sigma, and HAT-P-2 c and HD 83443 c (P about 23 yr) are not recovered, as expected when the orbital period is close to the baseline.

The three survivors without a DR4 NSS solution:

| Host | HG4 SNR (Hipparcos-1) | dv_tan (m/s) | DR4 epoch 3-sigma accel. limit | Literature status |
| --- | --- | ---: | ---: | --- |
| TOI-4603 (HIP 26250) | 6.90 (5.69, cos 0.99) | 335 +/- 55 | < 36.8 m/s/yr | Known Hipparcos-Gaia anomaly (Kervella et al. 2019, 2022); cited by Khandelwal et al. 2023 as a ~20.5 MJ companion near 1.8 AU |
| HD 149143 (HIP 81022) | 5.88 (5.56, cos 0.96) | 79 +/- 14 | < 14.2 m/s/yr | Outer-companion candidate in Do Ó et al. 2026 (arXiv:2609.37160), ~12.5 MJ near 19 AU |
| MASCARA-1 (HIP 104513) | 3.60 (1.76, cos 1.00) | 97 +/- 27 | < 53.3 m/s/yr | No published outer companion found; tentative |

All three have zero multipeak and zero blended DR4 CCDs and no bright Gaia neighbour within 15 arcsec. HD 46375 (6.36 sigma) is a two-star system whose anomaly points within about 12 degrees of its known M-dwarf companion HD 46375 B at 10.45 arcsec, so it is not treated as a planetary candidate.

### Discussion

The long-baseline excess is consistent with the parent's DR4 result, but it is carried mostly by hosts DR4 already flags, and the non-NSS subset alone is not significant. Raw DR4 epochs show no curvature for the three non-NSS survivors, which fits slowly changing, long-period accelerations, but the companion masses and separations remain degenerate without long-term radial velocities. TOI-4603 and HD 149143 are independent Gaia DR4 recoveries of previously reported signals, and MASCARA-1 is only a tentative candidate: its Hipparcos-1 significance is 1.76 sigma and 4.4% of matched field stars exceed 3.5 sigma. The decisive next test is continued radial-velocity monitoring of all three stars, plus high-contrast imaging of TOI-4603 to check the reported ~1.8 AU companion.
