---
id: gc-radio-imbh-gas-density-provenance
name: "Gas-Density Provenance of Radio IMBH Limits in 50 Globular Clusters"
batch_count: 50
short_description: "Audit of the n=0.2 cm^-3 GC gas prior: 0/50 recomputed 95% limits fall below 1,000 Msun"
claim: "The field-standard intracluster gas density n = 0.2 cm^-3 used in radio IMBH searches across 50 Galactic globular clusters traces to four M15 millisecond-pulsar dispersion measures in Freire et al. (2001); recomputing 95th-percentile limits with per-cluster gas priors yields 0 of 50 clusters below 1,000 Msun in all headline scenarios (vs 12 of 50 printed 3-sigma point limits)."
claim_type: audit
kind: catalog-audit
uat:
  - "Intermediate-mass black holes"
  - "Globular star clusters"
  - "Intracluster medium"
  - "Radio continuum emission"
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
  - "Tremou et al. 2018 (ApJ 862, 16)"
  - "Strader et al. 2012 (ApJL 750, L27)"
  - "Freire et al. 2001 (ApJL 557, L105)"
  - "Zhang et al. 2025"
  - "OCS Paper I v0.36 (last revised 2026-12-17), doi:10.5281/zenodo.25385967"
summary_rows:
  - label: Sample size
    value: "50 clusters"
    dim: "T1=1, T2=5, T3=44"
  - label: Printed < 10^3 Msun
    value: "12 / 50"
    dim: "3-sigma point limits"
  - label: Recomputed S1 < 10^3
    value: "0 / 50"
    dim: "95th percentile, 200k draws"
  - label: Prior root
    value: "n = 0.2 cm^-3"
    dim: "M15 (4 MSPs, n_e = 0.1)"
viewer_data:
  plot:
    mode: scatter
    x_label: "log10(Tremou+ 2018 printed 3-sigma limit / Msun)"
    y_label: "log10(Recomputed 95th-percentile limit / Msun)"
    series:
      - label: "S1 recomputed (per-cluster priors, A5.1)"
        color: "#2563eb"
        style: points
        points: [[3.1644, 4.3934], [3.0253, 3.9367], [2.5911, 3.8119], [2.9956, 4.3653], [3.0453, 4.0313], [2.9031, 4.5031], [2.8692, 4.1446], [3.0531, 3.0656], [3.0682, 4.1697], [2.9912, 4.1118], [3.0453, 3.8188], [2.9823, 3.6504], [3.0128, 4.2155], [3.1206, 3.3865], [3.0755, 4.5285], [3.0755, 3.5113], [3.1271, 3.8423], [3.1553, 4.1119], [3.0374, 4.5577], [2.7559, 3.6348], [2.9494, 3.3113], [2.7559, 3.9091], [3.0607, 4.4411], [3.4757, 4.1374], [3.0253, 4.3715], [2.959, 4.7623], [3.1847, 3.1076], [3.143, 4.1288], [3.0492, 3.481], [3.017, 3.4817], [3.2095, 4.1588], [3.0086, 4.6353], [3.0969, 5.0742], [3.1139, 4.6348], [3.0, 4.3834], [3.1847, 4.625], [3.2742, 3.987], [3.0453, 4.6359], [3.1206, 5.1117], [3.0645, 4.0024], [3.248, 3.895], [2.7853, 3.495], [3.356, 4.1152], [3.1614, 4.2943], [3.143, 4.7446], [3.1818, 3.5334], [3.0899, 4.1602], [3.1903, 3.9911], [3.2601, 4.2187], [2.9638, 3.7558]]
      - label: "1:1 reference line"
        color: "#94a3b8"
        style: line
        points: [[2.5911, 2.5911], [2.7559, 2.7559], [2.7559, 2.7559], [2.7853, 2.7853], [2.8692, 2.8692], [2.9031, 2.9031], [2.9494, 2.9494], [2.959, 2.959], [2.9638, 2.9638], [2.9823, 2.9823], [2.9912, 2.9912], [2.9956, 2.9956], [3.0, 3.0], [3.0086, 3.0086], [3.0128, 3.0128], [3.017, 3.017], [3.0253, 3.0253], [3.0253, 3.0253], [3.0374, 3.0374], [3.0453, 3.0453], [3.0453, 3.0453], [3.0453, 3.0453], [3.0492, 3.0492], [3.0531, 3.0531], [3.0607, 3.0607], [3.0645, 3.0645], [3.0682, 3.0682], [3.0755, 3.0755], [3.0755, 3.0755], [3.0899, 3.0899], [3.0969, 3.0969], [3.1139, 3.1139], [3.1206, 3.1206], [3.1206, 3.1206], [3.1271, 3.1271], [3.143, 3.143], [3.143, 3.143], [3.1553, 3.1553], [3.1614, 3.1614], [3.1644, 3.1644], [3.1818, 3.1818], [3.1847, 3.1847], [3.1847, 3.1847], [3.1903, 3.1903], [3.2095, 3.2095], [3.248, 3.248], [3.2601, 3.2601], [3.2742, 3.2742], [3.356, 3.356], [3.4757, 3.4757]]
