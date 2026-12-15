---
id: tyc-8656-1674-1-eclipsing-binary-theia-1934
name: TYC 8656-1674-1
short_description: Uncatalogued eclipsing pair of young hot stars, 11.4-day orbit, in the 16-million-year-old group Theia 1934
subtitle: TIC 253252756 · Gaia DR4 6060403265071464576 · B9 detached eclipsing binary
claim: 'TYC 8656-1674-1 (G = 10.66), a probable member of the young stellar group Theia 1934, is a detached eclipsing binary with a period of 11.44158 d that no catalogue lists: TESS shows eight primary eclipses and a secondary, and five Gaia DR4 dips fall on the same ephemeris.'
claim_type: new discovery
status: candidate
kind: eclipsing-binary-in-open-cluster
moving: false
discoverer: '@joce, with Claude (Anthropic)'
discovered_date: '2026-12-14'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: dss2
  blink_surveys: [dss2, unwise]
coords: {ra_deg: 195.537844, dec_deg: -57.297079, epoch_mjd: null}
identifiers: [TYC 8656-1674-1, TIC 253252756, Gaia DR4 6060403265071464576, 2MASS J13020909-5717494, Theia 1934]
summary_rows:
- {label: ephemeris (primary mid-eclipse), value: BJD 2460052.76356 ± 0.00072 + 11.441578 ± 0.000014 d x E, dim: '6 TESS eclipses timed, scatter 1.5 min'}
- {label: eclipses, value: 'primary 12% in TESS (diluted), up to 0.175 mag in Gaia G; secondary at phase 0.5083', dim: e cos(omega) = +0.0131}
- {label: Gaia-TESS link, value: 5 of 5 Gaia dips in eclipse; shuffle p = 0.0005, dim: TESS depth S/N 791; inverted light curve 1.1}
- {label: host group, value: 'Theia 1934, membership probability 0.87 (Hunt & Reffert 2023)', dim: 'about 1140 pc, 16 Myr'}
- {label: search, value: '68,605 members of 1,662 clusters screened; 1 uncatalogued star passes', dim: 'benchmark: 23 of 130 known eclipsing binaries linked'}
viewer_data:
  plot:
    mode: phase
    x_label: Orbital phase (P = 11.44158 d)
    y_label: Brightness change (%)
    y_ref: 0
    series:
    - label: TESS, 4 sectors 2019-2023 (binned; diluted by neighbours)
      color: '#b91c1c'
      style: line+points
      points:
      - [-0.245, -0.119]
      - [-0.235, -0.109]
      - [-0.225, -0.056]
      - [-0.215, -0.008]
      - [-0.205, -0.018]
      - [-0.195, 0.011]
      - [-0.185, -0.004]
      - [-0.175, 0.021]
      - [-0.165, -0.067]
      - [-0.155, -0.048]
      - [-0.145, 0.018]
      - [-0.135, 0.086]
      - [-0.125, 0.07]
      - [-0.115, 0.016]
      - [-0.105, -0.019]
      - [-0.095, 0.007]
      - [-0.085, 0.056]
      - [-0.075, 0.11]
      - [-0.065, 0.176]
      - [-0.055, 0.09]
      - [-0.045, 0.058]
      - [-0.035, 0.012]
      - [-0.0295, 0.013]
      - [-0.0285, 0.045]
      - [-0.0275, 0.03]
      - [-0.0265, -0.026]
      - [-0.0255, -0.032]
      - [-0.0245, 0.037]
      - [-0.0235, 0.084]
      - [-0.0225, -0.002]
      - [-0.0215, -0.014]
      - [-0.0205, 0.089]
      - [-0.0195, -0.03]
      - [-0.0185, 0.042]
      - [-0.0175, 0.057]
      - [-0.0165, 0.045]
      - [-0.0155, 0.033]
      - [-0.0145, -0.049]
      - [-0.0135, 0.008]
      - [-0.0125, -0.097]
      - [-0.0115, -0.695]
      - [-0.0105, -1.611]
      - [-0.0095, -2.786]
      - [-0.0085, -4.235]
      - [-0.0075, -5.235]
      - [-0.0065, -6.766]
      - [-0.0055, -7.838]
      - [-0.0045, -9.141]
      - [-0.0035, -10.182]
      - [-0.0025, -10.756]
      - [-0.0015, -11.497]
      - [-0.0005, -11.649]
      - [0.0005, -11.766]
      - [0.0015, -11.473]
      - [0.0025, -10.98]
      - [0.0035, -10.122]
      - [0.0045, -9.083]
      - [0.0055, -8.036]
      - [0.0065, -6.826]
      - [0.0075, -5.362]
      - [0.0085, -4.121]
      - [0.0095, -2.965]
      - [0.0105, -1.775]
      - [0.0115, -0.731]
      - [0.0125, -0.118]
      - [0.0135, -0.058]
      - [0.0145, -0.073]
      - [0.0155, -0.001]
      - [0.0165, 0.084]
      - [0.0175, -0.016]
      - [0.0185, -0.003]
      - [0.0195, -0.036]
      - [0.0205, 0.023]
      - [0.0215, -0.02]
      - [0.0225, 0.021]
      - [0.0235, 0.013]
      - [0.0245, -0.016]
      - [0.0255, -0.015]
      - [0.0265, -0.029]
      - [0.0275, 0.021]
      - [0.0285, 0.009]
      - [0.0295, 0.008]
      - [0.035, 0.035]
      - [0.045, 0.055]
      - [0.055, 0.083]
      - [0.065, 0.037]
      - [0.075, 0.044]
      - [0.085, 0.044]
      - [0.095, 0.021]
      - [0.105, 0.017]
      - [0.115, -0.044]
      - [0.125, -0.016]
      - [0.135, 0.019]
      - [0.145, -0.011]
      - [0.155, -0.023]
      - [0.165, -0.033]
      - [0.175, 0.007]
      - [0.185, 0.056]
      - [0.195, 0.018]
      - [0.205, -0.024]
      - [0.215, -0.039]
      - [0.225, -0.021]
      - [0.235, -0.005]
      - [0.245, -0.001]
      - [0.255, 0.01]
      - [0.265, 0.026]
      - [0.275, 0.016]
      - [0.285, 0.023]
      - [0.295, 0.06]
      - [0.305, 0.059]
      - [0.315, 0.091]
      - [0.325, -0.021]
      - [0.335, -0.034]
      - [0.345, -0.089]
      - [0.355, -0.045]
      - [0.365, -0.068]
      - [0.375, 0.004]
      - [0.385, 0.002]
      - [0.395, 0.001]
      - [0.405, 0.027]
      - [0.415, 0.042]
      - [0.425, 0.06]
      - [0.435, 0.065]
      - [0.445, 0.094]
      - [0.455, 0.066]
      - [0.465, -0.021]
      - [0.4742, -0.111]
      - [0.4788, -0.109]
      - [0.4798, -0.022]
      - [0.4808, -0.019]
      - [0.4818, -0.03]
      - [0.4828, 0.011]
      - [0.4838, -0.022]
      - [0.4848, -0.033]
      - [0.4858, 0.004]
      - [0.4868, 0.037]
      - [0.4878, -0.026]
      - [0.4888, 0.02]
      - [0.4898, -0.05]
      - [0.4908, -0.014]
      - [0.4918, 0.037]
      - [0.4928, -0.0]
      - [0.4938, -0.017]
      - [0.4948, -0.013]
      - [0.4958, -0.162]
      - [0.4968, -0.107]
      - [0.4978, -0.334]
      - [0.4988, -0.611]
      - [0.4998, -0.789]
      - [0.5008, -1.05]
      - [0.5018, -1.325]
      - [0.5028, -1.596]
      - [0.5038, -1.827]
      - [0.5048, -1.913]
      - [0.5058, -2.142]
      - [0.5068, -2.195]
      - [0.5078, -2.291]
      - [0.5088, -2.236]
      - [0.5098, -2.224]
      - [0.5108, -2.194]
      - [0.5118, -1.979]
      - [0.5128, -1.811]
      - [0.5138, -1.644]
      - [0.5148, -1.38]
      - [0.5158, -1.185]
      - [0.5168, -0.95]
      - [0.5178, -0.594]
      - [0.5188, -0.368]
      - [0.5198, -0.243]
      - [0.5208, -0.105]
      - [0.5218, 0.007]
      - [0.5228, -0.062]
      - [0.5238, 0.14]
      - [0.5248, -0.03]
      - [0.5258, 0.028]
      - [0.5268, 0.12]
      - [0.5278, 0.025]
      - [0.5288, 0.025]
      - [0.5298, 0.085]
      - [0.5308, 0.049]
      - [0.5318, 0.025]
      - [0.5328, 0.001]
      - [0.5338, 0.066]
      - [0.5348, 0.058]
      - [0.5358, 0.018]
      - [0.5368, 0.088]
      - [0.5378, 0.037]
      - [0.5433, 0.015]
      - [0.5533, 0.054]
      - [0.5633, 0.086]
      - [0.5733, 0.154]
      - [0.5833, 0.111]
      - [0.5933, 0.1]
      - [0.6033, -0.029]
      - [0.6133, 0.003]
      - [0.6233, -0.025]
      - [0.6333, -0.019]
      - [0.6433, -0.009]
      - [0.6533, 0.028]
      - [0.6633, 0.014]
      - [0.6733, 0.018]
      - [0.6833, 0.014]
      - [0.6933, -0.005]
      - [0.7033, -0.023]
      - [0.7133, -0.04]
      - [0.7233, -0.05]
      - [0.7333, -0.045]
      - [0.7433, -0.035]
    - label: Gaia DR4 G, 174 transits 2014-2020
      color: '#1d4ed8'
      style: points
      points:
      - [-0.2382, 0.06]
      - [-0.2334, 0.02]
      - [-0.2334, 0.04]
      - [-0.2229, 0.03]
      - [-0.2115, 0.05]
      - [-0.1861, -0.19]
      - [-0.1796, 0.12]
      - [-0.1708, -0.01]
      - [-0.1679, 0.08]
      - [-0.1643, 0.08]
      - [-0.1525, -0.01]
      - [-0.1461, 0.02]
      - [-0.1276, -0.1]
      - [-0.1202, 0.04]
      - [-0.1081, -0.0]
      - [-0.1016, 0.13]
      - [-0.0984, -0.17]
      - [-0.0923, -0.24]
      - [-0.0858, -0.16]
      - [-0.0735, -0.05]
      - [-0.0704, -0.05]
      - [-0.0666, 0.19]
      - [-0.0466, -0.03]
      - [-0.0447, 0.45]
      - [-0.0402, 0.14]
      - [-0.0382, 0.37]
      - [-0.0339, 0.13]
      - [-0.0248, 0.02]
      - [-0.0228, 0.43]
      - [-0.0164, 0.09]
      - [-0.0157, -0.15]
      - [-0.0092, -4.08]
      - [-0.001, -14.86]
      - [0.0038, -12.53]
      - [0.005, -10.65]
      - [0.0055, -10.33]
      - [0.0102, -2.47]
      - [0.02, 0.05]
      - [0.0204, 0.05]
      - [0.0209, -0.41]
      - [0.0209, -0.14]
      - [0.0225, -0.08]
      - [0.0264, 0.17]
      - [0.0274, -0.23]
      - [0.0274, 0.06]
      - [0.029, 0.0]
      - [0.0379, 0.25]
      - [0.0428, -0.27]
      - [0.0438, -0.16]
      - [0.0442, 0.0]
      - [0.0443, 0.33]
      - [0.0458, -0.09]
      - [0.0492, -0.08]
      - [0.0503, -0.08]
      - [0.0507, 0.18]
      - [0.0519, -0.2]
      - [0.0523, 0.14]
      - [0.0584, -0.01]
      - [0.0646, -0.46]
      - [0.0657, -0.23]
      - [0.0677, -0.13]
      - [0.0687, 0.01]
      - [0.0711, 0.02]
      - [0.0722, -0.69]
      - [0.0741, 0.21]
      - [0.0816, -0.32]
      - [0.0841, 0.05]
      - [0.0881, 0.01]
      - [0.0895, -0.05]
      - [0.0905, 0.49]
      - [0.0929, 0.18]
      - [0.096, -0.06]
      - [0.1053, 0.04]
      - [0.1059, -0.08]
      - [0.1069, -0.01]
      - [0.1117, -0.99]
      - [0.1134, 0.16]
      - [0.1278, 0.2]
      - [0.1288, -0.04]
      - [0.1343, 0.12]
      - [0.1373, -0.05]
      - [0.1497, 0.27]
      - [0.1527, -0.05]
      - [0.156, -0.02]
      - [0.1591, -0.23]
      - [0.1745, -0.07]
      - [0.1771, 0.06]
      - [0.181, 0.0]
      - [0.1812, 0.04]
      - [0.1876, 0.11]
      - [0.188, -0.19]
      - [0.1924, -0.04]
      - [0.1925, 0.36]
      - [0.1947, -0.09]
      - [0.1964, -0.11]
      - [0.2011, 0.01]
      - [0.2212, 0.12]
      - [0.2269, -0.0]
      - [0.2277, 0.08]
      - [0.2334, 0.21]
      - [0.2479, 1.11]
      - [0.2483, -0.18]
      - [0.2586, -0.07]
      - [0.2633, -0.09]
      - [0.2637, -0.47]
      - [0.2651, 0.08]
      - [0.2689, -0.06]
      - [0.2698, 0.15]
      - [0.2702, -0.02]
      - [0.271, 0.26]
      - [0.2754, 0.01]
      - [0.2852, -0.23]
      - [0.2856, -0.05]
      - [0.2889, 0.23]
      - [0.2908, 0.26]
      - [0.2917, -0.51]
      - [0.2954, -0.05]
      - [0.2972, 0.18]
      - [0.3071, 0.56]
      - [0.3135, -0.27]
      - [0.318, 0.23]
      - [0.3245, 0.12]
      - [0.3289, -0.57]
      - [0.3289, -0.49]
      - [0.3297, -0.03]
      - [0.3354, -0.67]
      - [0.3354, -0.52]
      - [0.3362, -0.02]
      - [0.3464, 0.66]
      - [0.3683, 0.39]
      - [0.3748, 0.33]
      - [0.3793, 0.26]
      - [0.3858, 0.11]
      - [0.3888, -0.1]
      - [0.3902, -0.02]
      - [0.3953, -0.14]
      - [0.3966, -0.08]
      - [0.4012, 0.01]
      - [0.4077, 0.01]
      - [0.4087, 0.07]
      - [0.4106, 0.03]
      - [0.412, 0.1]
      - [0.4171, -0.28]
      - [0.4185, 0.38]
      - [0.4212, -0.14]
      - [0.4231, 0.02]
      - [0.4277, 0.22]
      - [0.4325, -0.09]
      - [0.4431, 0.17]
      - [0.4432, -0.06]
      - [0.4495, 0.15]
      - [0.4544, -0.06]
      - [0.4608, -0.13]
      - [0.4806, 0.09]
      - [0.5025, -1.37]
      - [0.5048, -1.93]
      - [0.509, -1.8]
      - [0.5244, 0.05]
      - [0.5308, 0.06]
      - [0.5391, -0.07]
      - [0.5958, 1.01]
      - [0.6112, -0.17]
      - [0.6177, 0.66]
      - [0.6331, -0.25]
      - [0.6395, -0.21]
      - [0.6549, -0.16]
      - [0.6614, -0.2]
      - [0.6768, 0.45]
      - [0.6987, 0.02]
      - [0.7051, 0.18]
      - [0.7051, 0.21]
      - [0.7205, 0.13]
      - [0.7409, -0.1]
      - [0.7474, 0.11]
