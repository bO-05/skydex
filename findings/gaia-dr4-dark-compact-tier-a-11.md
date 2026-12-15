---
id: gaia-dr4-dark-compact-tier-a-11
name: "Gaia DR4 1806963939117958912"
batch_count: 11
short_description: "Eleven unclaimed Gaia DR4 binaries hosting dark 1.45–2.37 M☉ neutron-star and heavy-remnant candidates"
claim: "Batch catalog of 11 unclaimed Gaia DR4 astrometric + RVS binaries (9 giants, 1 subgiant, 1 dwarf; 0 matches across Skydex, gaiadr4.bh_two_body_orbit, 13 Dec 2026 arXiv preprints, and GAMS clean Class III) with StarHorse-calibrated dark companion masses M2 = 1.45–2.37 M☉ (95% >= 1.20–1.96 M☉) and clean Gaia XP/GALEX/TESS vetting, spotlighting lead object Gaia DR4 1806963939117958912 (M2 = 2.12 [>= 1.89] M☉, P = 5.00 yr, e = 0.07, K1 = 15.4 km/s, GALEX NUV > 22.4 mag, v_pec = 92.5 km/s)."
claim_type: "new discovery"
kind: dark-companion
moving: false
discoverer: "daghotur (@daghotur)"
discovered_date: "2026-12-15"
viewer: data-plot
coords:
  ra_deg: 302.717101
  dec_deg: 14.820395
  epoch_mjd: 57936.375
identifiers:
  - "Gaia DR4 1806963939117958912"
  - "Gaia DR3 1806963939117958912"
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: '10" (~18,040 AU at 1.80 kpc)'
  figure: "findings/assets/gaia-dr4-dark-compact-tier-a-11/discovery_figure.webp"
  figure_caption: "Four-panel batch summary: (a) lead object Gaia DR4 1806963939117958912 31 Gaia DR4 RVS epochs (P=5.00 yr, ΔRV=31.2 km/s); (b) lead 95 AL astrometric transits; (c) all 11 unclaimed Tier-A binaries in StarHorse-calibrated M2 vs Period; (d) 3D Galactic kinematics (Z_max vs e_gal, color-coded by v_pec)."
summary_rows:
  - label: batch size
    value: "11 unclaimed Tier-A binaries"
    dim: "9 giants, 1 subgiant, 1 dwarf · M2_cal = 1.45–2.37 M☉ · G = 8.06–14.35"
  - label: lead spotlight
    value: "1806963939117958912 (M2 = 2.12 M☉)"
    dim: "95% >= 1.89 M☉ · P = 5.00 yr · e = 0.07 · K1 = 15.4 km/s · 95 AL + 31 RVS"
  - label: lead UV & orbit
    value: "GALEX UL > 22.4 · v_pec = 92.5 km/s"
    dim: "MS <= 0.94–1.04 M☉, Twin <= 1.79–1.95 M☉ (d_DR3 vs d_DR4); Z_max = 0.57 kpc"
  - label: kinematics
    value: "6/11 high-velocity (v_pec > 65)"
    dim: "Up to v_pec = 120.8 km/s (1848…) & Z_max = 1.68 kpc (5051…)"
  - label: bright targets
    value: "G = 8.06–10.29 (3 bright giants)"
    dim: "HD 95405 (G=8.06), TYC 2560-286-1 (G=9.96), TYC 3474-1059-1 (G=10.29)"
  - label: GAMS status
    value: "0/11 clean Class III in GAMS"
    dim: "7 m1_flag_m, 1 no_m1, 1 absent, 1 orbit_cuts=False, 1 p_tr=0.036"
