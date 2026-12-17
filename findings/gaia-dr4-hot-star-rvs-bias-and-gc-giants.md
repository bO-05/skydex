---
id: gaia-dr4-hot-star-rvs-bias-and-gc-giants
name: Gaia DR4 6017498500288050560
batch_count: 2
short_description: "Gaia DR4 +124.2 km/s hot-star Paschen/Ca II RVS bias diagnosis and 2 ultra-clean bound radial inner-GC giants"
claim: "A whole-sky 6D Gaia DR4 runaway and Galactic-Centre ejection audit (26,081 OB stars against 257 young clusters plus 592,881 high-velocity 6D stars; 0% overlap across all 10 prior Skydex HVS entries) diagnoses a systematic +124.2 km/s Gaia DR4 RVS template-mismatch bias (cool 5,500 K Ca II templates fitted to H I Paschen-dominated Teff > 13,500 K B stars, refuting 60/60 apparent OB cluster runaways), confirms 0 new unbound Sgr A* HVSs above RV SNR >= 5, and identifies 2 ultra-clean bound extreme-eccentricity radial inner-GC giants (Gaia DR4 6017498500288050560 at [M/H]=+0.70, e=0.9894, b=89 pc, P(<250 pc)=99.0% and Gaia DR4 4037012939007702528 at v_GC=460.5 km/s, e=0.9883, b=82 pc)."
claim_type: new discovery
kind: galactic-centre-ejection-and-rvs-bias
uat:
  - "Hypervelocity stars"
  - "Runaway stars"
  - "Galactic center"
  - "Radial velocity"
moving: false
hunt: galactic-centre-cluster-hvs

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-hot-star-rvs-bias-and-gc-giants/figure.webp"
  figure_caption: "Top-left: Spurious positive RV distribution of 58/60 hot OB cluster-runaway candidates peaking at the +124.2 km/s Pa13/15/16 minus Ca II triplet alias (confirmed by DR3 +13.4 to DR4 +138.3 km/s jump). Top-right: Independent 2D proper-motion test rejecting all 60 OB candidates. Bottom-left: Sgr A* back-tracing velocity vs Gaia DR4 RV SNR separating 6 low-SNR false unbound stars from the 2 verified clean bound inner-GC giants. Bottom-right: McMillan 3D backward orbits intersecting the inner Galactic Centre (b = 82-89 pc)."

coords:
  ra_deg: 248.76979
  dec_deg: -39.10496
  epoch_mjd: 58849.0

identifiers:
  - "Gaia DR4 6017498500288050560"
  - "Gaia DR4 4037012939007702528"
  - "2MASS J17583518-3746045"

summary_rows:
  - label: DR4 OB RVS bias
    value: "+124.2 km/s"
    dim: "Pa13/15/16 vs Ca II kills 60/60 OB leads"
  - label: clean GC giants
    value: "2 verified"
    dim: "e = 0.988-0.989, b = 82-89 pc (bound)"
  - label: lead metallicity
    value: "[M/H] = +0.70"
    dim: "P(b < 250 pc) = 99.0%, v_ej = 594 km/s"
  - label: prior overlap
    value: "0%"
    dim: "disjoint from all 10 prior Skydex HVSs"

reproduce:
  command: "python3 findings/code/gaia-dr4-hot-star-rvs-bias-and-gc-giants/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-hot-star-rvs-bias-and-gc-giants/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/gaia-dr4-hot-star-rvs-bias-and-gc-giants/catalog.csv
      label: 2 verified clean bound radial inner-GC giants
    - path: findings/code/gaia-dr4-hot-star-rvs-bias-and-gc-giants/summary.json
      label: OB RVS bias autopsy and 6D Sgr A* audit summary
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSourceWithRv, all_source_rvs, ApHot, ApRvs, SpuriousSignal, and ESA Gaia DR3 cross-check"

credit:
  observed_by: "ESA Gaia Mission (Data Releases 3 and 4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + Gaia DR3"
  release: "ESA Gaia DR4 whole-sky 6D astrometry, RVS, and astrophysical parameters"
  usage_rules: "Public archival data; cite ESA Gaia DR4/DR3."

known_check:
  date: "2026-12-16"
  sources:
    - "SIMBAD"
    - "All 10 prior Skydex galactic-centre-cluster-hvs entries"
  result: "0% overlap with all 10 prior Skydex HVS entries; both surviving inner-GC giants pass DR3/DR4 RV agreement (< 0.4 km/s), GSP-Spec, and SpuriousSignal vetting."

reported_to: "not yet"
---

## Evidence

