---
id: hsc-ls-twelve-etg-tidal-features
name: PGC 007230
batch_count: 12
short_description: "12 uncatalogued 6-band locked tidal shells, umbrellas & streams around Northern ETGs in HSC-DR3 x Legacy DR10"
claim: "An independent PAVA-regularized multi-isophote harmonic, 12-wedge caustic-cliff, and polar-Radon sweep across all 538 untouched Northern SGA-2020 early-type galaxies (407 dual-covered in Subaru HSC-SSP PDR3 and DESI Legacy Survey DR10; Dec > -7 deg, 100% sky-disjoint from Southern Euclid DR1 searches; 3/3 positive controls, 0/22 undisturbed null false positives) discovers 12 previously uncatalogued 6-band locked tidal shells, umbrellas, loops, and stellar streams (16-42 kpc spans, mu_r = 25.5-27.4 mag/arcsec^2, 11.7x-98.0x above empirical extended-PSF wings; 7 unconditional blind AI-referee HOLDS led by PGC 007230, Mrk 1015, PGC 3092324, and PGC 029703, plus 5 reconciled HOLDS WITH CAVEATS)."
claim_type: new discovery
kind: extragalactic-tidal-features
moving: false
known_host: true
hunt: extragalactic-tidal-features

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/hsc-ls-twelve-etg-tidal-features/cutout_pgc007230.webp"
      label: "PGC 007230 (MCG-01-06-002) · HSC-DR3 (S Stream & Umbrella)"
    - src: "findings/assets/hsc-ls-twelve-etg-tidal-features/cutout_pgc007675.webp"
      label: "PGC 007675 (Mrk 1015) · HSC-DR3 (NE Fan & SW Shell)"
    - src: "findings/assets/hsc-ls-twelve-etg-tidal-features/cutout_pgc3092324.webp"
      label: "PGC 3092324 · HSC-DR3 (Interleaved Concentric Shells)"
    - src: "findings/assets/hsc-ls-twelve-etg-tidal-features/cutout_pgc029703.webp"
      label: "PGC 029703 · HSC-DR3 (S Umbrella Plume & W Shell)"
  crosshair: false
  fov_arcsec: 160
  scale_label: '160" FOV (Subaru HSC-DR3 & DECam LS-DR10)'
  figure: "findings/assets/hsc-ls-twelve-etg-tidal-features/figure.webp"
  figure_caption: 'Flagship uncatalogued dual-facility tidal systems (PGC 007230, Mrk 1015, PGC 047593, UGC 05182, UGC 01062) showing identical outer shell, umbrella, and stream morphology across Subaru 8.2m HSC-SSP PDR3 and Blanco 4m DECam LS-DR10.'

coords:
  ra_deg: 29.06324
  dec_deg: -2.70526
  epoch_mjd: 60000.0

identifiers:
  - "PGC 007230"
  - "PGC 007675"
  - "PGC 3111069"
  - "PGC 3092324"
  - "PGC 029703"
  - "PGC 004487"
  - "PGC 031976"
  - "UGC 01062"
  - "PGC 027794"
  - "PGC 047593"
  - "UGC 05182"
  - "PGC 072399"

summary_rows:
  - label: sample
    value: "12 tidal ETGs"
    dim: "7 unconditional HOLDS + 5 caveated"
  - label: footprint
    value: "538 Northern ETGs"
    dim: "407 dual HSC-DR3 × LS-DR10 (Dec > −7°)"
  - label: surface brightness
    value: "μ_r = 25.5–27.4"
    dim: "16–42 kpc spans, r_dual = 0.75–0.97"
  - label: psf wing margin
    value: "11.7×–98.0× PSF"
    dim: "empirical 6-star Gaia DR4 wing model"
  - label: controls
    value: "3/3 pos · 0/22 null"
    dim: "13 blind literature rediscoveries excluded"

