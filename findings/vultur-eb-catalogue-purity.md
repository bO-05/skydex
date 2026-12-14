---
id: vultur-eb-catalogue-purity
name: "EB catalogue purity, eight lists: Kostov 0.019, IJspeert 0.176, Gaia ECL 0.111, OGLE 0.189, Kepler 0.384, Chen 0.500 blend-risk, VSX 0.534, ASAS-SN 0.829 localised (Project VULTUR)"
short_description: "Eight EB lists, localised purity 0.02 to 0.83; Chen blend-risk, not PSF"
claim: "Stratified purity audit of Kostov et al. 2025 unvetted list (872,720) and IJspeert et al. 2024 OBAF EB catalogue (69,057) under one frozen credible-eclipse gate and identical PSF localisation. Population-weighted signal purity: Kostov 0.575, IJspeert 0.609 (controls 0.84/0.83). PSF-clean among credible: Kostov 8/131 all credible tested, median offset 1.50 px, validated controls 17/42; IJspeert 20/60 subsample, offset-flag median 0.98 px, Prsa controls 8/12. Population-weighted localised purity raw 0.019 Kostov vs 0.176 IJspeert; control-corrected about 0.044 vs 0.41 using the stratified Prsa PSF-clean ceiling 40/94 (see calibration panel; earlier 8/12 small-subset correction superseded). ASAS-SN EA/EB/EW panel (149,805 eligible, 360 sampled, amended period-known gate disclosed): signal purity 0.866, localised 0.829 population-weighted, PSF-clean 229/251, Prsa controls 17/23. VSX EA/EB/EW panel (149,068 auditable MagMax<=16, 360 sampled, morphology-aware period-known gate rerun, same gate as ASAS-SN panel): signal purity 0.907, localised 0.534 population-weighted, PSF-clean 60/90 period-agree tested, ROT control credible 12/45, Prsa control 20/29 credible and 3/10 PSF-clean (weak calibration, stated). Attribution purity, not signal purity, is the failure, and it is catalogue-dependent. PSF-clean is a lower bound; do not quote 0.019 without the corrected value and method limits. Gaia DR4 ECL panel (vari_classifier_result Ovr best_class=ECL, 3,568,981; G<=16 auditable about 400k, 300 sampled, same frozen gate): signal purity 0.412 population-weighted, localised 0.111; prob_ecl barely stratifies below 0.99 (0.32/0.32/0.35, >=0.99 0.49), PSF-clean 19/80, Prsa control 24/30 credible and 6/8 PSF-clean, SOLARLIKE control credible 12/44 localising 0/12, phase-shift 0/40 clean. Gate-leakage control prob_ecl>=0.9 not ECL-best (100 sampled G<=16): named-other purity 0.14 (6/42, population 8,523), null-best purity 0.68 (32/47, population 1,078,543, bright auditable tail only about 7,438, do not extrapolate to faint bulk), PSF-clean 13/38, phase-shift 0/38 clean; bright leakage adds about 3-4% to headline counts. Prsa calibration panel (control catalogue itself, 4,187 Per at most 12 d, 197 sampled Morph x period strata, identical frozen gate): population-weighted credible 0.544, localised 0.215, blind BLS period recovered 163/196 measurable including 43/47 Morph>0.8 contact systems, yet credible 0/47 at Morph>0.8 because the phase-control rule rejects contact light curves by construction; PSF-clean 40/94, median offset 0.50 px, phase-shift clean 6/94. The stratified PSF-clean ceiling is 43%, not the 67% small bright subset, so IJspeert credible localising at 33% is 0.78x control and its corrected localised purity is about 0.41, while Kostov at 6% remains an order of magnitude below control and corrected about 0.044. OGLE bulge panel (Soszynski et al. 2016 J/AcA/66/405, 425,193 ECL; auditable Porb 0.25-12 d and Imag at most 16 is 24,117, 5.7% bright tail, 300 sampled Type x Imag, period-anchored gate primary, disclosed fractional-flux extraction amendment): population-weighted signal purity 0.317, localised 0.189, PSF-clean 117/158 credible median offset 0.17 px, Prsa control 21/30 credible and 17/21 PSF-clean, phase-shift clean 11/158; bright Imag under 14 signal 0.79 localised 0.61, faint NC Imag 15-16 bulk (53% of auditable) purity 0.16 localised 0.06, median dilution about 1% of aperture flux. This is TESS-recoverability in crowded bulge fields, not OGLE truth at 0.26 arcsec pixels; blind-gate credible eclipses in bulge apertures usually are not the catalogue system (31/122 period-matched, contact 0/42). Chen ZTF panel (Chen et al. 2020 J/ApJS/249/18, EA 49,943 + EW 369,707 = 419,650, no EB type served; sampling frame 415,848 with rmag, 160 sampled Type x rmag plus 20 SR controls; same-survey later-release fold test at catalogue period, disclosed merged-oid amendment after frozen-literal run): population-weighted signal purity 0.815, blend-risk-clean purity 0.500, credible 131/159 measurable (EA 65/79, EW 66/80), SR control 1/20, frozen-literal signal 0.571 dominated by oid fragmentation. Localisation here is Gaia neighbour blend-risk (no capable neighbour within 5 arcsec, nearest Gaia source within 2 arcsec; capable neighbour 36/160), NOT TESS pixel PSF localisation, so 0.500 is not like-for-like with the PSF-clean localised purities above and must not be ranked against them without that caveat. Faint EW rmag over 18 bulk (40% of catalogue) signal 0.80, blend-risk-clean 0.30, capable neighbour 11/20. VSX 160/160 (Chen ingested, not independent), ASAS-SN 52/160, Gaia DR3 EB 126/160, shuffle 0/160 each; duplicates 0 within 2 arcsec in full population. Kepler panel (Kirk et al. 2016 Villanova Kepler EB Catalogue, 2,920 listed / 2,907 unique KIC; auditable 0.25-12 d morph>=0 population 2,057, 189 sampled morph x period, one long-cadence quarter, blind BLS, identical frozen gate): population-weighted signal purity 0.411, localised 0.384, credible 78/188 measurable, blind BLS period recovered 179/188 including 48/50 morph>0.8 contact systems yet credible 1/50 at morph>0.8 and 6/39 at 0.6-0.8 vs 32/50 morph<0.3 and 39/50 at 0.3-0.6, same contact-rejection by construction as Prsa panel. TPF difference-image localisation clean 70/77 credible tested, median offset 0.16 px, phase-shift clean 13/77 (secondary/ellipsoidal leakage in genuine EBs, stated). Space-photometry control: where the gate recovers a Kepler EB it localises on target, unlike Kostov credible localising 6% and IJspeert 33% in TESS pixels."
claim_type: measurement (catalogue audit)
status: candidate
kind: eclipsing binary catalogue purity audit
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 126
  survey: auto
  blink_surveys: []
  scale_label: null
  cutouts:
    - src: findings/assets/vultur-eb-catalogue-purity/purity_by_stratum.png
      label: "Signal purity vs localised purity by stratum, both catalogues"
    - src: findings/assets/vultur-eb-catalogue-purity/psf_offsets.png
      label: "PSF offset distributions, catalogue credible vs known-EB controls"
    - src: findings/assets/vultur-eb-catalogue-purity/asassn_purity_by_stratum.png
      label: "ASAS-SN signal vs localised purity by type and probability stratum"
    - src: findings/assets/vultur-eb-catalogue-purity/vsx_purity_by_stratum.png
      label: "VSX signal vs localised purity by type and MagMax stratum"
    - src: findings/assets/vultur-eb-catalogue-purity/gaia_purity_by_stratum.png
      label: "Gaia DR4 ECL signal vs localised purity by prob_ecl, plus gate-leakage control"
    - src: findings/assets/vultur-eb-catalogue-purity/prsa_purity_by_morph.png
      label: "Prsa control catalogue credible vs localised fraction by Morph"
    - src: findings/assets/vultur-eb-catalogue-purity/ogle_purity_by_stratum.png
      label: "OGLE bulge signal vs localised purity by type and Imag, auditable subset"
    - src: findings/assets/vultur-eb-catalogue-purity/chen_purity_by_stratum.png
      label: "Chen ZTF signal vs blend-risk-clean purity by type and rmag (Gaia neighbour, not PSF)"
    - src: findings/assets/vultur-eb-catalogue-purity/kepler_purity_by_morph.png
      label: "Kepler signal vs localised purity by morph and period, TPF localisation"
  figure: findings/assets/vultur-eb-catalogue-purity/purity_by_stratum.png
  figure_caption: "Signal purity near 0.6 in both lists; localised purity collapses for Kostov"
