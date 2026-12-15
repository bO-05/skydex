---
parent: elg-56-wdj085921
id: vlt-xshooter-2003-sdss
title: "Prior April 2025 VLT/X-SHOOTER spectra (+72σ Ca II, DAZ Mg II, deep Hα core) and missed 2003 SDSS baseline"
kind: follow-up
author: "@SinatrasC, with Paradigma Discovery Well"
date: "2026-12-14"
summary: "April 2025 VLT/X-SHOOTER spectra (ESO 115.28GM.001, 20 mo pre-ELG-56) confirm the Ca II disk (+72.4σ, 180° red-to-blue flip), detect Mg II 4481 (-6.7σ, DAZ), Ca II K (+5.8σ), Fe II (+5.1σ), and a deep Hα core; 2003 SDSS extends the flat baseline 7.8 yr earlier."
evidence:
  - label: "Prior ESO follow-up"
    value: "6 reduced Phase 3 VLT/X-SHOOTER (UVB+VIS+NIR) spectra explicitly targeting WDJ085921.91+043812.35 on 2025-04-23/24 (ESO 115.28GM.001, >3.8 hr; ADP.2025-04-30T10:44:39.{419,423,428} & 10:46:37.{942,947}) — reclassifying ELG-56 as a confirmed independent recovery"
  - label: "Ca II triplet (+72.4σ)"
    value: "Night 2 VIS (R=8,935, 3,500 s, BARYCOR=-28.33 km/s): EW[-500,+500] = +20.54 ± 0.28 Å (+72.4σ), optically thick ratio 0.88:1.00:1.19; BLUE[-420,+50] = +11.17 ± 0.19 Å vs RED[+50,+280] = +5.79 ± 0.17 Å (BLUE/RED = 1.93, flipped from 0.69 in 2022 DESI)"
  - label: "VLT UVB (DA → DAZ)"
    value: "Night 1 UVB (3,600 s, R=5,453): photospheric Mg II 4481.2 Å absorption EW = -0.156 ± 0.023 Å (-6.70σ, upgrading host DA → DAZ); circumstellar Ca II K 3933.7 Å (+0.324 ± 0.056 Å, +5.79σ after quadratic Hζ–Hε wing removal) and Fe II 5169.0 Å (+0.312 ± 0.062 Å, +5.07σ)"
  - label: "Hα NLTE core"
    value: "Night 2 VIS shows a clean, single, symmetric Hα absorption core at 6563.6 Å (mean ±0.8 Å = 0.483 ± 0.021, min = 0.397; matching 2003 SDSS min = 0.462 and 2010 SDSS min = 0.455), refuting persistent Hα emission, Zeeman splitting, or a cool companion"
  - label: "Missed 2003 SDSS"
    value: "SDSS DR4/DR7 spec-1190-52670-0632.fits (2003-01-31, S/N=13.3; 14 SIMBAD refs back to Eisenstein+2006) shows flat Ca II 8544 red horn (-1.73 ± 1.33 Å, -1.31σ) and deep Hα core (min = 0.462), extending the quiescent pre-turn-on baseline 7.8 yr earlier"
images:
  figure: "findings/followups/elg-56-wdj085921/assets/vlt-xshooter-2003-sdss/figure.webp"
  figure_caption: "4-epoch Ca II 8542/8544 Å evolution (2003 SDSS → 2010 SDSS → 2022 DESI → 2025 VLT/X-SHOOTER) showing +72.4σ confirmation and 180° red-to-blue precession flip, plus VLT UVB Ca II K, Fe II 5169, photospheric Mg II 4481 (DAZ), and deep symmetric Hα core."
reproduce:
  command: "python3 findings/followups/elg-56-wdj085921/code/vlt-xshooter-2003-sdss/verify_elg56_followup.py"
  files:
    - path: "findings/followups/elg-56-wdj085921/code/vlt-xshooter-2003-sdss/verify_elg56_followup.py"
      label: "Offline verifier measuring VLT/X-SHOOTER Ca II triplet, Ca II K (deg=2 Balmer arch), Fe II 5169, Mg II 4481, Hα core, and 2003 SDSS baseline"
    - path: "findings/followups/elg-56-wdj085921/code/vlt-xshooter-2003-sdss/elg56_vlt_sdss_windows.json"
      label: "Extracted spectral windows from ESO Phase 3 VLT/X-SHOOTER FITS (115.28GM.001), SDSS 1190-52670-0632, and ELG-56 2010/2022 epochs"
  data_inputs: "ESO Science Archive Phase 3 VLT/X-SHOOTER (115.28GM.001: ADP.2025-04-30T10:44:39.{419,423,428}, ADP.2025-04-30T10:46:37.{942,947}); SDSS DR17 SAS spec-1190-52670-0632.fits; CfA SIMBAD (GALEX J085921.9+043812)"
---

## Summary

An independent archival audit of **ELG-56 (`WDJ085921.91+043812.35` / `Gaia DR3 578709631539357440`)** across the ESO Science Archive (`ivoa.ObsCore`), CfA SIMBAD, and SDSS DR17/DR18 uncovers **two major missed spectroscopic datasets** that establish prior dedicated 8.2m follow-up (20 months before `ELG-56`) and upgrade the single-exposure (`NEXP = 1`) 2022 DESI candidate into a **4-epoch, 22.2-year (`2003 → 2010 → 2022 → 2025`) confirmed gaseous debris disk around a newly identified `DAZ` white dwarf**:

1. **Prior Dedicated VLT/X-SHOOTER Spectroscopy (`ESO Programme 115.28GM.001`, 2025-04-23/24):** Six public reduced Phase 3 VLT/X-SHOOTER (`UVB + VIS + NIR`) spectra explicitly targeted `WDJ085921.91+043812.35` over two consecutive nights (`3,600 s` UVB + `3,500 s` VIS + `2,400 s` NIR per night; `>3.8 hr` total). Because a dedicated VLT campaign had already recognized and observed this target 20 months prior to `ELG-56`, the novelty classification should be updated from an unconfirmed `NEXP = 1` archival candidate to a spectroscopically confirmed **`independent recovery`**.
2. **`+72.4σ` Optically Thick `Ca II` Confirmation, `~1.7×` Growth, and `180°` Red→Blue Precession Flip (`2022 → 2025`):** In the `R = 8,935` Night 2 VLT/X-SHOOTER VIS spectrum (`ADP.2025-04-30T10:46:37.942`, `BARYCOR = -28.33 km/s`), the `Ca II` triplet (`8498/8542/8662 Å` air) is detected at **`+72.4σ` (`EW[-500,+500] = +20.54 ± 0.28 Å`, ratio `0.878 : 1.000 : 1.194`)**. Compared to the March 2022 DESI spectrum (`EW = +12.48 ± 1.35 Å`, red-horn dominated `BLUE/RED = 0.69`), the disk has strengthened substantially and **reversed asymmetry to blue-horn dominated (`BLUE[-420,+50] = +11.17 ± 0.19 Å` vs `RED[+50,+280] = +5.79 ± 0.17 Å`, `BLUE/RED = 1.93`)** over 3.1 years, indicating rapid apsidal precession (`P_prec ~ 6–10 yr`).
3. **New VLT/X-SHOOTER UVB Detections (`DA → DAZ` Upgrade):** In the `3,600 s` Night 1 UVB spectrum (`ADP.2025-04-30T10:44:39.419`, `R = 5,453`):
   - **Photospheric `Mg II 4481.20 Å` absorption (`±2 Å`):** `EW = -0.156 ± 0.023 Å` (**`-6.70σ`**), directly upgrading the host from plain `DA` to a **metal-polluted `DAZ` white dwarf** actively accreting planetary debris.
   - **Circumstellar `Ca II K 3933.66 Å` emission (`±8 Å`):** After fitting a quadratic continuum across `3910–3924` and `3944–3960 Å` to remove the concave-down `Hζ–Hε` Balmer pseudo-continuum arch (a linear fit overestimates this line by >2×), double-horned `Ca II K` emission is robustly detected at **`EW = +0.324 ± 0.056 Å` (`+5.79σ`)**.
   - **Circumstellar `Fe II 5169.03 Å` emission (`±8 Å`):** **`EW = +0.312 ± 0.062 Å` (`+5.07σ`)**.
4. **Refutation of Persistent `Hα` Core Fill-In / Zeeman / Hidden Companion:** Normalized to `ELG-56`'s exact outer continuum sidebands (`|λ - 6562.8| ∈ [75, 125] Å`), the `R = 8,935` Night 2 VLT/X-SHOOTER VIS spectrum shows a deep, single, symmetric NLTE `Hα` absorption core centered at `6563.6 Å` (`mean ±0.8 Å = 0.483 ± 0.021`, `min = 0.397`), consistent with the 2003 SDSS (`min = 0.462`) and 2010 SDSS (`min = 0.455`) depths and showing zero emission reversal or Zeeman triplet splitting. The shallow `Hα` core (`min = 0.581`) in the single 2022 DESI `NEXP = 1` exposure was transient or single-exposure noise.
5. **Missed 2003 SDSS DR4/DR7 Spectrum (`spec-1190-52670-0632.fits`, `2003-01-31`):** SIMBAD lists 14 prior publications on this white dwarf back to Eisenstein et al. (2006) and Kleinman et al. (2013), anchored on an earlier SDSS spectrum missed by `ELG-56`. In 2003, the `Ca II 8544 Å` red horn is flat (`-1.73 ± 1.33 Å`, `-1.31σ`) and the `Hα` core is deep (`min = 0.462`), extending the quiescent pre-turn-on baseline 7.8 years earlier (`2003–2010` flat → `2022–2025` active).

## 4-Epoch Timeline

| Epoch | Facility / Product | `Ca II` `RED [+50,+280]` | `Ca II` `BLUE [-420,+50]` | `Ca II` Total EW | `Hα` Core Min |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2003-01-31` | SDSS `1190-52670-0632` | `-1.73 ± 1.33 Å (-1.3σ, 8544)` | — | Flat | `0.462` |
| `2010-12-05` | SDSS BOSS `3814-55535-0950` | `-0.88 ± 0.99 Å (-0.9σ)` | `-0.05 ± 1.31 Å (-0.1σ)` | `-1.19 ± 1.69 Å (-0.7σ)` | `0.455` |
| `2022-03-06` | DESI DR1 `00125204` (`NEXP=1`) | `+7.48 ± 0.83 Å (+9.0σ)` | `+5.14 ± 1.04 Å (+5.0σ)` | `+12.48 ± 1.35 Å (+9.3σ)` | `0.581` |
| `2025-04-24` | VLT/X-SHOOTER `115.28GM.001` (`N2`) | `+5.79 ± 0.17 Å (+34.7σ)` | `+11.17 ± 0.19 Å (+58.6σ)` | `+20.54 ± 0.28 Å (+72.4σ)` | `0.397` (`±0.8Å: 0.483`) |
