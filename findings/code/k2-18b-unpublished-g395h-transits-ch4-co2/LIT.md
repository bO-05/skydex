# K2-18 b: literature kill-check (2026-12-18)

## Question
Has any published analysis used JWST GO 2372 visits **o005** (G395H, obs 2025-05-26, public 2026-05-26) or **o006** (G395H, obs 2025-12-09, public 2026-12-10)?

## Checks done
- **arXiv API**, all fields "K2-18", 40 most recent (2024-09 → 2026-12-03). No abstract mentions new or additional G395H transits beyond Hu+2025. The 2026 K2-18 papers are interpretive or modelling papers (2603.26474, 2603.19803, 2609.04318, 2609.34635, which explicitly does not reanalyse spectra), age work (2609.17505), and technosignature/radio work (2612.05154, 2602.09553).
- **Hu et al. 2025** (arXiv:2507.12622): four GO 2372 transits (2 × G235H, 2 × G395H) plus GO 2722. Observation dates mean the G395H pair is o007 (2024-05) and o004 (2024-12), and the G235H pair is o001/o002. o005 and o006 were taken after submission.
- **Schmidt et al. 2025** (arXiv:2501.18477): written while GO 2372 had "4 additional G395H transits, 2 pending". It predicts that the improved precision may allow CO2 detection.
- **A&A 710, A375 (2026)** (arXiv:2510.18098): NIRISS SOSS + G395H, CH4 >3σ, CO2 "weak and strongly model-dependent", ~2σ.
- **Skydex** `jwst-hst-54-planet-bvoc-refutation`: lists o006 as not yet public, and was built from NEA/Zenodo spectra, so o005 was not used.

## Verdict
No published or preprinted analysis of o005/o006 was found. **Not yet checked:** ADS full text, NEA spectra table, Zenodo, and AAS abstracts. Re-run these before any submission.

## State of the claim we are testing
- CH4: robust (~4σ) across analyses.
- CO2: Hu+2025 "conclusive"; Schmidt+2025 and the 2026 A&A paper ~2σ, configuration-dependent.
- CO: not detected.
- DMS: not supported in NIR data (≤1–3σ, model-dependent).

## Re-check 2026-12-18 (before Skydex draft)
- **arXiv:** the 12 most recent K2-18 papers. The newest relevant one, arXiv:2609.34635v3 (December 2026), is a literature review that reanalyses no spectra. None uses o005 or o006 spectra.
- **Zenodo:** the 10 most recent K2-18 records. None covers GO 2372 o005/o006 spectra.
- **NEA spectra table:** K2-18 b holds HST/WFC3, Spitzer, NIRSpec/NIRISS (Madhusudhan+2023) and MIRI (2025) entries only.
- **Skydex:** `jwst-k2-18b-nine-visit-ttv-3d-dynamics` (Jimenez Alba) uses 2372/006 (and the other JWST visits) for **transit timing only**, not spectra. `jwst-hst-54-planet-bvoc-refutation` covers the K2-18 b MIRI data. `alien-life-claims-audit-2026` lists the K2-18 b re-analysis as "in progress".
- **Not checked:** ADS full text (no API token). AAS abstracts.
