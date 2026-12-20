---
id: desi-dr1-gaia-dr4-faint-halo-streams-census-null
name: "DESI DR1 MWS × Gaia DR4 Faint-Halo Stellar Stream Census & Bounded Null (407,922 Stars, 1,200 Injections)"
short_description: "407,922 faint DESI DR1 halo stars recover 9 known streams; 1,200 injections bound N_95 < 3.0–3.5 down to M_V = -4.3"
claim: "A contrast-seeded 6D+withheld-metallicity stellar-stream census across all 407,922 unmasked faint halo stars (G = 15.8–20.6, d = 4–75 kpc, [Fe/H] < -0.9, |b| > 20 deg; 343,063 MSTO/SGB + 65,683 RGB + 4,277 BHB across 12,102.0 deg^2, f_sky = 0.2934) from DESI DR1 MWS (4,427,829 spectra) blindly recovers 9 known streams/structures (Orphan-Chenab, ACS, Sagittarius, Pal 5 47.7-deg tail, New-3, Serpens-24, Cocytos, Monoceros, CorBor-Serpens), rejects 50/50 Sgr-masked DESI tile-boundary stripes (0.0% FPR), and finds zero surviving novel cold streams above 48 RV+PM-scrambled null skies (non-known leads fail live 66-month ESA Gaia DR4 non-DESI OOS at Z_OOS = 0.00 and 0.13 sigma). 1,200 real-DESI-footprint synthetic injections at the empirical null ceilings (S > 4.99 MSTO; S > 5.20 outer RGB/BHB; empirically calibrated blue-halo f_DESI,halo = 0.201 vs Gaia DR4) establish 85–100% completeness for N_DESI >= 20 (sigma_w = 0.4 deg), bounding undiscovered cold streams at 95% CL to N_95 < 3.00–3.52 in the DESI footprint (< 10.2–12.0 all-sky) down to M_V <= -4.3..-5.3 (8–18 kpc MSTO) and -6.4..-7.3 (15–45 kpc RGB/BHB)."
claim_type: null-result
kind: faint-halo-stellar-stream-null-limit
uat:
  - "Stellar streams"
  - "Milky Way stellar halo"
  - "Halo stars"
  - "Stellar kinematics"
moving: false
hunt: new-stellar-streams

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

viewer: figure

images:
  figure: "findings/assets/desi-dr1-gaia-dr4-faint-halo-streams-census-null/figure.webp"
  figure_caption: "(a) Combined 6D scores S = min(Z_emp, Z_RV) for 9 blindly recovered known streams/structures vs the 48-sky scrambled null band (max 4.99–5.43 sigma) and the 2 rejected non-known leads (both failing live Gaia DR4 OOS). (b) 50 highest-contrast DESI tile-boundary stripes (median naive spatial Z = 10.7 sigma; 50/50 rejected after Sgr masking, 0.0% FPR, max Z_RV = 3.35 sigma). (c) 1,200 real-DESI-footprint synthetic injections at the empirical null ceilings. (d) 95% CL progenitor M_V reach vs distance (f_DESI,halo = 0.201), extending ~2.3–3.0 mag fainter and >2x farther than the prior bright Gaia DR4 RVS null."

identifiers:
  - "DESI DR1 MWS Faint Halo Catalog (N=407,922, G=15.8–20.6)"
  - "galstreams + Serpens-24 + CorBor-Serpens + Cocytos (9 streams recovered)"

summary_rows:
  - label: faint halo sample
    value: "407,922 unmasked stars"
    dim: "343k MSTO/SGB (10.5% d) + 65.7k RGB + 4.3k BHB; G=15.8–20.6, 12,102 deg²"
  - label: blind recoveries
    value: "9 known streams"
    dim: "Orphan (10.4σ), ACS, Sgr, Pal 5 (48°), New-3, Serpens-24, Cocytos, Monoceros, CorBor"
  - label: nulls & Gaia DR4
    value: "0 surviving novel"
    dim: "48 scrambled skies; 50/50 tile stripes (0% FPR); non-known DR4 OOS Z ≤ 0.13σ"
  - label: 95% CL limits
    value: "N_95 < 3.0–3.5 (DESI)"
    dim: "1,200 inj; M_V ≤ -4.3..-5.3 (8–18 kpc MSTO), -6.4..-7.3 (15–45 kpc RGB); <10.2–12.0 all-sky"