reproduce:
  command: 'python3 findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/scripts/o06_recal.py 61   # after the steps in README.md'
  files:
  - {path: findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/README.md, label: Step-by-step rebuild commands}
  - {path: findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/PREREGISTRATION.md, label: Frozen rules and three dated amendments}
  - {path: findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/all_357_stars_tess_and_link.csv, label: 'Every star that reached TESS: statistics, link test, catalogue labels'}
  - {path: findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/unlinked_tess_eclipses_not_claimed.csv, label: 40 uncatalogued dip stars with TESS eclipses that could not be tied to the star (not claimed)}
  - {path: findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/gaia_dr4_g_light_curve.csv, label: Gaia DR4 G transits of TYC 8656-1674-1}
  - {path: findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/tess_eclipses.csv, label: TESS points near primary and secondary eclipse}
  - {path: findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/summary.json, label: Every number quoted on this page}
  - {path: findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/scripts/o06_recal.py, label: TESS detection statistic and Gaia-TESS link}
  repo: null
  data_inputs: Gaia DR4 vari_summary and EPOCH_PHOTOMETRY (ESA archive); TESS full-frame cutouts (MAST TESScut); Hunt & Reffert (2023) via VizieR J/A+A/673/A114; VSX via VizieR B/vsx.
credit: {observed_by: 'ESA Gaia (DPAC); NASA TESS (MIT, MAST)', measured_by: Survey pipelines; analysis by the submitter, found_by: '@joce, with Claude (Anthropic). Cluster membership: Hunt & Reffert (2023)'}
data: {survey: Gaia DR4 epoch photometry x TESS full-frame images, release: 'Gaia DR4; TESS sectors 11, 37, 38, 64', usage_rules: 'All public. Cite Gaia DPAC, TESS/MAST and Hunt & Reffert (2023).'}
known_check:
  date: '2026-12-14'
  sources: ['AAVSO VSX (VizieR B/vsx copy), 5 arcsec', Gaia DR3 eclipsing-binary and classifier tables (I/358), Gaia DR4 vari_eclipsing_binary and best class, 'TESS eclipsing-binary catalogue (Prsa et al. 2022, J/ApJS/258/16)', 'TESS OBA-type eclipsing binaries (IJspeert et al. 2021, J/A+A/652/A120)', ASAS-SN variables (II/366), ATLAS variables (J/AJ/156/241), 'ExoFOP-TESS for TIC 253252756 (no TOI, no community TOI)', 'SIMBAD (object type: star)', web search for TYC 8656-1674-1 and TIC 253252756, skydex.org/llms.txt]
  result: No catalogue or paper lists this star as variable or eclipsing. NED and ADS full text were not searched.
