---
parent: roman-gaia-dr4-runaway-velocity-tail
id: hunt-audit
title: "Live Gaia DR4 audit: all 8 top 'hypervelocity/runaway' tail stars are strongly bound in Galactocentric frame (142–430 km/s)"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-14
summary: "Auditing the 8 fastest Roman-Gaia DR4 tail stars (v_tan=340–627 km/s) shows all 8 are bound halo stars after DR4 parallax bias (-0.055 mas) and solar reflex (v_GC,min=142–430 km/s, 1.65–14.2σ below v_esc), with 0 RVs, 0 GC/cluster origins, and a spurious_signal flag on 1084-2587."
evidence:
  - label: Bias + solar reflex drop
    value: "All 5 HYPER≥400 stars drop well below v_esc (~550 km/s): 1049-146843 627→v_GC,min=394 (-1.65σ), 1084-5379 509→430 (-2.53σ), 1084-2587 428→324 (-6.32σ), 1084-23581 415→218 (-4.34σ), 1084-15389 407→294 (-5.85σ)"
  - label: Next 3 robust targets
    value: "1084-20364 (v_tan 348): v_GC,min=166.3 km/s (-5.17σ); 1049-104752 (v_tan 346, SIMBAD COSMOS 1942755 PM*): 141.9 km/s (-14.16σ); 1084-8061 (v_tan 340): 257.0 km/s (-5.11σ)"
  - label: DR4 astrometry & flag
    value: "Omitted tentative_parallax_bias (-0.053 to -0.060 mas) inflates 1/π distances by 6–19%; 1084-2587 (1652301960614570368) triggers spurious_signal (astro_circ_freq=0.0331 d^-1, log10 FAP=-3.06, scan_chi2=2.40, F2=5.51)"
  - label: 3D RV & traceback
    value: "0 valid RVs in Gaia DR4/DR3 RVS, LAMOST DR9, RAVE DR6, SIMBAD (1652301960614570368 all_source_rvs is invalid S/N=0.92 noise); no GC or star-cluster traceback"
  - label: Hunt-fit & verdict
    value: "Adjacent 2D heliocentric tail measurement (honestly caveated) that does not meet galactic-centre-cluster-hvs (0 RVs, 0 GC/cluster origins, 0/8 top stars unbound) — Tier D"
---

## Findings

### Scope & Prior Art
This submission is framed as a `measurement` (`kind: gaia-dr4-velocity-tail`) characterizing the 2D **heliocentric** transverse-velocity tail (`v_tan = 4.74047 × μ / ϖ ≥ 250 km/s`) among Gaia DR4 `ϖ/σ_ϖ ≥ 5` counterparts in Roman WFI commissioning fields 1049 (COSMOS), 1062 (EDFS), and 1084 (PFAC). The authors transparently caveat that they lack radial velocities, omit solar-reflex removal, and make no Galactic-Centre or birth-site claim. Live SIMBAD checks note that `1049-104752` (`3836269088049910912`) is already catalogued as `COSMOS 1942755` (`PM*`), while the other audited targets have `0` SIMBAD stellar matches (nearby COSMOS2015/2020 galaxies only for `1049-146843`). Zero valid RVs exist for any of the 8 top stars in Gaia DR4/DR3 RVS, LAMOST DR9 LRS/MRS, RAVE DR6, or SIMBAD (`1652301960614570368` has only an invalid `rv_expected_sig_to_noise = 0.92` noise row in `gaiadr4.all_source_rvs`).

### Independent Live Gaia DR4, Parallax-Bias, & Galactocentric Kinematics Audit
Auditing all **5 `HYPER≥400`** stars (4 claimed-new + 1 `gaia4pm` update) plus the **3 next-fastest** claimed-new targets via live `gaiadr4.gaia_source`, `gaiadr4.spurious_signal`, `gaiadr4.ap_xp`, and `gaiadr3.gaia_source` uncovers two major physical corrections omitted from the heliocentric `v_tan` table:

