---
id: uvudf-2d-pixel-model-highz-lyc-null
name: "2D Pixel Forward-Modeled High-z Lyman-Continuum Search in UVUDF v2.0 + XDF"
short_description: "5-model 2D pixel search across 440 untouched HUDF galaxies rejects 100% of impostors and sets calibrated LyC limits"
claim: "A 5-model 2D pixel forward-modeling search across 440 strictly unsearched HUDF spectroscopic galaxies (764 galaxy-band tests in UVUDF v2.0 F275W/F336W aligned to 5-band XDF optical/IR imaging; 0% overlap with prior DJA v4.4 or HUDF-F225W/HFF audits) blindly recovers 7 real confirmed LyC detections (Gold leaker F336W-189 at +6.64σ vs naive aperture +3.48σ, plus 6 lensed Sunburst Arc F275W LCE images at +12.44σ to +24.92σ), achieves 0/30 (0.0%) false positives on real physical impostors (vs 7/30 = 23.3% for naive apertures), exposes all 5/764 naive-aperture >= 4σ blind-search hits as artifacts or interlopers, and sets 95% CL upper limits of f_leaker < 0.68% (F275W) and < 0.92% (F336W) at 100%-complete m_LyC <= 28.0 AB alongside unbiased stack bounds m_LyC > 32.72 AB (F275W) and > 32.56 AB (F336W)."
claim_type: null-result
status: candidate
kind: null-result
moving: false
hunt: high-z-lyman-continuum-leakers
topic: extragalactic
uat:
  - Reionization
  - High-redshift galaxies
  - Lyman-alpha galaxies
  - HST photometry
discovered_date: "2026-12-18"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
reported_to: "not yet"
survey: "HST WFC3/UVIS (UVUDF v2.0, HST-15418) + HST ACS/WFC3-IR (XDF) + VLT/MUSE + VLT/VIMOS"
data_release: "UVUDF v2.0 (60 mas), XDF v1.0 (60 mas), MUSE-HUDF DR2, VANDELS DR4, MUSE-Wide, DJA NIRSpec v4.4"
identifiers:
  - F336W-189 (Kerutt+24 3052076)
  - Sunburst Arc (PSZ1 G311.65-18.48; Images 1.1, 1.2, 1.3, 1.4, 1.8, 1.12)
  - UVUDF v2.0 F275W/F336W (HUDF Epoch 3)
viewer: figure
images:
  figure: findings/assets/uvudf-2d-pixel-model-highz-lyc-null/figure.webp
  figure_caption: "Four-panel 5-model 2D pixel forward-modeling summary across 440 untouched HUDF spectroscopic galaxies (764 tests). (A) Real 2.0\"×2.0\" 5-band aligned cutouts (F336W LyC, F435W, F606W host, held-out F814W/F160W) showing blind H_LyC_aligned recovery of Gold leaker F336W-189 (+6.64σ vs naive r=0.25\" aperture +3.48σ) alongside two naive-aperture >= 4σ blind-search impostors exposed as H_lowz_interloper (MHUDF_6476 offset at 0.69\", MHUDF_6518 SED contradiction). (B) 5-model aligned S/N vs naive aperture S/N separating all 7 recovered real LyC controls (emerald stars) from 30 real physical impostors (0/30 FP) and 764 blind-search tests (0 H_LyC_aligned survivors; 5 naive >= 4σ FPs exposed). (C) Empirical correlated-noise calibration across 353 blank-sky patches (F275W κ=0.680, F336W κ=0.725) matching N(0, 1) and clean H_null fixed-host S/N. (D) N=630 real-mosaic PSF-convolved synthetic LyC injection completeness C(m_LyC, r_eff) establishing 100% point-source completeness to 28.0 AB."