coords:
  ra_deg: 159.766646
  dec_deg: -34.723945
  epoch_mjd: null
identifiers: ["TIC 54041318"]
summary_rows:
  - label: Kostov signal purity
    value: "0.575 population-weighted, 131/261 measurable credible, validated control 42/50"
  - label: IJspeert signal purity
    value: "0.609 population-weighted, 198/300 credible, Prsa control 25/30"
  - label: Kostov PSF
    value: "8/131 clean, 112 offset-flag, median offset 1.50 px; validated 17/42 clean"
  - label: IJspeert PSF
    value: "20/60 clean, 38 offset-flag; Prsa control 8/12 clean"
  - label: Localised purity raw
    value: "Kostov 0.019, IJspeert 0.176; control-corrected about 0.044 vs 0.41 at Prsa ceiling 40/94"
  - label: Phase-shift control
    value: "Kostov +0.25P clean 3/131 unvetted, 1/42 validated"
  - label: ASAS-SN signal purity
    value: "0.866 population-weighted, 251/298 measurable amended-credible, Prsa control 23/30"
  - label: ASAS-SN PSF
    value: "229/251 clean, 20 offset-flag, median offset 0.109 px; Prsa control 17/23 clean"
  - label: ASAS-SN localised purity
    value: "0.829 population-weighted measurable-basis; phase-shift clean 20/251"
  - label: VSX signal purity
    value: "0.907 population-weighted morphology gate, 300/327 measurable credible, ROT control 12/45"
  - label: VSX PSF
    value: "60/90 clean period-agree tested, 30 offset-flag; Prsa control 3/10 clean, ROT 0/10"
  - label: VSX localised purity
    value: "0.534 population-weighted auditable MagMax<=16; phase-shift clean 11/40"
  - label: Gaia ECL signal purity
    value: "0.412 population-weighted G<=16 auditable about 400k, 94/254 measurable credible"
  - label: Gaia ECL PSF
    value: "19/80 clean, median offset 0.99 px; Prsa 6/8 clean, SOLARLIKE 0/12, shift 0/40"
  - label: Gaia ECL localised purity
    value: "0.111 population-weighted G<=16; prob_ecl uncalibrated below 0.99"
  - label: Gaia gate-leakage control
    value: "prob>=0.9 not ECL-best: named-other 0.14 (6/42), null-best 0.68 (32/47 bright tail), PSF 13/38, shift 0/38"
  - label: Prsa calibration panel
    value: "4,187 Per<=12d, 197 sampled, credible 0.544 weighted, localised 0.215; period recovered 163/196"
  - label: Prsa PSF ceiling
    value: "40/94 clean, 54 offset-flag, median offset 0.50 px; phase-shift clean 6/94; Morph>0.8 credible 0/47"
  - label: OGLE signal purity
    value: "0.317 population-weighted auditable 24,117 (5.7% of 425,193 ECL), 158/298 measurable period-anchored credible"
  - label: OGLE PSF
    value: "117/158 clean, 40 offset-flag, median offset 0.17 px; Prsa control 17/21 clean; phase-shift clean 11/158"
  - label: OGLE localised purity
    value: "0.189 population-weighted auditable subset; bright Imag<14 0.61, faint NC 15-16 bulk 0.06; TESS-recoverability, not OGLE truth"
  - label: OGLE blind gate
    value: "122/298 blind credible but only 31/122 period-matched, contact 0/42; blind eclipse in bulge aperture usually not the catalogue system"
  - label: Chen signal purity
    value: "0.815 population-weighted frame 415,848 of 419,650, 131/159 measurable credible, SR control 1/20, frozen-literal 0.571"
  - label: Chen blend-risk-clean purity
    value: "0.500 population-weighted, 99/159; Gaia neighbour blend-risk, NOT PSF localisation, not like-for-like with PSF panels"
  - label: Chen neighbours and catalogue
    value: "Capable Gaia neighbour 36/160 within 5 arcsec; VSX 160/160 ingested, ASAS-SN 52/160, Gaia DR3 EB 126/160, shuffle 0/160"
  - label: Kepler signal purity
    value: "0.411 population-weighted auditable 2,057 (0.25-12d, morph>=0), 78/188 measurable credible, period recovered 179/188"
  - label: Kepler TPF localisation
    value: "70/77 clean, median offset 0.16 px; phase-shift clean 13/77 (secondary/ellipsoidal leakage, stated)"
  - label: Kepler localised purity
    value: "0.384 population-weighted; morph>0.8 credible 1/50 despite period recovery 48/50, gate rejects contact systems by construction"