reported_to: not yet
---

## Evidence

**The search.** I took 68,605 members (probability over 0.7, G < 15.5) of 1,662 open clusters and groups within 1.5 kpc from Hunt & Reffert (2023). Rules were frozen before any variability data were queried (`PREREGISTRATION.md`). Gaia DR4 summary statistics flag 775 stars whose faintest G transit lies far below the median; 387 of them are already listed as eclipsing or variable (Gaia DR4 or VSX) and 388 are not. I downloaded Gaia light curves for the 388 uncatalogued stars and 200 catalogued ones (the benchmark), kept those with at least three dip transits on separate dates (188 and 169), and made TESS light curves for them.

**What changed along the way.** The first eclipse statistic and link test, as frozen, linked only 27 of 97 known binaries. I recalibrated both on the benchmark stars and on inverted light curves only, wrote that down as Amendment 3, and applied it unchanged to the uncatalogued stars. Under the final rules a TESS detection needs an eclipse depth signal-to-noise above 61 (the 99th percentile for inverted light curves), and the link needs the Gaia dips to fall in the TESS eclipse windows better than 99.9% of shuffles.

**Result.** 41 uncatalogued stars show TESS eclipses; 1 is tied to the Gaia star itself: TYC 8656-1674-1.

**TYC 8656-1674-1.**
- TESS (sectors 11, 37, 38, 64) shows 8 primary eclipses about 12% deep and 7 hours long, and a secondary about 2.5% deep. Depth signal-to-noise 791; the inverted light curve gives 1.1.
- Gaia DR4 saw 5 dip transits between 2015 and 2018, 0.045, 0.122, 0.175, 0.118, 0.145 mag deep. All 5 fall within 2.5 hours of mid-eclipse on the TESS ephemeris, and no Gaia transit inside the eclipse window is at normal brightness. 0 of 2,000 shuffles of the dip labels do as well (p = 0.0005).
- Gaia resolves the star, so the eclipses belong to it and not to a neighbour in the 21-arcsec TESS pixel. The Gaia dips are deeper than the TESS ones, as expected when neighbours dilute TESS (the TESS input catalogue gives a contamination ratio of 0.47).

