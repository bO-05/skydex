---
id: jwst-brown-dwarf-phosphine-census
name: Phosphine (PH3) census of 93 JWST brown dwarfs
batch_count: 93
short_description: Toxic phosphine gas, a proposed biosignature, appears in just 1 of 93 cold brown dwarfs seen by JWST
claim: A uniform, pre-registered matched-filter census of 4.1-4.4 um PH3 in public JWST NIRSpec spectra of 93 brown dwarfs
  (20 programs) recovers Wolf 1130C blind and finds no other PH3 passing empirical shifted-template and CO2-only nulls (false
  alarms 0/123 controls). All 27 solar-metallicity late-T/Y dwarfs with G395H/M data are depleted >=4.6x below the full phosphorus
  budget (five Y dwarfs >=50-325x); PRISM-resolution PH3 claims lack PH3-specific empirical support.
claim_type: null-result
status: bounded null and audit
kind: brown-dwarf atmospheric chemistry
uat:
- Brown dwarfs
- Y dwarfs
- Atmospheric composition
- Biosignatures
moving: false
discoverer: Craig R. Walton (@dawnstrata) with Claude Code (Anthropic)
discovered_date: '2026-12-18'
viewer: data-plot
images:
  cutout: null
  figure: findings/assets/jwst-brown-dwarf-phosphine-census/figure.webp
  figure_caption: 'G395H residuals after removing continuum and CO2/CO/CH4/H2O/NH3: Wolf 1130C (detection) and ULAS J1316+0755
    (near-threshold), with the fitted PH3 template.'
coords:
  ra_deg: 301.327147
  dec_deg: 54.405839
  epoch_mjd: 60552.0
identifiers:
- Wolf 1130C
- ULAS J131610.28+075553.0
- JADES-GS-BD-11
- WISEPC J140518.40+553421.4
- JWST GO 2302
- JWST GO 4668
- JWST GO 2124
summary_rows:
- label: sample
  value: 93 brown dwarfs, 123 spectra, 20 JWST programs
  dim: 57 late-T/Y, 8 early-T, 28 L-dwarf negatives; PRISM, G395H, G395M x1d
- label: benchmark (blind)
  value: 'Wolf 1130C G395H: detection, z_shift 7.7'
  dim: slab VMR 2.6e-7 vs published 1.0e-7 (within frozen x3)
- label: false alarms
  value: 0/31 L dwarfs, 0/92 reversed spectra
  dim: <3.9% at 95% (scramble)
- label: depletion bound
  value: '>=4.6x (median 12x), 27 solar late-T/Y with G395H/M'
  dim: '>=50-325x in WISE 0825, 1541, 0535, 1405, 2354 (PH3 <= 6-14 ppb, calibrated)'
- label: injection
  value: G395H 50% at ~1e-7 (calibrated); PRISM 0% up to 4e-7
  dim: recovered/injected amplitude 0.96-0.98
- label: near-threshold
  value: 'ULAS J1316+0755 (sdT6.5): a = 2.33 +- 0.23, z_shift 1.9'
  dim: below frozen Tentative cut (2); follow-up candidate only
- label: trend test
  value: no significant Teff, [M/H] or log g trend
  dim: '[M/H] permutation p = 0.11 (censored regression, N = 56)'
