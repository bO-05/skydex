---
id: gaia-dr4-rv-constrained-ephemeris-fixes
name: 16 Cyg B b
batch_count: 2
short_description: "Raw Gaia DR4 epoch astrometry fixes systematic t0_rv = w_rv = 0 inclination biases on 16 Cyg B b & HD 134987 b"
claim: "Independent 1D along-scan (AL) modeling of raw transit-level Gaia DR4 EPOCH_ASTROMETRY using complete literature RV ephemerides corrects a systematic inclination bias in ESA Gaia DR4's rv_constrained_* tables caused by ingesting Stassun+2017 rows with t0_rv = 0 and w_rv = 0: for 16 Cyg B b (86 transits, 751 CCDs), we measure i = 67.65 deg [64.0, 72.0] (Wittenmyer+2007; 69.13 deg with Rosenthal+2021) and M_2 = 1.81-1.88 M_Jup (dchi2_vs_acc = 165.3), removing a +12 deg bias in ESA's 80.83 deg solution; for HD 134987 b (101 transits, 872 CCDs), we measure i = 40.80 deg [36.5, 46.5] (42.8 deg in a joint b+c fit) and M_2 = 2.46 [2.22, 2.71] M_Jup (dchi2_vs_acc = 155.0), improving on ESA's 58.39-60.24 deg solutions by delta chi2 = +37 to +59."
claim_type: correction
kind: exoplanet-astrometric-orbits
moving: false
hunt: gaia-dr4-known-exoplanet-astrometry

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-15"

viewer: figure

images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  blink_surveys: ["dss2", "ps1"]
  figure: "findings/assets/gaia-dr4-rv-constrained-ephemeris-fixes/figure.webp"
  figure_caption: "Raw Gaia DR4 1D along-scan (AL) epoch-astrometry fits for 16 Cyg B b (top, N = 86 transits) and HD 134987 b (bottom, N = 101 transits): observed vs RV-locked AL reflex signal (left), sky-projected Keplerian orbit (center), and 5-parameter vs RV-locked AL residuals (right)."

coords:
  ra_deg: 295.465525
  dec_deg: 50.516734

identifiers:
  - "16 Cyg B b"
  - "HD 186427"
  - "HIP 96901"
  - "TIC 27533327"
  - "Gaia DR4 2135550755683407232"
  - "HD 134987 b"
  - "23 Lib b"
  - "HIP 74500"
  - "TIC 376637093"
  - "Gaia DR4 6226694571859532800"

summary_rows:
  - label: 16 cyg b b
    value: "i = 67.7°–69.1°"
    dim: "M₂ = 1.81–1.88 M_Jup (ESA: 80.8°)"
  - label: hd 134987 b
    value: "i = 40.8°–42.8°"
    dim: "M₂ = 2.46 M_Jup (ESA: 58.4°–60.2°)"
  - label: esa table defect
    value: "t0_rv = w_rv = 0"
    dim: "Stassun+2017 ingestion bias"
  - label: fit gain (hd 134987)
    value: "Δχ² = +37..+59"
    dim: "raw AL improvement over ESA"
  - label: quiet-star null
    value: "max z_F = 2.32"
    dim: "90 trials across 15 stars"

reproduce:
  command: "python3 findings/code/gaia-dr4-rv-constrained-ephemeris-fixes/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-rv-constrained-ephemeris-fixes/catalog.csv"
      label: "Ephemeris-complete raw Gaia DR4 AL orbital parameters vs ESA rv_constrained_* values for 16 Cyg B b and HD 134987 b"
    - path: "findings/code/gaia-dr4-rv-constrained-ephemeris-fixes/controls_summary.json"
      label: "15-star / 90-trial quiet-star null calibration and HD 134987 b+c joint-fit control"
    - path: "findings/code/gaia-dr4-rv-constrained-ephemeris-fixes/reproduce.py"
      label: "Pure-stdlib offline verification script checking exact sin i true masses, ESA offsets, and null-control separation"
  data_inputs: "ESA Gaia DR4 DataLink EPOCH_ASTROMETRY & EPOCH_PARAMETERS_RVS_SINGLE; gaiadr4.rv_constrained_single_systems, rv_constrained_multiple_systems, nss_two_body_orbit; NASA Exoplanet Archive (Wittenmyer+2007, Rosenthal+2021, Jones+2010, Butler+2006)"

credit:
  observed_by: "ESA Gaia Mission (DR4 EPOCH_ASTROMETRY & RVS); McDonald/Keck/AAT radial-velocity programs (Wittenmyer+2007, Rosenthal+2021, Jones+2010)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4 EPOCH_ASTROMETRY & NASA Exoplanet Archive"
  release: "Gaia DR4 (Dec 2026)"
  usage_rules: "ESA Gaia Archive & NASA Exoplanet Archive open data"

