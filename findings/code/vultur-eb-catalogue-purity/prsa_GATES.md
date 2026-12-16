# Prša EB purity/localisation audit — FROZEN GATES (2026-12-14, before sampling)

Catalogue: Prša et al. 2022 TESS EB catalogue (J/ApJS/258/16),
local copy prsa2022.csv (J/ApJS/258/16), 4,584 rows / 4,578 unique TIC.
Role: control catalogue — the known-EB list used to validate the
Kostov/IJspeert purity audits. This audit measures the control itself
through the identical machinery, so its credible/localised rates are
the ceiling those audits should be read against.

Population: unique TIC with 0 < Per <= 12 d (BLS grid ceiling;
389 Per>12 d + 2 Per-missing excluded and stated, not sampled).
Strata: Morph {<0.3, 0.3-0.6, 0.6-0.8, >0.8} x Per {<3 d, >=3 d}
= 8 cells; 25 random/cell, seed 20261214 (197 sampled; >0.8|>=3d cell population is 22, taken whole — amendment at sampling, before any outcome).
QLP one sector (first listed), flatten 201/2, blind BLS P 0.25-12 d,
20,000 log grid, durations 0.03/0.06/0.12/0.2 d — identical to
kostov_purity / ijspeert_purity. No catalogue period used in detection.
Credible eclipse: depth >1,000 ppm AND >3x phase-control max AND
>5x depth error AND >=10 in-eclipse points (identical gate).
Period recovery (reported, not a gate): BLS period within 1% of
catalogue Per, or within 1% of Per/2 or 2*Per (alias).
Catalogue stack: VSX + ASAS-SN II/366 cones 21" + shuffle (+1 deg RA)
VSX control, identical to ijspeert_purity.
PSF: ALL credible rows (no subsampling), cloud TESSCut 5x5
difference-image Gaussian PSF, <=3 sectors, median offset;
clean = offset <0.35 px and amp SNR >=2.5. Negative control:
same targets at t0+0.25P.
Purity = credible fraction per stratum, Wilson 95% CI,
population-weighted overall. Localised purity = purity x PSF-clean
fraction among credible. PSF-clean is a lower bound on on-target.
Novelty: live Skydex tree + open PRs checked for prsa/purity entries.
Nothing submitted/pushed/contacted.
