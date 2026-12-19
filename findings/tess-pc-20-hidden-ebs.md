---
id: tess-pc-20-hidden-ebs
name: "TOI 4289.01"
batch_count: 20
short_description: "Twenty active TESS planet candidates showing significant secondary eclipses or odd-even mismatches in SPOC data"
claim: "Independent Box Least Squares vetting of TESS SPOC 2-minute PDCSAP light curves identifies 20 active ExoFOP-TESS Planet Candidates (PC) with 3.65 to 18.11 sigma secondary eclipses or odd-even depth asymmetries indicative of eclipsing binaries."
claim_type: new discovery
kind: eclipsing binary false-positive audit (TESS TOIs)
known_host: true
uat:
  - Eclipsing binary stars
  - Close binary stars
  - Exoplanet catalogs
moving: false
discoverer: "Chris Korhonen (@ckorhonen)"
discovered_date: "2026-12-17"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Orbital period (days)"
    y_label: "Max EB diagnostic significance (sigma, secondary or odd-even)"
    y_ref: 3.0
    series:
      - label: "19 other active TESS PC hidden EBs"
        points: [[4.733, 11.2], [1.993, 9.08], [1.7255, 8.05], [1.5961, 7.77], [5.9021, 7.01], [1.0283, 7.01], [2.1895, 6.54], [2.3244, 6.04], [2.2714, 5.82], [1.9392, 5.65], [2.7969, 5.57], [3.2693, 5.08], [1.8861, 4.99], [2.8422, 4.9], [4.3741, 4.14], [1.7919, 4.12], [4.5032, 3.85], [2.9837, 3.82], [3.5629, 3.65]]
      - label: "TOI 4289.01 (lead target, 18.11 sigma secondary)"
        points: [[2.9759, 18.11]]
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
coords:
  ra_deg: 121.188359
  dec_deg: -82.065763
  epoch_mjd: null
identifiers:
  - "TOI 4289.01"
  - "TIC 278540265"
summary_rows:
  - label: "Sample"
    value: "20 active ExoFOP-TESS PCs"
    dim: "Periods 1.03 to 5.90 d, SPOC 2-min PDCSAP"
  - label: "Lead target TOI 4289.01"
    value: "18.11 sigma secondary eclipse (2,238 ppm)"
    dim: "P = 2.9759 d, odd-even 3.46 sigma, spec = 0"
  - label: "Diagnostics (>= 3 sigma)"
    value: "16 secondary eclipses, 7 odd-even mismatches"
    dim: "Range 3.65 to 18.11 sigma (3 show both)"
  - label: "Public ExoFOP audit"
    value: "20/20 live PC, zero public EB/secondary notes"
    dim: "Audited 2026-12-16 to 2026-12-17"
reproduce:
  command: "python3 findings/code/tess-pc-20-hidden-ebs/reproduce.py"
  files:
    - path: findings/code/tess-pc-20-hidden-ebs/catalog.csv
      label: "All 20 TOIs: coordinates, sectors, periods, depths, secondary/odd-even/centroid SNRs"
    - path: findings/code/tess-pc-20-hidden-ebs/reproduce.py
      label: "Verifies sample counts, ranges, and diagnostic thresholds from catalog.csv"
  repo: "https://doi.org/10.57967/hf/12508"
  data_inputs: "NASA MAST TESS SPOC 2-minute PDCSAP light curves and live ExoFOP-TESS JSON/observing notes (audited 2026-12-16 to 2026-12-17)"
credit:
  observed_by: "NASA TESS Mission (SPOC 2-minute cadence)"
  measured_by: "Chris Korhonen (ORCID 0009-0005-5840-6649)"
  found_by: "Chris Korhonen (Project Tyche, using tyche-space/tyche-1 DOI 10.57967/hf/12508)"