known_check:
  date: "2026-12-15"
  sources:
    - "ESA Gaia DR4 rv_constrained_single_systems, rv_constrained_multiple_systems, nss_two_body_orbit, gaia_exoplanet_candidates"
    - "NASA Exoplanet Archive ps & pscomppars (all literature rows)"
    - "47 Dec 2026 Gaia DR4 arXiv preprints (including arXiv:2612.15775 & CLS-Gaia II arXiv:2612.06266)"
    - "SIMBAD TAP, VizieR, and live Skydex findings index (macrogrants/skydex main on 2026-12-15, verified disjoint from hd-22781-b-and-six-gaia-dr4-true-masses and gaia-dr4-fifteen-exoplanet-astrometric-orbits)"
    - "NOT CHECKED / LIMITED: OpenAlex returned HTTP 429; automated NASA ADS API was not queried (no API key configured)"
  result: "Both hosts appear in ESA Gaia DR4 rv_constrained_* / nss_two_body_orbit tables (0 mentions in arXiv:2612.15775 text; CLS-Gaia II noted HD 134987 b as astrometrically unresolved), where ESA's pipeline ingested Stassun+2017 rows with missing t0_rv = w_rv = 0; 0 overlap with existing live Skydex exoplanet entries on 2026-12-15."

reported_to: "not yet"
---

## Evidence

Inspecting raw transit-level Gaia DR4 `EPOCH_ASTROMETRY` for nearby (`<= 150 pc`) radial-velocity exoplanet hosts against official ESA Gaia DR4 non-single-star and `rv_constrained_*` tables exposed a systematic pipeline defect: where ESA's `rv_constrained_single_systems` and `rv_constrained_multiple_systems` tables ingested `Stassun+2017` reference rows lacking periastron time and argument (`t0_rv = 0`, `w_rv = 0`), the resulting catalog inclinations suffer large systematic biases (`+12 deg` to `+20 deg`). Refitting the raw 1D along-scan (AL) transit astrometry (with exact `J2017.5` reference epoch and `sqrt(chi2_red)`-scaled errors) using complete published RV ephemerides resolves both systems cleanly and was confirmed by independent blind-referee re-derivation:

1. **`16 Cyg B b`** (`HD 186427`, `Gaia DR4 2135550755683407232`, `d = 21.14 pc`, `P = 799.5 d`, `e = 0.689`): Across **`86` transits (`751` AGIS CCDs**, `0` blended, `0` multipeak), the RV-locked AL orbit yields **`i = 67.65 deg [64.0, 72.0]`** (`Wittenmyer+2007`; `67.95 deg` `Butler+2006`; `69.13 deg [65.5, 73.0]` `Rosenthal+2021`) and true mass **`M_2 = 1.81–1.88 M_Jup`** (`1.87 [1.82, 1.92] M_Jup` W07), compared to ESA's biased `i = 80.83 deg` (`rv_constrained_single_systems`) and `81.32 +/- 3.52 deg` (`nss_two_body_orbit`). Adding a 7-parameter 2D quadratic acceleration term (accounting for wide binary companion `16 Cyg A` at `~39.7"`) still leaves **`dchi2_vs_acc = 165.3`** (`z_vs_acc = 9.25 sigma` scaled) and shifts inclination by `< 2 deg` (`68.96–70.21 deg`). Free-amplitude ratio `a0_free / a0_locked = 1.01–1.05` confirms a dark companion, and `40/41` raw Gaia DR4 RVS transits (`K_RVS = 55.2 +/- 42.7 m/s`) agree with `K_lit = 51.2 m/s`.
2. **`HD 134987 b`** (`23 Lib b`, `Gaia DR4 6226694571859532800`, `d = 26.18 pc`, `P = 258.19 d`, `e = 0.233`): Across **`101` transits (`872` AGIS CCDs**, `0` blended, `0` multipeak), the RV-locked AL orbit yields **`i = 40.80 deg [36.5, 46.5]`** (`Jones+2010`; `40.88 deg` `Butler+2006`) and **`M_2 = 2.46 [2.22, 2.71] M_Jup`** (`z_Lk = 7.02`–`8.55 sigma` scaled, `a0_free / a0_locked = 1.01–1.02`), improving directly on ESA `rv_constrained_multiple_systems` (`i = 58.39 deg` 2-pl / `60.24 deg` 1-pl) by **`delta chi2 = +37` to `+59`** on the exact same raw AL transits (`chi2 = 212.8` vs `250.0–271.9`). Both a 7-parameter acceleration control (`dchi2_vs_acc = 155.0`, `i = 41.05 deg`) and a 13-parameter joint `b + c` fit (`P_c = 5000 d`, `dchi2_c = 11.7`, leaving `i_b = 42.8 deg`, `a0_free = 0.0667 mas`) confirm that outer planet `c` does not bias planet `b`.

