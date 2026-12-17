---
id: gaia-dr4-1164484419857659904-ultrametalrich-inner-bulge-halo-ejecta
name: "Gaia DR4 1164484419857659904: Ultra-Metal-Rich ([Fe/H] = +0.41) Outbound Inner-Bulge Halo Ejecta"
short_description: "Ultra-metal-rich ([Fe/H]=+0.41, Gaia XP +0.43) G-dwarf outbound at Z=+2.44 kpc from inner bulge 15.5 Myr ago"
claim: >-
  Gaia DR4 1164484419857659904 (G = 16.95) is an uncatalogued, single ultra-metal-rich G-dwarf
  ([Fe/H]_DESI = +0.41, [M/H]_XP = +0.426, [alpha/Fe] = -0.01) flying directly outbound at Z = +2.44 kpc
  (v_GC = 341 km/s, v_r = +297 km/s). Dual-potential 6D integration traces it directly back into the
  inner Galactic bulge/bar (r_peri = 2.46-2.52 kpc, disk crossing R = 2.66 kpc) just 13-16 Myr ago
  (94.8% < 3 kpc across 500 Monte Carlo draws).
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
  figure: "findings/assets/gaia-dr4-1164484419857659904-ultrametalrich-inner-bulge-halo-ejecta/figure.webp"
  figure_caption: >-
    A: Galactocentric (X, Y) backward (McMillan17 solid, MW2014 dashed, 45 MC ribbons) and forward (+80 Myr
    dotted) orbits launching outbound from the inner bulge/bar. B: Meridional (R, Z) trajectory reaching
    Z = +2.44 kpc (z_max = 7.8-9.0 kpc, e = 0.80). C: DESI [Fe/H] = +0.41 locked within 0.016 dex of Gaia XP
    [M/H] = +0.43 vs 1,368 |Z| >= 2 kpc halo peers. D: 500-draw MC pericenter distribution (94.8% < 3 kpc).

coords:
  ra_deg: 232.485845
  dec_deg: 8.068254
  epoch_mjd: null

identifiers:
  - "Gaia DR4 1164484419857659904"
  - "DESI 39627981408175122"

summary_rows:
  - label: Astrometry & Distance
    value: "G = 16.947, d_plx = 3.26 kpc (6.9 sigma) vs d_XP = 3.29 kpc (0.9% lock); RUWE = 0.999"
  - label: 6D Kinematics
    value: "OUTBOUND v_r = +296.8 km/s, v_GC = 341.1 km/s, Z = +2.44 kpc, L_z = +995 kpc km/s"
  - label: Dual-Potential Orbit
    value: "r_peri = 2.46 kpc (McMillan17) / 2.52 kpc (MW2014) @ 15.5 Myr ago; r_apo = 22-26 kpc, e = 0.80"
  - label: 500-Draw MC Lock
    value: "r_peri = 2.42 [1.87, 2.79] kpc (94.8% < 3 kpc, 23.4% < 2 kpc); d_min,LMC = 32.8 kpc"
  - label: Multi-Telescope Chemistry
    value: "DESI [Fe/H] = +0.41, [alpha/Fe] = -0.01 (SNR = 28.5); Gaia XP [M/H] = +0.426; RVS = +0.17"

reproduce:
  command: "python findings/code/gaia-dr4-1164484419857659904-ultrametalrich-inner-bulge-halo-ejecta/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-1164484419857659904-ultrametalrich-inner-bulge-halo-ejecta/reproduce.py"
      label: "Offline 6D Galactocentric transform and dual-potential orbit verifier"
    - path: "findings/code/gaia-dr4-1164484419857659904-ultrametalrich-inner-bulge-halo-ejecta/results.json"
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
**Gaia DR4 1164484419857659904** ($G = 16.95$) is an uncatalogued, single ultra-metal-rich G-dwarf ($[\text{Fe/H}]_{\text{DESI}} = +0.41$, $[\text{M/H}]_{\text{XP}} = +0.426$, $[\alpha/\text{Fe}] = -0.01$) flying directly outbound at $Z = +2.44\text{ kpc}$ ($v_{\text{GC}} = 341\text{ km/s}$). Dual-potential backward integrations trace it directly back into the inner Galactic bulge/bar ($r_{\text{peri}} = 2.46\text{--}2.52\text{ kpc}$, disk crossing $R = 2.66\text{ kpc}$) just $13\text{--}16\text{ Myr}$ ago, with 94.8% of 500 Monte Carlo draws inside $3\text{ kpc}$.