viewer_data: {}
reproduce:
  command: "python3 findings/code/vultur-eb-catalogue-purity/reproduce.py"
  files:
    - path: findings/code/vultur-eb-catalogue-purity/combined_table_19.csv
      label: "Combined 19-row stratum table, both catalogues plus controls"
    - path: findings/code/vultur-eb-catalogue-purity/kostov_ledger_350.csv
      label: "Kostov ledger 300 sampled + 50 validated controls"
    - path: findings/code/vultur-eb-catalogue-purity/ijspeert_ledger_330.csv
      label: "IJspeert ledger 300 sampled + 30 Prsa controls"
    - path: findings/code/vultur-eb-catalogue-purity/kostov_psf_173.csv
      label: "Kostov PSF all 131 credible + 42 validated"
    - path: findings/code/vultur-eb-catalogue-purity/kostov_psf_shift_173.csv
      label: "Kostov phase-shift negative control 173"
    - path: findings/code/vultur-eb-catalogue-purity/ijspeert_psf_72.csv
      label: "IJspeert PSF 60 credible subsample + 12 controls"
    - path: findings/code/vultur-eb-catalogue-purity/kostov_table.csv
      label: "Kostov stratum table with Wilson intervals"
    - path: findings/code/vultur-eb-catalogue-purity/ijspeert_table.csv
      label: "IJspeert stratum table with Wilson intervals"
    - path: findings/code/vultur-eb-catalogue-purity/GATES.md
      label: "Frozen PSF gates written before the Kostov PSF run"
    - path: findings/code/vultur-eb-catalogue-purity/reproduce.py
      label: "Recount all panel headlines from ledgers (consolidated per-panel scripts)"
    - path: findings/code/vultur-eb-catalogue-purity/kostov_audit.py
      label: "Kostov sampling and BLS gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/ijspeert_audit.py
      label: "IJspeert sampling and BLS gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/kostov_psf_sandbox.py
      label: "Kostov PSF localisation (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/ijspeert_psf_sandbox.py
      label: "IJspeert PSF localisation (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/combined_analyse.py
      label: "Combined table builder (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/kostov_population.json
      label: "Kostov population by stratum"
    - path: findings/code/vultur-eb-catalogue-purity/ijspeert_population.json
      label: "IJspeert population by stratum"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_ledger_390.csv
      label: "ASAS-SN ledger 360 sampled + 30 Prsa controls"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_table.csv
      label: "ASAS-SN stratum table"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_psf_274.csv
      label: "ASAS-SN PSF 251 credible + 23 controls"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_psf_shift_274.csv
      label: "ASAS-SN phase-shift negative control 274"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_GATES.md
      label: "ASAS-SN frozen gates plus disclosed amendment"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_audit.py
      label: "ASAS-SN sampling and BLS gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_period_gate2.py
      label: "ASAS-SN amended period-known gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_psf_sandbox.py
      label: "ASAS-SN PSF localisation (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_analyse.py
      label: "ASAS-SN table builder (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_population.json
      label: "ASAS-SN population by stratum"
    - path: findings/code/vultur-eb-catalogue-purity/asassn_injection.csv
      label: "ASAS-SN injection into variable LCs (not sensitivity)"
    - path: findings/code/vultur-eb-catalogue-purity/vsx_ledger_440.csv
      label: "VSX ledger 360 sampled + 50 ROT + 30 Prsa controls, morphology gate columns"
    - path: findings/code/vultur-eb-catalogue-purity/vsx_table.csv
      label: "VSX morphology-gate stratum table"
    - path: findings/code/vultur-eb-catalogue-purity/vsx_psf_150.csv
      label: "VSX PSF 90 EB + 20 controls + 40 phase-shift"
    - path: findings/code/vultur-eb-catalogue-purity/vsx_GATES.md
      label: "VSX frozen gates plus morphology-gate amendment"
    - path: findings/code/vultur-eb-catalogue-purity/vsx_audit.py
      label: "VSX sampling and BLS gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/vsx_morphology_gate.py
      label: "VSX morphology-aware period-known gate rerun (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/vsx_psf_sandbox.py
      label: "VSX PSF localisation (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/vsx_population.json
      label: "VSX auditable population by stratum"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_ledger_380.csv
      label: "Gaia ECL ledger 300 sampled + 30 Prsa + 50 SOLARLIKE controls"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_table.csv
      label: "Gaia ECL stratum table"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_psf_140.csv
      label: "Gaia PSF 80 ECL + controls + phase-shift"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_GATES.md
      label: "Gaia frozen gates"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_audit.py
      label: "Gaia sampling and BLS gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_psf_sandbox.py
      label: "Gaia PSF localisation (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_population.json
      label: "Gaia auditable population by prob bin"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_leakage_ledger_100.csv
      label: "Gate-leakage ledger 50 named-other + 50 null-best"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_leakage_table.csv
      label: "Gate-leakage stratum table"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_leakage_GATES.md
      label: "Gate-leakage frozen gates"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_leakage_best_class.csv
      label: "Gate-leakage best_class breakdown"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_leakage_population.json
      label: "Gate-leakage populations"
    - path: findings/code/vultur-eb-catalogue-purity/gaia_leakage_audit.py
      label: "Gate-leakage audit (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_ledger_197.csv
      label: "Prsa calibration ledger 197 sampled"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_table.csv
      label: "Prsa Morph x period stratum table"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_psf_94.csv
      label: "Prsa PSF all 94 credible"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_psf_shift_94.csv
      label: "Prsa phase-shift negative control 94"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_GATES.md
      label: "Prsa frozen gates"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_audit.py
      label: "Prsa sampling (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_analyse.py
      label: "Prsa ledger/table builder (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_bls_sandbox.py
      label: "Prsa blind BLS gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_psf_sandbox.py
      label: "Prsa PSF localisation (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/prsa_population.json
      label: "Prsa population by stratum"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_ledger_330.csv
      label: "OGLE ledger 300 sampled + 30 Prsa controls"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_table.csv
      label: "OGLE stratum table with Wilson intervals"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_psf_179.csv
      label: "OGLE PSF 158 credible + 21 controls"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_psf_shift_179.csv
      label: "OGLE phase-shift negative control 179"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_GATES.md
      label: "OGLE frozen gates plus disclosed extraction amendment"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_audit.py
      label: "OGLE sampling and catalogue stack (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_analyse.py
      label: "OGLE ledger/table builder (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_period_gate2.py
      label: "OGLE period-anchored gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_bls_sandbox.py
      label: "OGLE blind BLS gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_psf_sandbox.py
      label: "OGLE PSF localisation (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_population.json
      label: "OGLE auditable population by stratum"
    - path: findings/code/vultur-eb-catalogue-purity/ogle_injection.csv
      label: "OGLE injection recovery by depth"
    - path: findings/code/vultur-eb-catalogue-purity/chen_ledger_180.csv
      label: "Chen ledger 160 sampled + 20 SR controls, frozen and merged-oid gate columns"
    - path: findings/code/vultur-eb-catalogue-purity/chen_table.csv
      label: "Chen stratum table with Wilson intervals"
    - path: findings/code/vultur-eb-catalogue-purity/chen_GATES.md
      label: "Chen frozen gates plus disclosed merged-oid amendment"
    - path: findings/code/vultur-eb-catalogue-purity/chen_analyse.py
      label: "Chen ledger/table builder (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/chen_catalogue_cones.py
      label: "Chen catalogue cones and Gaia neighbours (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/chen_duplicates.py
      label: "Chen full-population duplicate audit (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/chen_lc_fold.py
      label: "Chen ZTF fold gate, frozen nearest-oid (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/chen_lc_fold_sensitivity.py
      label: "Chen merged-oid sensitivity rerun (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/chen_sample.py
      label: "Chen stratified sampling (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/chen_population.json
      label: "Chen sampling-frame population by stratum"
    - path: findings/code/vultur-eb-catalogue-purity/kepler_ledger_189.csv
      label: "Kepler ledger 189 sampled, BLS gate and TPF localisation columns"
    - path: findings/code/vultur-eb-catalogue-purity/kepler_table.csv
      label: "Kepler morph x period stratum table with population"
    - path: findings/code/vultur-eb-catalogue-purity/kepler_GATES.md
      label: "Kepler frozen gates plus disclosed localisation amendment"
    - path: findings/code/vultur-eb-catalogue-purity/kepler_bls_sandbox.py
      label: "Kepler blind BLS gate (scrubbed)"
    - path: findings/code/vultur-eb-catalogue-purity/kepler_tpf_sandbox.py
      label: "Kepler TPF difference-image localisation (scrubbed)"
  repo: null
  data_inputs: "Gaia DR4 vari_classifier_result Ovr + vari_eclipsing_binary, VSX B/vsx/vsx, ASAS-SN II/366, Kostov et al. 2025 J/ApJS/279/50 table2/table3, IJspeert et al. 2024 J/A+A/691/A242/obaf-eb1, TESS QLP light curves, TESSCut cutouts, VSX, ASAS-SN II/366, Prsa et al. 2022 J/ApJS/258/16 (calibration panel), OGLE Soszynski et al. 2016 J/AcA/66/405 ecl+ident, Chen et al. 2020 J/ApJS/249/18 table2, ZTF DR light curves via IRSA, Gaia DR3 source and vari_eclipsing_binary, Kirk et al. 2016 Villanova Kepler EB Catalogue J/AJ/151/68, Kepler long-cadence PDCSAP and TPFs"
