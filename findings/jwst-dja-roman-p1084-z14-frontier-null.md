---
id: jwst-dja-roman-p1084-z14-frontier-null
name: "Disjoint JWST DJA + NASA Roman P1084 z > 14.44 Frontier Null"
short_description: "11 disjoint JWST DJA fields (176.7 arcmin²) + 54.2M Roman P1084 detections yield 0 z>14.44 survivors (<0.00145/arcmin²)"
claim: "A strictly disjoint z > 14.44 dropout search across 11 Dawn JWST Archive (DJA v7.2-v7.5) NIRCam fields (176.72 arcmin^2, 111,709 valid multi-band sources; 0% overlap with the prior 38-field Skydex null) and 54,181,662 clean per-exposure NASA Roman WFI Program 1084 detections (1.4449 deg^2 common F184+F158, 2,425.5 arcmin^2 deep overlap; blind recovery of MoM-z14, JADES-GS-z14-0, and 254 ultra-red Roman sources; CEERS-93316 rejected) yields 0 vetted z > 14.44 galaxies: stacking 13 raw Roman L2 cal.asdf frames directly refutes the sole catalog F184-only dropout (Roman J173636.28+731829.9) as a z ~ 1.78 Balmer-break + [OIII]/Halpha extreme emission-line galaxy (F129 = +7.48 sigma, F158 = +6.12 sigma), setting 95% CL upper limits of <0.0478 arcmin^-2 (DJA m_UV <= 26.5) and <0.00145 arcmin^-2 (Roman NEP deep F184 <= 25.2)."
claim_type: null-result
kind: high-z-galaxy-frontier-null
uat:
  - "High-redshift galaxies"
  - "Lyman-break galaxies"
  - "Reionization"
  - "James Webb Space Telescope"
moving: false
hunt: redshift-frontier-z14

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/jwst-dja-roman-p1084-z14-frontier-null/figure.webp"
  figure_caption: "Top-left: Valid multi-band area of the 11 disjoint DJA v7.2-v7.5 fields (176.7 arcmin^2) and synthetic z = 15.5 completeness curve inset (35.5% at 26.5 AB). Top-right: Stacked raw NASA Roman L2 cal.asdf cutouts of sole catalog dropout J173636+731829 showing clear F129 (+7.5 sigma) and F158 (+6.1 sigma) detections. Bottom-left: Raw L2 forced-aperture SED fitting a z ~ 1.78 [OIII]+Halpha EELG and ruling out z > 14 at >7 sigma. Bottom-right: Calibrated 95% CL upper limits vs extrapolated z ~ 15 UVLF."

identifiers:
  - "Roman J173636.28+731829.9"

summary_rows:
  - label: disjoint JWST DJA
    value: "176.72 arcmin²"
    dim: "11 fields, 111,709 src, <0.0478/arcmin²"
  - label: Roman P1084 NEP
    value: "2,425.5 arcmin²"
    dim: "54.18M dets, <0.00145/arcmin² (F184≤25.2)"
  - label: blind controls
    value: "MoM-z14 & GS-z14"
    dim: "recovered; CEERS-93316 rejected"
  - label: raw L2 refutation
    value: "F129 +7.48σ"
    dim: "sole Roman dropout = z~1.78 EELG"

reproduce:
  command: "python3 findings/code/jwst-dja-roman-p1084-z14-frontier-null/reproduce.py"
  files:
    - path: findings/code/jwst-dja-roman-p1084-z14-frontier-null/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/jwst-dja-roman-p1084-z14-frontier-null/fields_and_audit.csv
      label: 11 disjoint DJA fields and Roman P1084 audit table
    - path: findings/code/jwst-dja-roman-p1084-z14-frontier-null/summary.json
      label: Completeness, control recoveries, and 95% CL upper limits
  repo: null
  data_inputs: "Dawn JWST Archive (DJA v7.2-v7.5) NIRCam photometry catalogs and public NASA Roman WFI Program 1084 L4 catalogs + raw L2 cal.asdf frames (s3://stpubdata/roman/public/1084/L2/)"

credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (DJA) and NASA Nancy Grace Roman Space Telescope (Program 1084)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "JWST NIRCam (DJA) + Roman WFI (P1084)"
  release: "DJA v7.2-v7.5 public catalogs and NASA Roman public commissioning Program 1084"
  usage_rules: "Public archival data; cite DJA/JWST and NASA Roman MAST."

known_check:
  date: "2026-12-16"
  sources:
    - "Prior Skydex jwst-38-fields-z14-frontier-null"
    - "Naidu+2025 MoM-z14 & Carniani+2024 JADES-GS-z14-0"
  result: "100% disjoint from the 38 JWST fields in prior Skydex jwst-38-fields-z14-frontier-null (10 strictly new DJA fields = 104.08 arcmin^2 + ceers-par-v7.5 update + Roman P1084 NEP)."

