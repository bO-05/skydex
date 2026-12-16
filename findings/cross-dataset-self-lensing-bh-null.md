---
id: cross-dataset-self-lensing-bh-null
name: "Cross-Dataset Calibrated Null Search for Self-Lensing Black Holes Across 2,748 Untouched Targets (TESS, Kepler/K2, ZTF & Gaia DR4)"
short_description: "Calibrated null search for self-lensing black holes across 2,748 untouched TESS, Kepler/K2, ZTF & Gaia DR4 targets"
claim: >-
  A calibrated, multi-telescope self-lensing black hole search across 2,748 previously untouched
  binary and binary-enriched systems (3,014 total including Pass 1) spanning TESS (28,570 stacked
  sectors), 4-year continuous Kepler/K2, and 7-year two-color ZTF yields a clean NULL (0 confirmed
  new self-lensing black holes). Complementing Kawahara et al. (2026) and Wolk (2026,
  gaia-dr4-tess-self-lensing-bh-null), this search explicitly closes five remaining observational
  blind spots: (1) 772 bright ground-measured SB9 single-lined binaries (hot O/B/WR/A stars outside
  Gaia RVS), bright Gaia DR4 pure spectroscopic SB1s (inclination IS NULL, f(M) >= 0.35 Msun), and
  bright hot edge-on Gaia DR4 stars (median 20-min MAD 539-1,719 ppm, 4x-12x deeper than faint G>13
  Gaia-TESS samples); (2) 53 continuous-viewing-zone and official Gaia DR4 black holes stacked
  directly across 723 raw TESSCut FFI pixel sectors (up to 44 sectors/star, including 40/40 sectors
  and 14 orbits of 7.82 Msun Gaia DR4 1418099696065444480); (3) 1,500 blind multi-year TESS CVZ
  compact binary-enriched dwarfs (23,760 sectors, median 16 sectors/star, no Gaia orbit required);
  (4) 308 wide-orbit (P = 30-3,000 d) Northern Gaia DR4 black holes and dark companions across 7
  years of two-color ZTF (g+r); and (5) 115 Gaia DR4 dark/SB1 binaries inside Kepler/K2 (median
  span 1,459 d, MAD 322 ppm). End-to-end sensitivity is proven live via blind recovery of SLB6
  (+261.2 ppm, 18.52 sigma raw / 9.35 sigma calibrated, 12.24 sigma odd / 12.79 sigma even across
  42 TESS sectors), synthetic +2,500 ppm 10-hour BH pulse injection into blind TESS CVZ data
  (recovered at 20.5 sigma, flat ratio 1.19), and blind recovery of 11 real repeating tidal
  heartbeat binaries down to +77 ppm (+0.008%), including an apparently uncataloged 10.7 sigma
  eccentric heartbeat binary (TIC 65614401 / Gaia DR4 1870644143596488064, P = 12.8298 d, e = 0.389).
claim_type: null-result
kind: self-lensing-binary-null
moving: false
hunt: self-lensing-bh-tess
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-15"
viewer: figure
coords: null
identifiers:
  - "TIC 65614401"
  - "Gaia DR4 1870644143596488064"
  - "Gaia DR4 1418099696065444480"
  - "Gaia DR4 4070010004408140928"
images:
  figure: "findings/assets/cross-dataset-self-lensing-bh-null/figure.webp"
  figure_caption: "Four-panel calibration and cross-dataset null summary across 2,748 untouched targets: (A) live blind TESS recovery of positive control SLB6 (+261 ppm, 18.5 sigma raw / 9.4 sigma calibrated across 42 sectors); (B) live synthetic +2,500 ppm 10-hour BH lensing injection into real TESS CVZ SPOC star TIC 25065471 recovered at 20.5 sigma with time-reversed symmetry overlay; (C) empirical median noise MAD and sample sizes across all seven searched channels versus the faint Gaia-TESS 6-sigma floor (6,700 ppm); (D) blind odd/even recovery of uncataloged eccentric heartbeat binary TIC 65614401 (+1,906 ppm, 10.7 sigma across 8 cycles, delta_phi_peri = 0.0014)."
summary_rows:
  - label: targets analyzed
    value: "2,748 new targets (3,014 total)"
    dim: "28,570 TESS sectors + 4-yr Kepler/K2 + 7-yr ZTF across 5 previously untouched blind spots"
  - label: positive controls
    value: "SLB6 18.5σ · Inj. BH 20.5σ"
    dim: "SLB6 +261 ppm (12.2σ odd / 12.8σ even); +2,500 ppm synthetic BH blindly recovered at 20.5σ"
  - label: calibrated null
    value: "0 new self-lensing BHs"
    dim: "Median single-bin noise 322 ppm (Kepler), 443 ppm (Blind CVZ), 539–1,719 ppm (Bright SB9/SB1)"
  - label: real catches (non-BH)
    value: "11 heartbeats · 1 25-day giant EB"
    dim: "Includes uncataloged 10.7σ heartbeat TIC 65614401 (+1,906 ppm) & Kepler +77 ppm heartbeat"
