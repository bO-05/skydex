---
id: gaia-dr4-ylgr-stream-kink-spur
name: Ylgr-Kink-Spur-0
short_description: "Sharp ~1.1-degree (~180 pc) step-kink and off-track spur in the Ylgr halo stream with 16 Gaia DR4 RVS giants"
claim: "Fresh Gaia DR4 astrometry and radial velocities identify Ylgr-Kink-Spur-0, a sharp ~1.05-1.6 deg (~180 pc) lateral step-kink across phi1 = -5 to +3 deg in the Ylgr halo stream (delta chi2 = 515.4, Z ~ 22.7 sigma, reproduced in both Ibata+2021 and Ibata+2024 coordinate frames) accompanied by an off-track spur wing (Z_bg = 5.11-6.71, MC p_LEE = 0.002) and 16 coherent Gaia DR4 RVS red-giant members (RV = +318.7 to +350.7 km/s, 6/6 ap_rvs metal-poor [M/H] = -3.02 to -1.18) with flat non-PM density (0.94-1.00), scan-law (1.039), and dust controls. Mirror-side asymmetry is cut-sensitive, and Galactic bar or epicyclic origins remain open relative to a dark-matter subhalo impact."
claim_type: new discovery
kind: tidal-stream-kink-and-spur
moving: false
hunt: tidal-stream-kinks

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-15"

viewer: figure

images:
  cutout: null
  figure: "findings/assets/gaia-dr4-ylgr-stream-kink-spur/figure.webp"
  figure_caption: "Ylgr stream in Gaia DR4: (A) high-purity 2D (phi1, delta phi2) map with Gaia DR4 RVS giants, (B) median centroid step-kink across phi1 = -5 to +3 deg, (C) transverse density shift into the off-track spur wing, and (D) flat non-PM field-density and matched-transit anti-artifact controls."

identifiers:
  - "Ylgr-Kink-Spur-0"
  - "Ylgr stream (phi1 = -5.0 to +3.0 deg)"
  - "Gaia DR4 3548034966688609152"

summary_rows:
  - label: stream
    value: "Ylgr"
    dim: "d = 9.21 kpc, b = +40.3°"
  - label: lateral step-kink
    value: "Δχ² = 515.4"
    dim: "Z ≈ 22.7σ (~1.1° / 180 pc)"
  - label: off-track spur
    value: "Z_bg = 5.1–6.7"
    dim: "MC p_LEE = 0.002 (cut-sensitive)"
  - label: dr4 rvs giants
    value: "16 members"
    dim: "RV +319..+351 km/s; 6/6 metal-poor"
  - label: controls
    value: "0.94–1.04 flat"
    dim: "non-PM, scan-law & dust clean"

reproduce:
  command: "python3 findings/code/gaia-dr4-ylgr-stream-kink-spur/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-ylgr-stream-kink-spur/ylgr_kink_spur_summary.json"
      label: "Step-kink chi2, spur counts, 16-giant DR4 RVS metallicity audit, and spur-vs-mirror anti-artifact controls"
    - path: "findings/code/gaia-dr4-ylgr-stream-kink-spur/reproduce.py"
      label: "Pure-stdlib offline verification script checking step-kink significance, RVS giant coherence, and flat controls"
  data_inputs: "ESA Gaia DR4 gaia_source & astrophysical_parameters (ap_rvs); galstreams / CATS Ibata+2021 & Ibata+2024 Ylgr stream frames"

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
  result: "0 prior reports of the Ylgr phi1 = -5..+3 deg step-kink or off-track spur across all checked catalogs, Dec 2026 arXiv preprints, and live Skydex findings on 2026-12-15."

reported_to: "not yet"
---

## Evidence

Across the thin `Ylgr` halo stream (`d = 9.21 kpc`, `1,942` matched-filter corridor stars in Gaia DR4 `G <= 20.5`, `RUWE < 1.4`), Gaia DR4's `~3x` faint proper-motion sharpening exposes a sharp lateral step-kink and off-track spur (`Ylgr-Kink-Spur-0`, center `RA = 174.793 deg`, `Dec = -19.357 deg`) that passed independent blind-referee re-derivation (`HOLDS WITH CAVEATS`):