reproduce:
  command: "python3 findings/code/hsc-ls-twelve-etg-tidal-features/reproduce.py"
  files:
    - path: "findings/code/hsc-ls-twelve-etg-tidal-features/catalog.csv"
      label: "Coordinates, redshifts, morphologies, dual-facility correlations, surface brightnesses, PSF excesses, and referee notes for all 12 systems"
    - path: "findings/code/hsc-ls-twelve-etg-tidal-features/controls.json"
      label: "538-host screening totals, 3/3 positive controls, 0/22 undisturbed nulls, and 13 excluded literature rediscoveries"
    - path: "findings/code/hsc-ls-twelve-etg-tidal-features/reproduce.py"
      label: "Pure-stdlib offline verification script checking hemisphere disjointness, PSF excess, dual-facility lock, and controls"
  data_inputs: "Subaru HSC-SSP PDR3 g,r,z and DESI Legacy Survey DR10 g,r,z cutouts for Northern SGA-2020 spectroscopic ETGs (Dec > -7 deg), Gaia DR4, AllWISE W3, Planck 857 GHz"

credit:
  observed_by: "Subaru HSC-SSP (PDR3), DESI Legacy Imaging Surveys (DR10), SGA-2020, ESA Gaia (DR4), AllWISE, and Planck HFI"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent blind AI referee audits; not human peer-reviewed)"

data:
  survey: "Subaru HSC-SSP PDR3 & DESI Legacy Survey DR10"
  release: "Public PDR3 / DR10 archives (Dec 2026)"
  usage_rules: "NAOJ HSC-SSP and NOIRLab DESI Legacy Surveys open data"

known_check:
  date: "2026-12-16"
  sources:
    - "SIMBAD TAP (CfA) & NED"
    - "Nair & Abraham 2010 (J/ApJS/186/427) & EFIGI (J/A+A/532/A74)"
    - "Hood et al. 2018, Kaviraj et al. 2010, Atkinson et al. 2013, Malin & Carter 1983, Arp Atlas"
    - "Morales+18, Bilek+20, Sola+22, Martinez-Delgado+23"
    - "Live Skydex findings index (all prior extragalactic-tidal-features entries excluded; 100% sky-disjoint Dec > -7 deg vs Southern Euclid DR1)"
  result: "0 prior tidal shell/umbrella/stream detections across all 12 promoted galaxies (reconciled Nair+10 Int=8 Warp on PGC 047593 and EFIGI Pert=0.25/Pair=8 on UGC 05182); 13 blind literature rediscoveries excluded."

reported_to: "not yet"
---

## Evidence

Screening all **538** untouched Northern SGA-2020 spectroscopic early-type galaxies (`407` dual-covered `>= 88%` in both Subaru 8.2m HSC-SSP PDR3 and Blanco 4m DECam DESI Legacy Survey DR10; `Dec > -7 deg`, `0.004 < z < 0.050`, 100% sky-disjoint from Southern Euclid DR1 tidal searches) with an independent **PAVA-regularized multi-isophote `m = 0, 2` subtraction + `m = 3, 4` Fourier harmonics + 12-wedge caustic-cliff + polar-Radon coherence + empirical 6-star extended-PSF wing model** discovers **12 previously uncatalogued 6-band locked (`HSC g,r,z` + `LS-DR10 g,r,z`) extragalactic tidal shell, umbrella, loop, and stellar stream systems**.

All **12** survived independent zero-contamination blind AI refereeing (**AI-refereed, same model family, not human peer-reviewed**): **7 unconditional `HOLDS`** plus **5 reconciled `HOLDS WITH CAVEATS`**.

**Controls:** Blindly recovered **`3 / 3`** known tidal-shell positive controls (`NGC 3640`, `NGC 4690`, `NGC 0533`), achieved **`0 / 22`** false positives across matched undisturbed early-type null controls, and blindly rediscovered & excluded `13` published tidal galaxies (`Arp 142`, `Arp 323`, `NGC 7364`, plus 10 Hood+18/Kaviraj+10/SAMI/Nair+10 systems).

## Measured

### Tier 1 — Unconditional Blind-Referee `HOLDS` (7 Systems)

