---
parent: "gaia-dr4-309743008344194816"
id: "tess-eclipsing-inner-binary-triple"
title: "TESS eclipses place a 0.356-day binary in the unseen companion; system is a hierarchical triple"
kind: "correction"
author: "Bryan Rush, Epic Sky (@epicsky0)"
date: "2026-12-14"
summary: "TESS shows 0.3557-d eclipses on this Gaia source, timed in antiphase with the 1728-d Gaia orbit. The \"dark\" companion is a ~1.7 Msun eclipsing star pair, so the neutron-star claim is withdrawn."
repo: "https://doi.org/10.5281/zenodo.25200002"
plot: {"mode": "timeseries", "x_label": "Time (BTJD)", "y_label": "Eclipse-time shift (s)", "series": [{"label": "TESS eclipse-time shifts (Sectors 17, 57, 84)", "color": "#1d4ed8", "style": "points", "points": [[1768.65, 595.0], [1782.8, 522.3], [2858.22, -87.1], [2874.27, -44.2], [3591.45, 27.2], [3605.38, 38.3]]}]}
evidence: [{"label": "Data checked", "value": "TESS SPOC light curves and TESScut images, Sectors 17, 57, 84 (2019-2024); Gaia DR4 epoch RVs and source flags; GAMS triage"}, {"label": "Inner binary", "value": "P = 0.355733 d, eclipse depths 1.8% and 1.6% (TIC 16881254)"}, {"label": "Source location", "value": "PSF fit assigns eclipse flux to the Gaia source in all 3 sectors (2.0-2.1% depth); neighbours consistent with zero"}, {"label": "Eclipse timing", "value": "A = -0.576 +/- 0.035 of luminous-star light-travel prediction; luminous star as eclipser excluded (chi2 = 6994)"}, {"label": "Gaia flag", "value": "g_photometry_origin = vari_eclipsing_binary; GAMS P_TR = 0.99998 (MS pair allowed)"}]
---

## Findings
- TESS shows an eclipsing binary with P = 0.355733 d (primary 1.8%, secondary 1.6%) in Sectors 17, 57 and 84.
- A multi-star PSF fit of TESScut difference images puts the eclipse flux on this Gaia source; the only plausible neighbour (T = 13.64, 58") would need an 11% eclipse and shows 0.1-0.2%.
- Eclipse times shift with the 1728-day Gaia orbit in antiphase with the luminous star (A = -0.576 +/- 0.035; A = +1 excluded at chi2 = 6994, A = 0 at chi2 = 943), placing the eclipsing pair in the companion.
- The system is a hierarchical triple: an F/G subgiant orbiting a ~1.7 Msun pair, plausibly two ~0.85 Msun K dwarfs supplying ~7-8% of the light.
- The darkness ratio r = 1.05 +/- 0.08 is explained by blending of the pair's broad lines into the RVS spectrum, which damps the measured K1. The RVS template fit is poor (gof 10.9; template Teff 6750 K vs GSP-Phot 5940 K).
- Caveat: the timing amplitude is below the expected -0.90, and with three epochs a steady period change fits nearly as well (chi2 = 12.9).
- Gaia DR4 already classifies the source as an eclipsing binary; this was missed in our v1/v2 notes. The neutron-star interpretation is withdrawn in Zenodo v3 (doi:10.5281/zenodo.25200002).
- Test: high-resolution spectra at inner-orbit quadrature should show broad K-star lines moving by about +/-150 km/s.
