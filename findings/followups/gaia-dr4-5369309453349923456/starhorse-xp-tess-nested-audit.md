---
parent: gaia-dr4-5369309453349923456
id: starhorse-xp-tess-nested-audit
title: "Independent raw Gaia XP, 4.1-yr TESS FFI, and StarHorse nested-sampling audit (SURVIVES)"
kind: follow-up
author: "daghotur (@daghotur)"
date: "2026-12-15"
summary: "Independent audit confirms dark mass-gap companion via raw Gaia DR3 XP (-25.5% to -47.4% UV deficit vs 20 twins), flat 4.1-yr TESS FFI (15,761 pts, max LS 0.029), and nested sampling (M2=2.39 [>=2.07] at StarHorse M1=1.02; 2.91 [>=2.53] at DPAC M1=1.48)."
reproduce:
  command: "python3 findings/followups/gaia-dr4-5369309453349923456/code/starhorse-xp-tess-nested-audit/verify_audit.py"
  files:
    - path: findings/followups/gaia-dr4-5369309453349923456/code/starhorse-xp-tess-nested-audit/verify_audit.py
      label: "Pure-stdlib audit verifier (raw XP blue deficit vs positive control #2, TESS PSD flatness, M2(M1) grid, 2027.8 RV trough)"
    - path: findings/followups/gaia-dr4-5369309453349923456/code/starhorse-xp-tess-nested-audit/xp_ratio_vs_twins.csv
      label: "Raw continuous Gaia DR3 XP flux ratio (336-1020 nm) vs 20 matched single-giant twins + positive control #2"
    - path: findings/followups/gaia-dr4-5369309453349923456/code/starhorse-xp-tess-nested-audit/m1_mass_grid.csv
      label: "Calibrated nested-sampling M2(M1) posterior grid across M1 = 0.8-2.6 M☉"
    - path: findings/followups/gaia-dr4-5369309453349923456/code/starhorse-xp-tess-nested-audit/ephemeris_2026_2029.csv
      label: "2026.5-2029.0 RV & angular separation ephemeris (StarHorse M1=1.02, DPAC M1=1.48, and DPAC nss_tbo)"
    - path: findings/followups/gaia-dr4-5369309453349923456/code/starhorse-xp-tess-nested-audit/tess_psd_3uhz.csv
      label: "Binned Lomb-Scargle PSD of stitched 4.1-yr TESS FFI (S10+S37+S64, 15,761 cadences)"
    - path: findings/followups/gaia-dr4-5369309453349923456/code/starhorse-xp-tess-nested-audit/audit_summary.json
      label: "Complete audit JSON summary including GALEX dust sensitivity up to E(B-V) = 0.336"
  data_inputs: "ESA Gaia DR4 EPOCH_ASTROMETRY & RVS (142 AL + 73 RVS); Gaia DR3 continuous XP spectra (336-1020 nm) & StarHorse DR3; TESS FFI Sectors 10, 37, 64 (MAST); GALEX AIS."