reproduce:
  command: "Run hunt1_deep_01..04b and hunt1_xdataset_01..03 pipelines (all channel statistics and forensic audit receipts in results.json)"
  files:
    - path: findings/code/cross-dataset-self-lensing-bh-null/results.json
      label: Machine-readable channel counts, noise floors, positive controls, injection recovery, and forensic vetting receipts
  repo: null
  data_inputs: >-
    ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_masses, bh_two_body_orbit); Harvard
    VizieR B/sb9 (9th Catalogue of Spectroscopic Binary Orbits); NASA MAST TESS SPOC / TESS-SPOC
    PDCSAP_FLUX, QLP SAP_FLUX (excluding KSPSAP_FLUX), and TESSCut 7x7 FFI pixel cutouts; NASA MAST
    Kepler 17-quarter and K2 timeseries; IRSA ZTF 7-year zg/zr light curves; AAVSO VSX / SIMBAD.
credit:
  observed_by: "NASA TESS (SPOC / TESS-SPOC / MIT QLP / TESSCut); NASA Kepler & K2; ZTF (Caltech/IPAC); ESA Gaia (DR4); SB9"
  measured_by: "Marce Coll (@MarceColl)"
  found_by: "Marce Coll (@MarceColl), in response to Skydex hunt self-lensing-bh-tess"
data:
  survey: "TESS; Kepler; K2; ZTF; Gaia DR4; SB9"
  release: "Gaia DR4; TESS Sectors 1-98; Kepler Q1-Q17; K2; ZTF DR22/DR23; SB9"
  usage_rules: "All public archival data; no proprietary data used."
known_check:
  date: "2026-12-15"
  sources:
    - "Kawahara et al. (2026, arXiv:2612.16695) Gaia DR4 + TESS self-lensing white dwarf discoveries (SLB5, SLB6)"
    - "Skydex finding gaia-dr4-tess-self-lensing-bh-null.md (Wolk 2026, 578 faint Gaia DR4 x TESS stars)"
    - "AAVSO VSX and VizieR cross-checks on all surviving multi-orbit candidates (TIC 65614401 has no VSX entry)"
  result: >-
    Zero new confirmed self-lensing black hole binaries across 2,748 newly screened targets spanning
    five untouched cross-dataset blind spots; TIC 65614401 (Gaia DR4 1870644143596488064) is
    flagged as an apparently uncataloged 10.7-sigma eccentric heartbeat binary.
reported_to: "not yet"
---

## Evidence