credit:
  observed_by: "TESS QLP and TESSCut"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Gilang Adam (Project VULTUR)"
data:
  survey: "TESS QLP + TESSCut"
  release: "QLP all sectors sampled, TESSCut 5x5"
  usage_rules: "public"
known_check:
  date: "2026-12-14"
  sources: ["VSX 21 arcsec with shuffle control", "ASAS-SN II/366 21 arcsec", "Prsa 2022 exact TIC", "IJspeert bulk 21 arcsec for Kostov sample", "Skydex live tree and open PR titles"]
  result: "Live novelty 2026-12-14 main c93259c086e0: slug vultur-eb-catalogue-purity and filename:kepler-purity code search 0, open PRs kepler+purity 0, only purity PR is Roman TDE classifier; earlier panels likewise clean (Kostov/IJspeert/Gaia-ECL/VSX/ASAS-SN/Prsa/OGLE/Chen). Recheck at submission hour."
reported_to: "not yet"
---

## Evidence

Two published eclipsing-binary lists were audited the same way.
Kostov et al. 2025 table2 lists 872,720 unvetted eclipse-like
targets with no score or period; strata are Tmag, 50 sampled per
stratum, 50 validated table3 EBs as controls. IJspeert et al. 2024
lists 69,057 OBAF EB candidates with score 1-6 and no period;
strata are score by Tmag, 25 sampled per cell, 30 Prsa-overlap
known EBs as controls. One frozen credible-eclipse gate for both:
BLS depth over 1,000 ppm, over 3x phase-control maximum, over 5x
depth error, at least 10 in-eclipse points. Shuffle-position
catalogue controls run for both.