1. **Omitted Gaia DR4 parallax zero-point bias:** All 8 stars have `tentative_parallax_bias = -0.053` to `-0.060 mas`. Using raw `1/ϖ` overestimates distances by **6%–19%** (`v_tan` inflated by `32–69 km/s`).
2. **Solar reflex motion (~246 km/s):** Transforming bias-corrected astrometry to the Galactocentric frame (`R0 = 8.122 kpc`, `v_sun = (12.9, 245.6, 7.78) km/s`, Gala `MilkyWayPotential` `v_esc ≈ 542–555 km/s`) shows **0 of 8 top candidates are unbound** — every single one is a normal bound halo star (`1.65σ` to `14.16σ` *below* escape speed):

| Target (Gaia DR4 ID) | Claimed `v_tan` | `ϖ_corr ± σ` (mas) | `v_tan,corr` | `v_GC,min` (km/s) | `N_σ` vs `v_esc` | DR4 `ap_xp` / Notes |
|---|---:|---:|---:|---:|---:|---|
| `1049-146843` (`3836388208967847424`) | 627 | `0.921 ± 0.117` | 588.6 | **394.1** | **-1.65σ** | `d=1.08 kpc`, `[M/H]=-0.91` (`gaia4pm`) |
| `1084-5379` (`1651517970167669248`) | 509 | `0.829 ± 0.069` | 476.8 | **429.5** | **-2.53σ** | `d=1.25 kpc`; DR3 `π=0.939` (`-1.22σ` shift) |
| `1084-2587` (`1652301960614570368`) | 428 | `0.493 ± 0.029` | 379.3 | **323.5** | **-6.32σ** | **`spurious_signal`: `circ_freq=0.0331`, `FAP=-3.06`, `F2=5.51`** |
| `1084-23581` (`1652404421354731392`) | 415 | `0.332 ± 0.036` | 346.7 | **217.5** | **-4.34σ** | `d=3.11 kpc`, `[M/H]=-1.17` |
| `1084-15389` (`1651968636792088576`) | 407 | `0.602 ± 0.043` | 369.8 | **293.7** | **-5.85σ** | `d=1.64 kpc`, `[M/H]=-0.62` |
| `1084-20364` (`1651576248580427136`) | 348 | `0.296 ± 0.032` | 283.4 | **166.3** | **-5.17σ** | `d=3.43 kpc`, `[M/H]=-0.62` |
| `1049-104752` (`3836269088049910912`) | 346 | `0.862 ± 0.034` | 322.4 | **141.9** | **-14.16σ** | `d=1.17 kpc`; SIMBAD `COSMOS 1942755` (`PM*`) |
| `1084-8061` (`1652362738695969792`) | 340 | `0.732 ± 0.070` | 315.6 | **257.0** | **-5.11σ** | `d=1.43 kpc`, `[M/H]=-0.60` |

- **Additional astrometric check:** While 7/8 stars show clean Gaia DR4 single-star fits (`RUWE = 0.96–1.04`, `excess_noise = 0.0`, DR3↔DR4 consistent), the #2 claimed-new "hypervelocity-leaning" star **`1084-2587` (`1652301960614570368`)** triggers a live `gaiadr4.spurious_signal` periodicity warning (`astro_circ_freq = 0.03312 d⁻¹`, `log10(FAP) = -3.06`, `astro_scanangle_red_chi2 = 2.40`, `astro_scanangle_f2 = 5.51`).

### Hunt-Fit & Verdict
- **Hunt-fit (`galactic-centre-cluster-hvs`):** **Does not meet criteria.** The submission is an adjacent 2D heliocentric velocity-tail catalog with zero radial velocities, zero Sgr A* or star-cluster tracebacks, and zero unbound stars among its 8 fastest objects once Gaia DR4 parallax zero-point bias and solar reflex motion are applied.
- **Verdict:** Clean Roman+Gaia crossmatch engineering with honest caveats, but none of its top "hypervelocity-leaning" or lead "runaway" stars survives basic Galactocentric conversion (`v_GC,min = 142–430 km/s`, `1.65–14.2σ` below `v_esc`) and it is off-target for the 3D GC/cluster HVS hunt (**Tier D**).