viewer_data:
  export_pill: "Gaia DR4 1806963939117958912 + 10 · 11 unclaimed dark NS/remnant candidates"
  plot:
    mode: timeseries
    title: "Lead object Gaia DR4 1806963939117958912 — 31 Gaia DR4 RVS epochs (P = 5.00 yr)"
    x_label: "Epoch (yr)"
    y_label: "Radial Velocity (km/s)"
    legend_pos: top-right
    series:
      - label: "Gaia DR4 1806963939117958912 RVS (31 epochs)"
        color: "#dc2626"
        style: points
        points:
          - [2014.9667, 14.3780, 0.9660]
          - [2014.9669, 15.4220, 1.0490]
          - [2015.1661, 16.2960, 1.3390]
          - [2015.1666, 15.9850, 1.0340]
          - [2015.1675, 18.6010, 1.6920]
          - [2015.1687, 18.8520, 1.7590]
          - [2015.1709, 15.0720, 1.5570]
          - [2015.7557, 22.8130, 0.7810]
          - [2015.8521, 24.6930, 1.0950]
          - [2015.9593, 24.2780, 1.1560]
          - [2015.9595, 22.8790, 1.0950]
          - [2015.9600, 22.9920, 1.1490]
          - [2015.9894, 21.4010, 0.9660]
          - [2015.9896, 22.3640, 1.1250]
          - [2016.4308, 20.8860, 1.0140]
          - [2016.4310, 19.3620, 0.9400]
          - [2016.4671, 17.8900, 1.2220]
          - [2016.4673, 20.4620, 0.8810]
          - [2016.7946, 15.5100, 1.6460]
          - [2016.8815, 14.8690, 0.8920]
          - [2017.2067, 7.7460, 1.5560]
          - [2017.3554, 5.4360, 1.0390]
          - [2017.4735, 6.5560, 1.1830]
          - [2017.4737, 4.7820, 1.0140]
          - [2017.7657, 0.3430, 0.8820]
          - [2017.9105, -1.9100, 0.7940]
          - [2018.3116, -6.5120, 0.8030]
          - [2018.8723, -5.8790, 1.4580]
          - [2018.9394, -6.3970, 0.8580]
          - [2018.9396, -5.1570, 1.1680]
          - [2019.3514, 1.1700, 0.8590]
reproduce:
  command: "python3 findings/code/gaia-dr4-dark-compact-tier-a-11/verify_batch.py"
  files:
    - path: findings/code/gaia-dr4-dark-compact-tier-a-11/verify_batch.py
      label: "Pure-stdlib batch verifier checking all 11 catalog rows and lead object epoch tables"
    - path: findings/code/gaia-dr4-dark-compact-tier-a-11/catalog_11.csv
      label: "Complete 11-object catalog with coordinates, DR4/DR3 parallaxes, orbits, StarHorse M2, GALEX, kinematics, GAMS status, and caveats"
    - path: findings/code/gaia-dr4-dark-compact-tier-a-11/lead_1806_al.csv
      label: "All 95 calibrated Gaia DR4 along-scan transits for lead spotlight 1806963939117958912"
    - path: findings/code/gaia-dr4-dark-compact-tier-a-11/lead_1806_rv.csv
      label: "All 31 Gaia DR4 RVS epochs for lead spotlight 1806963939117958912"
    - path: findings/code/gaia-dr4-dark-compact-tier-a-11/summary.json
      label: "Machine-readable batch summary and sample statistics"
  data_inputs: "ESA Gaia DR4 gaia_source, nss_two_body_orbit, EPOCH_ASTROMETRY, EPOCH_PARAMETERS_RVS_SINGLE; Gaia DR3 XP synthetic photometry & StarHorse DR3; MAST GALEX AIS; TESS FFI; 2MASS; AllWISE; APASS DR9."
credit:
  observed_by: "ESA Gaia (DR4, DR3); NASA GALEX & TESS (MAST); 2MASS; WISE; APASS"
  measured_by: "daghotur (@daghotur)"
  found_by: "daghotur (@daghotur)"
data:
  survey: "ESA Gaia DR4/DR3, GALEX, TESS, 2MASS, AllWISE, APASS"
  release: "Gaia DR4 (2026-12-02), Gaia DR3, GALEX AIS, TESS FFI"
  usage_rules: "Public archival data; no proprietary restrictions."
