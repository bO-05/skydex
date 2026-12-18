---
id: gaia-dr4-hypervelocity-m-subdwarfs
name: "Two Unclaimed Gaia DR4 Extreme-Velocity Halo / Unbound-Edge M-Subdwarfs"
batch_count: 2
short_description: "Two unclaimed extreme-velocity halo M-subdwarfs (nominal v_GC,min = 561 & 577 km/s; bound within +1 sigma)"
claim: "100,000-draw Monte Carlo parallax + zero-point-systematic propagations identify two unclaimed, astrometrically clean (RUWE = 0.965 & 0.997, excess_noise = 0.0, ipd_frac_multi_peak = 0) Gaia DR4 extreme-velocity halo / unbound-edge M-subdwarfs whose nominal RV-invariant minimum Galactocentric speeds sit above the Deason et al. (2019) local escape speed (531.7 km/s) while remaining gravitationally bound within +1 sigma parallax uncertainty: Gaia DR4 6803979236321664000 (v_GC,min = 560.7 [498.4, 643.1] km/s, P>531.7 = 66.6%, P>450 = 97.7%) and Gaia DR4 1179724436996819328 (v_GC,min = 577.2 [488.5, 696.8] km/s, P>531.7 = 68.4%, P>450 = 93.5%; 501.9 km/s at ap_xp 661 pc). Neither star has a measured RV and no Galactic Centre or globular-cluster ejection origin is claimed."
claim_type: new discovery
status: candidate
kind: high-velocity-halo-subdwarfs
moving: false
known_host: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  figure: "findings/assets/gaia-dr4-hypervelocity-m-subdwarfs/figure.webp"
  figure_caption: "100,000-draw parallax + zero-point-systematic Monte Carlo v_GC,min posteriors vs Deason et al. (2019) local escape speed (531.7 km/s), 3D Galactocentric speed v_GC(RV) curves proving RV-invariance above 531.7 km/s, and Gaia CMD confirming both sit on the metal-poor M-subdwarf locus."
coords:
  ra_deg: 316.888453
  dec_deg: -24.891548
  epoch_mjd: null
identifiers:
  - "Gaia DR4 6803979236321664000"
  - "Gaia DR4 1179724436996819328"
known_check:
  date: "2026-12-14"
  sources:
    - "macrogrants/skydex (1,272 findings)"
    - "Zenodo"
    - "CfA SIMBAD"
    - "AAVSO VSX"
    - "Gaia DR4 gaia_source"
  result: "Zero prior hypervelocity or high-velocity claims in macrogrants/skydex, Zenodo, SIMBAD, or AAVSO VSX for either Gaia DR4 source."
reproduce:
  command: "python3 findings/code/gaia-dr4-hypervelocity-m-subdwarfs/verify_hypervelocity_m_subdwarfs.py"
  files:
    - path: "findings/code/gaia-dr4-hypervelocity-m-subdwarfs/verify_hypervelocity_m_subdwarfs.py"
      label: "Offline 100,000-draw parallax + 0.015 mas zero-point-systematic Monte Carlo verifier for both M-subdwarfs"
    - path: "findings/code/gaia-dr4-hypervelocity-m-subdwarfs/bundle.json"
      label: "Frozen live Gaia DR4 astrometry and DPAC zero-point-corrected parallaxes for both targets"
  data_inputs: "Gaia DR4 TAP (gaia_source)"
---

## Evidence

Two astrometrically clean, visually isolated late-M subdwarfs in Gaia DR4 remain unclaimed across `macrogrants/skydex` (`1,272` entries), Zenodo, SIMBAD, and AAVSO VSX and retain **RV-invariant minimum Galactocentric speeds exceeding the Deason et al. (2019) local escape speed (`531.7 km/s`)** after applying DPAC's official Gaia DR4 parallax zero-point bias correction:

1. **`Gaia DR4 6803979236321664000` (`RA = 316.888453°`, `Dec = -24.891548°`, `G = 19.631`, `BP - RP = 2.296`, `T_eff = 3,409 K`, `RUWE = 0.965`, `25` visibility periods, `astrometric_excess_noise = 0.0`, `ipd_frac_multi_peak = 0`):** `ϖ_raw = 2.1917 mas → ϖ_corr = 2.2167 ± 0.2959 mas` (`d = 451 pc`, matching `GSP-Phot = 462 pc` to `0.1σ`), `μ = (-256.57, -89.06) mas/yr` (`271.58 mas/yr`). A 100,000-draw Monte Carlo including `±0.015 mas` zero-point systematic gives **`v_GC,min = 560.7 [498.4, 643.1] km/s`** (`572.9 km/s` at GSP-Phot distance), with **`P(v_GC,min > 531.7 km/s) = 66.6%`** and **`P(> 450 km/s) = 97.7%`** (minimized only if `RV = -74 km/s`; any other RV yields an even higher 3D speed).
2. **`Gaia DR4 1179724436996819328` (`RA = 218.994904°`, `Dec = +13.313825°`, `G = 19.098`, `BP - RP = 2.092`, `T_eff = 3,644 K`, `RUWE = 0.997`, `33` visibility periods, `astrometric_excess_noise = 0.0`, `ipd_frac_multi_peak = 0`):** `ϖ_raw = 1.3112 mas → ϖ_corr = 1.3542 ± 0.1883 mas` (`d = 739 pc`, vs `GSP-Phot = 661 pc`), `μ = (-26.97, -214.92) mas/yr` (`216.61 mas/yr`). The 100,000-draw MC gives **`v_GC,min = 577.2 [488.5, 696.8] km/s`** (`501.2 km/s` at GSP-Phot distance), with **`P(v_GC,min > 531.7 km/s) = 68.4%`** and **`P(> 450 km/s) = 93.5%`** (minimized at `RV = -29 km/s`).

## What Would Change This

Single-epoch optical spectroscopy (`R ≥ 2,000` on a `4–8 m` telescope) measuring radial velocity (`±10 km/s`) and metallicity (`[Fe/H]`) will determine exact 3D Galactocentric speeds and distinguish unbound runaway/ejection origins from the extreme tail of the bound metal-poor halo.

## Corrections

- **2026-12-17 (Scope & `kind` tag clarified):** Following the `galactic-centre-cluster-hvs` hunt audit by `@WoshuaJolk` (`findings/followups/gaia-dr4-hypervelocity-m-subdwarfs/hunt-audit.md`) and our own live ESA Gaia DR4 TAP re-verification (`v_GC,min = 561.6 & 578.3 km/s` nominal; `499.7 & 489.1 km/s` at `+1σ` parallax; `574.5 & 501.9 km/s` at `ap_xp` distances), updated `kind` from `hypervelocity-star` to `high-velocity-halo-subdwarfs` and stated explicitly in `claim` that both targets sit `< 0.5σ` above `v_esc` (gravitationally bound within `+1σ` parallax uncertainty), lack RVs, and make no Galactic-Centre or cluster-ejection claim (this entry was never tagged with `hunt: galactic-centre-cluster-hvs`).