- **Why This Extends Prior Gaia-Only Searches:** Previous TESS searches (`Kawahara et al. 2026` and `gaia-dr4-tess-self-lensing-bh-null`) focused on pre-built TESS light curves of Gaia-astrometric binaries (`inclination` near 90°), where stars fainter than `G ~ 13` hit a `6,700 ppm` 6σ photometric noise floor and wide orbits (`P > 100 d`) rarely transit during a single 27-day TESS sector. We systematically closed **five orthogonal blind spots** across **four telescopes** (`2,748` new systems; `3,014` total including our Pass 1 TESS sweep):
  1. **Bright, Hot & Pure-Spectroscopic Binaries in TESS (`772` stars, `4,087` sectors):** Pulled `226` bright (`V <= 13`) single-lined `B/sb9` ground-based binaries (`f(M) >= 0.12 Msun`, rich in hot O/B/WR/A stars outside Gaia RVS), `342` bright (`G <= 12.8`) Gaia DR4 **pure `SB1`/`SB1C`** binaries (`inclination IS NULL`, `f(M) >= 0.35 Msun` — invisible to every astrometric-inclination filter!), `199` bright hot (`BP-RP <= 0.45`, `G <= 12.0`) edge-on Gaia DR4 stars, and `5` known quiescent BH candidates (`LB-1`, `2M0521`, `HD 130298`, `MWC 656`, `HD 96670`). Uniform 20-minute sector binning achieved median noise `539–1,719 ppm` (`294 ppm` 25th percentile in `SB9`), `4×–12×` cleaner than faint `G > 13` stars.
  2. **Full Multi-Sector Raw TESSCut FFI Stacking (`53` stars, `723` raw pixel sectors):** Downloaded 7×7 pixel cutouts directly across up to **44 TESS sectors per star** with border-ring background subtraction for `41` official edge-on/near-edge-on `gaiadr4.bh_two_body_orbit` black holes (including `40/40` sectors / 14 stacked orbits of `7.82 Msun` `Gaia DR4 1418099696065444480` and `44/44` sectors of `5.19 Msun` `Gaia DR4 4767114601334275328`) plus `12` continuous-viewing-zone heavy dark companions (`5` of which revealed real grazing star eclipses dead-on at Gaia's predicted conjunction `φ = 0`).
  3. **Blind Multi-Year TESS Continuous-Viewing-Zone Pulse Search (`1,500` stars, `23,760` sectors):** Broke past the `~1,000`-star known-orbit bottleneck by blindly sweeping `1,500` bright (`G <= 11.5`), compact (`M_G >= 1.8`, excluding bloated giants), binary-enriched (`RUWE >= 1.35`, `rv_err >= 3 km/s`, or `rv_renormalised_gof >= 4`) dwarfs in both North and South CVZs (median `16` sectors/star, median 30-min MAD `443 ppm`) using a vectorized symmetric flat-top pulse detector (`5 h, 10 h, 20 h`) with flare-symmetry, background, and eclipse vetoes.
  4. **ZTF 7-Year Two-Color (`zg` + `zr`) Wide-Orbit Scan (`308` stars):** Tested Northern (`Dec >= -28°`) wide-orbit (`P = 30–3,000 d`) Gaia DR4 official BHs, edge-on heavy dark companions, and pure `SB1`s (`median 1,251` clean exposures/star) for long-period (`0.5–6 day`) achromatic lensing flashes missed by 27-day TESS sectors.
  5. **Kepler 4-Year + K2 × Gaia DR4 Ultra-Deep Scan (`115` matched stars):** Cross-matched Gaia DR4 edge-on dark companions and pure `SB1`s against full 17-quarter Kepler (`median span 1,459.2 d`, `median MAD 322 ppm`) and K2 light curves.
- **Live End-to-End Sensitivity Calibration:**
  - **Real Self-Lensing Control (`SLB6` / `TIC 382044802`):** Blindly recovered at `+261.2 ppm` (`18.52σ` raw / `9.35σ` empirical off-phase calibrated, `φ = +0.0032`) across `42` TESS sectors (`60` cycles: `12.24σ` odd / `12.79σ` even), plus its `-75.2 ppm` secondary WD eclipse at `φ = -0.4978`.
  - **Live Synthetic BH Injection (Blind TESS CVZ):** Injecting a `+2,500 ppm` (`+0.25%`) 10-hour flat-topped black-hole lensing pulse into real SPOC CVZ dwarf `TIC 25065471` (`MAD = 403.5 ppm`) was blindly recovered at **`20.5σ`** (`+2,349 ppm`, `lh = +2,281` vs `rh = +2,432 ppm`, `flat_ratio = 1.19`), confirming single-passage sensitivity down to `~+1,200 ppm` (`~0.12%`).
  - **Real Astrophysical Recoveries Proving Zero Blindness:** Blindly recovered `11` real repeating tidal heartbeat binaries (matching pixel-for-pixel in odd and even orbits) down to `+77 ppm` in Kepler (`Gaia DR4 2078780187208506368`, `48` cycles) and `+629 ppm` in TESS (`κ Cancri` / `HIP 44798`), including an apparently uncataloged `10.7σ` eccentric heartbeat binary **`TIC 65614401`** (`Gaia DR4 1870644143596488064`, `P = 12.8298 d`, `e = 0.389`, `+1,906 ppm`, `8.0σ` odd / `7.0σ` even, peaking at `φ = -0.125` vs predicted periastron `-0.1236`), plus a 25-day `-60%` (`g`) / `-32%` (`r`) total supergiant eclipse in ZTF (`Gaia DR4 4070010004408140928`, `P = 768.55 d`).
- **Hostile Forensic Rejection of Every Finalist:** Every candidate surviving automated filters was visually inspected across raw un-detrended `PDCSAP`/`SAP`, `SAP_BKG`, `MOM_CENTR1/2` centroids, odd/even cycles, periastron vs conjunction phasing, and ZTF green-vs-red colors. Notably, the strongest blind TESS CVZ single-event hit (`TIC 300141548`, `24.0σ` 20-hour symmetric bump at `BTJD 1426.27`) was cleanly killed by inspecting the raw Sector 4 light curve and centroid trace, revealing TESS's 6-day spacecraft safe-mode thermal recovery ramp (`+1.2"` Y centroid drift after `BTJD 1418.5–1424.5`).

## Measured

| Channel / Dataset | Targets Screened | Baseline / Coverage | Median Single-Bin MAD | Notable Real Recoveries (Non-Lensing) | Self-Lensing BHs |
|---|---:|---|---:|---|---:|
| **TESS Bright SB9 Ground SB1** | 226 | 1,217 sectors (med 4.0/star) | 817.5 ppm (p25: 294 ppm) | `HIP 44798` (`κ Cnc`, `+629 ppm`, `8.7σ` periastron) | 0 |
| **TESS Gaia DR4 Pure SB1 (`i` NULL)** | 342 | 1,775 sectors (med 5.0/star) | 1,719.0 ppm | **`TIC 65614401`** (`+1,906 ppm`, `10.7σ`, uncataloged HB) + 3 giant EBs/HBs | 0 |
| **TESS Bright Hot Edge-On DR4** | 199 | 1,068 sectors (med 5.0/star) | 539.3 ppm (p25: 301 ppm) | Deep eclipsing binaries (`-16%` to `-23%`) | 0 |
| **TESS Known Quiescent BHs** | 5 | 27 sectors (med 6.0/star) | 3,585.6 ppm | Flat null on `LB-1`, `2M0521`, `HD 130298`, `MWC 656`, `HD 96670` | 0 |
| **TESS Raw FFI (CVZ Dark + Official DR4 BHs)** | 53 | 723 raw sectors (up to 44/star) | 2,743–5,820 ppm | 5 grazing eclipses at `φ = 0`; 40/40 secs on `Gaia 1418099696065444480` | 0 |
| **Blind Multi-Year TESS CVZ Dwarfs** | 1,500 | 23,760 sectors (med 16.0/star) | 443.0 ppm (p25: 326 ppm) | `20.5σ` synthetic BH injection; `TIC 300141548` killed (Sec 4 thermal ramp) | 0 |
| **ZTF 7-Year Two-Color Wide Orbits** | 308 | 7+ yr `zg`+`zr` (med 1,251 pts) | 1.472% | `Gaia 4070010004408140928` (`P=768.6 d`, 25-day `-60%/-32%` eclipse) | 0 |
| **Kepler 4-Yr + K2 × Gaia DR4** | 115 | med 1,459.2 d (17 quarters) | 321.7 ppm | 6 repeating heartbeats down to `+77 ppm` (`Gaia 2078780187208506368`) | 0 |
| **Total (New Cross-Dataset Sweep)** | **2,748** | **28,570 TESS secs + Kepler + ZTF** | **322–14,720 ppm** | **11 repeating heartbeats, 6 eclipsing systems, 0 lensing BHs** | **0** |

## Interpretation

- **Geometric + Photometric Wall Confirmed Across Four Telescopes:** Even after pushing `4×–12×` deeper in TESS via bright hot/pure-SB1 targets, stacking up to 44 raw pixel sectors on official Gaia DR4 black holes, expanding to 1,500 blind multi-year CVZ compact binary-enriched dwarfs without orbit priors, and extending to 4-year Kepler and 7-year two-color ZTF for wide orbits (`P = 30–3,000 d`), zero genuine self-lensing black holes appear. Because self-lensing requires orbital inclination within `~0.5°` of edge-on (`~1/180` geometric probability), discovering the first self-lensing black hole will likely require blind all-sky photometric searches over `10^5–10^7` stars (Rubin LSST public alert streams / Roman Galactic Bulge Time-Domain Survey) or Gaia DR5's expanded wide-orbit BH census.
- **Methodology Safeguards Validated:** Strict exclusion of `KSPSAP_FLUX`, uniform 20–30 min sector binning, `SAP_BKG` + `MOM_CENTR1/2` centroid auditing, green-vs-red ZTF achromaticity checks, periastron-vs-conjunction phase tests, and synthetic BH injection recovery proved essential — catching both genuine subtle physics (`+77 ppm` Kepler heartbeats and uncataloged `+1,906 ppm` heartbeat `TIC 65614401`) and subtle spacecraft systematics (TESS Sector 4 safe-mode thermal drift on `TIC 300141548`).

## Links

- [Kawahara et al. (2026, arXiv:2612.16695) — Gaia DR4 + TESS Self-Lensing White Dwarfs](https://arxiv.org/abs/2612.16695)
- [Skydex Hunt #1 — Self-Lensing Black Holes in TESS](https://skydex.org/hunts)
- [Companion Null — Four Gaia DR4 × TESS Blind Spots (Wolk 2026)](https://skydex.org/gaia-dr4-tess-self-lensing-bh-null)
