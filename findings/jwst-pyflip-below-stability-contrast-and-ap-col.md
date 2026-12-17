---
id: jwst-pyflip-below-stability-contrast-and-ap-col
name: "GPU pyflip Below-Stability JWST Contrast Across 8 Coronagraphic Targets & AP Col Audit"
short_description: "GPU pyflip achieves 1.20-3.86x deeper JWST F444W contrast and confines AP Col's Gaia DR4 perturber inside r < 3.8 AU"
claim: "Independent A100-GPU execution of the Ferrer-Chavez et al. (Nature 2026) physics-based autodiff starlight subtraction method (pyflip) across 8 multi-roll public JWST NIRCam MASK335R/F444W coronagraphic targets (blindly recovering HIP 65426 b at 9.08 sigma and the AU Mic edge-on debris disk at +4.91 sigma with 0/7 wrong-sign derotation nulls) achieves 1.20x-3.86x deeper 5-sigma contrast than KLIP/RDI at 0.37 arcsec (2.8-6.2 AU) on 5/7 discovery stars with compact 2-exposure reference libraries (3.86x on Fomalhaut C -> 1.31 M_Jup; 3.48x on HIP 17695 -> 1.23 M_Jup; 3.30x on AU Mic -> 0.52 M_Jup), and combines 339-target JWST x Gaia DR4 cross-matching (22 astrometric accelerators) with JWST F444W limits on 11.37-sigma accelerator AP Col (8.67 pc, 40 Myr) to rule out >=0.50-0.56 M_Jup companions across 3.2-17.3 AU and confine any perturber inside r < 3.8 AU."
claim_type: new discovery
kind: jwst-direct-imaging-contrast-and-dynamical-limits
uat:
  - "Direct imaging"
  - "Coronagraphic imaging"
  - "Exoplanet detection methods"
  - "James Webb Space Telescope"
moving: false

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/jwst-pyflip-below-stability-contrast-and-ap-col/figure.webp"
  figure_caption: "Top-left: GPU pyflip 2D S/N maps blindly recovering positive control HIP 65426 b (+9.1 sigma, 0.857 arcsec) and the AU Mic NW debris disk spine (+4.9 sigma). Top-right: 5-sigma throughput-calibrated F444W contrast curves comparing GPU pyflip (solid) to KLIP/RDI (dashed). Bottom-left: Below-stability contrast gain factor G(r) reaching 3.86x on Fomalhaut C, 3.48x on HIP 17695, and 3.30x on AU Mic at 0.37 arcsec. Bottom-right: Joint Gaia DR4 11.4-sigma acceleration locus and JWST F444W exclusion on AP Col confining any companion to r < 3.8 AU."

identifiers:
  - "Fomalhaut C"
  - "AU Mic"
  - "HIP 17695"
  - "HIP 65426"
  - "2MASS J09445422-1220544"
  - "G 7-34"

summary_rows:
  - label: peak contrast gain
    value: '3.86× at 0.37"'
    dim: "Fomalhaut C (1.31 vs 1.96 M_Jup)"
  - label: sub-Jupiter floor
    value: "0.52 M_Jup"
    dim: 'AU Mic (3.30×) & 2MJ0944 (1.46×) at 0.37"'
  - label: positive controls
    value: "HIP 65426 b +9.08σ"
    dim: "AU Mic disk +4.91σ; 0/7 wrong-sign nulls"
  - label: AP Col constraint
    value: "r < 3.8 AU"
    dim: "rules out ≥0.50-0.56 M_Jup over 3.2-17.3 AU"

reproduce:
  command: "python3 findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/reproduce.py"
  files:
    - path: findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/contrast_and_controls.csv
      label: 9 GPU pyflip vs KLIP/RDI contrast curves, mass limits, and roll/null tests
    - path: findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/gaia_dr4_jwst_accelerators.csv
      label: 22 Gaia DR4 NssAccelerationAstro accelerators among public JWST coronagraphic targets
    - path: findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/summary.json
      label: Summary metrics and positive-control verification
  repo: null
  data_inputs: "MAST public JWST NIRCam MASK335R/F444W coronagraphic observations, Ferrer-Chavez et al. (arXiv:2611.13257, arXiv:2611.18912) pyflip framework, ATMO 2020 evolutionary tracks, and ESA Gaia DR4 NssAccelerationAstro/NssTwoBodyOrbit"

credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRCam Coronagraphy) and ESA Gaia Mission (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "JWST NIRCam Coronagraphy + Gaia DR4"
  release: "Public MAST JWST NIRCam MASK335R/F444W datasets and ESA Gaia DR4"
  usage_rules: "Public archival data; cite JWST/MAST, Ferrer-Chavez et al. (2026), and ESA Gaia DR4."

known_check:
  date: "2026-12-16"
  sources:
    - "Ferrer-Chavez et al. (arXiv:2611.13257, arXiv:2611.18912)"
    - "Skydex ap-col-gaia-dr4-jwst-1184 (Kronander 2026)"
    - "NASA Exoplanet Archive"
    - "SIMBAD"
  result: "HIP 65426 b and AU Mic debris disk recovered strictly as blind positive controls; 0 new roll-verified exoplanet discoveries across the 7 discovery targets, establishing below-stability 5-sigma contrast gains across 8 coronagraphic systems and independently confirming the wide-orbit (>3.8 AU) JWST F444W exclusion on AP Col consistent with the inner-mask (~3.1 AU) candidate in ap-col-gaia-dr4-jwst-1184."

reported_to: "not yet"
---

## Evidence

We cross-matched `339` public JWST NIRCam coronagraphic targets against whole-sky ESA Gaia DR4 (`323` matched), identifying **`22` `NssAccelerationAstro` astrometric accelerators** (up to `63.8 sigma`) and **`37` `NssTwoBodyOrbit` systems**, and executed **9 A100-GPU `pyflip` autodiff physical-model reductions** across **8 multi-roll `MASK335R/F444W` systems** against throughput-calibrated KLIP/RDI baselines.

- **Positive controls passed:** Blindly recovered `HIP 65426 b` at `r = 0.857"`, `PA = 146.9 deg`, `Delta F444W = 13.18 mag`, `SNR_FLIP = 9.08` (`Roll 1 = 8.39`, `Roll 2 = 7.93`, passing roll-angle rotation invariance), and blindly recovered the `AU Mic` edge-on debris disk spine (`r = 0.98"`, `PA = 307.2 deg`, `+4.91 sigma` FLIP, `+6.36/+7.11 sigma` KLIP).
- **Null control passed:** Wrong-sign roll derotation across all 7 discovery targets yielded **`0 / 7` false positives**.

## Measured

| Target (`F444W`) | Role | `d` (pc) / Age (Myr) | `Delta mag` FLIP / KLIP (`0.37"`) | Gain `G(0.37")` | Mass Limit FLIP / KLIP (`0.37"`, `M_Jup`) | Mass Limit FLIP (`1.00"`) | Roll-Verified New Planets / Wrong-Sign Nulls |
|---|---|---:|---:|---:|---:|---:|---:|
| **`FOMALHAUT-C`** | Discovery | `7.68` / `440` | `13.27` / `11.81` | **`3.86x`** | `1.31` / `1.96` | `0.64` | `0` / `0` |
| **`HIP 17695`** | Discovery | `16.84` / `150` | `13.27` / `11.92` | **`3.48x`** | `1.23` / `1.85` | `0.68` | `0` / `0` |
| **`V-AU-MIC`** | Discovery | `9.72` / `22` | `13.60` / `12.30` | **`3.30x`** | **`0.52`** / `0.78` | `0.50` | `0` / `0` (disk `+4.91 sigma`) |
| **`2MJ0944`** | Discovery | `13.17` / `40` | `12.88` / `12.47` | **`1.46x`** | **`0.52`** / `0.58` | `0.50` | `0` / `0` |
| **`G-7-34`** | Discovery | `14.62` / `150` | `12.47` / `12.28` | **`1.20x`** | `1.02` / `1.08` | `0.52` | `0` / `0` |
| **`V-AP-COL`** (`11.37 sigma` accel) | Discovery | `8.67` / `40` | `12.53` / `13.76` | `0.32x` (1-ref) | `0.56` / `0.50` | `0.50` | `0` / `0` |
| **`2MJ0443`** | Discovery | `21.09` / `22` | `10.59` / `12.10` | `0.25x` | — | — | `0` / `0` |
| **`HIP 65426`** | Pos. Control | `108.28` / `14` | `11.69` / `13.21` | `0.25x` (9-pt SGD) | `2.39` / `1.32` | `0.88` | Control `b` `+9.08 sigma` |

## Inferred

1. **Regime where `pyflip` excels:** GPU `pyflip` delivers substantial `1.20x-3.86x` below-stability sensitivity gains at `0.37"` (`2.8-6.2 AU`) on `5/7` discovery targets with compact 2-exposure reference libraries (where KLIP is reference-star starved), whereas KLIP remains competitive when large multi-point small-grid-dither (9-pt SGD) libraries exist (`HIP 65426`, `AP Col`).
2. **Joint Gaia DR4 x JWST constraint on `AP Col`:** Combining `AP Col`'s `11.37 sigma` Gaia DR4 `JerkColour` acceleration (`M_min(1") = 1.18 M_Jup`) with our independent JWST `F444W` `pyflip` (5,600-iter and 9,000-iter) and KLIP/RDI reductions (`>= 0.50-0.56 M_Jup` ruled out across `3.2-17.3 AU`) eliminates wide-orbit planetary or brown-dwarf explanations and confines any dynamical perturber strictly inside **`r < 3.8 AU`**, independently corroborating the wide-orbit exclusion behind the inner-mask (`~3.1 AU`) `AP Col b` candidate reported on Skydex (`ap-col-gaia-dr4-jwst-1184`).

## Confidence

High: positive controls (`HIP 65426 b` at `+9.08 sigma`, `AU Mic` disk at `+4.91 sigma`) and wrong-sign derotation nulls (`0/7`) validate the end-to-end throughput calibration and roll-invariance pipeline. Companion mass limits assume ATMO 2020 cloudless equilibrium tracks at nominal stellar ages.

## Left out

Raw single-roll speckle peaks that failed roll-angle rotation invariance (`3` on `Fomalhaut C`, `1` on `AP Col`, `1` on `AU Mic` disk knot) are counted in `contrast_and_controls.csv` and rejected as non-planetary static speckles or disk emission.

## Open questions

- High-precision radial-velocity monitoring and/or VLTI/GRAVITY interferometry of `AP Col` inside `r < 3.8 AU` to isolate the compact companion driving its `11.37 sigma` Gaia DR4 astrometric acceleration.
- Extending GPU `pyflip` with the full 100-star `arXiv:2611.18912` reference library across the remaining `21` Gaia DR4 coronagraphic accelerators listed in `gaia_dr4_jwst_accelerators.csv`.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/reproduce.py
```

Attached files:
- `findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/reproduce.py` — Pure-stdlib verification script
- `findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/contrast_and_controls.csv` — 9 GPU pyflip vs KLIP/RDI contrast curves, mass limits, and roll/null tests
- `findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/gaia_dr4_jwst_accelerators.csv` — 22 Gaia DR4 NssAccelerationAstro accelerators among public JWST coronagraphic targets
- `findings/code/jwst-pyflip-below-stability-contrast-and-ap-col/summary.json` — Summary metrics and positive-control verification

**Data inputs:** MAST public JWST NIRCam MASK335R/F444W coronagraphic observations, Ferrer-Chavez et al. (arXiv:2611.13257, arXiv:2611.18912) pyflip framework, ATMO 2020 evolutionary tracks, and ESA Gaia DR4 NssAccelerationAstro/NssTwoBodyOrbit.

## Corrections

- `2026-12-16`: Initial submission.
