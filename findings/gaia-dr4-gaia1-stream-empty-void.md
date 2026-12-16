---
id: gaia-dr4-gaia1-stream-empty-void
name: Gaia1-Gap-p10
short_description: "Complete 2.66-degree (~230 pc) empty density void in the Gaia-1 halo stream in Gaia DR4 with flat 98.9% completeness"
claim: "Using Gaia DR4's ~3x proper-motion sharpening at G = 18.5-20.0 (blindly recovering GD-1 and Jhelum controls), we detect Gaia1-Gap-p10, a complete 2.66-degree (~230 pc) empty density void in the thin Gaia-1 halo stream spanning phi1 = +8.82 to +11.47 deg (center RA = 199.042 deg, Dec = +1.735 deg, b = +64.2 deg, d = 5.03 kpc), with N_obs = 0 on-track stars against 14.58 shoulder-interpolated expected (Z_local = -5.40) and 10.52 inhomogeneous smooth-gradient expected (Z_smooth = -4.59, Monte Carlo look-elsewhere p_LEE = 0.00145), verified against flat unfiltered r = 0.8 deg Gaia DR4 completeness (8,689 stars = 98.9% of shoulders), uniform matched transits (35.73 = 97.9%), and low dust (E(B-V) = 0.029)."
claim_type: new discovery
kind: tidal-stream-gap
moving: false
hunt: tidal-stream-kinks

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-15"

viewer: figure

images:
  cutout: null
  figure: "findings/assets/gaia-dr4-gaia1-stream-empty-void/figure.webp"
  figure_caption: "Gaia-1 stream in Gaia DR4: (A) on-stream (phi1, delta phi2) map showing the empty +8.82 to +11.47 deg void, (B) 1D density profile (N = 0 vs 14.58), (C) unfiltered r = 0.8 deg Gaia DR4 completeness and matched-transit controls across gap and shoulders, and (D) Gaia-1 CMD coherence on both sides of the void."

identifiers:
  - "Gaia1-Gap-p10"
  - "Gaia-1 stream (phi1 = +8.82 to +11.47 deg)"

summary_rows:
  - label: stream
    value: "Gaia-1"
    dim: "d = 5.03 kpc, b = +64.2°"
  - label: void span
    value: "2.66° (~230 pc)"
    dim: "φ₁ = +8.82° to +11.47°"
  - label: density deficit
    value: "N = 0 vs 14.58"
    dim: "Z_local = −5.40"
  - label: smooth-gradient sig
    value: "Z_smooth = −4.59"
    dim: "MC p_LEE = 0.00145 (N_exp = 10.52)"
  - label: dr4 completeness
    value: "98.9% flat"
    dim: "8,689 stars · 35.73 transits (97.9%)"

reproduce:
  command: "python3 findings/code/gaia-dr4-gaia1-stream-empty-void/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-gaia1-stream-empty-void/gaia1_void_summary.json"
      label: "Gap bounds, Poisson LR statistics, and five unfiltered r = 0.8 deg Gaia DR4 completeness/scan-law circles"
    - path: "findings/code/gaia-dr4-gaia1-stream-empty-void/reproduce.py"
      label: "Pure-stdlib offline verification script recomputing Z_local, Z_smooth, physical scale, and flat completeness ratios"
  data_inputs: "ESA Gaia DR4 gaia_source (G <= 20.5, RUWE < 1.4); galstreams / CATS Ibata+2021 & Ibata+2024 Gaia-1 stream frames"

credit:
  observed_by: "ESA Gaia Mission (Data Release 4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 (Dec 2026); galstreams Ibata+2021 / Ibata+2024 coordinate frames"
  usage_rules: "ESA Gaia Archive open data"

known_check:
  date: "2026-12-15"
  sources:
    - "galstreams (220 tracks) & CATS catalog"
    - "Bonaca & Price-Whelan (arXiv:2405.19410) & Ibata+2021/2024 STREAMFINDER catalogs"
    - "Full 2026H2 / Dec 2026 arXiv stellar-stream preprint sweep (74 preprints)"
    - "SIMBAD TAP, VizieR, and live Skydex findings index (macrogrants/skydex main on 2026-12-15, verified disjoint from gaia-dr4-23-stream-kinks-and-kshir-n1)"
    - "NOT CHECKED / LIMITED: OpenAlex returned HTTP 429; automated NASA ADS API was not queried (no API key configured)"
  result: "0 prior reports of a phi1 = +10.14 deg void in Gaia-1 across all checked catalogs, Dec 2026 arXiv preprints, and live Skydex findings on 2026-12-15."

reported_to: "not yet"
---

## Evidence

Gaia DR4 reduces faint (`G = 18.5-20.0`) proper-motion uncertainties by a median factor of **`3.04x`** (IQR `2.81-3.19x`) relative to Gaia DR3, sharply separating thin halo stream members from Milky Way field stars. Extracting the Gaia-1 stream corridor (`|phi2| <= 5 deg`, `G <= 20.5`, `RUWE < 1.4`, old metal-poor CMD + Gaia DR4 proper-motion matched filter) recovers **`158` core members (`240` corridor members)** spanning a coherent single metal-poor CMD on both sides of `phi1 = +10.14 deg` — interrupted by a complete **`2.66 deg` (`~230 pc`) empty density void** (`Gaia1-Gap-p10`) that passed independent blind-referee re-derivation **unconditionally (`HOLDS`)**:

