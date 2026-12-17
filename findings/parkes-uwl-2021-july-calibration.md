---
id: parkes-uwl-2021-july-calibration
name: "Parkes UWL calibration, 1–5 July 2021"
short_description: "A sharp drop in one radio calibration band across eight observing projects"
claim: "Candidate instrumental or processing anomaly in Parkes UWL calibration data. The median normalized cross-product response at 1344–1472 MHz was 1.19% of the neighboring bands in 49 consecutive sampled scans, versus 99.88% in 21 comparison scans."
claim_type: "instrumental anomaly"
kind: "Radio polarimetry calibration"
uat: ["Calibration", "Radio telescopes", "Pulsars"]
moving: false
discoverer: "Alhwyn (@Alhwyn)"
discovered_date: "2026-12-15"
viewer: data-plot
identifiers: ["uwl_210702_175952.cf", "uwl_210702_225730.cf"]
summary_rows:
  - label: "Affected band"
    value: "1344–1472 MHz"
  - label: "Low scans"
    value: "49 of 70"
  - label: "Median response"
    value: "1.19%"
    dim: "relative to adjacent bands"
viewer_data:
  plot:
    mode: scatter
    x_label: "Days since 30 June 2021 00:00 UTC"
    y_label: "Relative switched response (%)"
    series:
      - label: "UWL block 5 relative to blocks 4 and 6"
        points: [[0.058507,103.0202],[0.061632,91.9482],[0.063021,96.8006],[0.069271,99.3887],[0.441146,99.5327],[0.447511,99.6222],[0.452603,99.975],[0.599132,99.7803],[0.602257,99.7462],[1.244618,0.7487],[1.922743,1.3406],[1.929572,1.1903],[1.93316,0.7024],[1.937326,1.0041],[1.941146,0.7073],[1.944965,1.0257],[1.949132,0.702],[1.953761,1.162],[2.045197,3.1573],[2.055382,2.9105],[2.294965,0.8682],[2.46545,0.8212],[2.750636,1.4259],[2.806539,1.1113],[2.855035,1.2588],[2.903993,1.172],[2.957349,1.2233],[3.006076,0.6954],[3.009896,1.0346],[3.013715,0.6302],[3.017882,1.0121],[3.021701,0.6746],[3.027373,1.2958],[3.038252,1.1741],[3.087442,1.1663],[3.136632,1.3097],[3.18397,1.1273],[3.232465,1.3456],[3.279919,1.2358],[3.296354,0.8349],[3.466492,0.7879],[4.053067,2.9741],[4.054802,1.2482],[4.056539,2.8589],[4.058275,1.2774],[4.060127,2.5075],[4.061863,1.2933],[4.066377,1.3789],[4.157812,1.1963],[4.16383,1.3215],[4.255728,1.2677],[4.296354,0.7927],[4.668923,1.1896],[4.671701,1.1098],[5.152951,0.7741],[5.208159,2.1446],[5.486862,2.279],[5.492419,2.0485],[6.189756,99.8303],[6.198784,99.9079],[6.606829,100.0294],[6.610301,100.2605],[6.918924,99.9794],[6.923784,99.9451],[7.031075,99.8822],[12.097048,99.6531],[12.91603,104.4056],[13.519849,100.0601],[13.859433,99.8167],[14.931655,100.1487]]
reproduce:
  command: "python3 findings/code/parkes-uwl-2021-july-calibration/check.py"
  files:
    - path: findings/code/parkes-uwl-2021-july-calibration/check.py
      label: "Recompute classifications and summary statistics"
    - path: findings/code/parkes-uwl-2021-july-calibration/scans.csv
      label: "Measurements, subintegration indices, CSIRO links and digests"
    - path: findings/code/parkes-uwl-2021-july-calibration/archive.py
      label: "Optional reconstruction from PSRFITS byte ranges"
    - path: findings/code/parkes-uwl-2021-july-calibration/CREDITS.md
      label: "Attribution and methods for the 14 CSIRO collections"
  data_inputs: "CSIRO DAP raw UWL CAL files listed by DOI and filename in scans.csv. Append --archive pair or --archive all to download selected byte ranges with NumPy and Astropy."
credit:
  observed_by: "Parkes/Murriyang observing teams, CSIRO. Individual credits in CREDITS.md."
  measured_by: "Alhwyn with OpenAI Codex"
  found_by: "Alhwyn (@Alhwyn) with OpenAI Codex"
data:
  survey: "CSIRO Parkes Ultra-Wideband Low (UWL)"
  release: "Parkes raw calibration archives, 2021APRS semester, 14 collections"
  usage_rules: "Derived from CSIRO 2021 data under CC BY 4.0. Source DOIs and author credits included."
known_check:
  date: "2026-12-16"
  sources: ["Skydex findings and PRs", "Hobbs et al. (arXiv:1911.00656)", "PPTA DR3 (arXiv:2306.16230)", "Parkes calibration literature (arXiv:2407.20015)"]
  result: "No matching date-and-band report located in the public sources checked. Observatory logs have not been reviewed. Prior recognition is unknown. The claim concerns local calibration, so sky-coordinate crossmatching does not apply."
reported_to: "not yet"
---

## Plain-language summary

A test signal generated at Parkes showed an unusually weak correlation between two polarization channels in one frequency band. The drop appears in 49 consecutive sampled scans across eight observing projects.

## Introduction

Unusual polarization near 1440 MHz in July 2 observations of PSR J1909−3744 and PSR J0437−4715 prompted a check of their preceding calibration scans. Both lie within a single 128 MHz processing band of the [UWL receiver, Table 1](https://arxiv.org/pdf/1911.00656#page=9).

## Methods

I measured the middle subintegration of each of 70 public switched calibration scans from June 30 to July 14, 2021. For each 1 MHz channel, I divided the quadrature amplitude of the two cross products at the switching frequency by the geometric mean of the two feed power amplitudes. I compared the median for block 5 (1344–1472 MHz) with the mean of the medians for blocks 4 and 6, flagging ratios below 20%.

## Results

The first and last low scans began at 05:51 UTC on July 1 and 11:48 UTC on July 5. The surrounding sampled scans on June 30 and July 6 were normal. A separate on/off estimator reproduced all 70 classifications.

| Sample | Median relative response | Interquartile range |
|---|---:|---:|
| 49 low scans | 1.19% | 0.87–1.32% |
| 21 comparison scans | 99.88% | 99.65–100.03% |

On July 2, the calibration scans preceding [J1909−3744](https://data.csiro.au/dap/ws/v2/collections/51570/data/58898416) and [J0437−4715](https://data.csiro.au/dap/ws/v2/collections/51570/data/58898433) gave 1.43% and 1.22%, respectively. Both feed powers showed the switch in these samples.

## Discussion

The local signal favors an instrumental or processing explanation. Intermittent sampling leaves the exact duration uncertain, and a short final subintegration of the J1909−3744 scan gave a higher ratio. An independent reduction of all subintegrations and comparison with receiver and backend logs could establish whether this was a known issue and which science products need review.