viewer_data:
  export_pill: PH3 95% upper limits vs Teff (Wolf-1130C-calibrated)
  plot:
    mode: scatter
    x_label: Teff (K)
    y_label: log10 PH3 VMR (95% upper limit; calibrated)
    y_ref: -6.357
    series:
    - label: G395H/M upper limits (line-resolved)
      style: points
      color: '#257de0'
      points:
      - - 285.0
        - -7.303
      - - 350.0
        - -7.457
      - - 363.0
        - -8.228
      - - 371.0
        - -7.866
      - - 381.0
        - -8.029
      - - 395.0
        - -8.13
      - - 400.0
        - -7.452
      - - 400.0
        - -7.496
      - - 405.0
        - -8.168
      - - 450.0
        - -8.128
      - - 450.0
        - -7.632
      - - 450.0
        - -7.246
      - - 450.0
        - -7.293
      - - 450.0
        - -7.431
      - - 450.0
        - -7.209
      - - 600.0
        - -7.467
      - - 600.0
        - -7.534
      - - 675.0
        - -7.369
      - - 675.0
        - -7.216
      - - 677.0
        - -7.5
      - - 750.0
        - -7.49
      - - 750.0
        - -7.143
      - - 750.0
        - -7.138
      - - 815.0
        - -7.435
      - - 880.0
        - -7.34
      - - 880.0
        - -7.376
      - - 880.0
        - -7.187
      - - 880.0
        - -7.19
      - - 940.0
        - -7.053
      - - 940.0
        - -6.759
      - - 1000.0
        - -7.016
      - - 1000.0
        - -7.05
      - - 1050.0
        - -6.945
      - - 1100.0
        - -6.894
      - - 960.0
        - -7.076
      - - 1125.0
        - -7.179
      - - 1125.0
        - -7.161
      - - 1200.0
        - -7.332
      - - 1220.0
        - -7.391
      - - 1220.0
        - -7.387
      - - 1255.0
        - -6.968
      - - 1300.0
        - -7.321
    - label: PRISM-only upper limits (no PH3-specific power)
      style: points
      color: '#9dc8f7'
      points:
      - - 350.0
        - -7.424
      - - 375.0
        - -6.725
      - - 400.0
        - -6.558
      - - 415.0
        - -6.088
      - - 454.0
        - -7.431
      - - 456.0
        - -6.849
      - - 463.0
        - -7.716
      - - 481.0
        - -7.909
      - - 500.0
        - -6.551
      - - 560.0
        - -7.258
      - - 571.0
        - -7.52
      - - 590.0
        - -6.656
      - - 591.0
        - -7.2
      - - 644.0
        - -6.156
      - - 679.0
        - -6.714
      - - 762.0
        - -6.278
      - - 766.0
        - -6.19
      - - 815.0
        - -6.9
      - - 978.0
        - -6.936
      - - 1010.0
        - -6.663
      - - 1037.0
        - -6.962
    - label: Wolf 1130C detection
      style: points
      color: '#f47230'
      points:
      - - 621.0
        - -6.999
        - 0.014
reproduce:
  command: cd findings/code/jwst-brown-dwarf-phosphine-census && python3 src/run_census.py results/census_raw.csv && python3
    src/analyze.py
  files:
  - path: findings/code/jwst-brown-dwarf-phosphine-census/README.md
    label: How to rebuild
  - path: findings/code/jwst-brown-dwarf-phosphine-census/FROZEN.md
    label: Pre-registration (targets, window, statistic, thresholds) with amendments
  - path: findings/code/jwst-brown-dwarf-phosphine-census/src/ph3lib.py
    label: 'Pipeline: HITRAN slab templates, joint ln-F fit, shifted and CO2-only nulls'
  - path: findings/code/jwst-brown-dwarf-phosphine-census/src/run_census.py
    label: Census runner
  - path: findings/code/jwst-brown-dwarf-phosphine-census/src/controls_inject.py
    label: Reversed-spectrum control, CO2 stress test, PH3 injection-recovery
  - path: findings/code/jwst-brown-dwarf-phosphine-census/src/analyze.py
    label: Summary, false-alarm rates, censored trend tests
  - path: findings/code/jwst-brown-dwarf-phosphine-census/src/audit_kothari.py
    label: Audit of Kothari+2026 PH3 VMRs (post hoc)
  - path: findings/code/jwst-brown-dwarf-phosphine-census/targets.csv
    label: '93 targets: files, Teff, [M/H], log g, sources'
  - path: findings/code/jwst-brown-dwarf-phosphine-census/census_table.csv
    label: Per-object result (best grating)
  - path: findings/code/jwst-brown-dwarf-phosphine-census/census_all_gratings.csv
    label: All 123 spectra
  - path: findings/code/jwst-brown-dwarf-phosphine-census/controls.csv
    label: Control results
  - path: findings/code/jwst-brown-dwarf-phosphine-census/injection.csv
    label: Injection-recovery grid
  - path: findings/code/jwst-brown-dwarf-phosphine-census/audit_kothari.csv
    label: Kothari+2026 audit table
  repo: null
  data_inputs: 'MAST: public JWST NIRSpec stage-3 x1d (PRISM, G395H, G395M), programs listed in targets.csv; HITRAN via HAPI
    (2000-2700 cm-1).'