- **Sharp `~1.1 deg` (`~180 pc`) lateral step-kink:** Between `phi1 = -5.0 deg` and `+3.0 deg`, the stream's sky centroid jumps abruptly by `~1.05-1.6 deg` in `+Delta phi2` relative to a smooth cubic spline fitted to the unperturbed wings (`delta chi2 = 515.4`, **`Z ~ 22.7 sigma`** in independent referee audit; `chi2 = 396.3`, `19.4 sigma` in finder high-purity cut). The exact same step-kink reproduces in both the **`Ibata+2021`** and **`Ibata+2024`** `galstreams` coordinate frames.
- **Off-track spur wing & 16 Gaia DR4 RVS red-giant members:** An off-track overdensity (`+Delta phi2 ~ 0.5-2.1 deg`) sits cleanly above empirical sideband background (**`Z_bg = 5.11-6.71`**, `p_LEE = 0.002`). Cross-matching Gaia DR4 RVS recovers **`16` coherent red-giant members** spanning Ylgr and the displaced kink/spur (`RV = +318.7` to `+350.7 km/s`, including `Gaia DR4 3548034966688609152` at `phi1 = -1.16 deg`, `Delta phi2 = +0.56 deg`, `RV = +325.1 +/- 2.9 km/s`), of which **`6 / 6`** with `ap_rvs` spectroscopic metallicities are confirmed metal-poor halo giants (`[M/H] = -3.02` to `-1.18`).
- **Flat anti-artifact controls:** Non-PM field density (`0.94-1.00`), Gaia DR4 `mean_matched_transits` (`1.039`; spur `56.91` vs mirror `54.78`), unfiltered `r = 0.8 deg` counts (`8,070` spur vs `8,614` mirror), and foreground extinction (`E(B-V) = 0.0586` vs `0.0611`) are uniform across the kink and spur.
- **Explicit caveats (post-referee):** While the `22.7 sigma` step-kink and RVS giant membership are unambiguous, the quantitative mirror-side (`+Delta phi2` vs `-Delta phi2`) asymmetry contrast depends on the transverse PM/CMD selection cut width, and dynamical perturbation by the rotating Milky Way bar or epicyclic feathering is not yet excluded relative to a dark-matter subhalo flyby.

## Measured

| Quantity | Value | Control / Notes |
|---|---|---|
| Sky center (ICRS) | `RA = 174.793 deg, Dec = -19.357 deg` | `d = 9.21 kpc`, `b = +40.3 deg` |
| Step-kink span & offset | `phi1 = -5.0 to +3.0 deg`; `~1.05–1.6 deg` (`~180 pc`) | Reproduced in `Ibata+2021` & `Ibata+2024` frames |
| Step-kink significance | `delta chi2 = 515.4` (`Z ~ 22.7 sigma`) | Finder tight cut: `chi2 = 396.3` (`19.4 sigma`) |
| Off-track spur vs sideband | `Z_bg = 5.11–6.71` (`MC p_LEE = 0.002`) | Mirror asymmetry cut-sensitive |
| Gaia DR4 RVS giants | `16` stars (`RV = +318.7 to +350.7 km/s`) | `6 / 6` `ap_rvs` metal-poor (`[M/H] = -3.02..-1.18`) |
| Spur vs mirror controls (`r = 0.8 deg`) | `N_all = 8,070` vs `8,614`; `mt = 56.91` vs `54.78` | `E(B-V) = 0.0586` vs `0.0611`; non-PM ratio `0.94–1.00` |

## Inferred

The `~180 pc` lateral step-kink traced by `16` metal-poor Gaia DR4 RVS giants is a genuine 6D/7D structural perturbation of the Ylgr halo stream. Distinguishing between a dark-matter subhalo encounter, Galactic bar resonant perturbation, and orbital epicyclic pile-up requires dense radial-velocity mapping across both the kink and unperturbed stream wings combined with live-potential orbit integrations.

## Confidence

High confidence that the `~1.1 deg` lateral step-kink (`Z ~ 22.7 sigma`, `16` DR4 RVS giants, `6/6` metal-poor) is a real stream structure (`HOLDS WITH CAVEATS` in blind independent re-derivation). Moderate confidence on the subhalo-spur interpretation specifically, due to cut sensitivity of the mirror asymmetry and the open Galactic bar / epicyclic alternative.

## Left out

- A second halo-stream perturbation from the same sweep (`Gaia1-Gap-p10`) is submitted as its own standalone spotlight finding (`gaia-dr4-gaia1-stream-empty-void`).
- A separate apparent underdensity near `phi1 = -8.5 deg` in Ylgr was rejected as an artifact of a `51%` Gaia scan-law cliff (`mean_mt: 94.7 -> 46.2`) and `2x` dust step.
- Companion blind stream searches across all-sky Gaia DR4 RR Lyrae (`58,106` clean halo stars, `p_LEE = 0.164`) and `~640 deg^2` of high-latitude Gaia DR4 tiles (`2.93M` stars, `min p_LEE = 0.314`) yielded `0` uncatalogued streams (bounded null).

## Open questions

1. Dense multi-object spectroscopy (DESI, 4MOST, WEAVE) across `phi1 = -12 to +10 deg` to resolve whether the `~1.1 deg` step-kink carries a sharp radial-velocity jump (`Delta v_los`) characteristic of a subhalo impact vs smooth bar/epicyclic velocity gradients.
2. Orbit modeling of Ylgr in a barred Milky Way potential (including the LMC perturbation) to test whether pericentric bar resonances can reproduce a `~1.1 deg` step at `phi1 = -5..+3 deg`.

## Reproduce

Run `python3 findings/code/gaia-dr4-ylgr-stream-kink-spur/reproduce.py` (Python standard library only, offline). It verifies the `delta chi2 = 515.4` (`Z = 22.70`) step-kink significance, `16` DR4 RVS giant / `6/6` metal-poor `ap_rvs` counts, and spur-vs-mirror completeness, scan-law, and dust controls.

## Corrections

- **2026-12-15:** Initial staged standalone spotlight release incorporating independent blind-referee verification (`delta chi2 = 515.4`, `16` DR4 RVS giants, `6/6` metal-poor) and explicit cut-sensitivity and bar/epicyclic caveats.