known_check:
  date: "2026-12-15"
  sources:
    - "ESA Gaia DR4 gaiadr4.bh_two_body_orbit (0/11 present)"
    - "Skydex catalog (macrogrants/skydex main, 1,110 findings checked by ID and <60 arcsec cone — 0/11 matches; 4 previously claimed stars from our full 18-star sweep were explicitly excluded)"
    - "GAMS DR4 triage TAP (gams_dr4.catalog_best — 0/11 in clean status='ok' Class III harvest; exact status recorded per star in catalog_11.csv)"
    - "Full-text search across 13 Dec 2026 Gaia DR4 compact-companion arXiv preprints (0/11 matches)"
    - "SIMBAD, SB9, VSX, WDS, X-ray catalogs (0/11 known compact-companion or spectroscopic binaries)"
  result: "All 11 objects are unclaimed as of 2026-12-15: 0 Skydex matches, 0 gaiadr4.bh_two_body_orbit matches, 0 arXiv/SIMBAD binary claims, and 0 clean GAMS Class III entries."
reported_to: "not yet"
---

## Evidence

- **Systematic all-sky Gaia DR4 screening + multi-archive vetting.** From an all-sky Bayesian joint-orbit (`AL + RVS`) sweep of Gaia DR4 non-single stars (`> 3.9M` NSS sources screened to `36` top orbital candidates), we applied an automated vetting battery: (1) StarHorse DR3 primary-mass recalibration, (2) 40-twin Gaia DR3 XP color-excess control (self-calibrated on positive control `277802646532785920`, which triggered `TIER_C_BLUE_UV_EXCESS` at `-3.4σ` in `B-V` and `-3.35 mag` in GALEX NUV), (3) MAST GALEX NUV single-MS and equal-mass twin-MS mass ceilings, (4) TESS FFI light curves for eclipse rejection, and (5) cross-checks against X-ray, SB9, VSX, WDS, GAMS DR4, and all `1,110` existing Skydex findings. Eighteen binaries passed `TIER_A_STRONG_DARK`; four were already claimed on Skydex (`5369309453349923456`, `6648697438221047680`, `2153770522346281344`, `2900973541973793792` — omitted here), three are submitted as standalone flagship pages (`1334427239149680128`, `6108504974611129088`, `2147472313583736704`), and the remaining **11 unclaimed Tier-A binaries** are bundled cleanly in this single catalog entry.
- **Lead spotlight (`Gaia DR4 1806963939117958912`, matched in cutout and interactive plot):** A thick-disk giant (`G = 12.27`, `v_pec = 92.5 km/s`) on a nearly circular, tightly closed **`P = 5.00 [4.9–5.1] yr`**, **`e = 0.07`**, **`i = 68.2°`**, **`K1 = 15.4 km/s`** orbit (`95` AL transits + `31` RVS epochs spanning `ΔRV = 31.2 km/s`, `ln B_5p = +258.1`, `ln B_MS2 = +5.5`, `ln B_Tri = +7.1`). StarHorse `M1 = 1.24 M☉` yields **`M2 = 2.12 [95% >= 1.89] M☉`**. GALEX non-detection (`NUV > 22.4 mag`) rules out any single MS star (`<= 0.94–1.04 M☉`) and constrains equal-mass twin MS+MS binaries to `<= 1.79 M☉` at `d_DR3 = 1.28 kpc` (relaxing to `~1.95 M☉` when adopting the larger DR4 orbital distance `d_DR4 = 1.80 kpc`, as noted transparently below).
- **Notable batch highlights:**
  - `1848188096066245120`: High-velocity thick-disk giant (`v_pec = 120.8 km/s`, `e = 0.38`, `P = 5.97 yr`, `M2 = 2.04 [>= 1.83] M☉`, `GALEX UL > 22.5`, missed by GAMS `status='no_m1'`).
  - `6221337682482337408`: Massive halo/thick-disk companion (`M2 = 2.37 [>= 1.96] M☉`, `P = 7.45 yr`, `Z_max = 1.63 kpc`).
  - `3535717137922819072` (`HD 95405`, `G = 8.06`), `1293959713688877952` (`TYC 2560-286-1`, `G = 9.96`), and `1589845095951299712` (`TYC 3474-1059-1`, `G = 10.29`): Ultra-bright `G = 8–10` giants hosting `1.47–1.86 M☉` neutron-star / heavy-WD candidates easily accessible to small telescopes.
  - `5413423616507348864`: Only main-sequence dwarf in the sample (`G = 14.35`, `M1 = 0.85`, `M2 = 1.60 [>= 1.43] M☉`, `GALEX UL > 22.2`), flagged for partial orbit (`P ~ 45 yr`, `e = 0.89`) and sparse RVS (`n_rv = 6`).

