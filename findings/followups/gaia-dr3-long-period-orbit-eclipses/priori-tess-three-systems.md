---
parent: gaia-dr3-long-period-orbit-eclipses
id: priori-tess-three-systems
title: TESS follow-up on three systems from the long-period Gaia survey
kind: follow-up
author: "Jack Wallner (@4Jackle4), with TESS analysis by Diego Priori"
date: "2026-12-14"
summary: "Diego Priori’s TESS analysis favors the target over a flagged neighbor in one system, disfavors an exact seasonal alias in another, and corroborates an earlier tentative secondary eclipse."
images:
  figure: findings/followups/gaia-dr3-long-period-orbit-eclipses/assets/priori-tess-three-systems/TIC-285767040-source.png
  figure_caption: "TESS difference-image centroid comparisons for TIC 285767040. Across 21 comparisons in nine sectors, the missing light is closer to the target than to the flagged 21.6″ neighbor. Figure: Diego Priori (CC BY 4.0)."
reproduce:
  files:
    - path: findings/followups/gaia-dr3-long-period-orbit-eclipses/code/priori-tess-three-systems/distanze.csv
      label: "Centroid comparison table (Diego Priori, CC BY 4.0)"
---

Diego Priori checked three systems from the [long-period Gaia survey, v2](https://doi.org/10.5281/zenodo.24985641) using NASA TESS data. These results supplement the survey; the original catalog entries and holds are unchanged.

- **TIC 285767040 / Gaia DR3 2167754897207402112.** The catalog put this system on hold in part because a nearby star could be responsible for the eclipses. Across 21 TESS difference-image comparisons in nine sectors, the missing light was consistently closer to the target: the largest target offset was 0.15 pixel, and the smallest offset from the flagged 21.6″ neighbor was about 0.90 pixel. The primary and secondary timings give a period of 20.84785 days. The images disfavor that particular neighbor but cannot exclude a closer unresolved blend.
- **TIC 141479140 / Gaia DR3 4647964924278939008.** Fitting 27 TESS primary and secondary eclipse times gives 61.09378 days with 2.57 minutes RMS scatter. Fixing the period at exactly one sixth of a Julian year (60.875 days), while still allowing each sequence its own epoch, raises the scatter to 3.19 days. This disfavors that exact alias in the TESS timings, without resolving the ground-survey hold. The [earlier TESS-SPOC pipeline fit](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast%3AHLSP%2Ftess-spoc%2Fs0056-s0069%2Ftarget%2F0000%2F0001%2F4147%2F9140%2Fhlsp_tess-spoc_tess_phot_0000000141479140-s0056-s0069_tess_v1_dvr.xml) already recovered a matching 61.09389-day signal; Priori’s contribution is the separate timing analysis of both eclipse sequences.
- **TIC 307035723 / Gaia DR3 5269363472725019008 / UCAC4 094-013693.** Ten TESS secondary minima place the second eclipse at phase 0.58877, consistent with the catalog’s tentative 0.58868. A fit to the earlier timings predicted four later minima within 4.7 minutes in a retrospective check. This corroborates the secondary eclipse on a binary the survey already classified.

Analysis credit: Diego Priori, with OpenAI Codex used for calculations, archive checks, and preparation of the analysis materials. Data: NASA TESS, [MIT Quick-Look Pipeline](https://archive.stsci.edu/hlsp/qlp), [MAST TESSCut](https://mast.stsci.edu/tesscut/), and ESA Gaia/DPAC.

Centroid figure and comparison table: Diego Priori (@blackrenard), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