**Benchmark.** Of 167 catalogued stars with usable TESS data, 130 pass the TESS threshold and 23 pass the link. For the 15 linked stars with a VSX period, 12 agree with it (or its double or half). The link test is strict: it needs several Gaia dips and narrow eclipses, so it misses most short-period and contact systems. This search is therefore far from complete.

## Measured

- Position (ICRS): RA 195.537844, Dec -57.297079. G = 10.66, BP-RP = 0.20. TESS input catalogue temperature 11,650 K.
- Primary mid-eclipse: BJD(TDB) 2460052.76356 ± 0.00072. Period: 11.441578 ± 0.000014 d (6 TESS eclipses timed, scatter 1.5 min).
- Secondary eclipse at phase 0.5083 ± 0.0007 (six eclipses).
- Gaia dip transits: -2.5 h, +1.4 h, -0.3 h, +1.5 h, +1.0 h from predicted mid-eclipse.

## Inferred

- A detached pair: flat light between eclipses, two eclipses of unequal depth. The secondary star is cooler than the primary.
- The secondary's offset from phase 0.5 gives e cos(omega) = +0.0131: the orbit is slightly eccentric, as expected for an 11-day orbit at this age.
- If the membership holds (probability 0.87), the pair is about 16 million years old and 1140 pc away (Hunt & Reffert's values for Theia 1934). Age and distance are theirs, not measured here.
- No masses or radii are claimed.

## Confidence

That the star is an eclipsing binary with this period: very high (two space missions, eight eclipses, on-target Gaia dips). That no one has catalogued it: as good as the eleven sources checked. That it belongs to Theia 1934: Hunt & Reffert's 0.87; a radial velocity would test it.

## Left out

- 40 other uncatalogued stars show TESS eclipses that I could not tie to the Gaia star (too few Gaia dips, or the eclipses come from a neighbour). They are in `unlinked_tess_eclipses_not_claimed.csv` and are not claimed.
- 1,140 members whose Gaia id changed between DR3 and DR4, and 25,652 with no Gaia DR4 variability summary, were not screened.
- Eclipsing binaries with periods over 13 d, or with fewer than three Gaia dip transits, cannot pass.

## Open questions

- Spectra: is it double-lined? Two sets of lines would give masses and radii to a few percent for a 16-million-year-old B star, a rare benchmark.
- A radial velocity to test membership of Theia 1934.
- Is Theia 1934 a bound cluster or a looser young group?

## Reproduce

Code and tables are in `findings/code/tyc-8656-1674-1-eclipsing-binary-theia-1934/`. `README.md` lists the commands; `summary.json` holds every number on this page.

## Corrections

None yet.