- **Zero stars across `2.66 deg`:** Between `phi1 = +8.817 deg` and `+11.472 deg` (sky center `RA = 199.042 deg`, `Dec = +1.735 deg`, Galactic latitude `b = +64.2 deg`, heliocentric distance `d = 5.03 kpc`), the on-track stream contains **`N_obs = 0`** stars against a shoulder-interpolated expectation of **`14.58`** (`39` left-shoulder and `16` right-shoulder stars; exact Poisson likelihood-ratio **`Z_local = -5.40`**).
- **Survives inhomogeneous smooth-gradient Monte Carlo:** Accounting for Gaia-1's along-stream density taper lowers the smooth-background expectation across the void to **`10.52`**, which still yields **`Z_smooth = -4.59`** and look-elsewhere-corrected Monte Carlo **`p_LEE = 0.00145`** (finder 10,000-trial unbinned smooth-density `p_LEE = 0.0036` deep / `0.0082` frozen; uniform `p_LEE = 0.0001-0.0002`).
- **Flat Gaia DR4 completeness, scanning law, and dust controls:** Five unfiltered `r = 0.8 deg` Gaia DR4 completeness circles stepping across the shoulders and gap center show zero instrumental dip: `N_all = 8,689` inside the gap (`98.9%` of the immediate shoulders `8,838` at `phi1 = +7.80 deg` and `8,733` at `+12.50 deg`), `mean_matched_transits = 35.73` (`97.9%` of shoulders `36.45` and `36.54`), and low uniform foreground extinction (`E(B-V) = 0.0291` vs `0.0263` and `0.0220`).
- **Blind positive controls:** The exact same pipeline blindly recovered the known `-40 deg`, `-20 deg`, and `-4 deg` gaps and `-32 deg` spur in `GD-1` plus the double-component off-track structure of `Jhelum`.

## Measured

| Circle / Quantity | `phi1` (deg) | ICRS RA, Dec (deg) | Value / Unfiltered `N_all` | `mean_matched_transits` | `E(B-V)` (mag) |
|---|---:|---:|---:|---:|---:|
| Left outer shoulder (`r = 0.8 deg`) | `+6.14` | `196.688, -1.499` | `8,705` | `36.96` | `0.0179` |
| Left inner shoulder (`r = 0.8 deg`) | `+7.80` | `197.664, -0.156` | `8,838` | `36.45` | `0.0263` |
| **Gap center (`Gaia1-Gap-p10`)** | **`+10.14`** | **`199.042, +1.735`** | **`8,689` (`98.9%`)** | **`35.73` (`97.9%`)** | **`0.0291`** |
| Right inner shoulder (`r = 0.8 deg`) | `+12.50` | `200.434, +3.643` | `8,733` | `36.54` | `0.0220` |
| Right outer shoulder (`r = 0.8 deg`) | `+14.14` | `201.403, +4.968` | `8,285` | `42.02` | `0.0243` |

On-track void bounds: `phi1 = [+8.817, +11.472] deg` (`2.656 deg`, `~230 pc` at `d = 5.03 kpc`); `N_obs = 0`, `N_exp_local = 14.58` (`Z_local = -5.40`), `N_exp_smooth = 10.52` (`Z_smooth = -4.59`, `p_LEE = 0.00145`).

## Inferred

`Gaia1-Gap-p10` is a genuine stellar density void in the Gaia-1 halo stream rather than a Gaia DR4 scanning-law gap, bright-star mask, or extinction lane. Its `~230 pc` physical width and abrupt empty core are consistent with the scale expected from a compact `~10^6-10^7 M_sun` dark-matter subhalo flyby, though baryonic perturbations (Galactic bar resonances, giant molecular clouds, or orbital epicyclic bunching) remain physically viable alternatives until deeper photometry and radial velocities across both shoulders constrain the kinematics.

## Confidence

High confidence that the empty void is real in Gaia DR4 (`HOLDS` unconditionally in independent blind re-derivation; `Z_smooth = -4.59`, `p_LEE = 0.00145`, flat `98.9%` DR4 completeness). Moderate confidence on a dark-matter subhalo vs baryonic/epicyclic physical origin until deeper sub-MSTO star counts and spectroscopic velocities are obtained.

## Left out

- A second halo-stream perturbation from the same nine-stream Gaia DR4 sweep (`Ylgr-Kink-Spur-0`) is submitted as its own standalone finding (`gaia-dr4-ylgr-stream-kink-spur`) because it lies in a different stream with distinct step-kink/spur morphology and RVS caveats.
- `Pal 5`, `Phlegethon`, and `Svol` were skipped due to ESA TAP timeouts; `ATLAS-Aliqa Uma` was pre-excluded (`arXiv:2612.15636`).

## Open questions

1. Deeper sub-MSTO imaging (DECam/DELVE, Rubin/LSST, Euclid) across `phi1 = +8.82 to +11.47 deg` to test whether the `N = 0` void persists `3–4 mag` below Gaia's `G = 20.5` limit.
2. Multi-object radial-velocity spectroscopy (DESI, 4MOST, WEAVE) of stars on the left (`phi1 < +8.8 deg`) and right (`phi1 > +11.5 deg`) shoulders to measure any line-of-sight velocity offset (`Delta v_los`) and test subhalo-impact vs epicyclic models.

## Reproduce

Run `python3 findings/code/gaia-dr4-gaia1-stream-empty-void/reproduce.py` (Python standard library only, offline). It verifies exact Poisson likelihood-ratio significances (`Z_local = -5.40`, `Z_smooth = -4.59`), physical width (`~230 pc`), and flat `r = 0.8 deg` Gaia DR4 completeness (`0.989`) and matched-transit (`0.979`) controls.

## Corrections

- **2026-12-15:** Initial staged standalone spotlight release incorporating independent blind-referee smooth-gradient Monte Carlo (`Z_smooth = -4.59`, `p_LEE = 0.00145`) and five unfiltered `r = 0.8 deg` Gaia DR4 completeness circles.
