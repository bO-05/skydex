---
id: gaia-gc-ejecta-count-test-preregistered
name: "Pre-Registered Gaia Count Test of Globular-Cluster Ejecta Predictions"
short_description: "Blinded power gate stops GC ejecta count test: expected Z0 <= 0.09, sentinel archive"
claim: "A pre-registered blinded count test of two published predictions for stars ejected from Milky Way globular clusters (Cabrera & Rodriguez 2023, Arm C; Evans et al. 2025, Arm E) closes without opening any signal count: for the roughly 130 predicted Arm C stars the model-free bound on expected significance is Z0 <= 0.09 (0.18% power at Z0 >= 3 against a 0.13% null tail), the Arm C archive withholds the most recent 500 Myr of positions and velocities behind a sentinel value, and the one testable Arm E region has 0 of 8 valid controls."
claim_type: null-result
kind: preregistered-negative-result
uat:
  - "Globular star clusters"
  - "Runaway stars"
  - "Astrostatistics"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-10-11"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
identifiers:
  - "Evans et al. 2025 (arXiv:2506.14273)"
  - "Cabrera & Rodriguez 2023 (Zenodo 7599870)"
  - "OCS Paper J v0.32 (last revised 2026-12-17), doi:10.5281/zenodo.25385969"
  - "OCS RNAAS note (last revised 2026-12-11), doi:10.5281/zenodo.25385971"
summary_rows:
  - label: Arm C (Cabrera+ 2023)
    value: "Closed"
    dim: "last 500 Myr behind a sentinel"
  - label: Arm E (Evans+ 2025)
    value: "Not run"
    dim: "NGC 7099: 0/8 valid controls"
  - label: Model-free Z0 bound
    value: "<= 0.09"
    dim: "S^2/B <= 130^2 / 2.0e6"
  - label: Power at Z0 >= 3
    value: "0.18%"
    dim: "vs 0.13% null tail"
viewer_data:
  plot:
    mode: scatter
    x_label: "Predicted Arm C signal stars S (Cabrera & Rodriguez 2023)"
    y_label: "Upper bound on expected significance Z0 (B = 2.0e6 field stars)"
    y_ref: 3.0
    series:
      - label: "Model-free bound S / sqrt(B), Paper J"
        color: "#2563eb"
        style: points
        points:
          - [130, 0.092]
reproduce:
  command: "python3 -c 'import math; print(130/math.sqrt(2.0e6))'"
  files:
    - path: findings/code/gaia-gc-ejecta-count-test-preregistered/rnaas-j.tex
      label: Concise RNAAS note summarizing registered design and negative outcomes
    - path: findings/code/gaia-gc-ejecta-count-test-preregistered/rnaas-j.bib
      label: Verified bibliography entries
    - path: findings/code/gaia-gc-ejecta-count-test-preregistered/PREREG1_REPORT.md
      label: Pre-registration power-gate report
    - path: findings/code/gaia-gc-ejecta-count-test-preregistered/SK1_REPORT.md
      label: S_k execution and sentinel-field report
  repo: "https://doi.org/10.5281/zenodo.25385969"
  data_inputs: "Cabrera & Rodriguez (2023) Zenodo record 7599870 (19.4 GB archive, checked by SHA-256/MD5); Evans et al. (2025) arXiv:2506.14273."
credit:
  observed_by: "ESA Gaia mission (design/control analysis using public published predictions)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed in source manuscript"
data:
  survey: "Gaia DR3 / DR4 (pre-registered power gate; signal un-opened)"
  release: "OCS Paper J v0.32 (2026-12-17, Zenodo doi:10.5281/zenodo.25385969) and RNAAS note (2026-12-11, Zenodo doi:10.5281/zenodo.25385971)"
  usage_rules: "No proprietary data; blinded signal-region counts were never opened."
known_check:
  date: "2026-12-18"
  sources:
    - "Skydex index (llms.txt and macrogrants/skydex main 5e781cbf, 1,517 findings, 2026-12-18)"
    - "Evans et al. 2025 (arXiv:2506.14273)"
    - "Cabrera & Rodriguez 2023 (Zenodo 7599870)"
    - "Battson 2025 MSc (near-cluster regime)"
    - "skydex.org/gaia-dr4-apogee-nsc-and-cluster-ejecta"
  result: "No prior Skydex entry testing published GC-ejecta count predictions with a blinded power gate. Related but distinct: gaia-dr4-apogee-nsc-and-cluster-ejecta (2026-12-15) traces individual 6D stars back to 165 globular clusters against a scrambled-sky null; it does not test the Cabrera & Rodriguez or Evans et al. count predictions. The entry has since gained one follow-up (not a count test). arXiv/OpenAlex/Zenodo searches to 2026-12-18 found no count test of these predictions. ADS was not queried (no API token in this session)."
reported_to: "Zenodo deposits doi:10.5281/zenodo.25385969 (Paper J) and doi:10.5281/zenodo.25385971 (RNAAS note), 2026-12-18; no journal submission recorded"
---

## Plain-language summary
Two published models predict where stars thrown out of globular clusters should sit on the sky today. A test designed and registered in advance shows that simple star counts in Gaia could not have detected either prediction, so it was stopped before any of the real counts were looked at.

## Introduction
Cabrera & Rodriguez (2023) and Evans et al. (2025) predict sky regions holding stars ejected from Milky Way globular clusters. We registered a blinded test of whether those regions hold the predicted excess over a field background estimated from rotated control regions (Arm C and Arm E respectively).

## Methods
Both arms were governed by a pre-registered power gate evaluated only on control-region counts and archive-derived template quantities; no signal-region count was ever computed. The Arm C templates come from the Cabrera & Rodriguez Zenodo record 7599870 (19.4 GB, verified by size and md5). A registered DR3-to-DR4 switch rule fired on 2026-11-15 and is recorded in Amendment A2.11 (ratified in minimal form on 2026-12-01).

## Results
Summed over clusters, the squared signal-to-background ratio for the roughly 130 predicted Arm C stars is at most 130^2 / 2.0e6 = 8.4e-3, so the expected Z0 is at most 0.09, with 0.18% power at the registered Z0 >= 3 threshold against a 0.13% null tail. The Arm C archive replaces positions and velocities with a sentinel value throughout the most recent 500 Myr that the test needs, so no cluster passes the information floor. For Arm E the template model was never implemented, and the one region testable without it (the NGC 7099 box) has 0 of 8 valid rotated controls against the 4 required.

## Discussion
Neither arm produced a verdict, and this entry claims only that count-only tests over these published credible regions cannot discriminate at Gaia DR3/DR4 depth. A DR4 run stays blocked by the registered kill rule until Gaia releases a DR4 selection-function product, and the Arm C test also needs non-sentinel phase-space exports from the simulations. Kinematic or chemical discriminants (as in individual-star traceback searches) are the more promising route. Paper J (doi:10.5281/zenodo.25385969) and the attached RNAAS note and reports carry the registered design and the archive check.

*AI assistance: archive queries, coding, citation checks and drafting were done with substantial help from large language models (Claude, Anthropic; Gemini, Google; GLM, Zhipu; DeepSeek) under the author's direction; the author takes responsibility for all claims.*