reproduce:
  command: "python3 findings/code/desi-dr1-gaia-dr4-faint-halo-streams-census-null/reproduce.py"
  files:
    - path: findings/code/desi-dr1-gaia-dr4-faint-halo-streams-census-null/reproduce.py
      label: Pure-stdlib offline verification script
    - path: findings/code/desi-dr1-gaia-dr4-faint-halo-streams-census-null/summary.json
      label: Catalog, footprint, Gaia DR4 f_DESI calibration, 48-sky null, and impostor summary
    - path: findings/code/desi-dr1-gaia-dr4-faint-halo-streams-census-null/blind_recoveries.csv
      label: All 12 blind known-stream detections spanning 9 unique streams
    - path: findings/code/desi-dr1-gaia-dr4-faint-halo-streams-census-null/audited_leads.csv
      label: 5-model BIC, held-out, 3D orbit, and live Gaia DR4 OOS audit on all 11 peaks
    - path: findings/code/desi-dr1-gaia-dr4-faint-halo-streams-census-null/completeness_grid_1200.csv
      label: 1,200-injection completeness, N_95, and progenitor M_V grid
  repo: null
  data_inputs: "DESI DR1 MWS (rvpix-main-{dark,bright}.fits, 4,427,829 spectra via NERSC), official 66-month ESA Gaia DR4 TAP, galstreams (Mateu 2023), LVDB (Pace 2024; 372 MW systems), and prior Skydex stream masks."

credit:
  observed_by: "DESI Collaboration (DR1 Milky Way Survey); ESA Gaia Mission (Data Release 4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"

data:
  survey: "DESI DR1 MWS; ESA Gaia DR4"
  release: "DESI DR1 MWS Iron v1.0 + official 66-month ESA Gaia DR4"
  usage_rules: "Public archival data; cite DESI DR1 MWS, ESA Gaia DR4, Mateu (2023), and Pace (2024)."

known_check:
  date: "2026-12-18"
  sources:
    - "galstreams (Mateu 2023; 196 tracks, 24,173 sky points including Ibata+2024)"
    - "Local Volume Database (Pace 2024; 372 MW dwarfs and globular clusters masked)"
    - "Aganze et al. (2025, arXiv:2504.11687) Cocytos stream"
    - "Prior Skydex submissions: Serpens-24, CorBor-Serpens, Roman limits, and Gaia DR4 RVS null"
  result: "9 unique known streams/structures blindly recovered; 0 novel cold streams survive 48-sky scrambled nulls, 5-model BIC, held-out tests, and live 66-month ESA Gaia DR4 OOS verification."

reported_to: "not yet"
---

## Evidence

- **Faint-Halo Sample (`G = 15.8–20.6`):** From `4,427,829` DESI DR1 MWS Main Dark and Bright spectra, we extract **`407,922` unmasked faint halo stars** (`|b| > 20°`, `RUWE < 1.4`, `[Fe/H] < -0.9`, `d = 4–75 kpc`, outside `372` LVDB systems): `343,063` MSTO/SGB stars (parallax-calibrated on `n = 40,179` stars to `MAD = 0.228 mag` = `10.5%` distance precision), `65,683` RGBs, and `4,277` BHBs. The `|b| > 20°` footprint spans **`12,102.0 deg²` (`f_sky = 0.2934`)** with empirically measured blue-halo sampling **`f_DESI,halo = 0.201`** (`1,105 / 5,507` vs live ESA Gaia DR4 across `14.1 deg²`).
- **Blind Recoveries & Controls:** Across `2,800` Fibonacci poles in four regimes (Sgr kinematically masked, `5,441` stars; empirical footprint normalization `α_emp` from `2,688,190` DESI stars; withheld `[Fe/H]`), our contrast-seeded heliocentric 6D detector blindly recovers **9 unique known streams/structures**: `Orphan-Chenab` (`10.41σ`), `ACS` (`10.16σ`), `Sagittarius` (`8.51σ` leading; `5.56σ` trailing), `Pal 5` (`8.24σ`, `47.7°` tail), `New-3` (`6.14σ`), `Serpens-24` (`5.43σ`, `28` MSTO + `4` RGB), `Cocytos` (`Aganze+2025`, `5.25σ`), `Monoceros` (`5.21σ`), and `CorBor-Serpens` (`5.13σ`, `14` MSTO + `2` RGB).
- **Nulls, Impostors & Gaia DR4 OOS:** Across `48` RV+PM-scrambled null regime-skies (`12 × 4`), null ceilings are `5.20` (outer RGB/BHB), `4.99` (VMP MSTO), `5.33` (MSTO), and `5.43` (intermediate `[Fe/H]`). On `50` highest-contrast DESI tile stripes (`med Z_naive = 10.7σ`), Sgr-masked `Z_RV` rejects **`50/50` (`0.0%` FPR, `max Z_RV = 3.35σ`)**. Of `11` initially unmatched peaks (`audited_leads.csv`), `8` resolve to known structures (`Pal 5`, `Sgr`, `ACS/Monoceros`, `Cocytos`), `1` is a sub-threshold `Cocytos` velocity wing (`4.87 < 5.20`, `ΔBIC_FP = -62.6`), and the `2` non-known leads fail empirical nulls and live 66-month ESA Gaia DR4 non-DESI OOS (`RA=217.29, Dec=-3.40`: `5.03 < 5.20`, `Z_OOS = 0.00σ`; `RA=176.97, Dec=+50.03`: `4.99`, orbit `rv_off = 68.6 km/s`, `Z_OOS = 0.13σ`).

