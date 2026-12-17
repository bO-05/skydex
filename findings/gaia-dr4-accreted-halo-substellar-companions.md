---
id: gaia-dr4-accreted-halo-substellar-companions
name: Gaia-ASOI-06879
batch_count: 6
short_description: "10.13 M_Jup GSE-halo planet candidate and 5 Gold accreted-halo substellar companions in raw Gaia DR4 astrometry"
claim: "A whole-sky Gaia DR4 astrometric, spectroscopic, and raw along-scan CCD audit across 9,595 GaiaExoplanetCandidates, NssTwoBodyOrbit/Supp, and 1,007 VariPlanetaryTransit systems (0% overlap with all 6 prior Skydex extragalactic-host entries) identifies 6 Gold raw-FoV-verified (cos >= 0.87) accreted-halo substellar companions: lead planetary-mass candidate Gaia-ASOI-06879 (DR4 4808236061335548544; pure Gaia-Sausage-Enceladus kinematics V_phi=+11.8 km/s, [M/H]=-0.901, P=334.9 d across 5.65 closed orbits, M_2,dark=10.13 M_Jup, FoV cos=+0.9980; equal-mass twin caveat pending RV follow-up) and 5 Gold accreted-halo brown-dwarf benchmarks including Wolf 1169 (44.3 M_Jup, twin ruled out >11 sigma) and retrograde DR4 1468648196966184960 (84.0 M_Jup, V_phi=-119.8 km/s, 11.2 sigma phase-locked RV)."
claim_type: new discovery
kind: accreted-halo-substellar-companions
uat:
  - "Exoplanets"
  - "Brown dwarfs"
  - "Astrometry"
moving: false
hunt: extragalactic-origin-host-planets

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-accreted-halo-substellar-companions/figure.webp"
  figure_caption: "Left: Toomre kinematics of the 6 Gold (stars) and 9 Silver (circles) novel Gaia DR4 accreted-halo substellar hosts colored by metallicity [M/H]. Center: Dark-companion mass M_2 versus host metallicity showing Gaia-ASOI-06879 in the planetary regime (<=13 M_Jup) and the metal-poor hydrogen-burning limit. Right: Independent FoV1 vs FoV2 Thiele-Innes consistency gate (cos >= 0.80) passing all 6 Gold systems and positive control LP 730-23 while rejecting FoV artifacts Gaia-ASOI-02222 and CD-51 1204."

coords:
  ra_deg: 85.58555
  dec_deg: -39.52711
  epoch_mjd: 58849.0

identifiers:
  - "Gaia-ASOI-06879"
  - "Gaia DR4 4808236061335548544"
  - "Wolf 1169"
  - "Gaia DR4 1898502027327562752"
  - "Gaia DR4 1468648196966184960"
  - "Gaia DR4 4604956496167928448"
  - "Gaia DR4 6727031014589383936"
  - "Gaia DR4 1256072157902590336"

summary_rows:
  - label: gold sample
    value: "6 verified"
    dim: "1 planet cand (10.1 M_Jup) + 5 halo BDs"
  - label: lead candidate
    value: "Gaia-ASOI-06879"
    dim: "P = 334.9 d, 5.65 orbits, FoV cos = +0.998"
  - label: host kinematics
    value: "GSE / retrograde"
    dim: "V_phi = -119.8 to +54.1 km/s, [M/H] = -2.16..-0.90"
  - label: prior overlap
    value: "0%"
    dim: "disjoint from all 6 prior Skydex entries"

reproduce:
  command: "python3 findings/code/gaia-dr4-accreted-halo-substellar-companions/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-accreted-halo-substellar-companions/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/gaia-dr4-accreted-halo-substellar-companions/catalog.csv
      label: 6 Gold + 9 Silver verified accreted-halo substellar companions
    - path: findings/code/gaia-dr4-accreted-halo-substellar-companions/summary.json
      label: Audit summary, positive control, and injection recovery metrics
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSource, GaiaExoplanetCandidates, NssTwoBodyOrbit/Supp, NssMasses/Supp, VariPlanetaryTransit, RvCombinedOrbitalSolutions, DataLink EPOCH_ASTROMETRY/PHOTOMETRY/RVS, and MAST TESS"

credit:
  observed_by: "ESA Gaia Mission (Data Release 4) and NASA TESS"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + TESS"
  release: "ESA Gaia DR4 public release and MAST TESS SPOC/QLP"
  usage_rules: "Public archival data; cite ESA Gaia DR4 and MAST TESS."