**Controls:** Blind recovery of positive control **`Gaia-4 b`** (`Gaia-ASOI-00047`) matches published inclination and true mass, while **`90` forced-orbit trials across `15` matched quiet single stars** (`RUWE < 1.05`, `non_single_star = 0`) yield `median z_F = 0.69`, `99th percentile = 2.22`, and **`max z_F = 2.32`** (`3x` below both detections).

## Measured

| Planet | Gaia DR4 `source_id` | RA, Dec (deg) | `N_tr` / `N_CCD` | `P` (d) | `M sin i` (`M_Jup`) | ESA `rv_constrained` `i` | Ephemeris-Complete Raw AL `i` | True Mass `M_2` (`M_Jup`) | `dchi2_vs_acc` | `a0_free / a0_Lk` |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| `16 Cyg B b` | `2135550755683407232` | `295.4655, +50.5167` | `86 / 751` | 799.5 | 1.68 | `80.83°` (`t0=w=0`) | `67.65° [64.0, 72.0]` (`69.13°` R21) | `1.87 [1.82, 1.92]` (`1.81–1.88`) | `165.3` | `1.01–1.05` |
| `HD 134987 b` | `6226694571859532800` | `228.3673, -25.3097` | `101 / 872` | 258.19 | 1.59 | `58.39° / 60.24°` (`t0=w=0`) | `40.80° [36.5, 46.5]` (`42.8°` b+c) | `2.46 [2.22, 2.71]` | `155.0` | `1.01–1.02` |

Both hosts have `ipd_frac_multi_peak = 0` and zero optical blends within `10"`.

## Inferred

Because `a0_free / a0_locked` equals `1.01–1.05` (consistent with `1.00`) and `16 Cyg B b` and `HD 134987 b` survive both 2D acceleration controls and (for `HD 134987`) joint two-planet modeling, the measured inclinations (`67.7–69.1 deg` and `40.8–42.8 deg`) directly establish planetary-regime true masses (`1.81–1.88 M_Jup` and `2.46 M_Jup`). The discrepancy with ESA Gaia DR4's `rv_constrained_*` tables is fully traced to ESA's ingestion of incomplete `Stassun+2017` ephemerides (`t0_rv = w_rv = 0`).

## Confidence

High confidence (`HOLDS WITH CAVEATS` in blind independent re-derivation, conditioned on framing explicitly as ephemeris-complete corrections to ESA's `rv_constrained_*` tables rather than first-ever astrometric listings). Formal uncertainties are inflated by `s_AL = sqrt(chi2_red) = 1.40–1.50` and remain well separated from the 90-trial quiet-star null ceiling (`max z_F = 2.32`).

## Left out

- **`HD 156846 b`** (which also suffers the same ESA `t0_rv = w_rv = 0` defect, yielding unphysical ESA `m2_lower < m sin i`) was intentionally omitted from this submission because an existing live Skydex entry already discusses and excludes it due to its 1-year `P = 359.5 d` parallax degeneracy (`r(parallax, G) = +0.962`) and `5.36"` M-dwarf companion.
- **`HD 147018 c`** was withdrawn after blind-referee audit confirmed non-NULL `gaiadr4.nss_masses` and prior Dec 2026 publication (`arXiv:2612.06171`, `arXiv:2612.15775`) with a complete Segransan+2010 ephemeris.

## Open questions

1. Simultaneous joint MCMC fitting of the full published RV time series, Hipparcos IAD, and raw Gaia DR4 `EPOCH_ASTROMETRY` (propagating stellar mass and RV-ephemeris posteriors simultaneously) to tighten `i` and `Omega` uncertainties further.
2. Systematic audit of all remaining ESA `gaiadr4.rv_constrained_single_systems` and `rv_constrained_multiple_systems` rows citing `Stassun+2017` with `t0_rv = 0` or `w_rv = 0`.

## Reproduce

Run `python3 findings/code/gaia-dr4-rv-constrained-ephemeris-fixes/reproduce.py` (Python standard library only, offline). It verifies exact `M_2 = (M sin i) / sin i` consistency, the `>= 10 deg` inclination corrections relative to ESA's `t0_rv = w_rv = 0` rows, acceleration-control margins, and separation above the 90-trial quiet-star null ceiling.

## Corrections

- **2026-12-15:** Initial staged release reframed explicitly as ephemeris-complete raw-AL corrections to ESA Gaia DR4's `rv_constrained_*` tables (`t0_rv = w_rv = 0` Stassun+2017 bug), excluding `HD 156846 b` and withdrawn `HD 147018 c`.