Signal purity is similar. Kostov population-weighted 0.575
(131 credible of 261 measurable sampled; 39/300 unmeasurable,
concentrated faint; bright stratum Tmag at most 10 only 0.20,
mid strata 0.46-0.69, faint bulk Tmag 14-15 at 0.55). IJspeert
0.609 (198/300; by score 0.49, 0.71, 0.71, 0.73). Controls pass
the same gate at 0.84 and 0.83, so the gate measures real
eclipses and the lists hold real signals at about 60% purity.

Localisation separates them. Identical PSF machinery (TESSCut
5x5, first up to 3 sectors, median difference image, Gaussian fit,
clean = offset under 0.35 px and amplitude SNR at least 2.5):
Kostov all 131 credible tested, 8 clean, 112 offset-flag, 7
inconclusive, 4 no-result, median offset 1.50 px; validated
controls 17/42 clean, median 0.50 px. The Tmag 14-15 stratum that
dominates the Kostov population localises 0/18. IJspeert 60
credible subsample (5 per cell), 20 clean, 38 offset-flag with
median offset 0.98 px among offset-flagged, 2 inconclusive;
Prsa controls 8/12 clean. Population-weighted localised purity
raw: Kostov 0.019, IJspeert 0.176. Correcting by the stratified Prsa
control clean rate (40/94, calibration panel below) gives about
0.044 and 0.41; the earlier 8/12 small-subset correction for
IJspeert (about 0.26) is superseded. The eclipse usually sits
on a neighbour, not the named star, catastrophically so for
Kostov's faint neural-network list.

