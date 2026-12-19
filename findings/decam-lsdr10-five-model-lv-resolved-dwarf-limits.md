---
id: decam-lsdr10-five-model-lv-resolved-dwarf-limits
name: "Five-Model IPPP Resolved-Dwarf Limits Across 10.0 deg² of Untouched <4 Mpc Halos"
short_description: "5-model IPPP resolved-dwarf bounds (<0.47 deg^-2, 95% CL) across 10.0 deg^2 of untouched <4 Mpc DECam LS-DR10 halos"
claim: "A unit-normalized five-competing-model Inhomogeneous Poisson Point Process (H_LV_UFD vs H_bg_cluster, H_fg_clump, H_artifact, and H_null) paired with held-out (g, r -> i) cross-validation, masked g,r,i,z unresolved LSB verification, and crowding-calibrated real-sky injections (540 trials verified to 0.96-1.01x TS on Sculptor A and Antlia B) audits 10.00 deg^2 gross (8.32 deg^2 strictly interior; 160 DECam LS-DR10 bricks; 2.38M sources) across three untouched <4 Mpc Local Volume halos (Sextans B at 1.43 Mpc, ESO 410-005 at 1.93 Mpc, and Cen A North Ultra-Deep at 3.68 Mpc; 0.00 deg^2 overlap with all 22 previously searched hosts and 5 prior Skydex submissions). Benchmarked on 25 real objects (4/4 <2.1 Mpc dwarfs recovered down to Sculptor A M_V=-6.90; 10/10 real dwarfs >=+10 sigma in unresolved g,r,i LSB; 0/15 real cluster/star-halo false positives with a 47.9 BIC separation gap) and 45 random-sky nulls (0/45 FP), the blind scan yields 0 surviving uncatalogued dwarfs, setting 95% CL bounds of <0.47 deg^-2 (M_V <= -10) and <0.49 deg^-2 (M_V <= -9, r_h=250-500 pc) across 6.37 deg^2 of <2.0 Mpc interior halos, <0.92 deg^-2 around Sextans B (M_V <= -8), and empirically establishing the ground-based DECam crowding limit at d ~ 3.7 Mpc."
claim_type: null-result
kind: local-volume-resolved-dwarf-limits
moving: false
hunt: nearby-ultrafaint-resolved-galaxies

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

uat:
  - "Dwarf galaxies"
  - "Dwarf spheroidal galaxies"
  - "Low surface brightness galaxies"
  - "Red giant branch"

viewer: figure

images:
  figure: "findings/assets/decam-lsdr10-five-model-lv-resolved-dwarf-limits/figure.webp"
  figure_caption: "Four-panel synthesis: (A) five-model IPPP delta-BIC vs held-out (g,r->i) excess across 25 real benchmark objects, 45 random-sky nulls, and 75 blind halo peaks; (B) resolved-star delta-BIC vs raw g,r,i masked unresolved LSB S/N showing 10/10 real dwarfs >=+10 sigma; (C) 540 crowding-calibrated real-sky injection completeness curves verified against Antlia B (1.01x) and Sculptor A (0.96x); (D) exact Poisson 95% CL areal surface-density upper limits."

coords:
  ra_deg: 150.000
  dec_deg: 5.332
  epoch_mjd: 60000.0

identifiers:
  - "Sextans B"
  - "ESO 410-005"
  - "NGC 5128"

summary_rows:
  - label: untouched area
    value: "10.00 deg² (8.32 int.)"
    dim: "160 LS-DR10 bricks · 0.00 deg² prior overlap"
  - label: real benchmark
    value: "4/4 <2.1 Mpc · 0/15 imp"
    dim: "47.9 BIC gap · 10/10 real dwarfs ≥10σ LSB"
  - label: null controls
    value: "0 / 45 random sky"
    dim: "max ΔBIC = −20.4 · max Z_i = +3.1"
  - label: <2 Mpc 95% UL
    value: "< 0.47 deg⁻²"
    dim: "6.37 deg² interior (M_V ≤ −10; <0.49 at −9)"
  - label: Sextans B UL
    value: "< 0.92 deg⁻²"
    dim: "1.43 Mpc (M_V ≤ −8, 94.4% complete)"

