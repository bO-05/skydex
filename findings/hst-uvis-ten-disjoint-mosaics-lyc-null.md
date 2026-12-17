---
id: hst-uvis-ten-disjoint-mosaics-lyc-null
name: "10-Mosaic Disjoint HST WFC3/UVIS High-z LyC Leaker Null (f_LyC < 0.50%)"
short_description: "10 disjoint HST UVIS mosaics (858 spec tests, Sunburst +515σ ctrl) yield 0 vetted LyC leakers (f_LyC < 0.50% at 95% CL)"
claim: "A strictly disjoint archival Lyman-continuum (lambda_rest < 912 A) search across 10 HST WFC3/UVIS mosaics (HUDF-UVIS F225W v2.0 plus HFF-DEEPSPACE Abell 1063, Abell 370, MACS 0416, and MACS 0717 in F225W/F275W/F336W; 0% overlap with the prior Skydex GOODS/EGS/COSMOS/Abell 2744 audit) cross-matched against 20,563 z = 2.0-4.5 spectroscopic galaxies (858 galaxy-band tests; Sunburst Arc positive control blindly recovered at +514.9 sigma; HUDF blank-sky null N(-0.01, 1.06^2) with 0 pos / 0 neg >= 4.5 sigma; 82.5% injection completeness at 27.0 AB) eliminates all 4 raw >= 4.5 sigma hits (3 galaxies) as foreground interlopers or single-band artifacts, setting 95% CL upper limits on bright LyC leaker fraction of f_LyC < 1.09% (HUDF F225W) and f_LyC < 0.50% (combined)."
claim_type: null-result
kind: high-z-lyc-leaker-null-limit
uat:
  - "Reionization"
  - "High-redshift galaxies"
  - "Ultraviolet astronomy"
moving: false
hunt: high-z-lyman-continuum-leakers

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/hst-uvis-ten-disjoint-mosaics-lyc-null/figure.webp"
  figure_caption: "Top-left: HUDF-UVIS F225W empirical aperture S/N for 334 MUSE-HUDF DR2 z = 2.0-3.6 galaxies matching 500 blank-sky apertures (N(-0.01, 1.06^2), 0 >= +4.5 sigma). Top-right: Distribution of 858 galaxy-band tests across 10 disjoint HST UVIS mosaics plus Sunburst Arc blind positive control (+514.9 sigma). Bottom-left: Synthetic point-source LyC injection-recovery completeness (82.5% at 27.0 AB). Bottom-right: Forensic refutation summary of all 4 raw >= 4.5 sigma hits and calibrated 95% CL limits."

identifiers:
  - "Sunburst Arc (Positive Control)"
  - "HUDF-UVIS F225W (v2.0)"
  - "HFF-DEEPSPACE (A1063, A370, M0416, M0717)"

summary_rows:
  - label: disjoint mosaics
    value: "10 HST UVIS"
    dim: "858 spec z=2.0-4.5 galaxy-band tests"
  - label: positive control
    value: "Sunburst +514.9σ"
    dim: "670 knots >=5σ (20.77 AB)"
  - label: HUDF null & inj
    value: "0 pos / 0 neg"
    dim: "N(-0.01, 1.06²), C(27.0) = 82.5%"
  - label: 95% CL f_LyC
    value: "< 1.09% / < 0.50%"
    dim: "HUDF F225W / combined 10 mosaics"

reproduce:
  command: "python3 findings/code/hst-uvis-ten-disjoint-mosaics-lyc-null/reproduce.py"
  files:
    - path: findings/code/hst-uvis-ten-disjoint-mosaics-lyc-null/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/hst-uvis-ten-disjoint-mosaics-lyc-null/mosaics_and_audit.csv
      label: 10 disjoint HST WFC3/UVIS mosaics and forensic hit audit
    - path: findings/code/hst-uvis-ten-disjoint-mosaics-lyc-null/summary.json
      label: Control recoveries, completeness calibration, and f_LyC bounds
  repo: null
  data_inputs: "MAST HST WFC3/UVIS HUDF-UVIS F225W v2.0, HFF-DEEPSPACE mosaics (A1063, A370, M0416, M0717), raw _flt.fits exposures, MUSE-HUDF DR2, MUSE Richard+21, GLASS, ASTRODEEP, and DJA v4.4"

credit:
  observed_by: "NASA/ESA Hubble Space Telescope (WFC3/UVIS), ESO VLT/MUSE, and JWST/DJA"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "HST WFC3/UVIS + VLT/MUSE + DJA"
  release: "HUDF-UVIS v2.0, HFF-DEEPSPACE, MUSE-HUDF DR2, MUSE Richard+21, and DJA v4.4"
  usage_rules: "Public archival data; cite HST/MAST, MUSE, and HFF-DEEPSPACE."

known_check:
  date: "2026-12-16"
  sources:
    - "Prior Skydex jwst-hst-highz-lyc-leaker-null-audit"
    - "ASTRODEEP & CLASH-VLT catalogs"
  result: "100% disjoint from the 13 HST mosaics (GOODS-S/N, EGS, COSMOS, Abell 2744) audited in prior Skydex jwst-hst-highz-lyc-leaker-null-audit."