Phase-shift negative control for Kostov (same 173 targets at
t0+0.25P): 3/131 unvetted and 1/42 validated clean, so a few of
the 8 clean verdicts could be false localisations. Shifted images
also mostly offset-flag, consistent with real displaced
variability. The offset-flag majority is not explained by the
control.

ASAS-SN panel, the positive control catalogue. EA/EB/EW types,
149,805 eligible at period 0.25-12 d, strata type by classification
probability, 40 sampled per cell plus 30 Prsa controls. The frozen
identical gate failed mechanically for EB/EW (phase control includes
the secondary; fixed durations exceed half the short EW period), so
headline uses a disclosed amended period-known gate; frozen counts
stay in the ledger. Measurable 298/360 (62 unmeasurable, faint-biased,
so purity is measurable-basis). Amended credible 251/298; population-
weighted signal purity 0.866, localised purity 0.829. PSF all
credible: 229/251 clean, 20 offset-flag, median offset 0.109 px;
Prsa controls 17/23 clean. Phase-shift clean 20/251, some expected
for broad EW eclipses overlapping the shifted window. A ground-based
period-known catalogue survives TESS plus PSF localisation; attribution
failure is a property of the faint candidate lists, not EB catalogues
in general. Do not quote 0.829 without measurable-basis, amended-gate
and unmeasurable-fraction caveats.


VSX panel, the curated-catalogue control. EA/EB/EW types, auditable
subset period 0.25-12 d and MagMax at most 16 (149,068; faint bulk
unmeasured, MagMax band heterogeneous), strata type by MagMax, 40
sampled per cell plus 50 VSX ROT and 30 Prsa controls. The frozen
identical gate is morphology-invalid for EB/EW (secondary inside the
phase control, NaN depths at duration at least 0.4 period; frozen
pop-weighted 0.33 is a gate artifact, in the ledger, not VSX
purity). Headline uses the morphology-aware period-known gate rerun,
identical to the ASAS-SN amended gate: TESSCut aperture phase scan
at catalogue period aliases, duration fractions 0.04/0.08/0.16,
shuffle-period depth control. Measurable 327/360, credible 300;
population-weighted signal purity 0.907 (EA 97/108, EB 97/108,
EW 106/111 measurable), ROT control 12/45, Prsa control 20/29.
PSF subset was selected on period-agree rows before the rerun:
60/90 clean, 30 offset-flag; localised purity 0.534
population-weighted. Phase-shift clean 11/40, mostly EB/EW where
continuous variation differences at quadrature; EA shift-clean 1/15
is the clean null. Prsa PSF calibration this run is weak (3/10,
small n), so VSX localised purity is a lower bound with noisy
calibration. Human curation beats the machine lists on attribution
and still loses about half to blends or centroid displacement at
TESS pixel scale; ASAS-SN localises higher (0.829) on its eligible
population. Do not quote 0.534 without auditable-subset,
morphology-gate and weak-calibration caveats.

Gaia DR4 ECL panel, the classifier-label test. vari_classifier_result
Ovr best_class=ECL lists 3,568,981 sources; auditable subset G at
most 16 is about 11% (about 400k, median G about 18.7, faint bulk
unmeasured, do not extrapolate). 75 sampled per prob_ecl bin plus
30 Prsa and 50 SOLARLIKE controls, identical frozen gate. Measurable
254/300, credible 94; population-weighted signal purity 0.412,
localised purity 0.111. prob_ecl barely stratifies below 0.99
(0.32, 0.32, 0.35) and only the top bin rises to 0.49. PSF-clean
19/80, median offset 0.99 px against Prsa control 0.25 px and 6/8
clean; SOLARLIKE controls pass credible 12/44 and localise 0/12;
phase-shift 0/40 clean. Only 53/300 sampled sit in
vari_eclipsing_binary and that subset is not purer by this gate.
Gate-leakage control, prob_ecl at least 0.9 but best class not ECL:
named-other population is only 8,523, sampled purity 0.14 (6/42,
mostly ELL, 49/50 in vari_eclipsing_binary); null-best population
1,078,543, sampled purity 0.68 (32/47) and PSF-clean 11/32, but
the G at most 16 auditable tail is only about 7,438 sources, so
bright leakage adds roughly 3% signal and 4% localised counts to
the ECL-best headline and says nothing about the faint 1.08M bulk.
Null-best sampled are 0/50 in vari_eclipsing_binary despite 32
credible. Phase-shift leakage control 0/38 clean. The ECL gate
both admits mostly neighbour eclipses and excludes a bright
null-best tail that is purer per source; the label is not
calibrated purity at any prob_ecl below 0.99.