reproduce:
  command: "python3 findings/code/decam-lsdr10-five-model-lv-resolved-dwarf-limits/reproduce.py"
  files:
    - path: "findings/code/decam-lsdr10-five-model-lv-resolved-dwarf-limits/results_summary.json"
      label: "Frozen audit bundle: footprint metrics, 25-object real benchmark, 45 nulls, 540 crowding-calibrated injections, 12 vetted runners-up, and 95% CL bounds"
    - path: "findings/code/decam-lsdr10-five-model-lv-resolved-dwarf-limits/reproduce.py"
      label: "Pure-stdlib offline verification script checking all counts, benchmark separation, and exact Poisson 95% CL limits"
  data_inputs: "DESI Legacy Survey DR10 South Tractor catalogs and raw g,r,i,z coadd cutouts (160 untouched halo bricks + 52 benchmark bricks), ESA Gaia DR4 (gaiadr4.gaia_source), Pace Local Volume Database (940 dwarfs)."

credit:
  observed_by: "DESI Legacy Imaging Surveys (DECam LS-DR10) and ESA Gaia (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "DESI Legacy Imaging Surveys DR10 (DECam g,r,i,z) & ESA Gaia DR4"
  release: "Public LS-DR10 South & Gaia DR4 archives (Dec 2026)"
  usage_rules: "NOIRLab / NERSC DESI Legacy Surveys and ESA Gaia open data policies"

known_check:
  date: "2026-12-18"
  sources:
    - "All 5 prior Skydex nearby-ultrafaint-resolved-galaxies findings (22 excluded host zones; 0.00 deg^2 overlap)"
    - "Pace Local Volume Database (lvdb_dwarf_all.csv, 940 known dwarfs)"
    - "DESI LS-DR10 raw g,r,i,z coadd cutouts and ESA Gaia DR4 TAP"
  result: "0 surviving uncatalogued resolved dwarfs across 10.00 deg^2 (8.32 deg^2 interior); 12/12 top runners-up forensically rejected on raw g,r,i,z cutouts, unresolved LSB S/N, and Gaia DR4."

reported_to: "not yet"
---

## Evidence

We executed a modelling-first resolved-star ultrafaint dwarf search across **10.00 deg² gross (`8.32 deg²` strictly interior with `>=96%` core coverage; `160` DECam LS-DR10 bricks; `2,383,773` Tractor sources)** spanning three strictly untouched `<4 Mpc` Local Volume outer halos—**Sextans B** (`1.43 Mpc`), **ESO 410-005** (`1.93 Mpc`), and **Cen A North Ultra-Deep** (`3.68 Mpc`)—with **`0.00 deg²` overlap** against all 22 previously searched host zones and all 940 catalogued Pace LVDB dwarfs.

Instead of single-hypothesis star-count filters, every candidate is evaluated jointly under **five unit-normalized competing Inhomogeneous Poisson Point Processes (IPPP)** on identical catalog data: an old metal-poor (`12 Gyr`, `[Fe/H] = -1.8`) Local Volume RGB+TRGB dwarf (`H_LV_UFD`), a `z = 0.25–0.85` red-sequence galaxy cluster (`H_bg_cluster`), a Milky Way foreground star clump with Gaia DR4 proper motions (`H_fg_clump`), a bright-star saturation halo (`H_artifact`), and uniform sky (`H_null`), paired with a common core/annulus completeness floor to eliminate DECam chip-overlap depth steps, held-out `(g, r -> i)` spatial-to-CMD cross-validation (`Z_i,heldout`), and odd/even quadrant coherence (`z_az,min`).

