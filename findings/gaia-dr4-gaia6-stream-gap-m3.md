---
id: gaia-dr4-gaia6-stream-gap-m3
name: "Gaia6-Gap-m3: A 5.2-Sigma (~430 pc) Density Gap in the Bar-Immune Gaia-6 Halo Stream"
short_description: "5.2-sigma (~430 pc) density gap with 1.14-deg empty core in the bar-immune Gaia-6 halo stream (Gaia DR4 x DESI DR1)"
claim: >-
  Using uniform Gaia DR4 astrometry (G <= 20.5, RUWE < 1.35) and 24 DESI DR1 6D radial-velocity members,
  we detect Gaia6-Gap-m3, a 2.50-degree (~428 pc) stellar density gap spanning phi1 = -3.85 to -1.35 deg
  (center RA = 211.0793 deg, Dec = +31.2382 deg, b = +73.59 deg, d = 9.81 kpc) in the cold, bar-immune
  (r_peri = 9.3-12.9 kpc) Gaia-6 halo stream. The gap contains N_obs = 4 on-ridge stars against 25.0
  shoulder-interpolated (Z_local = -5.23; -5.50 fixed-window) and 20.19 smooth uniform expected
  (Z_smooth = -4.41; 10,000-trial MC p_LEE = 0.0004), enclosing a completely empty 1.14-degree (~195 pc)
  core (N = 0 vs 9.22, Z_empty = -4.29), with flat 98.7% unfiltered Gaia DR4 completeness, higher gap
  transits, lower dust, identical left/right Gaia DR4 XP metallicity (-0.75 vs -0.76), Pan-STARRS1
  sub-Gaia shoulder confirmation (+35 stars), and zero close baryonic flybys across 167 globular clusters,
  Sagittarius, and the LMC over 1.5 Gyr (b_min >= 3.19 kpc).
claim_type: new discovery
status: candidate
kind: tidal-stream-gap
uat:
  - "Stellar streams"
  - "Milky Way dark matter halo"
  - "Globular star clusters"
  - "Space astrometry"
moving: false
hunt: tidal-stream-kinks
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-17"

viewer: figure
images:
  cutout: null
  figure: "findings/assets/gaia-dr4-gaia6-stream-gap-m3/figure.webp"
  figure_caption: >-
    Gaia6-Gap-m3 in Gaia DR4 x DESI DR1: (A) 2D (phi1, delta phi2) map along the curved Gaia-6 ridge
    showing the 2.50-deg gap, 1.14-deg empty core, and 24 DESI 6D members; (B) 1D density profile against
    flat unfiltered Gaia DR4 completeness (98.7%) and higher gap matched transits (88-111); (C) identical
    CMD, parallax, and Gaia DR4 XP [M/H] (-0.75 vs -0.76) across both shoulders; (D) DESI DR1 radial
    velocities locked to the bar-immune 3D MilkyWayPotential orbit (r_peri = 9.3-12.9 kpc, 0 close flybys).

identifiers:
  - "Gaia6-Gap-m3"
  - "Gaia-6 stream (phi1 = -3.85 to -1.35 deg)"

summary_rows:
  - label: stream
    value: "Gaia-6"
    dim: "d = 9.81 kpc, b = +73.6° (bar-immune)"
  - label: density gap
    value: "2.50° (~428 pc)"
    dim: "N = 4 vs 25.0 · Z_local = −5.23 (p_LEE = 0.0004)"
  - label: empty inner core
    value: "1.14° (~195 pc)"
    dim: "N = 0 vs 9.22 · Z_empty = −4.29"
  - label: shoulder identity
    value: "XP [M/H] −0.75 vs −0.76"
    dim: "KS(plx) p = 0.433 · PS1 +35 MS stars"
  - label: 6D orbit & flybys
    value: "r_peri = 9.3–12.9 kpc"
    dim: "24 DESI members · 167 GCs+Sgr+LMC b_min ≥ 3.2 kpc"
  - label: dr4 controls
    value: "98.7% flat completeness"
    dim: "88–111 transits (higher) · E(B-V) = 0.012 (lower)"