Prsa calibration panel, the control catalogue measured itself.
Prsa et al. 2022 lists 4,584 rows / 4,578 unique TIC; auditable
population period at most 12 d is 4,187 (389 longer-period and
2 period-missing excluded, stated), strata Morph by period,
197 sampled, identical frozen gate, catalogue period never used
in detection. Measurable 196/197, credible 94; population-
weighted credible 0.544, localised 0.215. By Morph credible:
under 0.3: 37/49, 0.3-0.6: 39/50, 0.6-0.8: 18/50, over 0.8:
0/47. The catalogue is not impure: blind BLS recovers the
catalogue period (exact or half-period alias) in 163/196
measurable, including 43/47 contact systems. The gate rejects
them anyway; among non-credible period-matched rows with a
measured depth, median phase-control depth is 0.93x the primary
depth, so the over-3x phase-control rule fails by construction
for contact and ellipsoidal light curves. Credible purity
through this gate is a detached-EB measurement, and any list
rich in contact systems scores low regardless of true purity.
PSF on all 94 credible: 40 clean, 54 offset-flag, median offset
0.50 px; phase-shift clean 6/94. That 43% clean rate is the
localisation ceiling for the frozen-gate panels. IJspeert
credible localising at 33% is 0.78x that ceiling, not half of
it; Kostov at 6% remains an order of magnitude below. The
attribution conclusion survives with the corrected numbers:
Kostov corrected localised purity about 0.044, IJspeert about
0.41. Offset-flag here also records that some Prsa entries may
themselves be blends; that is part of what the calibration
measures, not a defect in the control.

OGLE bulge panel, the crowded-field ground-based catalogue.
Soszynski et al. 2016 lists 425,193 ECL systems toward the
Galactic bulge (25,405 ellipsoidal excluded); auditable subset
period 0.25-12 d and Imag at most 16 is 24,117 systems, 5.7%
and the bright tail, strata contact/non-contact by Imag, 50
sampled per cell plus 30 Prsa controls. Two gates predeclared:
blind identical gate and period-anchored primary (catalogue-period
scan, shuffle-period depth control). One disclosed amendment:
frozen ring-background extraction left 100/300 OGLE rows
unmeasurable in crowded fields against 0/30 controls, so
fractional-flux extraction (depth relative to total aperture
flux, dilution included) was rerun on all 330 rows; measurable
298/300. Period-anchored credible 158/298; population-weighted
signal purity 0.317, localised purity 0.189. The faint bulk
drives it: non-contact Imag 15-16 alone is 53% of the auditable
population at purity 0.16, localised 0.06. Bright end is a
different catalogue: Imag under 14 purity 0.79, localised 0.61.
Median measured depth falls to about 1,100 ppm in the faint
strata, at the 1,000 ppm gate floor; median dilution against
OGLE intrinsic depth is of order 1% of aperture flux, the named
star is a small fraction of what TESS sees. PSF on all credible:
117/158 clean, 40 offset-flag, median offset 0.17 px, against
Prsa controls 17/21 clean at 0.09 px; phase-shift clean 11/158.
Where a signal is recovered at the catalogue period,
localisation is near control level; recovery is the wall.
Blind gate warning: 122/298 blind-credible, population-weighted
0.51, but only 31/122 match the catalogue period and contact
systems match 0/42; in bulge fields a blind credible eclipse in
the aperture is usually not the catalogue system. VSX cone
matching carries no information here (300/300 within 21 arcsec,
shuffle positions 158/300). Injection period recovery 28% at
0.3% depth, 69% at 1%, 94% at 3%. Read this panel as
TESS-recoverability of OGLE systems at 21 arcsec pixels, not
OGLE purity at 0.26 arcsec pixels; the faint 94% of the
catalogue is unmeasured and would score worse in TESS, which
says nothing about OGLE itself. Do not quote 0.189 without
auditable-subset, crowding/dilution and extraction-amendment
caveats.