## Measured

`1,200` synthetic cold streams (`20` trials/cell, `σ_v = 3–8 km/s`) injected on the real DESI footprint at exact scrambled-null ceilings (`S > 4.99` MSTO; `S > 5.20` outer RGB/BHB):

| Regime | `d` (`kpc`) | `σ_w` (`°`) | `N_DESI` | `C` | `N_95` (DESI) | `N_95` (All-Sky) | `M_V` (`f_DESI=0.201`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Faint MSTO | `8` | `0.4` | `16` / `20` | `75%` / **`100%`** | `3.99` / **`3.00`** | `13.6` / **`10.2`** | `-4.02` / **`-4.26`** |
| Faint MSTO | `12` | `0.4` | `20` / `30` | `85%` / **`100%`** | `3.52` / **`3.00`** | `12.0` / **`10.2`** | `-4.63` / **`-5.07`** |
| Faint MSTO | `18` | `0.4` | `20` / `30` | `90%` / **`100%`** | `3.33` / **`3.00`** | `11.3` / **`10.2`** | `-5.30` / **`-5.74`** |
| Outer RGB/BHB | `15` | `0.4` | `20` / `30` | `95%` / **`100%`** | `3.15` / **`3.00`** | `10.8` / **`10.2`** | `-6.52` / **`-6.96`** |
| Outer RGB/BHB | `25` | `0.4` | `20` / `30` | `90%` / `95%` | `3.33` / `3.15` | `11.3` / `10.8` | `-6.40` / `-6.84` |
| Outer RGB/BHB | `45` | `0.4` | `20` / `40` | `95%` / **`100%`** | `3.15` / **`3.00`** | `10.8` / **`10.2`** | `-7.33` / `-8.08` |

## Inferred

Within the `12,102 deg²` DESI DR1 MWS halo footprint (`f_sky = 0.2934`), undiscovered thin (`σ_w ≤ 0.4°`), cold, metal-poor streams with `N_DESI ≥ 20–30` are bounded at 95% CL to **`N_95 < 3.00–3.52` (`< 10.2–12.0` all-sky)** down to **`M_V ≤ -4.3..-5.3` (`8–18 kpc` MSTO; ~`2.3–3.0 mag` fainter than bright Gaia DR4 RVS)** and **`M_V ≤ -6.4..-7.3` (`15–45 kpc` RGB/BHB)**.

## Confidence

High: `9` blind known recoveries, `48` scrambled null skies, `50/50` (`0.0%` FPR) DESI tile-stripe rejections, live 66-month ESA Gaia DR4 OOS falsification, empirical `f_DESI,halo = 0.201`, and `1,200` exact-null-ceiling injections.

## Left out

All `11` initially unmatched peaks (`audited_leads.csv`), `|b| ≤ 20°`, `372` LVDB masks, Sagittarius (`5,441` stars), and the Southern sky (`Dec < -15°`) outside DESI DR1 are excluded.

## Open questions

DESI DR2/Year-5 MWS (`f_DESI ~ 60–80%`), WEAVE, and 4MOST will push these 6D spectroscopic stream limits another `~1.0–1.5 mag` deeper (`M_V ~ -3`) across both hemispheres.

## Reproduce

```bash
python3 findings/code/desi-dr1-gaia-dr4-faint-halo-streams-census-null/reproduce.py
```

Companion tables (`summary.json`, `blind_recoveries.csv`, `audited_leads.csv`, `completeness_grid_1200.csv`) are bundled in `findings/code/desi-dr1-gaia-dr4-faint-halo-streams-census-null/`.

## Corrections

- `2026-12-18`: Initial submission.
