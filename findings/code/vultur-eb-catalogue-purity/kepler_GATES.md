# Kepler EB purity/localisation audit — FROZEN GATES (2026-12-14, before sampling)

Catalogue: Kirk et al. 2016, Villanova Kepler Eclipsing Binary
Catalogue (J/AJ/151/68), fetched live from VizieR.
Role: eighth panel in EB-catalogue purity series (Kostov, IJspeert,
Gaia ECL, OGLE, Chen, VSX, ASAS-SN + Prsa calibration). Kepler is
the space-photometry control: curated catalogue, 4-yr baseline,
4-arcsec pixels. Question: does blind recovery + pixel localisation
hold at control level, unlike TESS candidate lists?

Population: catalogue rows with 0.25 <= Per <= 12 d and morph>=0 (BLS grid,
identical to prior panels); excluded rows stated, not sampled.
Strata: morph {<0.3, 0.3-0.6, 0.6-0.8, >0.8} x Per {<3 d, >=3 d}
= 8 cells; 25 random/cell, seed 20261214 (small cells taken whole,
amendment at sampling before outcomes).
Light curve: Kepler long-cadence PDCSAP, one quarter (first
available >=Q2), flatten, blind BLS P 0.25-12 d, durations
0.03/0.06/0.12/0.2 d. No catalogue period in detection.
Credible eclipse: depth >1,000 ppm AND >3x phase-control max AND
>5x depth error AND >=10 in-eclipse points (identical gate).
Period recovery (reported, not gate): BLS P within 1% of catalogue
Per or Per/2 or 2Per.
Localisation: Kepler TPF same quarter; difference image
(out-of-eclipse median - in-eclipse median at catalogue ephemeris);
flux-weighted centroid offset from target pixel position;
clean = offset <0.5 px AND difference SNR >=5. Negative control:
same at phase +0.25. Applied to credible rows.
Controls: phase-shift localisation; period-shuffle BLS recovery
(catalogue periods permuted) as false-recovery floor.
Purity = credible fraction/stratum, Wilson 95% CI, population-
weighted. Localised purity = purity x clean fraction among credible.
Novelty: live Skydex tree + open PRs for kepler/purity entries.
Nothing submitted/pushed/contacted.

AMENDMENT (localisation, after first TPF pass, before headline):
catalogue bjd0 phase gave diff SNR ~0 for many rows (epoch/ETV
drift); localisation rerun at BLS period/t0, target pixel from TPF
WCS. First-pass numbers discarded, not in ledger.