Chen ZTF panel, the ground-based contrast catalogue, with a
different localisation layer stated up front. Chen et al. 2020
lists 419,650 EBs (EA 49,943, EW 369,707, no EB type served);
sampling frame 415,848 rows with rmag, strata type by rmag,
20 sampled per cell plus 20 SR negative controls. Purity test
is a fold of later-release ZTF r-band light curves at the
catalogue period and epoch: same survey, later release, so
reproducibility rather than independent discovery data. The
frozen nearest-oid gate scored population-weighted 0.571,
dominated by ZTF oid fragmentation (46/180 nearest oids under
100 epochs while a same-source fragment within 5 arcsec had
at least 100); the disclosed amendment merges oids within
1 arcsec, identical gate otherwise, and the SR control rate
is unchanged at 1/20 under both versions. Amended headline:
credible 131/159 measurable (EA 65/79, EW 66/80),
population-weighted signal purity 0.815. Failures are shallow,
not noise: 24/28 under 0.08 mag folded depth, median failure
depth 0.056 mag against 0.225 credible; fixed phase-width
windows dilute narrow EA eclipses, so EA purity is a lower
bound. Localisation is Gaia neighbour blend-risk, not pixel
PSF: blend-risk-clean means credible, no capable Gaia
neighbour within 5 arcsec (G at most nearest-source G plus 2),
and nearest Gaia source within 2 arcsec (median separation
0.09 arcsec, max 0.63). Blend-risk-clean 99/159,
population-weighted 0.500. That number answers a different
question from the PSF-clean panels: it flags where a neighbour
could produce the eclipse, it does not measure where the
eclipse centroid sits, and a capable neighbour does not prove
the neighbour is the EB. Do not rank 0.500 against Kostov
0.019 or ASAS-SN 0.829 as like-for-like localisation; the
honest reading is that signal purity stays high (0.815) in a
ground-based period-known catalogue and blend risk, not signal
absence, is what falls at faint magnitudes. Faint EW rmag over
18 is 40% of the catalogue at signal 0.80 and blend-risk-clean
0.30, capable neighbour 11/20. Catalogue stack: VSX 160/160
within 5 arcsec with period agreement, which is ingestion,
not independent confirmation; ASAS-SN 52/160; Gaia DR3
vari_eclipsing_binary 126/160; shuffle-position control
0/160 for all three. Duplicates in the full population:
0 entries within 2 arcsec (minimum nearest-neighbour
separation 2.505 arcsec), 182/419,650 within 5 arcsec with no
duplicate period signature, so blend risk comes from non-Chen
neighbours. No injection run; completeness not claimed.

Kepler panel, the space-photometry control catalogue. Kirk et al.
2016 Villanova Kepler EB Catalogue lists 2,920 systems (2,907
unique KIC scraped live); auditable population period 0.25-12 d
and morph at least 0 is 2,057, strata morph by period, 25 sampled
per cell (small cell taken whole), 189 sampled, one Kepler
long-cadence quarter per star, blind BLS, identical frozen gate,
catalogue period never used in detection. Measurable 188/189,
credible 78; population-weighted signal purity 0.411, localised
purity 0.384. The gate, not the catalogue, is the limit: blind
BLS recovers the catalogue period (exact or half/double alias) in
179/188 measurable (period-shuffle floor 1.9%), including 48/50
morph over 0.8 contact systems, yet credible is 1/50 at morph
over 0.8 and 6/39 at 0.6-0.8, against 32/50 morph under 0.3 and
39/50 at 0.3-0.6. Same contact-rejection by construction as the
Prsa calibration panel: credible purity through this gate is a
detached-EB measurement in every panel. Localisation by TPF
difference image against the WCS target pixel (disclosed
amendment in kepler_GATES.md: catalogue-epoch first pass
discarded for epoch drift): 70/77 credible tested clean (offset
under 0.5 px, difference SNR at least 5), median offset 0.16 px,
1 credible row without a target WCS excluded. Phase-shift
control clean 13/77, secondary and ellipsoidal signal at
quadrature in genuine EBs, stated; it is not a false-clean floor
like the TESS panels. Where the identical gate recovers a Kepler
EB, it localises on target 91% of the time, against Kostov
credible localising 6% and IJspeert 33% in TESS pixels and the
Prsa TESS ceiling 43%: attribution collapse is a property of the
faint TESS candidate lists and their pixel scale, not of EB
catalogues or the gate alone. Caveats: one quarter against a
4-year catalogue baseline, long-cadence smearing at short
period, morph strata dominate population weighting (morph over
0.8 under 3 d alone is 574/2,057), localisation clean fraction
rests on 77 rows.

## Controls and limits

PSF-clean is a lower bound on on-target fraction. Control clean
rates are 40.5% (Kostov validated, faint and crowded) and 43%
(stratified Prsa calibration, 40/94; the 67% bright-subset rate
is superseded), so method sensitivity is limited and raw
localised purity understates truth; the control-corrected
values (about 0.044 Kostov, 0.41 IJspeert) are the quotable pair.
Small per-panel Prsa subsets (ASAS-SN 17/23, VSX 3/10, Gaia 6/8)
are noisy calibration, stated per panel, not ceilings. Gaussian template
is not the TESS PRF, cutouts are 5x5, offsets are median of up to
3 sectors, and BLS period and t0 come from one sector, so some
periods are aliases. Offset-flag does not prove the named star is
not an EB; it proves the measured eclipse centroid is displaced.
IJspeert PSF is a 5-per-cell subsample, coarser than Kostov
all-credible. Kostov purity is measurable-basis; sampled-basis
values are lower in the faint strata if unmeasurable means impure,
which is not established. No clean completeness claim: injection
into variable light curves did not measure it, and quiet-host
injection is still owed for completeness wording, not for the
purity headline. Catalogue-known fractions (VSX, ASAS-SN, Prsa)
are in the ledgers with shuffle controls. Chen localisation
is Gaia blend-risk only, with no PSF measurement, and its
fold test is same-survey reproducibility under a disclosed
merged-oid amendment; both limits travel with its 0.500. Kepler
localisation is TPF difference-image centroid against the WCS
target pixel at 4 arcsec pixels, not the TESS PSF fit; its
phase-shift clean rate includes genuine secondary/ellipsoidal
signal. Novelty recheck at
submission hour; Skydex main moves hourly.