| Target (`SIMBAD ID`) | RA, Dec (deg) | `z` / Morph | Tidal Feature & Span | `r_dual` (`g/r/z`) | `μ_r` | PSF Excess (HSC / LS) | Environment & Prior Art |
|---|---|---|---|---:|---:|---:|---|
| **`PGC 007230`** (`MCG-01-06-002`) | `29.06324, -2.70526` | `0.02959` / `E` | Collimated S stream + SSW umbrella (`31–36 kpc`) | `+0.94/+0.94/+0.90` | `25.93–26.53` | `31.9× / 58.2×` | Isolated; flat W3/Planck; `0` `G<12` `<147"`; `0` prior hits. |
| **`PGC 007675`** (`Mrk 1015`) | `30.33742, -1.30316` | `0.03951` / `S0` | NE umbrella fan + SW counter-shell (`27–30.5 kpc`) | `+0.83/+0.93/+0.88` | `26.04–26.09` | `47.8× / 82.0×` | Isolated; `0` shell notes across FBS & 27 SIMBAD refs. |
| **`PGC 3111069`** (`LEDA 3111069`) | `190.93784, -0.35735` | `0.04796` / `E` | Double-sided N/NE & S/SW shells (`32–37 kpc`) | `+0.93/+0.96/+0.95` | `27.09` | `26.7× / 11.7×` | Pair w/ `2MASS J12434522` (`10.5"`, `Δv=−146`); `Nair Int=0`. |
| **`PGC 3092324`** (`LEDA 3092324`) | `175.51356, +3.00470` | `0.04059` / `E1` | 3–4 interleaved concentric shells (`31.3 kpc`) | `+0.82/+0.80/+0.82` | `26.46` | `56.4× / 98.0×` | Fossil/2-gal group `[CDE2023] FG 33`; `Nair Int=0`. |
| **`PGC 029703`** (`SDSS J101200+0321`) | `153.00375, +3.35459` | `0.04759` / `E` | Massive S umbrella plume + W shell (`33–42 kpc`) | `+0.96/+0.96/+0.97` | `25.52` | `26.4× / 40.9×` | Compact group `V1CG 491` (`Ngr=5`); `Nair Int=2`. |
| **`PGC 004487`** (`Z 385-44`) | `18.67529, +2.53173` | `0.04415` / `S0-a` | Double-sided E + W umbrella shells (`38.2 kpc`) | `+0.86/+0.87/+0.88` | `27.37` | `30.9× / 48.4×` | Group S0 (`0` comp `<5'`); survives free-PA/e fit. |
| **`PGC 031976`** (`2dFGRS TGN295Z089`) | `160.89477, -0.93426` | `0.03871` / `E2` | Concentric N/NW/E shell + satellite loop (`29–30 kpc`) | `+0.81/+0.82/+0.80` | `26.97` | `32.3× / 69.7×` | 8-member group `Yang 1177` (`0` comp `<60"`); `Nair Int=0`. |

### Tier 2 — Blind-Referee `HOLDS WITH CAVEATS` (5 Systems, Reconciled)

