---
id: gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway
name: "Gaia DR4 1553105052348786176: Super-Solar Disk-to-Outer-Halo Runaway (r_apo = 38-51 kpc)"
short_description: "Super-solar ([Fe/H]=+0.24, XP +0.30) F/G star returning from r_apo=38-51 kpc outer-halo orbit at 368 km/s"
claim: >-
  Gaia DR4 1553105052348786176 (G = 15.70) is an uncatalogued, single super-solar F/G turnoff star
  ([Fe/H]_DESI = +0.24, [M/H]_XP = +0.30, [alpha/Fe] = +0.04; 18.3 sigma parallax) plunging inbound at
  Z = +2.67 kpc with v_GC = 368 km/s from an extreme e = 0.84-0.87 outer-halo excursion reaching
  r_apo = 38-51 kpc (91.4% > 30 kpc in 500 MC draws). Because its pericenter stays at r_peri = 3.38-3.48 kpc,
  we classify it as a violently kicked inner/mid-disk-to-outer-halo runaway rather than a central NSC ejection.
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
  figure: "findings/assets/gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway/figure.webp"
  figure_caption: >-
    A: Galactocentric (X, Y) backward (McMillan17 solid, MW2014 dashed, 45 MC ribbons) and forward (+80 Myr
    dotted) orbit plunging inbound at v_GC = 368 km/s toward r_peri = 3.38 kpc. B: Meridional (R, Z)
    trajectory returning from r_apo = 38-51 kpc (z_max = 12.6-13.9 kpc, e = 0.84). C: DESI [Fe/H] = +0.24
    and Gaia XP [M/H] = +0.30 vs 1,368 |Z| >= 2 kpc halo peers. D: 500-draw MC apocenter distribution (91.4% > 30 kpc).

coords:
  ra_deg: 200.669890
  dec_deg: 49.115946
  epoch_mjd: null

identifiers:
  - "Gaia DR4 1553105052348786176"
  - "DESI 2305843020781584716"

summary_rows:
  - label: Astrometry & Distance
    value: "G = 15.700, d_plx = 2.87 kpc (18.3 sigma) vs d_XP = 2.79 kpc (2.8% lock); RUWE = 1.013"
  - label: 6D Kinematics
    value: "INBOUND v_r = -317.7 km/s, v_GC = 367.6 km/s, Z = +2.67 kpc, prograde L_z = +1480 kpc km/s"
  - label: Dual-Potential Orbit
    value: "r_apo = 38.4 kpc (McMillan17) / 50.6 kpc (MW2014), z_max = 12.6-13.9 kpc, r_peri = 3.38-3.48 kpc, e = 0.84-0.87"
  - label: 500-Draw MC Lock
    value: "r_apo = 38.0 [31.7, 48.7] kpc (91.4% > 30 kpc); r_peri = 3.39 [3.37, 3.46] kpc; d_min,LMC = 39.0 kpc"
  - label: Multi-Telescope Chemistry
    value: "DESI [Fe/H] = +0.24, [alpha/Fe] = +0.04 (SNR = 42.9); Gaia XP [M/H] = +0.30; RVS = +0.17"

reproduce:
  command: "python findings/code/gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway/reproduce.py"
      label: "Offline 6D Galactocentric transform and dual-potential orbit verifier"
    - path: "findings/code/gaia-dr4-1553105052348786176-supersolar-outer-halo-runaway/results.json"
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
**Gaia DR4 1553105052348786176** ($G = 15.70$, $18.3\sigma$ parallax) is an uncatalogued, triple-confirmed super-solar F/G turnoff star ($[\text{Fe/H}]_{\text{DESI}} = +0.24$, $[\text{M/H}]_{\text{XP}} = +0.30$, $[\alpha/\text{Fe}] = +0.04$) plunging inbound at $Z = +2.67\text{ kpc}$ ($v_{\text{GC}} = 368\text{ km/s}$). Dual-potential orbit integration reveals an $e = 0.84\text{--}0.87$ outer-halo loop reaching $r_{\text{apo}} = 38\text{--}51\text{ kpc}$ with $r_{\text{peri}} = 3.38\text{--}3.48\text{ kpc}$, diagnosing a violently kicked disk runaway rather than a central NSC ejection.

## Executive Summary (For Everyone)
Stars born in the Milky Way's thin disk normally stay in neat, circular orbits close to the galactic plane. Using DESI and Gaia DR4, we uncovered a metal-rich disk-type star ($1.7\times$ the Sun's iron) diving back toward the galaxy at 368 km/s like a boomerang after swinging 125,000 to 165,000 light-years out into the empty outer halo. Its closest approach stays well outside the central black hole, meaning it was violently kicked straight out of the galactic disk—likely by an exploding companion star or a gravitational sling inside a dense star cluster.

## Introduction
Identifying super-solar thin-disk stars kicked onto extreme bound outer-halo orbits constrains the high-velocity tail of binary-supernova and dynamical disk ejection mechanisms beyond the bright Gaia RVS frontier.

## Methods
We cross-matched zero-QSO DESI DR1 MWS spectra with bias-corrected Gaia DR4 astrometry to select single (`RUWE < 1.1`, zero multi-peak flags), high-altitude ($|Z| > 2\text{ kpc}$), super-solar stars with $v_{\text{GC}} > 300\text{ km/s}$. We verified distances against Gaia DR4 XP spectrophotometry and integrated 500 Monte Carlo orbits backward 600 Myr and forward 180 Myr in both `McMillan17` and `MWPotential2014`.

## Results
**Gaia DR4 1553105052348786176** (`DESI 2305843020781584716`, $d_{\text{plx}} = 2.87\text{ kpc}$ vs. $d_{\text{XP}} = 2.79\text{ kpc}$, $T_{\text{eff}} = 5962\text{ K}$, $\log g = 4.30$) has a consistent radial velocity between DESI ($-120.3 \pm 0.3\text{ km/s}$) and 67 Gaia DR4 RVS transits ($-130.5 \pm 10.6\text{ km/s}$), with triple-confirmed super-solar chemistry ($[\text{Fe/H}]_{\text{DESI}} = +0.24$, $[\text{M/H}]_{\text{XP}} = +0.30$, RVS $+0.17$; $[\alpha/\text{Fe}] = +0.04$). Currently moving inward ($v_r = -318\text{ km/s}$, $L_z = +1480\text{ kpc km/s}$), its orbit reaches $r_{\text{apo}} = 38.4\text{ kpc}$ (`McMillan17`) to $50.6\text{ kpc}$ (`MW2014`) with $z_{\max} = 12.6\text{--}13.9\text{ kpc}$ (91.4% of MC draws $> 30\text{ kpc}$) and $d_{\min,\text{LMC}} = 39.0\text{ kpc}$. Its pericenter remains tightly locked at $r_{\text{peri}} = 3.38\text{--}3.48\text{ kpc}$ (0% $< 3\text{ kpc}$), ruling out an Sgr A* / Nuclear Star Cluster origin.

## Discussion & Conclusion
Combining thin-disk super-solar chemistry with a 38–51 kpc halo excursion and an inner-disk pericenter demonstrates that disk-born stars can be flung deep into the outer halo without approaching the Galactic Center. High-resolution follow-up spectroscopy searching for supernova-ejecta pollution or rapid rotation can distinguish between a disrupted massive binary and a dynamical cluster kick.
