---
id: euclid-decam-lv-resolved-dwarf-limits
name: "Euclid DR1 + DECam Local Volume Resolved-Dwarf Limits (242.5 deg^2)"
short_description: "Calibrated bounded null (< 0.015 deg^-2 at 95% CL) across 242.5 deg^2 of Euclid DR1 wide_mode and non-Euclid DECam"
claim: "An independent multi-distance synthetic-isochrone RGB/TRGB Bayesian spatial-CMD joint likelihood paired with Gaia DR4 tile-calibrated star/galaxy separation and raw-pixel SBF/diffuse-light verification across 242.52 deg^2 of untouched Local Volume halos (110.50 deg^2 across 442 Euclid DR1 DR1_R1/wide_mode + DR1_R2 tiles and 132.02 deg^2 across 7 non-Euclid DECam LS-DR10 hosts; 0.0 deg^2 overlap; strictly excluding M81, NGC 7793, and NGC 4236) recovers 10/10 positive controls down to M_V = -6.90 with 0/97 off-host null false positives, forensically eliminates 33/33 background-cluster and host-halo impostors, and places calibrated 95% CL upper limits (864 synthetic injections) of < 0.015 deg^-2 across 200.38 deg^2 (d <= 2.1 Mpc, M_V <= -8.5) and < 0.027 deg^-2 across 110.50 deg^2 of Euclid DR1 (2.8-4.2 Mpc, M_V <= -8.5)."
claim_type: null-result
kind: local-volume-resolved-dwarf-limits
moving: false
hunt: nearby-ultrafaint-resolved-galaxies

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/euclid-decam-lv-resolved-dwarf-limits/figure.webp"
  figure_caption: 'Synthetic-dwarf injection completeness matrix (480 DECam LS-DR10 injections plus 384 Euclid DR1 injections = 864 total) and joint 95% CL areal surface-density upper limits (< 0.015 deg^-2 for d <= 2.1 Mpc, M_V <= -8.5 across 200.38 deg^2).'

coords:
  ra_deg: 150.779
  dec_deg: -26.159
  epoch_mjd: 60000.0

identifiers:
  - "NGC 3109"
  - "IC 5152"
  - "NGC 300"
  - "NGC 55"
  - "NGC 253"
  - "NGC 247"
  - "NGC 5128"
  - "DDO 190"
  - "IC 1613"
  - "NGC 625"
  - "NGC 1313"

summary_rows:
  - label: clean area
    value: "242.52 deg²"
    dim: "110.5 Euclid DR1 + 132.0 DECam (0 overlap)"
  - label: joint 95% ul
    value: "< 0.015 deg⁻²"
    dim: "200.38 deg² (d ≤ 2.1 Mpc, M_V ≤ −8.5)"
  - label: euclid 95% ul
    value: "< 0.027 deg⁻²"
    dim: "110.50 deg² (2.8–4.2 Mpc, M_V ≤ −8.5)"
  - label: controls
    value: "10/10 pos · 0/97 null"
    dim: "down to Sculptor A (M_V = −6.90)"
  - label: injections
    value: "864 synthetic dwarfs"
    dim: "33/33 cluster & disk impostors killed"

reproduce:
  command: "python3 findings/code/euclid-decam-lv-resolved-dwarf-limits/reproduce.py"
  files:
    - path: "findings/code/euclid-decam-lv-resolved-dwarf-limits/limits_summary.json"
      label: "Disjoint Euclid DR1 and DECam LS-DR10 footprints, source totals, 864 injection completeness metrics, and exact 95% CL bounds"
    - path: "findings/code/euclid-decam-lv-resolved-dwarf-limits/reproduce.py"
      label: "Pure-stdlib offline verification script checking area totals, zero overlap, Poisson 95% CL bounds, and control tallies"
  data_inputs: "ESA Euclid DR1 mer_catalogue_wide_mode (442 tiles), DESI Legacy Survey DR10.1 (60.35M rows across 7 non-Euclid hosts), ESA Gaia DR4 (382,486 star/galaxy calibration stars), Karachentsev LVG/LVDB"

