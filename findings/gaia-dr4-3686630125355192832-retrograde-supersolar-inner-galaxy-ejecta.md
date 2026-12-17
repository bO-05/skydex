---
id: gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta
name: "Gaia DR4 3686630125355192832: Retrograde Super-Solar Outbound Inner-Galaxy Halo Ejecta"
short_description: "Super-solar ([Fe/H]=+0.22) retrograde star outbound at Z=+3.84 kpc, traced to r_peri=1.50 kpc 18.5 Myr ago"
claim: >-
  Gaia DR4 3686630125355192832 (G = 16.55) is an uncatalogued, single super-solar subgiant
  ([Fe/H]_DESI = +0.22, [M/H]_XP = +0.15, [alpha/Fe] = -0.02) flying directly outbound at Z = +3.84 kpc
  (v_GC = 329 km/s, v_r = +318 km/s) on a retrograde orbit (L_z = -424 kpc km/s). Dual-potential 6D
  orbit integration traces it back to r_peri = 1.50-1.55 kpc just 18.5 Myr ago (93% < 2 kpc across 500
  Monte Carlo draws), making it a strong faint-regime Nuclear Star Cluster / inner-bulge ejecta candidate.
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
  figure: "findings/assets/gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta/figure.webp"
  figure_caption: >-
    A: Galactocentric (X, Y) backward (McMillan17 solid, MW2014 dashed, 45 MC ribbons) and forward (+80 Myr
    dotted) orbits passing through the inner 2 kpc core zone. B: Meridional (R, Z) trajectory reaching
    Z = +3.84 kpc (z_max = 15-18 kpc, e = 0.89). C: DESI [Fe/H] = +0.22 and Gaia XP [M/H] = +0.15 vs 1,368
    |Z| >= 2 kpc halo peers. D: 500-draw MC pericenter distribution (93% < 2 kpc).

coords:
  ra_deg: 199.987407
  dec_deg: -0.910447
  epoch_mjd: null

identifiers:
  - "Gaia DR4 3686630125355192832"
  - "DESI 2305843036677997360"

summary_rows:
  - label: Astrometry & Distance
    value: "G = 16.552, d_plx = 4.36 kpc (5.7 sigma) vs d_XP = 4.23 kpc; RUWE = 0.965"
  - label: 6D Kinematics
    value: "OUTBOUND v_r = +318.3 km/s, v_GC = 329.0 km/s, Z = +3.84 kpc, retrograde L_z = -424 kpc km/s"
  - label: Dual-Potential Orbit
    value: "r_peri = 1.50 kpc (McMillan17) / 1.55 kpc (MW2014) @ 18.5 Myr ago; r_apo = 25-30 kpc, e = 0.89"
  - label: 500-Draw MC Lock
    value: "r_peri = 1.27 [1.09, 1.48] kpc (93.0% < 2 kpc, 97.0% < 3 kpc); d_min,LMC = 49.4 kpc"
  - label: Multi-Telescope Chemistry
    value: "DESI [Fe/H] = +0.22, [alpha/Fe] = -0.02 (SNR = 24.3); Gaia XP [M/H] = +0.15; RVS = +0.10"

reproduce:
  command: "python findings/code/gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta/reproduce.py"
      label: "Offline 6D Galactocentric transform and dual-potential orbit verifier"
    - path: "findings/code/gaia-dr4-3686630125355192832-retrograde-supersolar-inner-galaxy-ejecta/results.json"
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
**Gaia DR4 3686630125355192832** ($G = 16.55$) is an uncatalogued, single super-solar subgiant ($[\text{Fe/H}]_{\text{DESI}} = +0.22$, $[\text{M/H}]_{\text{XP}} = +0.15$, $[\alpha/\text{Fe}] = -0.02$) traveling directly outbound at $Z = +3.84\text{ kpc}$ ($v_{\text{GC}} = 329\text{ km/s}$) on a retrograde orbit ($L_z = -424\text{ kpc km/s}$). Dual-potential backward integrations trace it back to $r_{\text{peri}} = 1.50\text{--}1.55\text{ kpc}$ just $18.5\text{ Myr}$ ago (93% $< 2\text{ kpc}$ across 500 Monte Carlo draws), establishing a strong DESI-faint-regime Nuclear Star Cluster / inner-bulge ejecta candidate.