summary_rows:
  - label: "disjoint sample"
    value: "440 untouched spec-z galaxies · 764 tests (F275W=440, F336W=324; 326 DJA v4.4 overlaps excised)"
  - label: "positive controls"
    value: "7/7 blind H_LyC_aligned recoveries (F336W-189 +6.64σ; 6 Sunburst F275W LCEs +12.44σ to +24.92σ)"
  - label: "impostor rejection"
    value: "0/30 (0.0%) benchmark FPs & 0/764 blind FPs (vs 7/30 benchmark & 5/764 blind naive-ap >= 4σ FPs)"
  - label: "95% CL LyC limits"
    value: "f_leaker < 0.68% (F275W) / < 0.92% (F336W) at <=28.0 AB; unbiased stacks >32.72 / >32.56 AB"
credit:
  observed_by: "NASA/ESA Hubble Space Telescope (HLSP UVUDF v2.0, XDF v1.0, HST Programs 15418/15101/15377); ESO VLT/MUSE & VIMOS (MUSE-HUDF DR2, MUSE-Wide, VANDELS DR4); DAWN JWST Archive NIRSpec v4.4"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"
data:
  survey: "HST WFC3/UVIS & ACS/WFC3-IR (UVUDF v2.0, XDF v1.0, Sunburst Arc), VLT/MUSE, VLT/VIMOS, JWST DJA"
  release: "UVUDF v2.0 (doi:10.17909/T9KS3K), XDF v1.0 (doi:10.17909/T97P46), MUSE-HUDF DR2, VANDELS DR4, MUSE-Wide, DJA NIRSpec v4.4"
  usage_rules: "Public archival data releases via MAST, VizieR, and DAWN JWST Archive"
known_check:
  date: "2026-12-18"
  sources:
    - "Prior Skydex findings jwst-hst-highz-lyc-leaker-null-audit and hst-uvis-ten-disjoint-mosaics-lyc-null"
    - "DAWN JWST Archive (DJA) NIRSpec v4.4 GOODS-S table (22,358 rows; 1.5\" exclusion)"
    - "Kerutt et al. (2024, arXiv:2312.08791), Zhu et al. (2024, arXiv:2409.20349), Saxena et al. (2022), Rivera-Thorsen et al. (2019), Sharon et al. (2022, arXiv:2209.03417)"
  result: "100% disjoint from prior Skydex LyC audits: UVUDF v2.0 F275W/F336W were never audited in hst-uvis-ten-disjoint-mosaics-lyc-null (F225W-only in HUDF), and all 326 spectroscopic galaxies within 1.5\" of DJA v4.4 GOODS-S spectra plus 2 covered Kerutt+24 benchmarks were excised prior to blind search. Confirmed leakers F336W-189 and Sunburst Arc LCE images 1.1–1.12 were separated into the positive-control benchmark."
reproduce:
  command: "python3 findings/code/uvudf-2d-pixel-model-highz-lyc-null/reproduce.py"
  files:
    - path: findings/code/uvudf-2d-pixel-model-highz-lyc-null/reproduce.py
      label: "Pure Python stdlib verification script recomputing all counts, benchmarks, completeness curves, and 95% CL upper limits"
    - path: findings/code/uvudf-2d-pixel-model-highz-lyc-null/summary.json
      label: "Machine-readable calibration parameters, positive-control recoveries, impostor rates, and upper limits"
    - path: findings/code/uvudf-2d-pixel-model-highz-lyc-null/benchmark_and_impostors.csv
      label: "Per-target 5-model outputs for all literature LyC controls (UVUDF + Sunburst Arc) and all 30 real physical impostors"
    - path: findings/code/uvudf-2d-pixel-model-highz-lyc-null/blind_search_audit.csv
      label: "Complete 764-row 5-model 2D pixel audit across all 440 untouched HUDF spectroscopic galaxies"
    - path: findings/code/uvudf-2d-pixel-model-highz-lyc-null/injection_completeness.csv
      label: "42-cell real-mosaic synthetic PSF-convolved LyC injection recovery grid (N=630 total injections)"
  data_inputs: "MAST HLSP UVUDF v2.0 (60 mas F275W/F336W drz/rms/wht), HLSP XDF v1.0 (60 mas F435W/F606W/F814W/F125W/F160W), HST Sunburst Arc DRZ (idri01010/idpv54010/jdl901020/idpv01010), MUSE-HUDF DR2, VANDELS DR4, MUSE-Wide, and DJA v4.4 GOODS-S."
