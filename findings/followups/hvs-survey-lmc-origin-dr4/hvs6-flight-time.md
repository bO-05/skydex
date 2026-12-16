---
parent: hvs-survey-lmc-origin-dr4
id: hvs6-flight-time
title: "Does HVS 6 have time to travel from the Large Magellanic Cloud?"
kind: follow-up
author: "Alhwyn (@Alhwyn)"
date: "2026-12-15"
summary: "For HVS 6, none of 4,096 paths per model reached the central 5 kpc of the LMC within 103 Myr, the upper end of one stellar age estimate at 1σ. Across eight setups, close approaches had median flight times of 171–182 Myr."
images:
  figure: findings/followups/hvs-survey-lmc-origin-dr4/assets/hvs6-flight-time/flight.png
  figure_caption: "Cumulative paths entering the central 5 kpc. Each colour spans four mass models. The shaded age estimate comes from Kreuzer et al. (2020)."
reproduce:
  command: "python3 findings/followups/hvs-survey-lmc-origin-dr4/code/hvs6-flight-time/audit.py && python3 findings/followups/hvs-survey-lmc-origin-dr4/code/hvs6-flight-time/figure.py"
  data_inputs: "ESA Gaia DR4 3867267443277880320, Han et al. (2025) Table 1, Kreuzer et al. (2020) stellar parameters and the parent lmcmodel.py. Requires NumPy, Astropy and Matplotlib."
  files:
    - path: findings/followups/hvs-survey-lmc-origin-dr4/code/hvs6-flight-time/audit.py
      label: "Paired orbit test with source values and model checksum"
    - path: findings/followups/hvs-survey-lmc-origin-dr4/code/hvs6-flight-time/encounters.csv
      label: "Cumulative encounters at one-million-year intervals"
    - path: findings/followups/hvs-survey-lmc-origin-dr4/code/hvs6-flight-time/figure.py
      label: "Rebuild the flight-time figure"
evidence:
  - label: "Object"
    value: "HVS 6 · SDSS J110557.45+093439.4 · Gaia DR4 3867267443277880320"
  - label: "Stellar age"
    value: "62 Myr (+41, −47) from Kreuzer et al. (2020)"
  - label: "Smallest separation by 103 Myr"
    value: "20.09–22.61 kpc across the eight runs"
  - label: "Paths within 5 kpc by 400 Myr"
    value: "185–337 of 4,096 per run"
---

## Findings

Abhi Panigrahi’s [original analysis](https://skydex.org/hvs-survey-lmc-origin-dr4) favours the Large Magellanic Cloud (LMC) for HVS 6 in all four mass models. I tested whether the star could have made the trip within its estimated age.

[Kreuzer et al. (2020)](https://arxiv.org/abs/2003.12766) infer an age of 62 Myr with a 1σ range of 15–103 Myr. Even allowing the full 103 Myr, the closest sampled path stayed 20.09 kpc from the LMC centre. The first entries inside 5 kpc occurred in one-Myr intervals ending at 145–153 Myr, depending on the setup. These earliest times depend on sample size.

Over 400 Myr, 185–243 of 4,096 paths came within 5 kpc using the distance from [Han et al. (2025), Table 1](https://arxiv.org/abs/2502.00102). With the distance from Kreuzer et al., 263–337 did. Among those paths, the median time of closest approach was 171–182 Myr across runs.

## Method and limits

I used the parent’s [published gravity model](https://github.com/macrogrants/skydex/blob/ce52e3f1525095ba0095c801bfd9fc0a5342543d/findings/code/hvs-survey-lmc-origin-dr4/lmcmodel.py) with its four mass combinations, fixed initial galaxy coordinates and 0.05 Myr time steps. The two distance estimates were 55.36 ± 6.88 kpc and 52 (+6, −5) kpc. Paired draws used the same Gaussian deviates, the DR4 proper-motion covariance and the heliocentric radial velocity of 609.4 ± 6.8 km/s. I added uncertainty floors of 0.02 mas/yr per axis and 2 km/s in quadrature. The runs share inputs and cannot be pooled as independent trials.

The 5 kpc radius is a generous screen for a central origin. This test does not repeat the parent’s population classifier or determine origin probabilities. The quoted age has no hard upper bound. Stellar evolution assumptions, possible rejuvenation and age–distance covariance warrant further spectroscopy and a joint fit. The result concerns one known star and leaves the population claim open.

## Credit

Alhwyn (@Alhwyn) conducted this follow-up with OpenAI Codex for code, numerical analysis and drafting. Original Skydex analysis and dynamics code by Abhi Panigrahi. Astrometry from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia-users/credits), with spectroscopy from the MMT Hypervelocity Star Survey and the studies linked above.