## Executive Summary (For Everyone)
Stars orbiting high above the Milky Way's disk are almost always ancient and metal-poor, whereas iron-rich stars form deep inside the galaxy's crowded core. By combining DESI spectra with Gaia DR4 3D motions, we caught an iron-rich star ($1.7\times$ the Sun's iron) currently 12,500 light-years above the disk, rocketing outward at 329 km/s while orbiting backwards against the rest of the galaxy. Rewinding gravity shows it was violently launched out of the Milky Way's inner core roughly 18 million years ago, likely by a gravitational slingshot near the central black hole or a binary supernova explosion.

## Introduction
Chemically tagging super-solar stars on plunging halo orbits provides a direct way to identify stars dynamically ejected from the Milky Way's Nuclear Star Cluster and inner bulge, yet existing APOGEE and Gaia RVS searches are largely limited to $G \lesssim 15.5$.

## Methods
We cross-matched zero-QSO DESI DR1 Milky Way Survey optical spectra (`|rr_z| <= 0.005`, `|vrad - c*rr_z| <= 40 km/s`, `rvs_warn = 0`) with bias-corrected Gaia DR4 astrometry to isolate single (`RUWE < 1.1`, zero multi-peak flags), high-altitude ($|Z| > 2\text{ kpc}$), super-solar ($[\text{Fe/H}] \ge +0.15$) stars with $v_{\text{GC}} > 300\text{ km/s}$. We independently verified distances against Gaia DR4 XP spectrophotometry and integrated 500 Monte Carlo orbits (including a $0.020\text{ mas}$ systematic parallax floor) in both `McMillan17` and `MWPotential2014`.

## Results
**Gaia DR4 3686630125355192832** (`DESI 2305843036677997360`, $d_{\text{plx}} = 4.36\text{ kpc}$ vs. $d_{\text{XP}} = 4.23\text{ kpc}$, $T_{\text{eff}} = 5467\text{ K}$, $\log g = 4.05$) has triple-confirmed super-solar chemistry ($[\text{Fe/H}]_{\text{DESI}} = +0.22$, $[\text{M/H}]_{\text{XP}} = +0.15$, Gaia RVS $+0.10$) with solar $[\alpha/\text{Fe}] = -0.02$, placing it in the top 6.1% metallicity tail of 1,368 $|Z| \ge 2\text{ kpc}$ halo peers. It moves outward ($v_r = +318\text{ km/s}$) on an eccentric ($e = 0.89\text{--}0.90$), retrograde ($L_z = -424\text{ kpc km/s}$, 99% retrograde) halo loop reaching $r_{\text{apo}} = 25\text{--}30\text{ kpc}$ and $z_{\max} = 15\text{--}18\text{ kpc}$. Backward integration locks its pericenter to $r_{\text{peri}} = 1.50\text{ kpc}$ (`McMillan17`) and $1.55\text{ kpc}$ (`MW2014`) $18.5\text{ Myr}$ ago ($1.27\,[1.09, 1.48]\text{ kpc}$ in MC; 93% $< 2\text{ kpc}$), crossing the Galactic plane at $R = 2.20\text{ kpc}$ $15.2\text{ Myr}$ ago and remaining $49.4\text{ kpc}$ from the LMC.

## Discussion & Conclusion
The combination of super-solar, solar-$\alpha$ abundances, retrograde motion, and a recent outbound launch from the inner $1.5\text{ kpc}$ rules out an accreted halo or quiescent thick-disk origin, pointing instead to a sub-escape Hills-mechanism ejection, inner-bulge binary supernova kick, or bar-resonance scattering. Follow-up high-resolution spectroscopy measuring $[\text{N/Fe}]$, $[\text{Na/Fe}]$, and multi-epoch radial-velocity stability will distinguish an NSC slingshot from an inner-bulge binary disruption.