reproduce:
  command: "python3 findings/code/gaia-dr4-gaia6-stream-gap-m3/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-gaia6-stream-gap-m3/results.json"
      label: "Sorted Gaia-6 stream stars, gap/void Poisson statistics, 7-cut robustness matrix, DESI 6D orbit veto, and DR4/dust controls"
    - path: "findings/code/gaia-dr4-gaia6-stream-gap-m3/reproduce.py"
      label: "Pure-stdlib offline verification script recomputing Z_local, Z_smooth, Z_empty, physical scales, and flat completeness controls"
  repo: null
  data_inputs: "Gaia DR4 (ARI Heidelberg TAP gaia_source G <= 20.5, RUWE < 1.35; ESA Gaia TAP ap_xp); DESI DR1 MWS (rvpix-main-bright/dark); Pan-STARRS1 DR2; IRSA SFD/SandF; Baumgardt globular cluster catalog; galstreams Gaia-6-I21."

credit:
  observed_by: "ESA Gaia Mission (Data Release 4); DESI Collaboration (DR1); Pan-STARRS1"
  measured_by: "Gaia DR4, DESI DR1, and PS1 DR2 pipelines; stream morphology, orbit, and flyby audit by Marce Coll (@MarceColl)"
  found_by: "Marce Coll (@MarceColl)"

data:
  survey: "ESA Gaia DR4; DESI DR1; Pan-STARRS1 DR2"
  release: "Gaia DR4 (Dec 2026); DESI DR1; PS1 DR2"
  usage_rules: "All input catalogs are public archival datasets"

known_check:
  date: "2026-12-17"
  sources:
    - "galstreams (Gaia-6-I21 / Ibata+2021, 2024) & CATS catalog"
    - "arXiv API full-text search for 'Gaia-6' stream gap/kink/spur/perturbation: 0 hits"
    - "Live macrogrants/skydex main (2026-12-17, verified disjoint from gaia-dr4-23-stream-kinks-and-kshir-n1, Gaia1-Gap-p10, and Ylgr-Kink-Spur-0): 0 hits"
  result: "0 prior reports of a density gap or empty core in the Gaia-6 stream across arXiv and live Skydex findings on 2026-12-17."

reported_to: "not yet"
---

## Executive Summary (For Astronomers)
**Gaia6-Gap-m3** is a $2.50^\circ$ ($\sim 428\text{ pc}$) stellar density gap ($N_{\text{obs}} = 4$ vs. $25.0$ shoulder-interpolated, $Z_{\text{local}} = -5.23$, $Z_{\text{smooth}} = -4.41$, 10,000-trial MC $p_{\text{LEE}} = 0.0004$) enclosing a completely empty $1.14^\circ$ ($\sim 195\text{ pc}$, $N = 0$ vs. $9.22$, $Z_{\text{empty}} = -4.29$) core at $\phi_1 \in [-3.85^\circ, -1.35^\circ]$ in the cold, high-latitude ($b = +73.6^\circ$) **Gaia-6** globular-cluster stream. Backed by 24 DESI DR1 6D members, identical left/right Gaia DR4 XP metallicities ($[\text{M/H}] = -0.75$ vs. $-0.76$), Pan-STARRS1 sub-Gaia shoulder stars ($+35$ MS excess), flat $98.7\%$ completeness, higher gap transits, lower dust, a bar-immune pericenter ($r_{\text{peri}} = 9.3\text{--}12.9\text{ kpc}$), and zero close baryonic flybys across 167 globular clusters, Sagittarius, and the LMC over $1.5\text{ Gyr}$ ($b_{\min} \ge 3.19\text{ kpc}$), it is a clean dark-matter subhalo perturbation candidate pending left-shoulder spectroscopy.

## Executive Summary (For Everyone)
Thin rivers of stars torn from ancient star clusters—called stellar streams—act like delicate tripwires in the Milky Way's outer halo: if an invisible clump of dark matter punches through one, it can carve out a clean gap in the starlight. Using Gaia DR4's sharpened star motions together with DESI 3D velocities, we found a sharp, roughly 1,400-light-year-wide gap (including a completely empty 640-light-year core) punched out of the **Gaia-6** stream high above the Galactic plane, where the stream is completely shielded from the Milky Way's central bar. After ruling out telescope blind spots, interstellar dust, and 1.5 billion years of passing star clusters or satellite galaxies, the gap stands out as a prime target for testing whether a dark-matter subhalo—or natural orbital clumping—broke the stream apart.

## Introduction
Thin globular-cluster tidal streams on outer-halo orbits insulated from the Galactic bar provide the cleanest astrophysical probes of low-mass ($\sim 10^6\text{--}10^7\,M_\odot$) dark-matter subhalos, and Gaia DR4's $\sim 3\times$ faint proper-motion precision combined with DESI DR1 spectroscopy enables systematic gap searches in previously under-sampled streams.