| Target (`SIMBAD ID`) | RA, Dec (deg) | `z` / Morph | Tidal Feature & Span | Reconciled Environment & Hardening Notes |
|---|---|---|---|---|
| **`UGC 01062`** (`PGC 5540`) | `22.24821, -0.56192` | `0.01823` / `S0-a` | SW outer loop (`19–20 kpc`) + NE shell (`μ_r = 26.4–27.2`) | 2-gal group `RESOLVE 153` (`Yang GrID 19451`); `0` tidal flags across Hood+18, Kaviraj+10, Nair+10, EFIGI; free-`e/PA`+`cos4θ` reduced inner RMS `9.2%` while keeping `10.1σ` SW loop. |
| **`PGC 027794`** (`Z 35-39`) | `145.78203, +3.43003` | `0.02400` / `E` | N/NE outer shell arch + S plume (`16–17.4 kpc`, `μ_r = 26.72`) | Isolated in Yang/Nair, but Tempel+17 assigns 2-gal pair (`Ngal=2`, `328 kpc`); `0` prior flags (`Hood+18`, `Nair+10`). |
| **`PGC 047593`** (`CGCG 017-012`) | `203.02326, +1.59735` | `0.03144` / `S0-a` | Double N + S umbrella arch + outer shell (`21.8 kpc`, `μ_r = 26.4–27.1`) | 4-gal group `MSPM 01158`, prior SDSS flag Nair+10 `Int=8 (Warp)`; free-`PA/e`+`cos4θ` reduced inner warp RMS `31.0%` isolating outer caustics. |
| **`UGC 05182`** (`PGC 27753`) | `145.60404, +4.28318` | `0.02889` / `S0` | `180°` concentric E/NE/S outer shell (`30.7 kpc`, `μ_r = 25.6–26.0`) | Actively merging pair with `SDSS J094224.15+041648.7` (`15.4" = 8.9 kpc`, `Δv = +112 km/s`, `Pair=8`, `MSPM 00914`, `EFIGI Pert=0.25`); simultaneous 2-galaxy fit suppressed companion halo `90.5%`. |
| **`PGC 072399`** (`MCG+00-60-047`) | `356.78561, -0.61087` | `0.03733` / `E?` | Collimated S stream + N plume (`40.0 kpc`, `μ_r = 27.11`) | NED `GPair` (`Pair=4`) with active blue core (`g−r = 0.72`, `NUV = 19.44`); `0` prior tidal flags (`Kaviraj+10`, `Nair+10`). |

## Inferred

All 12 outer structures exhibit sharp radial caustics, umbrella fans, or collimated streams spanning `16–42 kpc` that exceed empirical extended-PSF scattered light by `11.7x–98.0x` across two independent 4m and 8.2m telescopes on low-cirrus skies (`WISE W3` and `Planck 857 GHz` flat), consistent with minor-merger and satellite-accretion tidal debris tracing outer dark-matter halo assembly.

## Confidence

High confidence in the physical reality and dual-telescope spatial lock of all 12 features (`7` unconditional `HOLDS` + `5` reconciled `HOLDS WITH CAVEATS`, `3/3` positive controls, `0/22` undisturbed nulls). Environment, close-pair, and SDSS warp/perturbation flags on the 5 Tier-2 systems have been explicitly reconciled via multi-component and simultaneous 2-galaxy modeling.

## Left out

Across `538` screened Northern SGA-2020 hosts (`407` dual-covered), `395` did not enter this release: `13` blind literature rediscoveries excluded by prior art, `43` rejected impostors (star-bleed spikes, neighbor/cluster-core halos, and misclassified spiral/ring galaxies), `3` lower-confidence systems with HSC bleed or incomplete `z`-band coverage, and `336` undisturbed hosts below threshold.

## Open questions

- **Progenitor kinematics & stellar populations:** Deep imaging alone cannot measure progenitor mass ratios or strictly rule out low-contrast outer star-forming rings on the two S0-a/active-core hosts (`PGC 047593`, `PGC 072399`); deep IFU or long-slit spectroscopy of the shells and streams is the natural next step.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/hsc-ls-twelve-etg-tidal-features/reproduce.py
```

Attached files:
- `findings/code/hsc-ls-twelve-etg-tidal-features/catalog.csv` — Coordinates, redshifts, morphologies, dual-facility correlations, surface brightnesses, PSF excesses, and referee notes for all 12 systems
- `findings/code/hsc-ls-twelve-etg-tidal-features/controls.json` — 538-host screening totals, 3/3 positive controls, 0/22 undisturbed nulls, and 13 excluded literature rediscoveries
- `findings/code/hsc-ls-twelve-etg-tidal-features/reproduce.py` — Pure-stdlib offline verification script checking hemisphere disjointness, PSF excess, dual-facility lock, and controls

**Data inputs:** Subaru HSC-SSP PDR3 g,r,z and DESI Legacy Survey DR10 g,r,z cutouts for Northern SGA-2020 spectroscopic ETGs (Dec > -7 deg), Gaia DR4, AllWISE W3, Planck 857 GHz

## Corrections

- `2026-12-16`: Initial submission.