plot:
  mode: spectrum
  title: "Raw Gaia DR3 XP flux ratio vs 20 single-giant twins (target vs hidden-A7V control)"
  x_label: "Wavelength (nm)"
  y_label: "F_target / F_twin_median"
  y_ref: 1.0
  legend_pos: top-right
  series:
    - label: "5369309453349923456 vs 20 twins (-47% @ 380 nm)"
      color: "#1d4ed8"
      style: line
      points:
          - [336.0000, 0.8319]
          - [342.0000, 0.7180]
          - [348.0000, 0.7739]
          - [354.0000, 0.7179]
          - [360.0000, 0.5816]
          - [366.0000, 0.7845]
          - [372.0000, 0.6679]
          - [378.0000, 0.5235]
          - [384.0000, 0.4491]
          - [390.0000, 0.6144]
          - [396.0000, 0.7065]
          - [402.0000, 0.8066]
          - [408.0000, 0.7761]
          - [414.0000, 0.7095]
          - [420.0000, 0.6901]
          - [426.0000, 0.8671]
          - [432.0000, 0.9507]
          - [438.0000, 0.9267]
          - [444.0000, 0.9471]
          - [450.0000, 0.9652]
          - [456.0000, 0.9943]
          - [462.0000, 0.9844]
          - [468.0000, 0.9581]
          - [474.0000, 0.9946]
          - [480.0000, 1.0092]
          - [486.0000, 1.0001]
          - [492.0000, 0.9991]
          - [498.0000, 0.9936]
          - [504.0000, 0.9772]
          - [510.0000, 0.9414]
          - [516.0000, 0.9381]
          - [522.0000, 0.9609]
          - [528.0000, 0.9873]
          - [534.0000, 1.0018]
          - [540.0000, 1.0025]
          - [546.0000, 1.0091]
          - [552.0000, 1.0049]
          - [558.0000, 1.0067]
          - [564.0000, 1.0081]
          - [570.0000, 1.0071]
          - [576.0000, 1.0156]
          - [582.0000, 1.0280]
          - [588.0000, 1.0351]
          - [594.0000, 1.0353]
          - [600.0000, 1.0331]
          - [606.0000, 1.0258]
          - [612.0000, 1.0178]
          - [618.0000, 1.0136]
          - [624.0000, 1.0121]
          - [630.0000, 1.0115]
          - [636.0000, 1.0118]
          - [642.0000, 1.0171]
          - [648.0000, 1.0278]
          - [654.0000, 1.0175]
          - [660.0000, 1.0220]
          - [666.0000, 1.0183]
          - [672.0000, 1.0193]
          - [678.0000, 1.0207]
          - [684.0000, 1.0226]
          - [690.0000, 1.0150]
          - [696.0000, 1.0091]
          - [702.0000, 0.9957]
          - [708.0000, 0.9862]
          - [714.0000, 0.9960]
          - [720.0000, 0.9898]
          - [726.0000, 0.9736]
          - [732.0000, 0.9824]
          - [738.0000, 0.9892]
          - [744.0000, 0.9948]
          - [750.0000, 0.9979]
          - [756.0000, 0.9987]
          - [762.0000, 1.0090]
          - [768.0000, 1.0233]
          - [774.0000, 1.0229]
          - [780.0000, 1.0128]
          - [786.0000, 1.0067]
          - [792.0000, 0.9862]
          - [798.0000, 0.9741]
          - [804.0000, 0.9797]
          - [810.0000, 0.9695]
          - [816.0000, 0.9643]
          - [822.0000, 0.9724]
          - [828.0000, 0.9758]
          - [834.0000, 0.9739]
          - [840.0000, 0.9734]
          - [846.0000, 0.9868]
          - [852.0000, 0.9845]
          - [858.0000, 0.9744]
          - [864.0000, 0.9824]
          - [870.0000, 0.9950]
          - [876.0000, 0.9964]
          - [882.0000, 0.9886]
          - [888.0000, 0.9977]
          - [894.0000, 1.0116]
          - [900.0000, 1.0176]
          - [906.0000, 0.9984]
          - [912.0000, 0.9769]
          - [918.0000, 0.9774]
          - [924.0000, 0.9654]
          - [930.0000, 0.9496]
          - [936.0000, 0.9394]
          - [942.0000, 0.9440]
          - [948.0000, 0.9616]
          - [954.0000, 0.9685]
          - [960.0000, 0.9602]
          - [966.0000, 0.9438]
          - [972.0000, 0.9487]
          - [978.0000, 0.9724]
          - [984.0000, 0.9952]
          - [990.0000, 0.9962]
          - [996.0000, 0.9871]
          - [1002.0000, 0.9813]
          - [1008.0000, 1.0003]
          - [1014.0000, 1.0161]
          - [1020.0000, 1.0189]
    - label: "Positive control #2 (hidden A7V: +79% @ 380 nm)"
      color: "#f59e0b"
      style: line
      points:
          - [336.0000, 1.2750]
          - [342.0000, 1.1932]
          - [348.0000, 1.2381]
          - [354.0000, 1.2054]
          - [360.0000, 1.3695]
          - [366.0000, 1.1393]
          - [372.0000, 1.2524]
          - [378.0000, 1.9964]
          - [384.0000, 1.8412]
          - [390.0000, 2.5614]
          - [396.0000, 1.8149]
          - [402.0000, 1.3590]
          - [408.0000, 1.1991]
          - [414.0000, 1.1885]
          - [420.0000, 1.3006]
          - [426.0000, 1.2748]
          - [432.0000, 1.0833]
          - [438.0000, 1.0934]
          - [444.0000, 1.0283]
          - [450.0000, 1.0136]
          - [456.0000, 0.9867]
          - [462.0000, 0.9734]
          - [468.0000, 0.9900]
          - [474.0000, 0.9883]
          - [480.0000, 0.9641]
          - [486.0000, 0.9589]
          - [492.0000, 0.9706]
          - [498.0000, 0.9710]
          - [504.0000, 0.9943]
          - [510.0000, 1.0376]
          - [516.0000, 1.0435]
          - [522.0000, 0.9839]
          - [528.0000, 0.9458]
          - [534.0000, 0.9551]
          - [540.0000, 0.9791]
          - [546.0000, 0.9870]
          - [552.0000, 0.9799]
          - [558.0000, 0.9581]
          - [564.0000, 0.9543]
          - [570.0000, 0.9681]
          - [576.0000, 0.9883]
          - [582.0000, 0.9949]
          - [588.0000, 0.9928]
          - [594.0000, 0.9852]
          - [600.0000, 0.9803]
          - [606.0000, 0.9856]
          - [612.0000, 0.9961]
          - [618.0000, 1.0043]
          - [624.0000, 1.0101]
          - [630.0000, 1.0054]
          - [636.0000, 0.9971]
          - [642.0000, 0.9690]
          - [648.0000, 0.9969]
          - [654.0000, 0.9804]
          - [660.0000, 0.9810]
          - [666.0000, 1.0029]
          - [672.0000, 1.0158]
          - [678.0000, 1.0148]
          - [684.0000, 1.0006]
          - [690.0000, 0.9941]
          - [696.0000, 0.9862]
          - [702.0000, 0.9886]
          - [708.0000, 1.0008]
          - [714.0000, 1.0082]
          - [720.0000, 1.0139]
          - [726.0000, 0.9940]
          - [732.0000, 0.9831]
          - [738.0000, 0.9872]
          - [744.0000, 0.9839]
          - [750.0000, 0.9838]
          - [756.0000, 0.9911]
          - [762.0000, 0.9832]
          - [768.0000, 0.9857]
          - [774.0000, 0.9982]
          - [780.0000, 0.9965]
          - [786.0000, 0.9792]
          - [792.0000, 0.9844]
          - [798.0000, 0.9885]
          - [804.0000, 0.9867]
          - [810.0000, 0.9829]
          - [816.0000, 0.9840]
          - [822.0000, 0.9832]
          - [828.0000, 0.9820]
          - [834.0000, 0.9818]
          - [840.0000, 0.9816]
          - [846.0000, 0.9826]
          - [852.0000, 0.9879]
          - [858.0000, 0.9925]
          - [864.0000, 0.9900]
          - [870.0000, 0.9926]
          - [876.0000, 0.9990]
          - [882.0000, 1.0066]
          - [888.0000, 1.0047]
          - [894.0000, 0.9963]
          - [900.0000, 0.9962]
          - [906.0000, 1.0003]
          - [912.0000, 0.9997]
          - [918.0000, 0.9975]
          - [924.0000, 0.9974]
          - [930.0000, 1.0039]
          - [936.0000, 1.0080]
          - [942.0000, 1.0059]
          - [948.0000, 1.0024]
          - [954.0000, 1.0023]
          - [960.0000, 1.0080]
          - [966.0000, 1.0123]
          - [972.0000, 1.0057]
          - [978.0000, 1.0021]
          - [984.0000, 1.0050]
          - [990.0000, 1.0163]
          - [996.0000, 1.0279]
          - [1002.0000, 1.0142]
          - [1008.0000, 1.0001]
          - [1014.0000, 0.9902]
          - [1020.0000, 1.0052]