credit:
  observed_by: JWST programs GO/GTO 1189, 1230, 2124, 2288, 2302, 3486, 3558, 3670, 3762, 4084, 4539, 4668, 5118, 5224, 5814,
    5997, 6084, 7793, 8060, 8441 (their PIs and teams)
  measured_by: Craig R. Walton with Claude Code (Anthropic)
  found_by: Craig R. Walton with Claude Code (Anthropic)
data:
  survey: JWST NIRSpec (MAST)
  release: Public stage-3 x1d products as of 2026-12-18
  usage_rules: Public, non-embargoed MAST data
known_check:
  date: '2026-12-18'
  sources:
  - arXiv API (phosphine/PH3 x brown/T/Y dwarf, JWST; ULAS J1316+0755)
  - skydex.org/llms.txt
  - SIMBAD (CfA mirror)
  - MAST
  result: 'No uniform cross-program PH3 census found. Closest: Kothari+2026 (arXiv:2604.05104), a 22-object single-program
    retrieval (tentative PH3 in 10). No PH3 claim found for ULAS J1316+0755. Metal-poor PH3 population paper announced as
    in preparation, not yet posted.'
reported_to: not yet
---

## Plain-language summary
Phosphine is a poisonous gas that has been proposed as a sign of life on rocky planets, but it should also form without life in hydrogen-rich worlds like brown dwarfs. Checking 93 brown dwarfs observed by JWST in the same way, we find it clearly in only one, and show that in ordinary (metal-rich) cold brown dwarfs it is suppressed at least 5-300-fold, which sets a non-biological baseline for phosphine claims.

## Introduction
Equilibrium chemistry predicts ~0.1-1 ppm PH3 near 4.3 um in T and Y dwarfs, but JWST mostly sees far less; Wolf 1130C (metal-poor) is the one clean detection (Burgasser et al. 2025). Proposed sinks (NH4H2PO4 condensation, metal phosphides, oxidation) predict different trends with Teff and metallicity.

## Methods
We fitted every public NIRSpec PRISM/G395H/G395M stage-3 spectrum covering 4.1-4.4 um (93 objects, 20 programs) with a joint ln-flux model: polynomial continuum plus HITRAN slab templates for PH3, CO2, CO, CH4, H2O and NH3. Method, thresholds and controls were frozen before fitting. A detection requires 3 sigma formally, 3 sigma against 26 wavelength-shifted PH3 templates, and p <= 0.0033 against 300 CO2/CO-only simulations. Controls are 28 L dwarfs and reversed spectra; PH3 was also injected into every real spectrum.

## Results
Wolf 1130C is recovered blind (G395H, shifted-template z = 7.7; slab VMR 2.6e-7 vs published 1.0e-7) and is the only detection. Controls give 0/31 and 0/92 false alarms. Using Wolf 1130C to calibrate the slab scale (/2.56), all 27 solar-metallicity late-T/Y dwarfs with G395H/M spectra have PH3 at least 4.6x below the full-P abundance (median 12x), and five Y dwarfs at least 50-325x (<= 6-14 ppb). Injected PH3 is recovered unbiased in G395H (50% at about 1e-7), but never at PRISM resolution, where shifted templates fit the band as well (empirical error 9.8x formal). The ten PRISM-based PH3 "detections" of Kothari et al. (2026) are therefore neither confirmed nor refuted here (tension <= 2.4 sigma), and none of their five objects with independent G395H spectra shows PH3. ULAS J1316+0755 (sdT6.5) has a Wolf-1130C-like 4.31 um feature (a = 2.33 +- 0.23) but misses the frozen shifted-template cut (z = 1.9): candidate only.

## Discussion
The absolute VMR scale rests on one calibrator and a slab model (about x3 systematic). Metal-poor limits are too shallow to test the metal-phosphide sink, so the Teff/[M/H]/log g trend test is inconclusive ([M/H] permutation p = 0.11). A petitRADTRANS cross-check was not run, and time-series and most IFU data were excluded. The decisive next test is deeper G395H of ULAS J1316+0755 and other metal-poor late-T dwarfs. For biosignature use: abiotic H2 atmospheres can show PH3 anywhere from undepleted to >100x depleted, depending at least partly on bulk composition.
