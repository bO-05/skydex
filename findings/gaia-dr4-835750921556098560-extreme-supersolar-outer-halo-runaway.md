---
id: gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway
name: "Gaia DR4 835750921556098560: Extreme Super-Solar Outer-Halo Runaway (v_GC = 414 km/s, r_apo = 79-119 kpc)"
short_description: "Super-solar ([Fe/H]=+0.16, XP +0.35) F/G star plunging at 414 km/s from r_apo=79-119 kpc outer-halo orbit"
claim: >-
  Gaia DR4 835750921556098560 (G = 16.42) is an uncatalogued, single super-solar F/G turnoff star
  ([Fe/H]_DESI = +0.16, [M/H]_XP = +0.35, [alpha/Fe] = +0.05; 0.2% parallax/XP distance lock) plunging
  inbound at Z = +3.55 kpc with v_GC = 414 km/s from a colossal e = 0.88-0.92 outer-halo orbit reaching
  r_apo = 79-119 kpc (100% > 30 kpc, 89.6% > 50 kpc in 500 MC draws). Its mid-disk pericenter
  (r_peri = 5.01-5.09 kpc) cleanly separates it from central NSC ejecta as an extreme disk-to-outer-halo runaway.
claim_type: new discovery
status: candidate
kind: hypervelocity-and-runaway-stars
moving: false
hunt: galactic-centre-cluster-hvs
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-16"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway/figure.webp"
  figure_caption: >-
    A: Galactocentric (X, Y) backward (McMillan17 solid, MW2014 dashed, 45 MC ribbons) and forward (+80 Myr
    dotted) orbit plunging inbound at v_GC = 414 km/s toward r_peri = 5.01 kpc. B: Meridional (R, Z)
    trajectory returning from a 79-119 kpc outer-halo excursion (z_max = 18 kpc, e = 0.88). C: DESI
    [Fe/H] = +0.16 and Gaia XP [M/H] = +0.35 vs 1,368 |Z| >= 2 kpc halo peers. D: 500-draw MC apocenter
    distribution (100% > 30 kpc, 89.6% > 50 kpc).

coords:
  ra_deg: 161.472447
  dec_deg: 49.773147
  epoch_mjd: null

identifiers:
  - "Gaia DR4 835750921556098560"
  - "DESI 39633243951074392"

summary_rows:
  - label: Astrometry & Distance
    value: "G = 16.418, d_plx = 4.21 kpc (6.9 sigma) vs d_XP = 4.20 kpc (0.2% lock); RUWE = 0.959"
  - label: 6D Kinematics
    value: "INBOUND v_r = -344.4 km/s, v_GC = 414.1 km/s, Z = +3.55 kpc, prograde L_z = +2185 kpc km/s"
  - label: Dual-Potential Orbit
    value: "r_apo = 78.6 kpc (McMillan17) / 118.7 kpc (MW2014), z_max = 18 kpc, r_peri = 5.01-5.09 kpc, e = 0.88-0.92"
  - label: 500-Draw MC Lock
    value: "r_apo = 79.5 [53.9, 134.8] kpc (100% > 30 kpc, 89.6% > 50 kpc); r_peri = 5.03 kpc; d_min,LMC = 52.1 kpc"
  - label: Multi-Telescope Chemistry
    value: "DESI [Fe/H] = +0.16, [alpha/Fe] = +0.05 (SNR = 51.2); Gaia XP [M/H] = +0.35; RVS = +0.15"

reproduce:
  command: "python findings/code/gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway/reproduce.py"
      label: "Offline 6D Galactocentric transform and dual-potential orbit verifier"
    - path: "findings/code/gaia-dr4-835750921556098560-extreme-supersolar-outer-halo-runaway/results.json"
      label: "Gaia DR4/DR3, DESI DR1, and 500-draw MC orbital parameters"
  repo: null
  data_inputs: "DESI DR1 MWS (desi_dr1.mws); Gaia DR4 (gaia_source, all_source_rvs, ap_xp, ap_rvs); Gaia DR3."

credit:
  observed_by: "DESI Collaboration; ESA Gaia"
  measured_by: "DESI DR1 RVS and Gaia DR4 pipelines; 6D orbit and chemical analysis by Marce Coll (@MarceColl)"
  found_by: "Marce Coll (@MarceColl)"

data:
  survey: "DESI DR1; Gaia DR4; Gaia DR3"
  release: "DESI DR1; Gaia DR4"
  usage_rules: "All input catalogs are public archival datasets"