images:
  figure: "findings/followups/gaia-dr4-5369309453349923456/assets/starhorse-xp-tess-nested-audit/audit_figure.webp"
  figure_caption: "Four-panel independent audit: (a) raw continuous Gaia DR3 XP flux ratio vs 20 matched twins compared with positive control #2 (known hidden A7V star); (b) stitched 4.1-yr 3-sector TESS FFI PSD (15,761 cadences, max power 0.029); (c) calibrated 5-model nested-sampling M2(M1) scaling vs GALEX twin-MS ceiling; (d) 2026.5-2029.0 RV & angular-separation ephemeris."
evidence:
  - label: Raw Gaia XP (336–1020 nm)
    value: "UV/violet deficit vs 20 single-giant twins: -25.5% (-2.5σ) at 336–364 nm, -47.4% (-3.4σ) at 366–394 nm, -24.9% (-4.7σ) at 396–430 nm; positive control #2 (hidden A7V) shows +78.6% (+6.0σ) on identical pipeline"
  - label: 4.1-yr TESS FFI (3 sectors)
    value: "S10 + S37 + S64 (15,761 cadences, 1,497 d): RMS = 6.76 ppt (S10 = 3.35 ppt, S64 = 5.39 ppt), max Lomb-Scargle power = 0.029 — flat noise, zero eclipses or ellipsoidal variability"
  - label: 5-model nested fit (StarHorse vs DPAC M1)
    value: "StarHorse M1 = 1.02 M☉ -> M2 = 2.39 [95%: 2.07–2.73] M☉ (lnB_MS2=+12.4, lnB_Tri=+8.3); DPAC M1 = 1.48 M☉ -> M2 = 2.91 [95%: 2.52–3.18] M☉ (lnB_MS2=+16.7, lnB_Tri=+17.9)"
  - label: GALEX dust & tile geometry
    value: "4/4 detector quadrants covered (p95 = 22.29 mag); twin MS+MS ceiling stays <= 1.96 M☉ at SH50 E(B-V)=0.12 (<= 1.99 at SH84 0.15) — hiding a twin binary requires E(B-V) >= 0.336 (~3x StarHorse)"
  - label: 2026.5–2029.0 ephemeris
    value: "Next RV trough at 2027.8 (RV = 14.9 ± 0.6 km/s, agreeing with DPAC nss_tbo 14.9 km/s); angular separation peaks at ρ = 1.62–1.79 mas (VLTI/GRAVITY regime)"
  - label: Verdict
    value: "CONFIRMED / STRENGTHENED — survives raw continuous XP, multi-sector TESS, and Bayesian nested-sampling model comparison; spectroscopic M1 remains the main mass lever (2.39 vs 2.91 M☉)"