## Measured

Full machine-readable measurements are in `findings/code/gaia-dr4-dark-compact-tier-a-11/catalog_11.csv`. Summary of all 11 unclaimed objects:

| Gaia DR4 `source_id` | Alias / Class | `G` | `d_DR4` (pc) | `P` (yr) | `e` | `AL/RV` | `M1_SH` | `M2_cal [>=95%]` | GALEX | `v_pec` (km/s) | GAMS DR4 |
| --- | --- | ---: | ---: | ---: | ---: | :---: | ---: | :---: | :---: | ---: | --- |
| `1806963939117958912` | giant | 12.265 | 1804 | 5.00 | 0.07 | 95/31 | 1.24 | **2.12** [1.89] | UL(>22.4) | 92.5 | `m1_flag_m` |
| `1848188096066245120` | giant | 12.360 | 2333 | 5.97 | 0.38 | 82/35 | 1.19 | **2.04** [1.83] | UL(>22.5) | 120.8 | `no_m1` |
| `3071653034054312064` | TYC 4867-987-1 (giant) | 11.527 | 1898 | 3.52 | 0.03 | 47/23 | 1.17 | **2.16** [1.84] | DET(18.68) | 66.2 | `m1_flag_m` |
| `5413423616507348864` | dwarf | 14.355 | 657 | 44.67 | 0.89 | 101/6 | 0.85 | **1.60** [1.43] | UL(>22.2) | 55.5 | `ok` |
| `1589845095951299712` | TYC 3474-1059-1 (giant) | 10.291 | 905 | 49.06 | 0.71 | 67/46 | 1.23 | **1.86** [1.62] | DET(18.85) | 71.3 | `ABSENT` |
| `1293959713688877952` | TYC 2560-286-1 (giant) | 9.964 | 734 | 5.69 | 0.09 | 97/42 | 0.97 | **1.80** [1.55] | DET(18.62) | 25.8 | `m1_flag_m` |
| `5051423534905988480` | TYC 7022-404-1 (giant) | 11.137 | 1847 | 17.64 | 0.73 | 82/53 | 1.03 | **1.94** [1.76] | DET(19.42) | 73.3 | `m1_flag_m` |
| `6221337682482337408` | UCAC4 306-076427 (giant) | 13.270 | 3735 | 7.45 | 0.10 | 49/27 | 0.90 | **2.37** [1.96] | DET(20.46) | 75.1 | `m1_flag_m` |
| `5468674518174169984` | UCAC4 313-064530 (giant) | 12.527 | 2437 | 3.06 | 0.02 | 71/38 | 0.94 | **1.95** [1.71] | DET(20.72) | 102.7 | `m1_flag_m` |
| `2054513381467711232` | UCAC4 613-102589 (subgiant) | 12.494 | 452 | 8.85 | 0.12 | 114/42 | 1.09 | **1.45** [1.20] | NOT_COVERED | 23.3 | `ok` |
| `3535717137922819072` | HD  95405 (giant) | 8.065 | 263 | 17.97 | 0.83 | 68/39 | 1.03 | **1.47** [1.30] | DET(17.00) | 43.6 | `m1_flag_m` |

## Inferred