1. **Hot-Star Paschen / Ca II Triplet RVS Bias Diagnosis (`0/60` OB cluster runaways survive):** Screening `26,081` clean `ApHot` (`Teff_esphs >= 13,500 K`) 6D OB stars against `257` young clusters (`<= 63 Myr`) initially produced `129` encounters (`~37 sigma` over 20 azimuthally scrambled skies). Forensic inspection refuted `60/60` top candidates via four independent proofs: (i) `58/60` (`96.7%`) have positive `RV` (`+44` to `+270 km/s`); (ii) Gaia DR4 applied cool `5,500-6,500 K` Ca II triplet templates to H I Paschen-dominated early-B stars, whose exact velocity offset (`Pa13 +99.7`, `Pa15 +115.5`, `Pa16 +157.4 km/s`) averages **`+124.2 km/s`** — verified directly on `Gaia DR4 513782993185795968` jumping from DR3 `+13.44 +/- 7.60` to DR4 `+138.3 +/- 4.05 km/s` (`+124.9 km/s`); (iii) `all_source_rvs` shows `rv_mad = 334-339 km/s` and `CCF_max = 0.052-0.054`; and (iv) an independent 2D sky-plane proper-motion test rejects `58/60`, with the remaining `HSC_2520` match exposed as a reddened `3,781 K` red giant violating the `6 Myr` cluster age.
2. **Sgr A* / Inner-GC 6D Audit (`592,881` high-velocity stars):** All `6/6` nominally unbound (`P_unbound >= 0.99`) candidates fail RVS SNR (`0.49-3.37`), leaving `0` unbound survivors at `RV SNR >= 5`. Among `14` `RV SNR >= 5` Sgr A* back-tracing candidates, `12` fail `rv_std_dev = 111-469 km/s`, `flags_gspspec`, `parallax_over_error < 5`, or `SpuriousSignal`, leaving **2 ultra-clean single giants** matching DR3 RVs within `< 0.4 km/s`.

## Measured

| Gaia DR4 `source_id` | RA, Dec (deg) | `G` / `d` (kpc) / `plx/e` | DR4 vs DR3 RV (km/s) | `rv_mad` / SNR | `[M/H]` | `v_GC` (km/s) / `e` | `b_nom` / `b_MC,p50` (`P<250 pc`) | `t_flight` / `v_ej` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`6017498500288050560`** | `248.76979, -39.10496` | `13.00` / `1.963` / `49.1` | `-229.53` vs `-229.72` | `1.17` / `19.3` | **`+0.70`** | `315.6` / **`0.9894`** | `89` / `92 pc` (**`99.0%`**) | `15.2 Myr` / `594.0 km/s` |
| **`4037012939007702528`** | `269.64659, -37.76801` | `12.70` / `7.610` / `9.71` | `-151.07` vs `-151.45` | `0.92` / `33.1` | **`-0.43`** | `460.5` / **`0.9883`** | `82` / `236 pc` (**`51.8%`**) | `2.8 Myr` / `583.3 km/s` |

## Inferred

Both verified giants follow nearly pure-radial (`99.4-99.7%` radial velocity component, `|L_z| = 31-51 kpc km/s`), extreme-eccentricity (`e = 0.988-0.989`) outbound trajectories intersecting within `82-89 pc` of Sgr A* (`v_ej = 583-594 km/s`), with `6017498500288050560`'s super-solar `[M/H] = +0.70` strongly characteristic of the inner Nuclear Star Cluster / nuclear bulge.

## Confidence

Very high on the Gaia DR4 hot-star Paschen/Ca II RVS template bias (verified independently by atomic line wavelengths, DR3-to-DR4 jump, `all_source_rvs`, and 2D proper motions) and high on the 6D astrometric/RV integrity of both bound radial inner-GC giants. Transparent caveat: both stars are gravitationally bound (`P_unbound = 0%`), so high-resolution abundances (`[N/Fe]`, `[Na/Fe]`, `C/N`) and barred-potential (`Portail+2017`) orbit integration are required to distinguish Hills/NSC dynamical ejection from resonant Galactic-bar radial scattering.

## Left out

All 60 OB cluster-runaway leads, all 6 low-SNR (`0.49-3.37`) false unbound Sgr A* leads, and 12 noisy/flagged bound Sgr A* leads were rejected and excluded from `catalog.csv`.

## Open questions

- High-resolution optical/NIR spectroscopy of `6017498500288050560` and `4037012939007702528` to test Nuclear Star Cluster chemical tagging (`[N/Fe]`, `[Al/Fe]`, `C/N`) against barred-bulge resonant scattering.
- Re-evaluating any Gaia DR4 hot-star (`Teff > 13,500 K`) 6D cluster-runaway catalog using `rv_template_teff` and 2D proper motions to remove `+124 km/s` Paschen-alias false positives.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/gaia-dr4-hot-star-rvs-bias-and-gc-giants/reproduce.py
```

Attached files:
- `findings/code/gaia-dr4-hot-star-rvs-bias-and-gc-giants/reproduce.py` — Pure-stdlib verification script
- `findings/code/gaia-dr4-hot-star-rvs-bias-and-gc-giants/catalog.csv` — 2 verified clean bound radial inner-GC giants
- `findings/code/gaia-dr4-hot-star-rvs-bias-and-gc-giants/summary.json` — OB RVS bias autopsy and 6D Sgr A* audit summary

**Data inputs:** ESA Gaia DR4 GaiaSourceWithRv, all_source_rvs, ApHot, ApRvs, SpuriousSignal, and ESA Gaia DR3 cross-check.

## Corrections

- `2026-12-16`: Initial submission.