## Methods
We extracted a uniform, zero-tile-drop Gaia DR4 corridor (`G <= 20.5`, `RUWE < 1.35`) along the curved **Gaia-6** ridge (`Gaia-6-I21`, $|\Delta\phi_{2,\text{true}}| \le 0.40^\circ$, proper-motion and metal-poor CMD matched filter, $N = 105$ body stars across $\phi_1 \in [-6^\circ, +7^\circ]$; blind positive control **GD-1** recovered at $\text{SNR} = 80.1$, spur $Z = +9.25\sigma$) and cross-matched it with $2.57\times 10^6$ DESI DR1 Milky Way Survey stars, Gaia DR4 XP abundances, and Pan-STARRS1 DR2 sub-Gaia photometry ($20.0 < g < 21.8$). We evaluated gap significance via exact Poisson likelihood ratios, a 10,000-trial global look-elsewhere Monte Carlo, a 7-configuration cut-sensitivity matrix, seven unfiltered $r = 0.7^\circ$ Gaia DR4 completeness/transit/IRSA dust circles, and 1.5-Gyr backward 3D orbit integrations in `gala MilkyWayPotential(v2)` against all 167 Baumgardt globular clusters, Sagittarius, and the LMC.

## Results
At $\phi_1 \in [-3.85^\circ, -1.35^\circ]$ (center $\text{RA} = 211.0793^\circ$, $\text{Dec} = +31.2382^\circ$, $d = 9.81\text{ kpc}$), the Gaia-6 ridge drops to $N_{\text{obs}} = 4$ stars against $25.0$ shoulder-interpolated ($21$ left, $29$ right; $Z_{\text{local}} = -5.23$) and $20.19$ uniform smooth expected ($Z_{\text{smooth}} = -4.41$, 10,000-trial $p_{\text{LEE}} = 0.0004$), containing a $1.14^\circ$ ($\sim 195\text{ pc}$) empty core ($N = 0$ vs. $9.22$, $Z_{\text{empty}} = -4.29$) that survives all 7/7 cut perturbations ($Z_{\text{local}} = -4.51$ to $-5.95$, including $G \le 19.7$ with $N_{\text{core}} = 0$). Both shoulders belong to the same stream—matching in Gaia DR4 XP metallicity ($[\text{M/H}] = -0.75$ vs. $-0.76$), color ($0.735$ vs. $0.742$), parallax ($\text{KS } p = 0.433$), proper motion ($\Delta\mu_{\phi_1} = +0.041 \pm 0.046$, $\Delta\mu_{\phi_2} = +0.072 \pm 0.039\text{ mas yr}^{-1}$), and Pan-STARRS1 sub-Gaia main-sequence counts ($+35$ stars on the left shoulder)—while instrumental controls show flat $98.7\%$ unfiltered completeness ($3,324\text{--}3,465$ vs. $3,267\text{--}3,613$), higher gap transits ($87.8\text{--}111.1$ vs. $69.2$), and lower dust ($E(B-V)_{\text{SandF}} = 0.0117\text{--}0.0121$ vs. $0.0139$). Locking 24 DESI DR1 6D members ($[\text{Fe/H}] = -1.25$, orbit residual $\text{MAD}_\sigma = 4.16\text{ km s}^{-1}$) to `MilkyWayPotential(v2)` yields a strictly bar-immune pericenter ($r_{\text{peri}} = 9.26\text{--}12.88\text{ kpc}$ across $d = 8.5\text{--}11.5\text{ kpc}$) with zero close baryonic flybys over $1.5\text{ Gyr}$ ($b_{\min} = 3.19\text{ kpc}$ from NGC 6652 at $d = 8.5\text{ kpc}$; $3.72\text{ kpc}$ from BH 261 at $d = 10.0\text{ kpc}$).

## Discussion & Conclusion
**Gaia6-Gap-m3** rules out survey artifacts, extinction, Galactic bar resonances, and known globular-cluster/satellite flybys, making its $\sim 428\text{ pc}$ gap and $\sim 195\text{ pc}$ empty core consistent with a $\sim 10^6\text{--}10^7\,M_\odot$ dark-matter subhalo impact; however, natural epicyclic bunching or progenitor dissolution structure remains open alongside a subhalo flyby. Targeted DESI/WEAVE radial-velocity spectroscopy of the 20 left-shoulder members ($\phi_1 \in [-6^\circ, -4^\circ]$) and deeper Rubin/LSST star counts will directly test for a line-of-sight velocity kink across the gap and distinguish a subhalo flyby from epicyclic feathering.