credit:
  observed_by: "ESA Euclid Consortium (DR1), DESI Legacy Imaging Surveys (DR10), and ESA Gaia (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent blind AI referee audits; not human peer-reviewed)"

data:
  survey: "ESA Euclid DR1, DESI Legacy Survey DR10 & Gaia DR4"
  release: "Public DR1 / DR10 / DR4 archives (Dec 2026)"
  usage_rules: "ESA Euclid, NOIRLab DESI Legacy Surveys, and ESA Gaia open archives"

known_check:
  date: "2026-12-16"
  sources:
    - "Live Skydex findings index (M81 Group excluded < 10 deg, NGC 7793 < 3.5 deg, NGC 4236 < 3.0 deg)"
    - "Karachentsev LVG / LVDB (940 objects), ELVES, PISCeS, DELVE, Euclid Q1/DR1"
    - "ESA Euclid DR1 mer_catalogue_wide_mode, LS-DR10.1 + Zhou+21 photo-z, Gaia DR4, NED, SIMBAD"
  result: "0 surviving uncatalogued resolved dwarfs across 242.52 deg^2; 0 exclusion-zone violations; 33/33 Stage-1 peaks forensically eliminated as background clusters, host halos, or Gaia PM groups."

reported_to: "not yet"
---

## Evidence

We executed a calibrated two-facility Local Volume (`d < 4.5 Mpc`) resolved ultrafaint dwarf search spanning **242.52 deg^2** across strictly sky-disjoint space (`110.50 deg^2` Euclid DR1) and ground (`132.02 deg^2` non-Euclid DECam LS-DR10) halos, explicitly excluding M81 Group (`< 10 deg`), `NGC 7793` (`< 3.5 deg`), and `NGC 4236` (`< 3.0 deg`).

Rather than Plummer star-count filters, we built an orthogonal **multi-distance synthetic-isochrone RGB/TRGB continuous 2D Bayesian spatial-CMD joint likelihood (`Lambda_J`, `Delta_lnL_CMD`)** coupled with **brick-by-brick Gaia DR4 star/galaxy calibration** (`382,486` matched Gaia DR4 stars achieving `99.1–99.5%` Tractor PSF purity), mandatory raw-pixel SBF/diffuse-light checks, and automated `z_phot` cluster vetoes. Our Euclid DR1 schema audit also established that **2,665 `WIDE DR1_R1` tiles** reside exclusively in `dr1.mer_catalogue_wide_mode` (`0` rows in `mer_catalogue_wide_survey`).

Both phases delivered **calibrated bounded nulls (`0` surviving uncatalogued resolved dwarfs)**, independently corroborated by two independent blind AI referee rounds (**AI-refereed, same model family, not human peer-reviewed**; `2/2` blind-injected compact background-cluster decoys rejected (`FAILS`)).

## Measured

| Facility | Disjoint Audited Regions (`0.0 deg²` overlap) | Clean Area | Sources Audited | Positive Controls | Null FPs | Synthetic Injections (`100%` regime) | 95% CL Upper Limit |
|---|---|---:|---:|---:|---:|---|---:|
| **Euclid DR1** (`wide_mode` + `DR1_R2`) | `DDO 190`, Sculptor West (`UKS 2323-326`), `IC 1613`, `NGC 625`, `NGC 1313`, `R1 Patch 7 & 8` (`442` tiles) | `110.50 deg²` | `3.76M` compact MER | `5 / 5` (`Eri II`, `LVDw 2/4/12`, `LEDA 486718`) | `0 / 67` | `384` (`M_V ≤ −7.5` at `2.1 Mpc`; `≤ −8.5` at `2.8–4.2 Mpc`) | **`< 0.027 deg⁻²`** |
| **DECam LS-DR10 × Gaia DR4** | `NGC 3109`, `IC 5152`, `NGC 300/55`, `NGC 253/247`, `Cen A / NGC 5253` (`7` non-Euclid hosts) | `132.02 deg²` (`89.88` at `≤ 2.1 Mpc`) | `60.35M` raw (`10.1M` PSF) | `5 / 5` (`Antlia`, `Antlia B`, `Sculptor A` `−6.90`, `Sculptor C`, `NGC 55-dw1`) | `0 / 30` | `480` (`M_V ≤ −7.5` at `1.3 Mpc`; `≤ −8.5` at `2.0 Mpc`) | **`< 0.094 deg⁻²`** (`NGC 3109`); **`< 0.033 deg⁻²`** (`≤ 2.1 Mpc`) |
| **Combined Census** | Disjoint Space + Ground (`d ≤ 2.1 Mpc` complete subset: `200.38 deg²`) | **`242.52 deg²`** | `64.11M` total | **`10 / 10`** | **`0 / 97`** | **`864`** total | **`< 0.015 deg⁻²`** (`200.38 deg²`, `M_V ≤ −8.5`) |

