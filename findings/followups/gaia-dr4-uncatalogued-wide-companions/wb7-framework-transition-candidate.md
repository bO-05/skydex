---
parent: gaia-dr4-uncatalogued-wide-companions
id: wb7-framework-transition-candidate
title: "WBC7 framework transition sweep: a new clean companion (Gaia DR4 6233808717027514624) and seven candidate-tier co-movers"
kind: follow-up
author: "Carl Zimmerman (@carlzimmermanbriar)"
date: "2026-12-17"
summary: "WBC7 searched the 10,000 lowest-acceleration remaining Chae pairs (a_N/a0 = 1-22) and found one new clean uncatalogued companion (Gaia DR4 6233808717027514624) plus seven candidate-tier uncatalogued co-movers; gravity-curve and cutout visuals attached."
coords:
  ra_deg: 238.187971
  dec_deg: -27.099061
images:
  figure: findings/followups/gaia-dr4-uncatalogued-wide-companions/assets/wb7-framework-transition-candidate/gravity_figure.jpg
  figure_caption: "A: v_rel vs projected separation with Newtonian and Zimmerman a0-line v_circ/v_esc curves (M = 1.5 Msun) and the a_N < a0 regime shaded. B: vtilde_N vs y_fw against the framework gamma(y) boost relation. Blue circles: clean uncatalogued; orange triangles: candidate tier; grey squares: flagged; black star: BD+17 3346 C."
evidence:
  - label: Clean candidate
    value: "Gaia DR4 6233808717027514624: G 18.60, 6,109 AU (39.64 arcsec), v_rel/v_esc 0.552, y_fw 7.18 (boost 1.033), RUWE 0.98, AEN 0, ipd 0, 71 transits"
  - label: Sample
    value: "10,000 remaining Chae pairs with the lowest pair-frame a_N, y_pair = 1.0-21.9 (a0 = 9.36e-11 m/s^2 canonical)"
  - label: Counts
    value: "23.6M cone rows, 35,701 cut rows, 935 reliable, 282 reliable+bound, 276 cleaned; 258 in DR4 NSS, 18 no NSS: 10 catalogued, 1 clean, 7 candidate-tier"
reproduce:
  files:
    - path: findings/followups/gaia-dr4-uncatalogued-wide-companions/code/wb7-framework-transition-candidate/wb7_new8.csv
      label: "WBC7 new uncatalogued candidates (1 clean + 7 candidate-tier) with metrics and framework columns"
    - path: findings/followups/gaia-dr4-uncatalogued-wide-companions/assets/wb7-framework-transition-candidate/cutouts.jpg
      label: "PS1 i-band (DSS2 Red south of -30 deg) 128 arcsec cutouts for the 8 new co-movers with host A/B marked"
---

## Findings
- WBC7 searched the 10,000 still-unused Chae wide-binary pairs with the lowest pair-frame Newtonian acceleration, y_pair = G(M1+M2)/(s² a0) = 1.0–21.9 (a0 = 9.36e-11 m/s² canonical), the a0-line transition regime just above the WBC4 low-acceleration sample. Counts: 23.6M cone rows, 35,701 cut rows, 935 reliable, 282 reliable+bound (273 pairs), 276 after pair-consistency cleaning; 258 are in Gaia DR4 NSS (243 linked to A/B), 18 have no NSS entry.
- One new clean uncatalogued companion: **Gaia DR4 6233808717027514624** (wb7_10-5; host pair 6233808785747677824 / 6233808824407848832, pair y_pair 17.1). G = 18.60, 39.64″ = 6,109 AU at 154.1 pc, v_rel = 0.612 km/s vs v_esc = 1.108 (ratio 0.552); framework y_fw = 7.18, boost_fw = 1.033, vtilde_fw = 0.755; RUWE 0.982, AEN 0, ipd 0, 71 transits; no DR4 NSS entry, no WDS/SUPERWIDE/Tian+2020/ER18/ER21/NESSI/Moschella/González-Payo match; SIMBAD lists it only as 2MASS J15524513-2705560 (no companion designation).
- Seven further uncatalogued co-movers fail at least one clean quality cut and are candidate tier: 1121799175148463232 (y_fw 0.44, boost 1.34, AEN 1.81), 5606020395415995520 (y 0.91, boost 1.20, RUWE 3.5, AEN 24.7), 5995216862775570432 (y 1.09, boost 1.18, RUWE 6.8), 2034967088384484352, 2947991442314729984, 3213116028284740608, and 6065138895984798208.
- The gravity figure shows all uncatalogued candidates found in WBC2–WBC7 on the Newtonian and a0-line curves and the framework γ(y) relation; the cutout montage shows the eight new co-movers with their host stars. No proper-motion decoy cones were run for WBC7 (the WBC5 decoy rate implies about 0.9 chance hits in 10,000 cones); boundness is projected and two-dimensional.