data:
  survey: "NASA TESS"
  release: "TESS SPOC 2-minute PDCSAP light curves (Sectors 78-109); ExoFOP-TESS public catalog"
  usage_rules: "Public MAST TESS photometry and public ExoFOP-TESS metadata"
known_check:
  date: "2026-12-17"
  sources:
    - "ExoFOP-TESS live JSON API (disp_tfop, disp_tess, tois.notes, spectroscopy/imaging/time-series counts)"
    - "ExoFOP-TESS public Observing Notes and 23 public TFOPWG SG1 .txt reports"
    - "NASA Exoplanet Archive TOI table"
  result: "All 20 targets carried live PC dispositions on ExoFOP-TESS at audit time with zero public EB, SB2, NEB, secondary-eclipse, or odd-even notes. Three targets (TOI 3068.01, TOI 3124.01, TOI 4230.01) carried generic QLP V-shaped caution tags only."
reported_to: "not yet (ExoFOP-TESS community notes staged for review)"
---

## Plain-language summary
We audited active NASA TESS planet candidates using higher-cadence 2-minute spacecraft photometry and found 20 systems that behave like eclipsing binary stars rather than planets. Flagging these false positives openly helps ground-based follow-up observers avoid spending telescope time on stellar binaries.

## Introduction
Many TESS Objects of Interest (TOIs) originally detected in faint-star Quick-Look Pipeline (QLP) searches remain listed as active Planet Candidates (`PC`) on ExoFOP-TESS even after newer 2-minute SPOC light curves become available. Systematic secondary-eclipse and odd-even depth vetting on SPOC photometry can rapidly retire hidden eclipsing binaries before expensive radial-velocity or high-resolution imaging follow-up is scheduled.

## Methods
We blindly screened disjoint batches of active TESS `PC`s with SPOC 2-minute PDCSAP light curves using `tyche-space/tyche-1` to generate Box Least Squares (`astropy.timeseries.BoxLeastSquares`, weighted by flux uncertainty) vetting scripts, followed by an independent Python re-measurement of primary depth, phase-0.5 secondary eclipse depth, odd-even transit depth difference, and in-transit centroid shift. Only targets whose blind period matched the catalogued TOI period and whose secondary-eclipse or odd-even diagnostic exceeded 3.2 sigma were retained; non-harmonic detections (such as TOI 5491.01) were excluded. Every survivor was audited live against ExoFOP-TESS JSON metadata, public Observing Notes, and public SG1 `.txt` reports on 2026-12-16 and 2026-12-17.

## Results
Twenty active `PC`s (orbital periods 1.03 to 5.90 days, TESS Sectors 78-109) show strong eclipsing-binary signatures ranging from 3.65 to 18.11 sigma (`catalog.csv`). Lead target TOI 4289.01 (TIC 278540265, Sector 94, P = 2.9759 d) exhibits an 18.11 sigma phase-0.5 secondary eclipse (2,238 ppm) alongside a 3.46 sigma odd-even depth mismatch, with zero public spectroscopy files on ExoFOP. Other high-significance catches include TOI 3107.01 (11.20 sigma secondary), TOI 3079.01 (9.08 sigma secondary, zero follow-up files of any kind), and TOI 4208.01 (8.05 sigma odd-even mismatch, indicating a true period of 3.451 d).

## Discussion
ExoFOP-TESS restricts internal TFOPWG subgroup (SG1/SG2/SG4) notes to authenticated members, so some targets may have private vetting activity not visible in the public API. Three targets (TOI 3068.01, TOI 3124.01, and TOI 4230.01) already carried generic QLP V-shaped notes without secondary-eclipse or odd-even confirmation, and a few deep secondary eclipses (such as TOI 4162.01 at 4.14 sigma) could alternatively reflect a low-mass brown-dwarf or grazing companion. Posting these SPOC diagnostics to ExoFOP-TESS and checking private TFOPWG SG1/SG2 records or single-epoch reconnaissance spectra is the decisive next step to formally retire them as `FP`/`EB`.
