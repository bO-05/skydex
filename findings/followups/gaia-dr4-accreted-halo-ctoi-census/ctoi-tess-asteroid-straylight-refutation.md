---
parent: gaia-dr4-accreted-halo-ctoi-census
id: ctoi-tess-asteroid-straylight-refutation
title: 'Raw TESS FITS, TPF & JPL Horizons audit refutes all 3 single-transit CTOIs as stray light and passing asteroids (AI-assisted, unreviewed)'
kind: correction
author: "Joel Kronander (@JoelKronander)"
date: "2026-12-16"
summary: >-
  AI-assisted (unreviewed) raw TESS FITS/TPF & JPL Horizons (@-95) audit refutes 3/3 single-transit
  CTOIs: CTOI-233190203.01 is 100% QUALITY=4096 stray light, while CTOI-434307868.01 and
  CTOI-62632191.01 are BKG-mask asteroids (7811) Zhaojiuzhang and (445) Edna.
repo: https://github.com/JoelKronander/exoagent-toolkit
images:
  figure: findings/followups/gaia-dr4-accreted-halo-ctoi-census/assets/ctoi-tess-asteroid-straylight-refutation/figure.webp
  figure_caption: >-
    AI-assisted (not yet peer-reviewed) 3-for-3 raw TESS FITS, 2-min TPF, and JPL Horizons (@-95)
    refutation of the three single-transit CTOIs in gaia-dr4-accreted-halo-ctoi-census. Column A
    (CTOI-233190203.01, S15): 14/14 in-transit TESS-SPOC cadences carry QUALITY=4096 (STRAYLIGHT)
    with 0/14 valid PDCSAP, while TESS-SPOC SAP_BKG surges 6.0x (7,183 e-/s > star flux) and QLP
    SAP_BKG hits its entire-Sector-15 maximum (399,007) inside transit (+1.7 h). Columns B & C
    (CTOI-434307868.01 S33; CTOI-62632191.01 S35): Top panels show contaminated SPOC SAP dips
    (red) mirroring SPOC SAP_BKG spikes (orange) and vanishing completely under asteroid-free
    r>=7 clean-background re-extraction (teal); bottom panels show 11x11 unsubtracted TPF
    difference-image SNR maps where (7811) Zhaojiuzhang (+14.7σ) and (445) Edna (+60.1σ) march
    directly across the SPOC background pixels (white dashed) along their JPL Horizons @-95 tracks
    (gold line & 3 time-sliced photometric peaks matching to 0.17–0.37 px) while 0/6 and 0/4
    target pixels (cyan) dim.
reproduce:
  command: python3 findings/followups/gaia-dr4-accreted-halo-ctoi-census/code/ctoi-tess-asteroid-straylight-refutation/verify_offline.py
  files:
    - path: findings/followups/gaia-dr4-accreted-halo-ctoi-census/code/ctoi-tess-asteroid-straylight-refutation/verify_offline.py
      label: Pure-stdlib zero-network verifier for all straylight, clean-BKG, and Horizons asteroid checks
    - path: findings/followups/gaia-dr4-accreted-halo-ctoi-census/code/ctoi-tess-asteroid-straylight-refutation/audit_data.json
      label: Derived 11x11 TPF difference/SNR maps, aperture masks, binned light curves, and JPL Horizons @-95 tracks
  data_inputs: >-
    Public MAST TESS light curves and 2-min Target Pixel Files (TESS-SPOC & QLP S15 for TIC 233190203;
    SPOC 2-min LC, TPF, and QLP S33 for TIC 434307868; SPOC 2-min LC & TPF S35 for TIC 62632191),
    JPL Horizons TESS spacecraft-centric (@-95) ephemerides for (7811) Zhaojiuzhang and (445) Edna,
    and ESA Gaia DR4 TAP (gaiadr4.gaia_source, ap_rvs, ap_xp, external.xgboost_table1).