known_check:
  date: "2026-12-16"
  sources:
    - "SIMBAD (8 arcsec), OpenAlex, arXiv, APOGEE DR17, GALAH DR4, LAMOST DR7, and Skydex: 0 hits"
  result: "Uncatalogued in SIMBAD, OpenAlex, arXiv, external spectroscopic surveys, and Skydex."
reported_to: "not yet"
---

## Executive Summary (For Astronomers)
**Gaia DR4 835750921556098560** ($G = 16.42$) is an uncatalogued, single super-solar F/G turnoff star ($[\text{Fe/H}]_{\text{DESI}} = +0.16$, $[\text{M/H}]_{\text{XP}} = +0.35$, $[\alpha/\text{Fe}] = +0.05$) plunging inbound at $Z = +3.55\text{ kpc}$ with $v_{\text{GC}} = 414\text{ km/s}$ ($0.2\%$ parallax/XP distance agreement). Dual-potential orbit integrations trace an extreme $e = 0.88\text{--}0.92$ outer-halo loop reaching $r_{\text{apo}} = 79\text{--}119\text{ kpc}$ (100% $> 30\text{ kpc}$, 89.6% $> 50\text{ kpc}$) with a mid-disk pericenter ($r_{\text{peri}} = 5.0\text{ kpc}$), marking an extreme kicked disk runaway near Galactic escape speed.

## Executive Summary (For Everyone)
Deep in the outer reaches of the Milky Way's halo—hundreds of thousands of light-years out—almost every star is a metal-poor relic from small galaxies swallowed long ago. By pairing DESI spectra with Gaia DR4 motions, we caught a metal-rich star born in our galaxy's main disk diving back inward at 414 km/s after being flung an astonishing 250,000 to 390,000 light-years out—nearly fast enough to escape the Milky Way altogether. Because its orbit loops back through the middle of the disk rather than the central black hole, it must have received a massive local kick from an exploding partner star or a crowded star-cluster encounter.

## Introduction
Extreme bound runaway stars carrying thin-disk super-solar chemistry into the distant outer halo ($r_{\text{apo}} \gtrsim 80\text{ kpc}$) provide rare benchmarks for the upper velocity limit of non-central Galactic ejection mechanisms.

## Methods
We cross-matched zero-QSO DESI DR1 MWS spectra with bias-corrected Gaia DR4 astrometry to isolate single (`RUWE < 1.1`, zero multi-peak flags), high-altitude ($|Z| > 2\text{ kpc}$), super-solar stars with $v_{\text{GC}} > 300\text{ km/s}$. Distances were locked against Gaia DR4 XP spectrophotometry, and 500 Monte Carlo orbits (including a $0.020\text{ mas}$ systematic parallax floor) were integrated backward 600 Myr and forward 180 Myr in `McMillan17` and `MWPotential2014`.

## Results
**Gaia DR4 835750921556098560** (`DESI 39633243951074392`, $T_{\text{eff}} = 5895\text{ K}$, $\log g = 4.28$, $\text{SNR} = 51.2$) shows a 0.2% distance lock ($d_{\text{plx}} = 4.21\text{ kpc}$ vs. $d_{\text{XP}} = 4.20\text{ kpc}$) and triple-confirmed super-solar disk chemistry ($[\text{Fe/H}]_{\text{DESI}} = +0.16$, $[\text{M/H}]_{\text{XP}} = +0.35$, RVS $+0.15$; $[\alpha/\text{Fe}] = +0.05$). Diving inward at $v_r = -344\text{ km/s}$ ($v_{\text{GC}} = 414\text{ km/s}$, $L_z = +2185\text{ kpc km/s}$), its orbit reaches $r_{\text{apo}} = 78.6\text{ kpc}$ (`McMillan17`) to $118.7\text{ kpc}$ (`MW2014`) with $z_{\max} = 18\text{ kpc}$ (100% of MC draws $> 30\text{ kpc}$, 89.6% $> 50\text{ kpc}$; $d_{\min,\text{LMC}} = 52.1\text{ kpc}$). Its pericenter remains at $r_{\text{peri}} = 5.01\text{--}5.09\text{ kpc}$, ruling out a Galactic Center origin.

## Discussion & Conclusion
Flinging a super-solar disk star out to $\sim 80\text{--}120\text{ kpc}$ from a mid-disk pericenter requires a $\sim 300+\text{ km/s}$ impulsive kick, pushing binary-supernova disruption and dense-cluster three-body ejection models to their upper velocity limits. High-resolution follow-up spectroscopy testing for supernova-ejecta enrichment or fast stellar rotation will distinguish between these two disk-ejection pathways.