known_check:
  date: "2026-12-16"
  sources:
    - "SIMBAD"
    - "AAVSO VSX"
    - "NASA Exoplanet Archive"
    - "All 6 prior Skydex extragalactic-origin-host-planets entries"
  result: "0% overlap with all 6 prior Skydex entries and NASA Exoplanet Archive confirmed halo planets; LP 730-23 and TOI-7019 recovered strictly as blind positive controls."

reported_to: "not yet"
---

## Evidence

Cross-matching all `9,595` Gaia DR4 `GaiaExoplanetCandidates`, whole-sky `NssTwoBodyOrbit`/`NssTwoBodyOrbitSupp` joined with `NssMasses`/`Supp`, `1,007` `VariPlanetaryTransit`, and `163` `RvCombinedOrbitalSolutions` against Gaia DR4 kinematics, `ApRvs`/`ApChem`, and Andrae+23 XGBoost metallicities yielded 20 completely novel accreted-halo candidates outside all 6 prior Skydex submissions (`0%` overlap). Every candidate underwent raw Gaia DR4 DataLink along-scan (AL) CCD refitting, independent Field-of-View (`FoV1` vs `FoV2`) Thiele-Innes consistency vetting (`cos >= 0.80`), 200-trial scan-law permutation tests (`perm_fap_200`), epoch photometry flatness checks, raw single-transit RVS verification, and MAST TESS vetting where covered.

- **Positive controls:** `LP 730-23` was reproduced bit-for-bit (`488` clean CCDs, `chi2_5p = 200.95`, `FoV cos = +0.9663`, `Delta chi2_scan|orb = 3.86`, `perm_fap_200 = 0.005`), and `TOI-7019` was blindly recovered as the sole halo target in `VariPlanetaryTransit`.
- **Artifact rejection:** The `FoV1/FoV2` gate caught and eliminated `Gaia-ASOI-02222` (`DR4 1711005951573009792`, `16.3 pc` halo WD, `M_2,dark = 2.33 M_Jup`, `Delta chi2 = 86.3` but `FoV cos = +0.2073`) and `CD-51 1204` (`DR4 4778294366846200704`, `FoV cos = +0.3241`).
- **Synthetic orbital injection-recovery:** Across 36 grid points x 40 randomized orientations injected directly onto real Gaia DR4 scan-law residuals of `Gaia-ASOI-06879`, recovery reaches `87.5%` for `10 M_Jup` at `P = 300 d` and `100%` at `P = 600 d` (photocenter semi-major axis bias `< 2%`), quantitatively confirming why `< 13 M_Jup` planets fall below Gaia DR4's astrometric floor at `d ~ 300-600 pc`.

## Measured

| System (Gaia DR4 `source_id`) | Tier | `G` / `d` (pc) | `v_Toomre` / `V_phi` (km/s) | `[M/H]` | `P` (d) / Orbits | `M_2,dark` (`M_Jup`) | `Delta chi2_orb` / `red chi2` | `FoV1/2 cos` | RV & Photometry Verification |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **`Gaia-ASOI-06879`** (`4808236061335548544`) | **Gold Planet** | `14.55` / `155.4` | `229.2` / `+11.8` | `-0.901` | `334.9` / `5.65` | **`10.13`** | `61.5` / `0.922` | `+0.9980` | 18 clean RVs flat (`K_1=-4.0+/-7.6`); Gaia MAD `2.39 mmag` |
| **`Wolf 1169`** (`1898502027327562752`) | **Gold BD** | `12.87` / `272.7` | `217.6` / `+54.1` | `-1.16` | `344.3` / `5.51` | **`44.29`** | `664.9` / `1.145` | `+0.9341` | 53/54 RVs (`K_1=-2.31+/-1.55`); **twin killed >11 sigma**; 4 flat TESS sectors |
| **`DR4 1468648196966184960`** | **Gold HBL BD** | `11.20` / `602.5` | `360.4` / **`-119.8`** | `-1.33` | `102.8` / `18.35` | **`83.97`** | `68.4` / `3.996` | `+0.8747` | **52/52 RVs (`K_1=-3.93+/-0.35`, 11.2 sigma RV-locked)**; Gaia MAD `2.27 mmag` |
| **`DR4 4604956496167928448`** | **Gold BD** | `13.84` / `501.2` | `356.7` / `+45.6` | `-1.513` | `1982.5` / `0.96` | **`34.22`** | `580.6` / `0.932` | `+0.9959` | 10 clean RVs flat (`K_1=+3.8+/-4.6`); Gaia MAD `1.41 mmag` |
| **`DR4 6727031014589383936`** | **Gold BD** | `14.23` / `280.6` | `319.7` / `+32.6` | `-0.929` | `603.5` / `2.75` | **`42.67`** | `419.5` / `0.992` | `+0.9799` | 6 clean RVs flat (`K_1=-4.1+/-4.9`); Gaia MAD `1.48 mmag` |
| **`DR4 1256072157902590336`** | **Gold UMP BD** | `13.72` / `434.5` | `234.0` / `+35.3` | **`-2.158`** | `1258.3` / `1.42` | **`85.23`** | `2770.9` / `0.915` | `+0.9985` | 9 clean RVs flat (`K_1=+0.7+/-5.0`); 3 flat TESS sectors |