---

## Evidence

- **Disjoint 7-band dataset:** We forward-modeled the untouched 60 mas **UVUDF v2.0** `F275W` and `F336W` mosaics jointly with exact-grid-aligned 5-band **XDF v1.0** (`F435W`, `F606W`, held-out `F814W`/`F125W`/`F160W`; WCS alignment `0.00045 px`). Cross-matching `MUSE-HUDF DR2`, `VANDELS DR4`, and `MUSE-Wide` (`z_spec >= 2.45` for `F275W`, `>= 3.12` for `F336W`, `<= 4.50`) and removing `30` internal duplicates, `326` galaxies within `1.5"` of `DJA v4.4` GOODS-S spectra, and `2` literature controls yields **`440` untouched galaxies (`764` galaxy-band tests: `440` `F275W`, `324` `F336W`)**.
- **Five competing 2D pixel models & blank-sky calibration:** Each target is evaluated under `H_null`, `H_LyC_aligned`, `H_lowz_interloper`, `H_red_leak_psf`, and `H_sky_corr` using empirical stacked PSFs (`FWHM = 0.075"` `F275W`/`F606W`, `0.117"` `F336W`) and correlated-noise scaling calibrated on `N = 353` source-masked blank-sky patches (`F275W`: `N = 192`, `κ_corr = 0.680`, `Z_eff ~ N(+0.076, 1.000^2)`, `max Z = +2.67`; `F336W`: `N = 161`, `κ_corr = 0.725`, `Z_eff ~ N(+0.037, 1.000^2)`, `max Z = +2.72`). Out-of-sample consistency is enforced using held-out `F814W`/`F125W`/`F160W`, `F435W`, and cross-UVIS bounds.
- **Blind validation (`7` positive recoveries, `0/30` impostor FPs):** Inside `UVUDF`, Gold leaker **`F336W-189` (`3052076`, `z = 3.462`)** is blindly recovered as `H_LyC_aligned` at **`SNR_al = +6.64`, `ΔBIC = +30.9`** (`m_LyC = 28.19 AB`, `dr = 0.18"`, `f_esc = 0.66`) vs naive `r = 0.25"` aperture `+3.48σ` (`1.9×` gain). On archival `HST-15418/15101/15377` imaging of the **`Sunburst Arc` (`z = 2.370`, `F275W`)**, the unmodified engine blindly recovers **6 independent lensed LCE Clump 1 images** (`1.1, 1.2, 1.3, 1.4, 1.8, 1.12`) as `H_LyC_aligned` at **`+12.44σ` to `+24.92σ`** (`2.4–3.3×` aperture S/N). Across `30` real physical impostors (spectroscopic foreground pairs, PSF wings, blank-sky peaks), naive apertures yield **`7/30` (`23.3%`) FPs at `>= 3σ` (`6/30` at `>= 4σ`)**, whereas the 5-model engine gives **`0/30` (`0.0%`)**.
- **Blind search:** Across `764` untouched tests, the 5-model engine returns **`0` `H_LyC_aligned` survivors** (`723` `H_null`, `41` `H_lowz_interloper`), exposing all `5` naive-aperture `>= 4σ` hits as zero-weight/hot-pixel artifacts (`MHUDF_7661` `+17.94σ`, `MHUDF_6297` `+13.31σ`), offset neighbors (`MHUDF_6476` `0.69"`, `MHUDF_6459` `0.63"`), or SED contradictions (`MHUDF_6518`, `f_LyC/f_1500 = 1.28`).

## Measured