reproduce:
  command: "python3 -c \"import csv; r=[x for x in csv.DictReader(l for l in open('findings/code/gc-radio-imbh-gas-density-provenance/q2_limits.csv') if not l.startswith('#'))]; [print(s, sum(x['limit_below_1e3']=='True' for x in r if x['scenario']==s), 'of', sum(x['scenario']==s for x in r)) for s in ('S1','S2','S3','S4','T3V10')]\""
  files:
    - path: findings/code/gc-radio-imbh-gas-density-provenance/q2_limits.csv
      label: Recomputed per-cluster x scenario 95% IMBH mass limits (249 data rows)
    - path: findings/code/gc-radio-imbh-gas-density-provenance/tiers.csv
      label: Per-cluster gas-density tier assignments (T1=1, T2=5, T3=44)
    - path: findings/code/gc-radio-imbh-gas-density-provenance/recomp.py
      label: Monte Carlo recomputation script (200,000 draws/unit, seed 20261009; reference copy, needs the OCS repo layout and ingredients.json to run)
    - path: findings/code/gc-radio-imbh-gas-density-provenance/tiers.py
      label: Tier classification logic
  repo: "https://doi.org/10.5281/zenodo.25385967"
  data_inputs: "Published flux limits and distances from Tremou et al. (2018), gas priors from Abbate et al. (2018) / Wrobel et al. (2020) and Zhang et al. (2025)."
credit:
  observed_by: "Published radio/pulsar surveys (Freire+ 2001, Strader+ 2012, Tremou+ 2018, Abbate+ 2018, Zhang+ 2025)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed in source manuscript"
data:
  survey: "Literature / radio IMBH catalog audit"
  release: "OCS Paper I v0.36 (last revised 2026-12-17), Zenodo doi:10.5281/zenodo.25385967 (2026-12-18)"
  usage_rules: "Derived table from published literature values; no proprietary data."
known_check:
  date: "2026-12-18"
  sources:
    - "Skydex index (llms.txt and macrogrants/skydex main 5e781cbf, 1,517 findings, 2026-12-18)"
    - "Tremou et al. 2018 (ApJ 862, 16)"
    - "Strader et al. 2012 (ApJL 750, L27)"
    - "Freire et al. 2001 (ApJL 557, L105)"
  result: "No prior Skydex entry covering globular-cluster gas-density provenance for radio IMBH limits. arXiv, OpenAlex and Zenodo searches (2026-12-01 to 2026-12-18) returned no new work recomputing these limits. Related but distinct: ApJ doi:10.3847/1538-4357/aebf7d (2026-12-14, inverse fundamental-plane IMBH masses) does not revisit the gas prior, and the new arXiv items 2612.05975 (omega Cen orbit modelling), 2612.15652 and 2612.23485 (IMBH papers) are not gas-prior audits. ADS was not queried (no API token in this session)."
reported_to: "Zenodo deposit doi:10.5281/zenodo.25385967 (2026-12-18); no journal submission recorded"
---

## Plain-language summary
Radio searches for black holes in 50 Milky Way globular clusters all assumed the same thin central gas density, and that value traces back to four pulsars in a single cluster. Recomputing the limits with a gas range for each cluster leaves no cluster with a limit below 1,000 solar masses, against 12 in the published table.

## Introduction
A radio non-detection becomes an intermediate-mass black hole (IMBH) mass limit only through an assumed accretion rate, which scales with the gas density at the cluster centre. Tremou et al. (2018) applied n = 0.2 cm^-3 to all 50 clusters, following Strader et al. (2012).

## Methods
We traced the 0.2 cm^-3 value (n_e = 0.1 cm^-3) to four millisecond-pulsar dispersion measures in M15 (Freire et al. 2001). Each cluster then received a gas prior by tier: a measured pulsar-timing Gaussian for 47 Tuc (T1), the Zhang et al. (2025) scale for five clusters (T2), and a one-sided log-uniform prior on [T3/100, T3] below a stellar-wind ceiling for the other 44 (T3, Amendment A5.1). Every cluster-scenario cell was resampled with 200,000 Monte Carlo draws (master seed 20261009). As a reproduction check, the closed-form limits recomputed from the published fluxes and distances match the printed Tremou et al. values within 0.05 dex (largest deviations +0.0032 dex for M22 and -0.0027 dex for NGC 6397).

## Results
In the three headline scenarios (S1-S3) and in S4, which keeps the printed prior, 0 of 50 clusters have a recomputed 95th-percentile limit below 1,000 Msun, against 12 of 50 printed 3-sigma limits. The printed values are point evaluations at the assumed density, not percentiles of a marginalised distribution. The narrower [T3/10, T3] variant leaves M15 alone below the threshold, at 537 Msun. Per-cluster rows for all 249 cells are in `q2_limits.csv`.

## Discussion
This is a statement about priors, not a new measurement: the limits rise because the central gas density is uncertain by up to two decades in most clusters, and the T3 ceilings are themselves assumptions. The 47 Tuc gas fit that anchors T1 is not plotted here. Direct gas measurements (pulsar dispersion-measure gradients) for more of the 44 T3 clusters are the decisive next step. The full paper (Paper I v0.36) is public on Zenodo (doi:10.5281/zenodo.25385967); the attached tables and scripts are the per-cluster record.

*AI assistance: archive queries, coding, citation checks and drafting were done with substantial help from large language models (Claude, Anthropic; Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