Nine additional Silver accreted-halo/Splash substellar candidates (`14.1-78.3 M_Jup`, all `FoV cos >= 0.839`) are documented in `findings/code/gaia-dr4-accreted-halo-substellar-companions/catalog.csv`.

## Inferred

- **Accreted-halo origin:** All 6 Gold hosts exhibit non-disk kinematics (`v_Toomre = 217.6-360.4 km/s`, `V_phi = -119.8` to `+54.1 km/s`) combined with metal-poor spectroscopic/XGBoost abundances (`[M/H] = -0.90` to `-2.16`), consistent with Gaia-Sausage-Enceladus (GSE) and retrograde accreted-halo progenitors.
- **Mass regime:** Assuming negligible companion flux (`M_2,dark`), `Gaia-ASOI-06879` sits below the `13 M_Jup` deuterium-burning threshold (`10.13 M_Jup`), while `Wolf 1169`, `DR4 4604956496167928448`, and `DR4 6727031014589383936` are firm brown dwarfs (`34-44 M_Jup`), and `DR4 1468648196966184960` (`84.0 M_Jup`) and `DR4 1256072157902590336` (`85.2 M_Jup`) lie below the metal-poor hydrogen-burning limit (`~90-92 M_Jup` at `[Fe/H] <= -1.4`).

## Confidence

High for the orbital reality of all 6 Gold astrometric signals (`FoV1/FoV2 cos = +0.875` to `+0.999`, `perm_fap_200 = 0.005-0.05`, flat Gaia/TESS photometry) and high for the substellar nature of `Wolf 1169` (twin excluded at `> 11 sigma`) and `DR4 1468648196966184960` (`11.2 sigma` phase-locked RV). Moderate for the strictly planetary classification of `Gaia-ASOI-06879` because an astrometric photocenter orbit alone allows a nearly equal-mass M+M binary twin (`M_2,upper = 354.4 M_Jup`, expected `K_1,twin ~ 15 km/s`) until targeted RV epochs are obtained.

## Left out

Five of the 20 raw vetted candidates were rejected and excluded from `catalog.csv`: two FoV1/FoV2 astrometric artifacts (`Gaia-ASOI-02222`, `CD-51 1204`), two faint stars whose nominal halo speeds were driven by invalid low-SNR RVS radial velocities, and one high-metallicity prograde thick-disk star (`[M/H] = -0.37`, `V_phi = +124.8 km/s`).

## Open questions

- **Targeted 2-epoch high-resolution RV follow-up for `Gaia-ASOI-06879`** at predicted quadrature extrema (`2027-06-01` and `2028-06-10`, ~`100 m/s` precision) will decisively distinguish a `10.1 M_Jup` accreted-halo giant planet (`K_1 ~ 0.5 km/s`) from an equal-mass M+M twin (`K_1 ~ 15 km/s`).
- Ground-based high-resolution `[Fe/H]` and `[alpha/Fe]` spectroscopy on the 9 Silver candidates will refine halo membership and twin vetoes.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/gaia-dr4-accreted-halo-substellar-companions/reproduce.py
```

Attached files:
- `findings/code/gaia-dr4-accreted-halo-substellar-companions/reproduce.py` — Pure-stdlib verification script
- `findings/code/gaia-dr4-accreted-halo-substellar-companions/catalog.csv` — 6 Gold + 9 Silver verified accreted-halo substellar companions
- `findings/code/gaia-dr4-accreted-halo-substellar-companions/summary.json` — Audit summary, positive control, and injection recovery metrics

**Data inputs:** ESA Gaia DR4 GaiaSource, GaiaExoplanetCandidates, NssTwoBodyOrbit/Supp, NssMasses/Supp, VariPlanetaryTransit, RvCombinedOrbitalSolutions, DataLink EPOCH_ASTROMETRY/PHOTOMETRY/RVS, and MAST TESS.

## Corrections

- `2026-12-16`: Initial submission.
