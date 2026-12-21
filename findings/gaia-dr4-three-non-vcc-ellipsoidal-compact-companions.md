---
id: gaia-dr4-three-non-vcc-ellipsoidal-compact-companions
name: "Three Novel Non-VCC Gaia DR4 Ellipsoidal Compact-Companion Candidates"
batch_count: 3
claim_type: new discovery
status: candidate
kind: compact-binary-candidates
moving: false
hunt: ellipsoidal-compact-companions
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"
reported_to: "not yet"
short_description: "Three novel non-VCC Gaia DR4 SB1 giants phase-locked in TESS around dark 1.5-4.3 Msun companions (0/21 impostor FPR)"
claim: "A blind 5-model search of 4,053 Gaia DR4 SB1 orbits outside vari_compact_companion and bh_two_body_orbit (calibrated to 0/21 impostor FPR on real stars) recovers three uncatalogued, pixel-localized ellipsoidal compact-companion candidates: mass-gap/BH candidate Gaia DR4 4302505002297183872 (f(M) = 1.303 M_sun, M2 = 2.47-4.28 M_sun) and neutron-star candidates Gaia DR4 579721530130028032 (G = 11.44, M2 = 1.54-1.76 M_sun) and Gaia DR4 5614271783517764480 (76 RVs, M2 = 1.82-2.06 M_sun)."
coords:
  ra_deg: 293.732676
  dec_deg: 9.832586
identifiers:
  - "Gaia DR4 4302505002297183872"
  - "TIC 135674719"
  - "ATO J293.7326+09.8325"
  - "Gaia DR4 579721530130028032"
  - "TYC 233-1711-1"
  - "TIC 290473991"
  - "Gaia DR4 5614271783517764480"
  - "TIC 125891240"
uat:
  - "Ellipsoidal variable stars"
  - "Compact binary stars"
  - "Spectroscopic binary stars"
  - "Neutron stars"
  - "Stellar mass black holes"
  - "Tidal distortion"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-three-non-vcc-ellipsoidal-compact-companions/figure.webp"
  figure_caption: "Five-model blind search of 4,053 non-VCC Gaia DR4 SB1 orbits calibrated on 29 real benchmark stars (0/21 real-impostor FPR) isolating three novel phase-locked ellipsoidal compact-companion candidates: Gaia DR4 4302505002297183872 (M2 = 2.47-4.28 M_sun), Gaia DR4 579721530130028032 (TYC 233-1711-1, M2 = 1.54-1.76 M_sun), and Gaia DR4 5614271783517764480 (76 RVs, M2 = 1.82-2.06 M_sun)."
summary_rows:
  - label: "4302505002297183872 (TIC 135674719)"
    value: "P = 15.3304 d, f(M) = 1.303 M_sun, M2 = 2.47-4.28 M_sun"
    dim: "Mass-gap/BH candidate; M1_t/M1_FL = 0.471; TESS phase lock +4.08 deg, R^2_hold = 0.703"
  - label: "579721530130028032 (TYC 233-1711-1)"
    value: "G = 11.44, P = 12.2493 d, M2 = 1.54-1.76 M_sun"
    dim: "NS candidate; M1_t/M1_FL = 0.895; 5 TESS sectors locked within -2.0 to +3.7 deg"
  - label: "5614271783517764480 (TIC 125891240)"
    value: "P = 20.8726 d, 76 RVs, M2 = 1.82-2.06 M_sun"
    dim: "Heavy NS candidate; M1_t/M1_FL = 0.864; Gaia G early/late A2 steady to 1.4%"
  - label: "29-star real benchmark"
    value: "0/21 (0.0%) real-impostor FPR; 4/5 clean DR4-SB1 dark recalls"
    dim: "Rejects stripped giants V723 Mon & 2M0412, SB2s, W UMas, RS CVns, and EBs"
credit:
  observed_by: "ESA Gaia (DR4); NASA TESS; 2MASS; WISE; eROSITA (eRASS1)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"
data:
  survey: "ESA Gaia DR4, NASA TESS (SAP & TESSCut), 2MASS, AllWISE, eRASS1"
  release: "Gaia DR4 (Dec 2026); TESS Cycles 1-7; eRASS1 public release"
  usage_rules: "Public archival data only; no proprietary observations used"