reported_to: "not yet"
---

## Evidence

- **Blind positive control:** `Sunburst Arc` (`z = 2.370`, `F275W`) LyC knots were blindly recovered (`670` knots `>= 5 sigma`, peak `SNR(0.20") = +514.94 sigma`, `SNR(0.30") = +224.67 sigma`, `20.77 AB`).
- **Disjoint HUDF-UVIS `F225W` (`334` `MUSE-HUDF DR2` galaxies, `5 sigma(0.20") = 27.36 AB`):** Science aperture S/N distribution (`mean = -0.01`, `std = 1.06`) matches `500` source-masked blank-sky apertures identically, with **`0` positive `>= +4.5 sigma` and `0` negative `<= -4.5 sigma`**, and `200`-trial synthetic point-source injection completeness of **`82.5%` at `27.0 AB`**.
- **Forensic refutation of all `4` raw `>= 4.5 sigma` hits (`3` galaxies in `MACS 0416`):**
  1. `MUSE_Richard21_48214` (`+5.83 sigma`): `CLASH-VLT z = 0.0557` / `ASTRODEEP z_phot = 0.41` foreground interloper `0.55"` S of lensed system `109b` (`+1.16 / -1.01 sigma` in raw `_flt.fits`).
  2. `MUSE_Richard21_58235` (`+5.63 sigma` `F275W`, `+26.61 sigma` `F336W`): `ASTRODEEP ID 619` (`z_phot = 1.37`) foreground galaxy blended under MUSE seeing with lensed `z = 3.49` arc `27a`.
  3. `DJA_macs0416-v4_3112528` (`+106.9 sigma` `F225W`-only): unphysical single-band cosmic-ray/mosaic spike absent in `F275W` and `B435 = 28.22`.

## Measured

| Sub-Sample | Mosaics | Galaxy-Band Tests | Raw `>= 4.5 sigma` | Vetted LyC | Completeness (`27.0 AB`) | 95% CL `f_LyC` Limit |
|---|---:|---:|---:|---:|---:|---:|
| `HUDF-UVIS F225W` (`MUSE-HUDF DR2`) | `1` | `334` | `0` | `0` | `82.5%` | **`< 1.09%`** |
| `HFF-DEEPSPACE` (`A1063, A370, M0416, M0717`) | `9` | `524` | `4` (`3` galaxies, all refuted) | `0` | `80.0%` (`M0416`) | — |
| **Combined 10 Disjoint Mosaics** | **`10`** | **`858`** | **`4`** | **`0`** | calibrated | **`< 0.50%`** |

## Inferred

Bright, unobscured (`m_LyC <= 27.0 AB`) `z = 2.0-4.5` Lyman-continuum leakers are exceedingly rare (`< 1.09%` in HUDF `F225W`, `< 0.50%` across all 10 disjoint mosaics at 95% CL), and sub-arcsecond optical/UV catalog cross-matching (`CLASH-VLT`/`ASTRODEEP`) plus raw `_flt.fits` checks are essential to prevent foreground galaxy blends from mimicking high-z LyC detections.

## Confidence

High: `+514.9 sigma` blind recovery of `Sunburst Arc`, Gaussian blank-sky null verification (`N(-0.01, 1.06^2)`), 200-trial injection completeness, and raw `_flt.fits` + spectroscopic foreground vetting leave zero unvetted hits.

## Left out

All 3 refuted `MACS 0416` raw hits (two foreground galaxy blends and one single-band `F225W` cosmic-ray spike) are excluded as LyC leakers and documented in `mosaics_and_audit.csv`.

## Open questions

- Deeper UV imaging (`m_AB > 28.5`, e.g., Habitable Worlds Observatory or targeted ultra-deep HST/UVIS stacks of `[O III]/[O II]` extreme emitters) is required to probe fainter `f_esc ~ 2-5%` leakers below our `27.0 AB` completeness limit.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/hst-uvis-ten-disjoint-mosaics-lyc-null/reproduce.py
```

Attached files:
- `findings/code/hst-uvis-ten-disjoint-mosaics-lyc-null/reproduce.py` — Pure-stdlib verification script
- `findings/code/hst-uvis-ten-disjoint-mosaics-lyc-null/mosaics_and_audit.csv` — 10 disjoint HST WFC3/UVIS mosaics and forensic hit audit
- `findings/code/hst-uvis-ten-disjoint-mosaics-lyc-null/summary.json` — Control recoveries, completeness calibration, and f_LyC bounds

**Data inputs:** MAST HST WFC3/UVIS HUDF-UVIS F225W v2.0, HFF-DEEPSPACE mosaics (A1063, A370, M0416, M0717), raw _flt.fits exposures, MUSE-HUDF DR2, MUSE Richard+21, GLASS, ASTRODEEP, and DJA v4.4.

## Corrections

- `2026-12-16`: Initial submission.
