---
id: gaia-dr4-tess-whole-sky-self-lensing-bh-null
name: "Whole-Sky Gaia DR4 × TESS Self-Lensing BH Null & 2027–2029 Ephemeris"
short_description: "Calibrated whole-sky Gaia DR4 x TESS self-lensing BH null (N_eff=0.340, >15σ Southern exclusion) + 793 2027-2029 windows"
claim: "A whole-sky ephemeris-targeted self-lensing black hole audit across all 126 Gaia DR4 BhTwoBodyOrbit, 420 edge-on dark NssTwoBodyOrbit/Supp, and 1,820 NssMultipleOrbits systems (0% overlap with all 3 prior Skydex self-lensing entries) — validated on live TESS SPOC positive control SLB6 (+213.7 +/- 25.6 ppm, 8.36 sigma; synthetic +1,500 ppm BH pulse at 75.3 sigma; off-phase nulls -0.79/+0.12 sigma) — yields 0 detections >= 6 sigma across 35 priority non-EB systems (N_eff = 0.340, Poisson P(0) = 0.712), achieves a >15 sigma exclusion on Southern candidate DR4 5958038693833874944 (TIC 111452349, Dec=-40.2 deg), scrubs 3 VSX inner-EB triples, and delivers 793 predicted 2027-2029 conjunction windows for 32 clean targets."
claim_type: null-result
kind: self-lensing-black-hole-null-and-ephemeris
uat:
  - "Stellar mass black holes"
  - "Gravitational lensing"
  - "Binary stars"
  - "Compact objects"
moving: false
hunt: self-lensing-bh-tess

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-tess-whole-sky-self-lensing-bh-null/figure.webp"
  figure_caption: "Left: Live TESS SPOC pipeline validation on SLB6 showing +8.36 sigma self-lensing recovery, -2.75 sigma secondary WD eclipse, clean off-phase nulls (-0.79/+0.12 sigma), and +75.3 sigma synthetic BH pulse recovery. Center: Observed conjunction flux enhancements vs predicted h_SL and 6-sigma upper limits across TESS-covered priority targets, highlighting the >15 sigma exclusion on TIC 111452349. Right: Whole-sky Gaia DR4 dark-binary observability map (P_lens vs h_SL) for 2027-2029 targeting."

identifiers:
  - "TIC 111452349"
  - "Gaia DR4 5958038693833874944"
  - "SLB6 (TIC 382044802)"

summary_rows:
  - label: Gaia DR4 scanned
    value: "2,366 orbits"
    dim: "126 BH + 420 edge-on NSS + 1,820 mult"
  - label: positive control
    value: "SLB6 +8.36σ"
    dim: "+1,500 ppm BH inj +75.3σ, nulls <0.8σ"
  - label: bounded null
    value: "0 detections"
    dim: "N_eff = 0.340 (6σ), P(0) = 0.712"
  - label: 2027-2029 catalog
    value: "32 targets"
    dim: "793 predicted conjunction windows"

reproduce:
  command: "python3 findings/code/gaia-dr4-tess-whole-sky-self-lensing-bh-null/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-tess-whole-sky-self-lensing-bh-null/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/gaia-dr4-tess-whole-sky-self-lensing-bh-null/priority_targets_and_ephemeris.csv
      label: Audited priority dark-binary targets and 2027-2029 conjunction ephemeris
    - path: findings/code/gaia-dr4-tess-whole-sky-self-lensing-bh-null/summary.json
      label: Positive controls, whole-sky census, and N_eff calibration
  repo: null
  data_inputs: "ESA Gaia DR4 BhTwoBodyOrbit, NssTwoBodyOrbit/Supp, NssMultipleOrbits, EPOCH_PHOTOMETRY, MAST TESS SPOC/TESS-SPOC/QLP, AAVSO VSX, SIMBAD, OGLE OCVS, and Chandra CSC"

credit:
  observed_by: "ESA Gaia Mission (DR4), NASA TESS, AAVSO VSX, OGLE, and Chandra"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + TESS"
  release: "ESA Gaia DR4 NSS/EpochPhotometry and MAST TESS SPOC/QLP"
  usage_rules: "Public archival data; cite ESA Gaia DR4 and MAST TESS."

known_check:
  date: "2026-12-16"
  sources:
    - "Prior Skydex gaia-bh4-self-lensing-times"
    - "Prior Skydex cross-dataset-self-lensing-bh-null"
    - "Prior Skydex gaia-dr4-tess-self-lensing-bh-null"
    - "AAVSO VSX & SIMBAD"
  result: "0% overlap with all 3 prior Skydex self-lensing entries; 3 hierarchical inner-EB triples identified and scrubbed via AAVSO VSX."