---

## Findings

This independent follow-up adds **four lines of archival evidence not present** in `@nnnvs`'s original discovery claim or `@rpinho`'s DR4 dark-companion scorecard:

- **1. Raw continuous Gaia DR3 XP spectroscopy (`336–1020 nm`) vs 20 matched single-giant twins (self-calibrated on a positive control):** Beyond synthetic broadband colors, comparing the full sampled Gaia DR3 XP flux spectrum of `5369309453349923456` against `20` matched single-giant twins reveals a clean **UV/violet deficit** (`-25.5%` / `-2.52σ` at `336–364 nm`; `-47.4%` / `-3.40σ` at `366–394 nm`; `-24.9%` / `-4.67σ` at `396–430 nm`; `0.0%` at `500–580 nm`), consistent with its slightly super-solar metallicity (`[M/H] = +0.05`) and reddening (`A_V = 0.38`) and zero hot-companion contribution. Running the exact same pipeline on a known hidden-A7V giant control (`Gaia DR4 277802646532785920`) recovers a `+78.6% (+5.96σ)` Balmer-jump peak at `366–394 nm`.
- **2. Stitched 4.1-year 3-sector TESS FFI photometry (`15,761` cadences, `1,497 d`):** Complementing `@nnnvs`'s `169`-epoch Gaia DR4 `G`-band flatness check, stitching TESS Sectors `10`, `37`, and `64` yields `overall RMS = 6.76 ppt` (`S10 = 3.35 ppt`, `S64 = 5.39 ppt`) and a flat Lomb-Scargle PSD (`max power = 0.029` across `2–100 µHz`), ruling out short-period eclipses or ellipsoidal variability from an inner binary over a 4.1-yr baseline.
- **3. Calibrated 5-model Bayesian nested sampling & StarHorse `M1` sensitivity (`2.39` vs `2.91 M☉`):** Fitting `142` calibrated AL transits + `73` RVS epochs across `M1 = 0.8–2.6 M☉` shows that the companion mass scales cleanly with the primary-mass prior:
  - At **StarHorse DR3 `M1 = 1.02 [0.96–1.41] M☉`:** `M2 = 2.39 [95%: 2.07–2.73] M☉` (`P(> 2.0 M☉) = 98.1%`, `P(> 2.2 M☉) = 84.6%`, `ln B_5p = +393.6`, `ln B_MS2 = +12.4`, `ln B_Tri = +8.3`).
  - At **DPAC `M1 = 1.48 M☉`:** `M2 = 2.91 [95%: 2.53–3.18] M☉` (`P(> 2.5 M☉) = 97.6%`, `ln B_MS2 = +16.7`, `ln B_Tri = +17.9`).
  - Both brackets comfortably exceed the GALEX twin-MS ceiling (`<= 1.96 M☉` at StarHorse `E(B-V) = 0.12`, confirmed across `4/4` GALEX quadrants; hiding a twin binary would require `E(B-V) >= 0.336`), so the dark mass-gap nature is robust, while a single high-resolution optical spectrum is still needed to pin down `M1` (`1.02` vs `1.48 M☉`) and separate a heavy neutron star / `~2.4 M☉` remnant from a `~2.9 M☉` mass-gap black hole.
- **4. 2026.5–2029.0 follow-up ephemeris:** Both our StarHorse-calibrated fit and DPAC `nss_two_body_orbit` converge closely through the upcoming RV minimum at **`2027.8` (`RV = 14.86–14.92 km/s`)**, with maximum sky-plane separation **`ρ = 1.62–1.79 mas`** in `2027.5–2027.8`. Full reproduction scripts and CSVs are attached under `findings/followups/gaia-dr4-5369309453349923456/code/starhorse-xp-tess-nested-audit/`.