known_check:
  date: "2026-12-18"
  sources:
    - "Live macrogrants/skydex main (459 existing Gaia IDs and 120 sky coordinates excluded)"
    - "ESA Gaia DR4 vari_compact_companion, bh_two_body_orbit, and Gaia DR3 NSS/VCC"
    - "SIMBAD TAP, AAVSO VSX, ASAS-SN, arXiv, OpenAlex, and Zenodo (2 prior Zenodo-cited survivors excluded)"
  result: "All three survivors are absent from Gaia DR4 vari_compact_companion and bh_two_body_orbit, Gaia DR3 NSS/VCC, SIMBAD literature, arXiv, OpenAlex, Zenodo, and live Skydex; listed only as generic ROT variables in ASAS-SN/VSX."
reproduce:
  command: "python3 findings/code/gaia-dr4-three-non-vcc-ellipsoidal-compact-companions/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-three-non-vcc-ellipsoidal-compact-companions/reproduce.py"
      label: "Pure-stdlib offline verifier checking the 29-star real-impostor benchmark and all three novel survivors"
    - path: "findings/code/gaia-dr4-three-non-vcc-ellipsoidal-compact-companions/candidates_summary.csv"
      label: "Orbital, ellipsoidal, Gaia/TESS phase-lock, WCS, SED, and eRASS1 summary for the three survivors"
    - path: "findings/code/gaia-dr4-three-non-vcc-ellipsoidal-compact-companions/benchmark_29_summary.csv"
      label: "29-star real benchmark (8 known dark-companion ellipsoidals + 21 real impostors, 0/21 FPR)"
    - path: "findings/code/gaia-dr4-three-non-vcc-ellipsoidal-compact-companions/bundle.json"
      label: "Frozen Gaia DR4 epoch RVs/photometry, TESS phase-lock metrics, and competing-model outputs"
  data_inputs: "ESA Gaia DR4 TAP & CDN77 Parquet (nss_two_body_orbit, nss_masses, RvsEpochParametersSingle/Double, EpochPhotometry, ap_xp, all_source_rvs); NASA MAST TESS SAP & TESSCut; 2MASS/AllWISE; eRASS1"
---

## Summary

We searched all **4,053** Gaia DR4 `nss_two_body_orbit` `SB1%` orbits (`P = 0.4–25 d`, `K1 >= 50 km/s`, `significance >= 10`) strictly **outside** `vari_compact_companion` (`vcc`) and `bh_two_body_orbit` (`3,004` novel after excluding `459` existing Skydex Gaia IDs and `120` coordinates). Combining raw Gaia DR4 `RvsEpochParametersSingle`, `RvsEpochParametersDouble`, `EpochPhotometry` (`G, BP, RP`), multi-year TESS `SAP_FLUX` (avoiding spline-detrended `KSPSAP_FLUX` that attenuates `12–21 d` waves), 11×11 `TESSCut` pixel centroids, and 10–13 band SEDs, we tested five competing models (`H1_dark_compact`, `H2_luminous_binary`, `H3_stripped_giant`, `H4_spotted_rotator`, `H5_contact_or_blend`).

Calibrated blindly on **29 real benchmark stars** (8 known dark-companion ellipsoidals + 21 real impostors: stripped giants `V723 Mon` and `2M04123153+6738486`, DR4 SB2s, W UMa, RS CVns `II Peg`/`UX Ari`/`AR Lac`, and eclipsing binaries), the tidal-to-FLAME ratio **`M1_tidal / M1_FLAME >= 0.45`** plus phase-lock (`|φ₂_off| < 20°`), `0` SB2, `BP/RP > 0.75`, and `fill < 0.95` rejects **`21 / 21` (`0.0%` FPR)** real impostors while recovering **`4 / 5` (`80%`)** clean non-stripped DR4-SB1 dark-companion benchmarks (`benchmark_29_summary.csv`).

After OpenAlex/Zenodo screening excluded two additional non-`vcc` survivors (`151763601413057152`, `5721328103966693888`) cited in 2026 Zenodo preprints, **three completely novel, uncrowded (`r < 6" = 0`), pixel-localized (`1.8"–5.3"` WCS), multi-year phase-locked candidates** remain—all misclassified as `ROT` in ASAS-SN/VSX and absent from Gaia DR3 NSS/VCC, SIMBAD literature, arXiv, OpenAlex, Zenodo, and Skydex.