Calibrated before scanning on **25 real sky objects**, the frozen catalog gate (`winner = H_LV_UFD`, `ΔBIC >= +10`, `Z_i,heldout >= +3.5`, `z_az,min >= +2.0`) recovers **`4 / 4 (100%)`** of real `<2.1 Mpc` benchmark dwarfs down to **Sculptor A (`M_V = -6.90`, `ΔBIC = +11.1`)** plus **KKs 54** (`3.75 Mpc`, `M_V = -10.41`, `ΔBIC = +193.4`), while rejecting **`15 / 15 (100%)`** of real physical impostors (`6/6` `z = 0.40–0.74` galaxy clusters at `ΔBIC = -67.4` to `-320.1`, `5/5` Milky Way star clusters, `4/4` bright-star halos; **`47.9` BIC-unit gap**) and **`45 / 45 (100%)`** interior random-sky nulls (`max ΔBIC = -20.4`, `max Z_i = +3.1`). Critically, **`10 / 10 (100%)`** of real benchmark dwarfs—including all five `3.5–3.9 Mpc` dwarfs below DECam's resolved-star limit—register `min(LSB SNR_g,r,i) >= +10.0σ` in masked raw `g,r,i,z` diffuse light.

## Measured

Blind scanning of all `75` interior Stage-1 matched-filter peaks yields **`0` surviving dwarfs** (`max ΔBIC = -3.1`). Forensic raw-FITS LSB, RGB cutout inspection, and Gaia DR4 checks on the top `12` runners-up confirm background galaxy groups or empty fields. We calibrate end-to-end sensitivity with **`540` real-sky synthetic UFD injections** incorporating DECam `1.1"` Tractor deblending crowding (`r_blend = 2.4"`), directly reproducing real benchmark twins (**Antlia B** `1.01×` TS; **Sculptor A** `0.96×` TS).

| Field (Host) | Distance (`DM`) | Bricks (`Area` Gross / Int.) | Median `g/r/i` (`5σ`) | Sources / RGB PSF | Null FPs | Top Peak `ΔBIC` | `95% CL` Upper Limit (Interior) |
|---|---:|---|---:|---:|---:|---:|---|
| **Sextans B** | `1.43 Mpc` (`25.78`) | `64` (`4.00 / 3.44 deg²`) | `26.57 / 25.27 / 25.27` | `1.18M / 56.9k` | `0 / 15` | `-3.1` | **`<0.92 deg⁻²`** (`M_V ≤ -8`, `94.4%`); **`<1.31 deg⁻²`** (`-7`, `250 pc`) |
| **ESO 410-005** | `1.93 Mpc` (`26.43`) | `56` (`3.50 / 2.93 deg²`) | `25.50 / 25.19 / 24.58` | `0.61M / 42.8k` | `0 / 15` | `-6.5` | **`<1.02 deg⁻²`** (`M_V ≤ -10`, `100%`); **`<1.11 deg⁻²`** (`-9`, `250–500 pc`) |
| **Cen A North Deep** | `3.68 Mpc` (`27.83`) | `40` (`2.50 / 1.95 deg²`) | `25.56 / 25.40 / 25.30` | `0.59M / 32.2k` | `0 / 15` | `-20.5` | Ground DECam resolved-star crowding frontier (`0%` for `M_V ≥ -10`) |
| **Combined `<2 Mpc`** | `1.43–1.93 Mpc` | `120` (`7.50 / 6.37 deg²`) | `+1.7–3.0` below TRGB | `1.79M / 99.7k` | `0 / 30` | `-3.1` | **`<0.47 deg⁻²`** (`M_V ≤ -10`); **`<0.49 deg⁻²`** (`M_V ≤ -9`, `250–500 pc`) |

## Caveats & Follow-up

This work is AI-assisted and has not undergone human peer review. Ground-based `1.0"–1.2"` seeing limits catalog-only resolved-star searches beyond `~2.5 Mpc` to bright systems (`M_V <= -10`), as demonstrated quantitatively in **Cen A North Ultra-Deep**; deep `3–4 Mpc` ultrafaint searches should pair space-resolution catalogs (Euclid/Roman) or joint unresolved-LSB + resolved-star pixel likelihoods.