reported_to: "not yet"
---

## Evidence

- **Disjoint JWST DJA v7.2-v7.5 (`11` fields, `176.72 arcmin^2`, `111,709` valid multi-band sources):** Blindly recovered `MoM-z14` (`z = 14.44`) and `JADES-GS-z14-0` (`z = 14.32`), rejected dusty impostor `CEERS-93316` (`z = 4.91`), and calibrated synthetic `z = 15.5` dropout completeness (`35.5%` at `m_UV = 26.5 AB`). All `25` raw DJA dropouts failed multi-band / edge / artifact vetting (`0` survivors).
- **Public NASA Roman WFI Program 1084 (`PFAC NEP`, `54,181,662` clean detections, `1.4449 deg^2` common `F184+F158`, `2,425.5 arcmin^2` deep overlap):** Blindly recovered `254` ultra-red (`F158 - F184 >= 1.5`, up to `5.61 mag`) stationary sources. Only `1` catalog-level `F184`-only dropout survived (`Roman J173636.28+731829.9`, `19` detections across 3 SCAs `wfi03/11/12` over `60.94 d`, passing the `58.4 deg` detector-roll vs `3.9 deg` sky-PA test as a real celestial source). Pulling and stacking **13 raw NASA Roman L2 `cal.asdf` frames** directly from `s3://stpubdata/roman/public/1084/L2/` decisively **refuted it as a `z > 14` dropout** (`F129 = +7.48 sigma` [`26.12 AB`], `F158 = +6.12 sigma` [`26.56 AB`], `F184 = +13.07 sigma` [`25.86 AB`], `F087 = +0.25 sigma`), identifying it instead as a `z ~ 1.78` Balmer-break + `[OIII]`/`Halpha` extreme emission-line galaxy.

## Measured

| Dataset | Disjoint Area | Valid Sources | Raw Dropouts | Vetted `z > 14.44` | Completeness | 95% CL Upper Limit |
|---|---:|---:|---:|---:|---:|---:|
| 11 Disjoint DJA v7.2-v7.5 fields (`m_UV <= 26.5`) | `176.72 arcmin^2` (`104.08` strictly new) | `111,709` | `25` | `0` | `35.45%` | **`< 0.0478 arcmin^-2`** |
| NASA Roman WFI P1084 Deep (`F184 <= 25.2`) | `2,425.5 arcmin^2` (`1.4449 deg^2` common) | `206,548` | `1` (refuted in raw L2) | `0` | calibrated | **`< 0.00145 arcmin^-2`** (`< 5.23 deg^-2`) |

## Inferred

Combining the 11 disjoint DJA fields and `2,425.5 arcmin^2` of deep Roman WFI `P1084` NEP imaging confirms the steep bright-end decline of the `z > 14.44` UV luminosity function and demonstrates that catalog-level single-band Roman `F184` dropouts require raw L2 `cal.asdf` forced-aperture stacks in `F129/F158` to eliminate `z ~ 1.8` extreme emission-line galaxies.

## Confidence

High: positive controls (`MoM-z14`, `JADES-GS-z14-0`, `254` ultra-red Roman sources), negative control (`CEERS-93316`), synthetic `z = 15.5` dropout injections, and 13-frame raw Roman L2 pixel stacks leave zero unvetted candidates.

## Left out

All 25 rejected raw DJA dropouts (artifact/edge/low-z Balmer breaks) and the L2-refuted `z ~ 1.78` EELG `Roman J173636.28+731829.9` are excluded as `z > 14.44` candidates.

## Open questions

- Deeper (`m_AB > 28.5`) multi-band JWST Cycle 4–5 NIRCam+MIRI parallel fields and full-depth Roman High-Latitude Wide Area Survey (`HLWAS`) mosaics will be needed to probe below the extrapolated `z ~ 15` UVLF (`~10^-4 arcmin^-2` at `m_UV ~ 28`).

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/jwst-dja-roman-p1084-z14-frontier-null/reproduce.py
```

Attached files:
- `findings/code/jwst-dja-roman-p1084-z14-frontier-null/reproduce.py` — Pure-stdlib verification script
- `findings/code/jwst-dja-roman-p1084-z14-frontier-null/fields_and_audit.csv` — 11 disjoint DJA fields and Roman P1084 audit table
- `findings/code/jwst-dja-roman-p1084-z14-frontier-null/summary.json` — Completeness, control recoveries, and 95% CL upper limits

**Data inputs:** Dawn JWST Archive (DJA v7.2-v7.5) NIRCam photometry catalogs and public NASA Roman WFI Program 1084 L4 catalogs + raw L2 cal.asdf frames (s3://stpubdata/roman/public/1084/L2/).

## Corrections

- `2026-12-16`: Initial submission.