| Benchmark / Sample | Band | $N$ | Naive Ap. $\ge 4\sigma$ | 5-Model `H_LyC_aligned` | Key Calibrated Result |
|---|---|---:|---:|---:|---|
| `F336W-189` (Gold, $z=3.462$) | `F336W` | `1` | `0` (`+3.48σ`) | **`1` (`+6.64σ`)** | `ΔBIC = +30.9`, `28.19 AB`, `dr = 0.18"`, `f_esc = 0.66` |
| `Sunburst Arc` (`1.1–1.4, 1.8, 1.12`) | `F275W` | `6` | `6` (`+4.49–8.22σ`) | **`6` (`+12.44–24.92σ`)** | `ΔBIC = +150.5–616.6`, `dr = 0.00"`, `f_LyC/f_1500 = 0.020–0.055` |
| Real impostors (fg / wing / sky) | Both | `30` | `6` (`7` at $\ge 3\sigma$) | **`0` (`0.0%` FP)** | `100%` rejection across all physical impostor classes |
| Blind HUDF (`z = 2.45–4.50`) | `F275W` | `440` | `1` (`MHUDF_6297`) | **`0`** | `426` `H_null`, `14` interloper; `m_50(pt) = 28.34 AB` |
| Blind HUDF (`z = 3.12–4.50`) | `F336W` | `324` | `4` (`7661,6476,6518,6459`) | **`0`** | `297` `H_null`, `27` interloper; `m_50(pt) = 28.66 AB` |

**95% CL upper limits (`N = 630` real-mosaic injections; `100%` point completeness at `m_LyC <= 28.0 AB`):**
- **`F275W` (`440` tested, `426` `H_null`):** Individual median `m_LyC > 29.03 AB`; unbiased fixed-host stack `SNR = -0.10`, **`m_LyC > 32.72 AB`** (`f_esc,abs < 25.8%` at median `m_1500 = 28.06`, Inoue+14 `T_IGM = 0.159`); bright point-leaker fraction **`f_leaker < 0.68%`**.
- **`F336W` (`324` tested, `297` `H_null`):** Individual median `m_LyC > 29.45 AB`; unbiased fixed-host stack `SNR = +0.87`, **`m_LyC > 32.56 AB`** (`f_esc,abs < 27.6%` at median `m_1500 = 28.33`, `T_IGM = 0.222`); bright point-leaker fraction **`f_leaker < 0.92%`**.

## Inferred

Explicit 2D pixel forward modeling with held-out red-band vetting yields `1.9–3.3×` higher sensitivity on real compact LyC leakers than `r = 0.25"` apertures while reducing real-impostor false positives from `23.3%` to `0.0%`. Bright unobscured `z = 2.45–4.50` point-like LyC leakers (`m_LyC <= 28.0 AB`) remain rare (`< 0.68%` `F275W`, `< 0.92%` `F336W` at 95% CL), confirming that unvetted single-aperture detections are dominated by pixel artifacts and interlopers.

## Confidence

High: empirical blank-sky `κ_corr` (`N = 353`), blind recovery of `7` real LyC detections across `F275W`/`F336W`, `0/30` impostor FPs, and `N = 630` real-mosaic synthetic injections are all directly measured on archival HST pixels.

## Left out

All `326` galaxies within `1.5"` of `DJA v4.4` spectra and `2` covered `Kerutt+24` benchmarks were excised prior to blind search for strict non-duplication. Faint `Kerutt+24` Silver candidates (`1521589` `+3.41σ`, `4172404` `+3.25σ`) fall below our calibrated `4.0σ` floor.

## Open questions

- Untouched UV-bright galaxy `MHUDF_1019` (`z = 3.192`, `m_1500 = 25.66`) shows a sub-threshold fixed-host `F336W` excess (`+3.26σ`) warranting deeper UV follow-up.
- Extending this 5-model framework to multi-field HST/UVIS + JWST/NIRCam mosaics can push stacked `f_esc,abs` limits below `5%`.

## Reproduce

```bash
python3 findings/code/uvudf-2d-pixel-model-highz-lyc-null/reproduce.py
```

Attached files under `findings/code/uvudf-2d-pixel-model-highz-lyc-null/`: `reproduce.py` (pure stdlib), `summary.json`, `benchmark_and_impostors.csv`, `blind_search_audit.csv`, and `injection_completeness.csv`.

## Corrections

- `2026-12-18`: Initial local staging package.