evidence:
  - label: Review status
    value: AI-assisted audit (Antigravity + exoagent-toolkit); not yet independently peer-reviewed
  - label: CTOI-233190203.01 (S15)
    value: 14/14 (100%) TESS-SPOC cadences QUALITY=4096 (STRAYLIGHT), 0/14 finite PDCSAP; BKG 6.0x quiet median (7,183 e-/s); QLP entire-sector BKG max at +1.72 h
  - label: CTOI-434307868.01 (S33)
    value: Main-belt asteroid (7811) Zhaojiuzhang (V=16.70, 56.8"/2.71 px) crosses SPOC BKG (+14.7σ); 0/6 target px dim; clean r>=7 BKG SAP = +2.54 e-/s (+2.1σ); QLP +3,710 ppm
  - label: CTOI-62632191.01 (S35)
    value: Main-belt asteroid (445) Edna (V=14.51, 78.8"/3.75 px) crosses SPOC BKG (+60.1σ); 0/4 target px dim; clean r>=7 BKG SAP = +2.04 e-/s (+7.0σ); raw SAP+BKG +2.36%
  - label: Sub-pixel motion proof
    value: 3-bin moving TPF centroids match JPL Horizons @-95 to 0.17–0.37 px (3.5–7.8") for (7811) Zhaojiuzhang and 0.30–0.31 px (6.3–6.4") interior for (445) Edna
  - label: Unchanged parent results
    value: Parent 11,473-host 6D Gaia DR4 kinematic census, 0 confirmed planets, TOI-324.01 12.7σ EB confirmation, and Splash metallicity of CTOI-272575113.01 remain valid
---

> **AI-Assisted Audit & Review Disclosure:** This correction follow-up was executed using an AI-assisted raw-FITS and Target Pixel File (TPF) vetting workflow built alongside [`exoagent-toolkit`](https://github.com/JoelKronander/exoagent-toolkit) (directed by `@JoelKronander`). **It has not yet undergone independent scientific or human peer review.** All derived `11×11` pixel difference maps, aperture masks, JPL Horizons `@-95` tracks, and a zero-network pure-stdlib verifier are attached for direct independent inspection.

## Summary of Correction

Ricardo Pinho's `gaia-dr4-accreted-halo-ctoi-census` provides a valuable 11,473-host 6D Gaia DR4 kinematic census (correctly concluding `0` confirmed transiting planets around metal-poor accreted-halo stars and independently confirming `TOI-324.01` as an eclipsing binary via a `12.7σ` 5-sector secondary eclipse). However, inspecting the raw public **MAST TESS light curves (`SAP_BKG`, `QUALITY`), 2-minute Target Pixel Files (`FLUX + FLUX_BKG`), and JPL Horizons TESS spacecraft-centric (`@-95`) ephemerides** demonstrates that **all three highlighted single-transit CTOIs (`CTOI-233190203.01`, `CTOI-434307868.01`, and `CTOI-62632191.01`) are 100% instrumental / Solar System background-subtraction artifacts**, not astrophysical transits. (Note also that all three events were pre-existing 2021–2022 ExoFOP community TOIs — `dragomir` `2022-04-28` and `steuer` `2021-02-15` / `2021-05-04` — rather than newly discovered dips.)

| Candidate (`TIC`, Sector) | Claimed Event (`T_0` BTJD, Dur) | Raw SPOC / TESS-SPOC Diagnostics | Clean-BKG / Independent Photometry | Exact Physical Cause |
| :--- | :--- | :--- | :--- | :--- |
| **`CTOI-233190203.01`** (`233190203`, S15) | `1722.6689`, `6.9 h` (`6.6–8.2σ` QLP V-shape) | **`14/14` (`100%`) `QUALITY=4096` (`STRAYLIGHT`)**, `0/14` finite `PDCSAP`; `SAP_BKG = 6,964–7,183 e-/s` (`5.8×–6.0×` quiet med, `1.22×` star flux) | `QLP` `SAP_BKG` hits **entire-Sector-15 global maximum (`399,007`)** at `dt = +1.72 h` inside transit | **100% Earth/Moon scattered light** (unmasked in QLP) |
| **`CTOI-434307868.01`** (`434307868`, S33) | `2225.0591`, `2.67 h` (`10.7–11.2σ` SPOC) | `dSAP = -8.13 e-/s` (`-11.5σ`) vs `dBKG = +7.71 e-/s` (`|dSAP|/dBKG = 1.055`, `r = -0.478`); **`0/6` target pixels dim** (`+1.91 e-/s` sum) | **Clean `r >= 7` BKG `SAP = +2.54 e-/s` (`+1,555 ppm`, `+2.1σ`)**; **`QLP = +3,710 ppm` (`+2.3σ`) brightening** | **Asteroid `(7811) Zhaojiuzhang` (`V = 16.70`)** crossing SPOC BKG mask (`56.8"`, `+14.7σ` BKG streak, `0.17–0.37 px` Horizons match) |
| **`CTOI-62632191.01`** (`62632191`, S35) | `2259.0203`, `6.07 h` (`21.0σ` SPOC U-shape) | `dSAP = -5.25 e-/s` (`-24.1σ`) vs `dBKG = +7.99 e-/s` (`r = -0.580`, centroid `7.58σ`); **`0/4` target pixels dim** (`+3.26 e-/s` sum, `+5.0σ` to `+12.1σ`) | **Clean `r >= 7` BKG `SAP = +2.04 e-/s` (`+18,612 ppm`, `+7.0σ` brightening)**; unsubtracted raw `SAP+BKG = +2.94 e-/s` (`+2.36%`) | **Asteroid `(445) Edna` (`V = 14.51`)** crossing SPOC BKG mask (`78.8"`, `+60.1σ` BKG streak, `0.30–0.31 px` interior Horizons match) |

---

## Detailed Forensic Proof

### 1. `CTOI-233190203.01` (`TIC 233190203`, Sector 15) — 100% Earth/Moon Stray Light (`QUALITY = 4096`)
- In the official MAST `TESS-SPOC` Sector 15 light curve (`hlsp_tess-spoc_tess_phot_0000000233190203-s0015_tess_v1_lc.fits`), **`14/14` (`100%`) of the in-transit cadences (`|t - 1722.6689| < 3.45 h`) carry `QUALITY = 4096` (`STRAYLIGHT`)**, and **`0/14` have finite `PDCSAP_FLUX`** because SPOC explicitly masked a continuous `2.88 d` (`139`-cadence, `BTJD 1720.57–1723.45`) Earth/Moon scattered-light flood.
- Across this window, `TESS-SPOC` `SAP_BKG` surges from its clean (`QUALITY == 0`) Sector 15 median of `1,192.7 e-/s` to **`6,964.0 e-/s` median (`7,183.3 e-/s` peak — `6.0×` quiet background and `1.22×` brighter than the `5,876.1 e-/s` star itself)**.
- `QLP` does not apply SPOC's bit-12 `STRAYLIGHT` mask (`14/14` in-transit cadences carry `QUALITY = 0` in QLP), leaving the straylight background-subtraction residual visible as a `-1,503` to `-4,962 ppm` V-shaped dip precisely as **`QLP` `SAP_BKG` hits its single highest value of the entire 27-day Sector 15 (`399,007` at `BTJD 1722.7407`, `dt = +1.72 h` from `T_0`)**.

### 2. `CTOI-434307868.01` (`TIC 434307868`, Sector 33) — Main-Belt Asteroid `(7811) Zhaojiuzhang` (`V = 16.70`)
- In the SPOC 2-minute light curve and TPF (`tess2020351194500-s0033-0000000434307868-0203-s_tp.fits`, `N_ap = 6 px`, `N_bkg = 23 px`), the in-transit `SAP_FLUX` drop (`-8.13 e-/s`, `-4,562 ppm`, `-11.5σ`; scaled to `-9,380 ppm` in `PDCSAP_FLUX` by crowding) mirrors a synchronous **`+7.71 e-/s` (`+25.4σ`) `SAP_BKG` spike** (`|dSAP|/dBKG = 1.055`, Pearson `r = -0.478`).
- In the **unsubtracted (`FLUX + FLUX_BKG`) `11×11` TPF difference image** (`N_in = 80` vs `N_oot = 1,728`), **`0/6` target aperture pixels dim** (every target pixel is `+0.17` to `+0.44 e-/s`, `+0.3σ` to `+1.4σ`; total `+1.91 e-/s`), whereas the highest-SNR pixels in the entire stamp are SPOC background pixels **`(r=1, c=5)` (`+14.7σ`)**, **`(r=2, c=4)` (`+12.9σ`)**, and **`(r=1, c=4)` (`+12.0σ`)** (`+14.23 e-/s` total across the `BKG` mask).
- **Direct moving-body identification:** Dividing the `2.67 h` transit into three equal time slices reveals a `+9.9` to `+11.0 e-/s` point source marching across the bottom `BKG` strip from `(c=2.67, r=2.26)` (`-0.89 h`) → `(c=4.05, r=1.78)` (`0.00 h`) → `(c=5.74, r=0.95)` (`+0.89 h`). Querying **JPL Horizons from TESS (`CENTER='500@-95'`)** shows main-belt asteroid **`(7811) Zhaojiuzhang` (`V = 16.70`, closest approach `56.8"` / `2.71 px`)** at `(2.85, 2.31)`, `(4.37, 1.59)`, and `(5.89, 0.88)` — matching the observed moving centroid to **`0.17–0.37 px` (`3.5"–7.8"`)** across all three epochs.
- **Clean-background null & QLP check:** Re-extracting `SAP_FLUX` using only the `7` asteroid-free SPOC background pixels in the upper half of the stamp (`r >= 7`) **completely eliminates the transit (`+2.54 e-/s`, `+1,555 ppm`, `+2.1σ`)**, consistent with independent `QLP` Sector 33 photometry (`+3,710 ppm`, `+2.3σ` brightening).

### 3. `CTOI-62632191.01` (`TIC 62632191`, Sector 35) — Main-Belt Asteroid `(445) Edna` (`V = 14.51`)
- In the SPOC 2-minute light curve and TPF (`tess2021039152502-s0035-0000000062632191-0205-s_tp.fits`, `N_ap = 4 px`, `N_bkg = 21 px`), the claimed `21σ` `-42,146 ppm` (`-43,995 ppm` PDCSAP) flat-bottomed "U-shaped transit" (`dSAP = -5.25 e-/s`, `-24.1σ`) coincides with a **`+7.99 e-/s` (`+71.9σ`) `SAP_BKG` surge** (`r = -0.580`, `MOM_CENTR` shift `7.58σ`).
- Adding `SAP_BKG` back (`SAP_FLUX + SAP_BKG`) yields **`+2.94 e-/s` (`+2.36%`) net brightening** of the unsubtracted target aperture. In the unsubtracted `11×11` TPF difference image (`N_in = 183` vs `N_oot = 1,728`), **`0/4` target pixels dim** (all four brighten by `+0.49` to `+1.08 e-/s`, `+5.0σ` to `+12.1σ`; total `+3.26 e-/s`, strongest on the `r=5` pixels facing the lower half of the stamp), while the SPOC background mask absorbs **`+36.94 e-/s`**, peaking at **`+60.1σ` on `BKG` pixel `(r=4, c=9)`** and **`+44.2σ` to `+52.2σ` on four additional `BKG` pixels (`(3,6)`, `(2,6)`, `(2,5)`, `(3,5)`)**.
- **Direct moving-body identification:** Across three `2.02 h` time slices, a bright `+60–69 e-/s` point source sweeps across the lower `BKG` clusters from `(c=4.73, r=1.75)` (`-2.02 h`) → `(c=7.70, r=2.70)` (`0.00 h`) → `(c=9.76, r=3.32)` (`+2.02 h`, right-edge truncated at `c=10`). **JPL Horizons (`@-95`)** places main-belt asteroid **`(445) Edna` (`V = 14.51` — `0.6 mag` brighter than the `G = 15.13` host star; closest approach `78.8"` / `3.75 px`)** at `(4.89, 1.49)`, `(7.87, 2.45)`, and `(10.86, 3.40)` — matching both interior epochs to **`0.30–0.31 px` (`6.3"–6.4"`)** and explaining both the `6.1 h` flat-bottomed shape (6-hour stamp transit across multiple `BKG` clusters) and the `+2.36%` PSF-wing brightening in the target aperture.
- **Clean-background null:** Re-extracting `SAP_FLUX` using only the `7` asteroid-free `BKG` pixels (`r >= 7`) **completely erases the `-4.2%` dip, leaving a `+2.04 e-/s` (`+18,612 ppm`, `+7.0σ`) brightening** from `(445) Edna`'s PSF wings.

### Note on Remaining Parent-Finding Claims
- **`CTOI-272575113.01` (`TIC 272575113`, `Gaia DR4 1563904489916251008`):** Live Gaia DR4 checks confirm `ap_xp [M/H] = -0.26`, `XGBoost [M/H] = -0.45`, and `ΔM_G = -0.10` relative to the solar main sequence, consistent with the parent finding's own `Splash` caveat (not a low-metallicity accreted-halo host).
- **Intact parent results:** The parent finding's 11,473-host 6D Gaia DR4 census, overall null result (`0` confirmed extragalactic planets), and independent 5-sector `12.7σ` secondary-eclipse confirmation of `TOI-324.01` are unaffected by this correction. With all three single-transit CTOIs refuted, the transiting accreted-halo planet tally across Hunt #18 stands cleanly at **zero**.