## Executive Summary (For Everyone)
Stars with more than twice the Sun's iron content are almost exclusively born in the dense, heavily enriched inner bulge of the Milky Way. Using DESI spectroscopy and Gaia DR4 astrometry, we found an exceptionally iron-rich Sun-like star ($2.6\times$ solar iron, confirmed independently by both telescopes) soaring 8,000 light-years above the galactic plane at 341 km/s. Rewinding its 3D path places it right inside the galaxy's central bar just 15 million years ago, showing it was recently flung out into the halo on an elongated 70,000-light-year orbit.

## Introduction
Ultra-metal-rich ($[\text{Fe/H}] > +0.40$) stars found several kiloparsecs above the Galactic plane serve as clean chemical tracers of violent dynamical ejections from the inner Milky Way bulge and bar.

## Methods
We screened zero-QSO DESI DR1 Milky Way Survey stars cross-matched with bias-corrected Gaia DR4 astrometry for single (`RUWE < 1.1`, zero multi-peak flags), high-altitude ($|Z| > 2\text{ kpc}$), super-solar ($[\text{Fe/H}] \ge +0.15$) stars with $v_{\text{GC}} > 300\text{ km/s}$. Distances were cross-checked against Gaia DR4 XP spectrophotometry, and 500 Monte Carlo 6D orbits (with a $0.020\text{ mas}$ systematic parallax floor) were integrated in `McMillan17` and `MWPotential2014`.

## Results
**Gaia DR4 1164484419857659904** (`DESI 39627981408175122`, $T_{\text{eff}} = 5750\text{ K}$, $\log g = 4.55$) exhibits a 0.9% distance lock ($d_{\text{plx}} = 3.26\text{ kpc}$ vs. $d_{\text{XP}} = 3.29\text{ kpc}$) and a $0.016\text{ dex}$ two-telescope metallicity lock ($[\text{Fe/H}]_{\text{DESI}} = +0.41$, $[\text{M/H}]_{\text{XP}} = +0.426$, Gaia RVS $+0.17$), placing it in the top 3.95% of 1,368 $|Z| \ge 2\text{ kpc}$ halo peers and far above every Milky Way globular cluster. Moving directly outward ($v_r = +297\text{ km/s}$, $W = +140\text{ km/s}$) on an $e = 0.80\text{--}0.82$ orbit reaching $r_{\text{apo}} = 22\text{--}26\text{ kpc}$ and $z_{\max} = 7.8\text{--}9.0\text{ kpc}$, it traces back to $r_{\text{peri}} = 2.46\text{ kpc}$ (`McMillan17`) and $2.52\text{ kpc}$ (`MW2014`) $15.5\text{ Myr}$ ago ($94.8\% < 3\text{ kpc}$ in MC; $d_{\min,\text{LMC}} = 32.8\text{ kpc}$).

## Discussion & Conclusion
Its extreme metallicity ($[\text{Fe/H}] \approx +0.42$), solar $[\alpha/\text{Fe}]$, and recent $13\text{--}15\text{ Myr}$ outbound trajectory from the inner bulge/bar strongly point to an impulsive inner-Galaxy ejection via a binary supernova kick or dense cluster/bar scattering. Multi-epoch spectroscopy to verify radial-velocity constancy and measure detailed light- and neutron-capture element abundances will pinpoint the exact ejection channel.