## Three Novel Survivors

| Gaia DR4 `source_id` (Alias) | $G$ / $d$ (pc) | $P_{\rm joint}$ (d) | $N_{\rm RV}$ | $f(M)$ ($M_\odot$) | $M_{1,\rm t}/M_{1,\rm FL}$ | $M_2$ ($M_\odot$, tid–FL) | $M_2$ ($M_1=0.4$) | $A_{2,G}/A_{2,T}$ (ppt) | $\Delta\phi_{2,T}$ / $R^2_{\rm hold}$ | WCS ($\prime\prime$) | `eRASS1` $L_X$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **4302505002297183872** (`TIC 135674719`) | 13.09 / 1594 | 15.330404 | 18 | **1.3032** | 0.471 | **2.47–3.30** (3.31–4.28) | 1.91–2.66 | 60.9 / 52.2 | `+4.08°` / 0.703 | 3.4 | `< lim` |
| **579721530130028032** (`TYC 233-1711-1`) | **11.44** / 899 | 12.249283 | 23 | **0.6090** | **0.895** | **1.54–1.68** (1.61–1.76) | 1.12–1.24 | 52.8 / 42.5 | **`-0.54°`** / 0.718 | 5.3 | $1.5\times10^{31}$ |
| **5614271783517764480** (`TIC 125891240`) | 12.84 / 2093 | 20.872598 | **76** | **0.7128** | **0.864** | **1.82–1.94** (1.94–2.06) | 1.24–1.34 | 60.8 / 52.4 | **`-0.16°`** / 0.526 | 1.8 | $3.3\times10^{31}$ |

All three have `0` `RvsEpochParametersDouble` detections, `0` neighbors `< 6"`, single-star astrometry (`DR4 RUWE = 1.005` on `579721530130028032`; `DR3 RUWE = 1.022, 1.069` on `4302505002297183872` and `5614271783517764480` where DR4 parallax is blank), deeper gravity-darkened minima at superior conjunction (`φ = 0.5`, opposite to hot-companion irradiation), and held-out Gaia-to-TESS `R^2_hold = 0.53–0.72` with zero free phase (`candidates_summary.csv`). On `579721530130028032` (`5` sectors, `2019–2025`), sector phase stays locked within `-2.0°` to `+3.7°`; on `5614271783517764480`, early-vs-late Gaia G amplitude varies by `1.4%` over 5 yr and lacks the `71 ppt` secondary occultation predicted for a `1.93 M_sun` MS star at `i = 74.5°`.

## Caveats & Falsifiable Follow-Up

1. **Free-`A_V` SED & Stripped-Giant Margin (`4302505002297183872`):** A `3.30 M_sun` B-star companion is strongly disfavored near Gaia GSP-Phot extinction (`A_V ~ 2.5`), but allowing `A_V` to float freely to `3.6 mag` reduces the 13-band optical/IR `Δχ²` to `+4.9`. Its `M1_tidal/M1_FLAME = 0.471` sits near the `0.45` stripped-giant boundary, and TESS `S81` shows a `22 ppt` `1f` spot asymmetry.
2. **Optical Contrast & Coronal X-Rays (`579721530130028032`, `5614271783517764480`):** Optical/IR SEDs alone cannot exclude `1.6–1.9 M_sun` F/A MS companions next to `8–13 R_sun` K giants (`Δχ² = -0.7, +1.0`), and both match soft `eRASS1` X-ray sources (`1.5–3.3 × 10^31 erg/s`) plus Gaia Ca II IRT activity (`0.018–0.021`), consistent with either tidally locked giant coronae or weak neutron-star wind accretion.
3. **Decisive Test:** One high-resolution blue spectrum (`R >= 20,000`, `3900–5200 Å`) at quadrature plus `Swift/UVOT` NUV imaging will separate dark compact companions (zero secondary lines `L2/L1(4400 Å) < 5%`, normal giant `log g`/CNO, faint `NUV > 18.4, 21.5, 22.3` AB) from MS or stripped-giant binaries.

## Reproduction

```bash
python3 findings/code/gaia-dr4-three-non-vcc-ellipsoidal-compact-companions/reproduce.py
```