- **Companion mass regime:** StarHorse-calibrated masses span **`M2 = 1.45–2.37 M☉`** (`95% >= 1.20–1.96 M☉`), consistent predominantly with **dormant neutron stars (`1.4–2.2 M☉`)**, **massive white dwarfs (`~1.2–1.4 M☉`)**, or **double-degenerate inner pairs**, with `6/11` objects exhibiting thick-disk / kicked peculiar velocities (`v_pec = 66–121 km/s`, `Z_max = 0.6–1.7 kpc`).
- **Expected false-positive channels:** All `11/11` show zero Gaia XP blue excess (`min Z >= -1.5σ`) and `10/11` have GALEX limits excluding a single MS companion of mass `M2`. However, for giant primaries (`L ~ 30–300 L☉`), a faint equal-mass `G+G` or `F+F` inner binary with total mass `~1.7–2.1 M☉` remains a physical impostor channel wherever `M2_95 <= M_twin_GALEX` (specifically for `3071`, `1589`, `1293`, `5051`, `6221`, `5468`, `3535`, and for `1806`/`1848` once the DR4 vs DR3 parallax shift is accounted for). Based on archival twin-binary demographics among wide giant binaries, we estimate a realistic triple-impostor contamination rate of `~20–40%` prior to high-resolution blue/optical spectroscopy.

## Confidence

- **High orbital reality (`ln B_5p = +103.3` to `+435.7` across all 11 stars); candidate-level compact-remnant classification.** All 11 orbits are decisively detected in Gaia DR4 astrometry + RVS. Per-object caveats are explicitly encoded in `catalog_11.csv`:
  - **DR3 vs DR4 orbital parallax shift:** Four closed-orbit giants (`1806963939117958912`, `3071653034054312064`, `6221337682482337408`, `5468674518174169984`) had DR3 5-parameter parallaxes biased high by orbital motion (`0.554 vs 0.781 mas` for lead `1806…`). Adopting `d_DR4` increases distance modulus by `+0.5–0.8 mag`, relaxing their GALEX twin-MS ceilings by `~0.10–0.16 M☉` (e.g., `1.79 -> ~1.95 M☉` for `1806…`).
  - **Partial orbits (`P > 15 yr`):** `5413423616507348864` (`P ~ 45 yr`, `n_rv = 6`, `dTeff(773K)`), `1589845095951299712` (`P ~ 49 yr`), `5051423534905988480` (`P ~ 17.6 yr`), and `3535717137922819072` (`P ~ 18.0 yr`) exceed the DR4 baseline and need a 2027 RV anchor.
  - **Subgiant `2054513381467711232`:** Not covered by GALEX and carries a `FAST_JUMP_5D(15.5)` RV-jump flag (`i = 20.3°`, `K1 = 3.8 km/s`), making it the lowest-priority target in the batch.

## Left out

- Four Tier-A binaries from the same 18-star sweep were excluded from this batch because they were already claimed on Skydex prior to `2026-12-15` (`5369309453349923456`, `6648697438221047680`, `2153770522346281344`, `2900973541973793792`).
- Three standalone flagships (`1334427239149680128`, `6108504974611129088`, `2147472313583736704`) are submitted in separate single-object PRs and omitted here to avoid internal duplicates.

## Open questions

- **High-resolution blue/optical spectroscopy (`3900–5200 Å`)** of the brightest closed-orbit targets (`1293959713688877952`, `3071653034054312064`, `1806963939117958912`, `1848188096066245120`, `3535717137922819072`) will measure spectroscopic `M1`, test for veiled F/G twin binaries, and provide 2027 RV epochs for the long-period systems (`1589`, `5051`, `5413`, `3535`).
- **Radio pulsar searches** on the high-`v_pec` neutron-star candidates (`1848188096066245120`, `5468674518174169984`, `1806963939117958912`, `6221337682482337408`).

## Reproduce

Run the standalone pure-stdlib batch verifier from the repository root:

```bash
python3 findings/code/gaia-dr4-dark-compact-tier-a-11/verify_batch.py
```

## Corrections

- `2026-12-15`: Initial batch submission to Skydex.