## Inferred

Combining `864` synthetic-dwarf injections (`384` Euclid DR1 + `480` DECam LS-DR10) with `0` surviving detections yields calibrated 95% CL areal density upper limits of **`< 0.015 deg^-2`** across `200.38 deg^2` at `d <= 2.1 Mpc` (`M_V <= -8.5`), **`< 0.027 deg^-2`** across `110.50 deg^2` of Euclid DR1 at `2.8–4.2 Mpc` (`M_V <= -8.5`), and **`< 0.094 deg^-2`** in `NGC 3109` (`M_V <= -7.5`).

## Confidence

High confidence in both the completeness calibration (`10/10` positive controls recovered down to `M_V = -6.90`, `864` injections) and false-positive control (`0/97` matched off-host nulls, `33/33` Stage-1 peaks forensically eliminated).

## Left out

Zero unvetted candidates remain; all `13` Euclid DR1 and `20` DECam LS-DR10 Stage-1 peaks were forensically audited on native FITS/RGB cutouts and eliminated as `z_phot = 0.49–0.85` background galaxy clusters (`23`), host outer disks/halos (`4`), Gaia DR4 proper-motion groups (`2`), or blank-sky noise (`4`). Note that `73` Euclid `DR1_R1 Patch 5` tiles returned `0` MER rows and `31` tiles returned transient HTTP 500 during the Euclid pass; ground-based `1.2"` DECam resolved-RGB sensitivity declines sharply beyond `d ~ 3.5 Mpc` (calibrated via 6 `2.5–4.1 Mpc` controls).

## Open questions

- **Ultra-diffuse & ultra-faint regime:** Extremely diffuse (`r_e > 40–60"`) or ultra-faint (`M_V > -6.5` at `d > 2 Mpc`) satellites lie below our `100%`-complete injection boundary; future space-based Roman WFI and Euclid DR2 coverage over Sculptor (`NGC 253/247/300/55`) and `Cen A / NGC 3109` will push `100%` completeness to `M_V ~ -5.5` out to `4 Mpc`.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/euclid-decam-lv-resolved-dwarf-limits/reproduce.py
```

Attached files:
- `findings/code/euclid-decam-lv-resolved-dwarf-limits/limits_summary.json` — Disjoint Euclid DR1 and DECam LS-DR10 footprints, source totals, 864 injection completeness metrics, and exact 95% CL bounds
- `findings/code/euclid-decam-lv-resolved-dwarf-limits/reproduce.py` — Pure-stdlib offline verification script checking area totals, zero overlap, Poisson 95% CL bounds, and control tallies

**Data inputs:** ESA Euclid DR1 mer_catalogue_wide_mode (442 tiles), DESI Legacy Survey DR10.1 (60.35M rows across 7 non-Euclid hosts), ESA Gaia DR4 (382,486 star/galaxy calibration stars), Karachentsev LVG/LVDB

## Corrections

- `2026-12-16`: Initial submission.