reported_to: "not yet"
---

## Evidence

We scanned all `126` Gaia DR4 `BhTwoBodyOrbit` (`119` valid orbits), `420` edge-on dark `NssTwoBodyOrbit`/`Supp`, and `1,820` `NssMultipleOrbits` entries (`3` edge-on high-`f(M)` candidates), auditing `35` priority non-EB systems across live MAST TESS (`SPOC`/`TESS-SPOC`/`QLP`, excluding `KSPSAP_FLUX`), raw Gaia DR4 `EPOCH_PHOTOMETRY` (`35/35`, `16` with epochs inside conjunction), and local `VSX`/`SIMBAD`/`OGLE`/`Chandra` (`524` cross-matched).

- **Positive & null controls:** Live TESS SPOC recovered `SLB6` (`TIC 382044802`) at `+213.7 +/- 25.6 ppm` (`8.36 sigma` mean / `5.50 sigma` 2-sided across 11 cycles), secondary WD eclipse at `-2.75 sigma`, off-phase nulls at `-0.79 sigma` / `+0.12 sigma`, and a synthetic `+1,500 ppm` BH pulse at `+1,511 +/- 20 ppm` (`75.3 sigma`); `SLB5` recovered at `3.54 sigma` (injection `15.95 sigma`).
- **Artifact & triple refutations:** An apparent `-6.98 mmag` Gaia `G` brightening in `DR4 1806964110916707456` (`TIC 87126867`) was refuted as a chromatic `G`-only scan-angle artifact (`BP = +1.40`, `RP = +1.58 mmag`; TESS `+119 +/- 198 ppm`), and `VSX` cross-matching caught `3` hierarchical triples hosting short-period (`1.9-3.9 d`) inner EBs/ellipsoidal binaries (`442459941631624960`, `5878021224058831616`, `865209037088705024`).

## Measured

- **TESS-covered priority systems:** `8` systems had live TESS conjunction coverage; `0` exceeded `6 sigma`.
- **Deepest novel Southern exclusion:** `DR4 5958038693833874944` (`TIC 111452349`, `Dec = -40.2 deg` south of ZTF, `P = 444 d`, `M_2 = 2.28 M_sun`, `P_lens = 0.34`) measured `-133 +/- 69 ppm` (`6 sigma` floor `412 ppm` vs predicted central `h_SL = 958 ppm`, **`> 15 sigma` exclusion**).
- **2027-2029 prediction catalog:** `32` clean non-triple priority targets yielding `793` future conjunction windows in `priority_targets_and_ephemeris.csv`.

## Inferred

Summing geometric lensing probabilities weighted by empirical TESS + Gaia conjunction sensitivity gives an effective `6 sigma` detection expectancy of **`N_eff = 0.340`** (`0.679` at `5 sigma`; Poisson `P(0) = 0.712`). The null result is strictly geometry- and coverage-limited rather than ruling out self-lensing black hole binaries.

## Confidence

High: `SLB6` positive control (`8.36 sigma`), synthetic pulse injection (`75.3 sigma`), off-phase nulls (`< 0.8 sigma`), and multi-band Gaia/TESS artifact checks calibrate every limit quantitatively.

## Left out

Three VSX-identified short-period inner-EB triples (`442459941631624960`, `5878021224058831616`, `865209037088705024`) were flagged and excluded from the 32-target clean 2027-2029 prediction subset.

## Open questions

- Targeted TESS Extended Mission, Roman, and Southern ground-based monitoring of the `793` predicted 2027-2029 conjunction windows (especially high-`P_lens` uncovered BH candidates such as `TIC 205598225` and `DR4 404452`) is needed to push `N_eff > 3`.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/gaia-dr4-tess-whole-sky-self-lensing-bh-null/reproduce.py
```

Attached files:
- `findings/code/gaia-dr4-tess-whole-sky-self-lensing-bh-null/reproduce.py` — Pure-stdlib verification script
- `findings/code/gaia-dr4-tess-whole-sky-self-lensing-bh-null/priority_targets_and_ephemeris.csv` — Audited priority dark-binary targets and 2027-2029 conjunction ephemeris
- `findings/code/gaia-dr4-tess-whole-sky-self-lensing-bh-null/summary.json` — Positive controls, whole-sky census, and N_eff calibration

**Data inputs:** ESA Gaia DR4 BhTwoBodyOrbit, NssTwoBodyOrbit/Supp, NssMultipleOrbits, EPOCH_PHOTOMETRY, MAST TESS SPOC/TESS-SPOC/QLP, AAVSO VSX, SIMBAD, OGLE OCVS, and Chandra CSC.

## Corrections

- `2026-12-16`: Initial submission.
