---
parent: elg-55-wdj144819
id: precession-sensitivity-audit
title: "DBA Ca II disk confirmed, but +3.62σ precession drops to 2.4-2.9σ (1.1σ symmetric) after BRIGHTSKY masking"
kind: correction
author: "@SinatrasC, with Paradigma Discovery Well"
date: "2026-12-14"
summary: "The DBA Ca II debris disk holds (0 prior gas reports; clean 2010 SDSS 8544 Å = +6.9σ), but +3.62σ precession used use_mask=False (11/11 BRIGHTSKY pixels on 8664 Å) and unequal bins; clean resolution-matched 8544 Å drops to 2.38-2.85σ (+1.14σ on symmetric bins)."
evidence:
  - label: "Disk discovery holds"
    value: "CfA SIMBAD lists 6 plain-DBA catalog refs (Kepler+2015, Koester & Kepler 2015, Gentile Fusillo+2019/2021, Genest-Beaulieu & Bergeron 2019) with 0 prior gas reports; clean unmasked 2010 SDSS 8544.44 Å detects the disk at EW = +8.66 ± 1.26 Å (+6.90σ)"
  - label: "BRIGHTSKY contamination"
    value: "verify_elg55.py computed c_2010 with use_mask=False, pulling in 11/11 (100%) BRIGHTSKY bit-23 (and_mask=8388608) pixels on 8664.52 Å and 3/11 on 8500.35 Å inside [-300,+460] km/s; only 8544.44 Å has 0/11 masked pixels"
  - label: "Unequal bin-width bias"
    value: "C = (BLUE + RED) - 2*MID uses unnormalized EWs across widths 180 / 280 / 300 km/s (2*280 = 560 > 180 + 300 = 480 km/s), introducing a negative baseline bias even for a flat profile"
  - label: "Clean 8544 Å shape test"
    value: "Convolving 2021+2022 DESI (R~4,600) to SDSS BOSS (R~2,100, σ_kern=54 km/s) gives bin-free pure-shape χ² = 28.72/12 dof (p=0.0043, 2.85σ) with author sidebands [-1300,-560] and χ² = 24.55/12 dof (p=0.0171, 2.38σ) with wide sidebands [-1600,-700]"
  - label: "Bin-choice sensitivity"
    value: "On strictly unmasked width-normalized 8544 Å, significance is +3.04σ on author asymmetric bins [-300,-120]/[-120,+160]/[+160,+460] but falls to +1.14σ on symmetric v=0 bins [-360,-120]/[-120,+120]/[+120,+360]"
images:
  figure: "findings/followups/elg-55-wdj144819/assets/precession-sensitivity-audit/figure.webp"
  figure_caption: "Clean unmasked 8544.44 Å resolution-matched comparison (2010 SDSS vs 2021+2022 DESI convolved to BOSS R~2,100), BRIGHTSKY bit-23 contamination across 11/11 pixels of 2010 SDSS 8664.52 Å, and precession significance sensitivity across masking, sideband, and binning choices."
reproduce:
  command: "python3 findings/followups/elg-55-wdj144819/code/precession-sensitivity-audit/verify_elg55_followup.py"
  files:
    - path: "findings/followups/elg-55-wdj144819/code/precession-sensitivity-audit/verify_elg55_followup.py"
      label: "Offline verifier checking 2010 SDSS BRIGHTSKY pixel counts, resolution-matched bin-free 8544 Å pure-shape χ², and width-normalized bin sensitivity"
    - path: "findings/followups/elg-55-wdj144819/code/precession-sensitivity-audit/elg55_audit_windows.json"
      label: "Extracted 2010 SDSS and 2021/2022 DESI Ca II triplet windows with SDSS bitmasks from elg55_bundle.json"
  data_inputs: "ELG-55 bundled spectra (findings/code/elg-55-wdj144819/elg55_bundle.json); CfA SIMBAD (6 references)"
---

## Summary

An independent archival and statistical audit of **ELG-55 (`WDJ144819.48+322500.97` / `Gaia DR3 1283510882895711872`)** confirms that the **DBA white dwarf `Ca II` gaseous debris disk discovery holds**: CfA SIMBAD lists 6 plain-DBA catalog references with zero prior circumstellar gas reports, and clean unmasked 2010 SDSS `8544.44 Å` alone detects the disk at `EW = +8.66 ± 1.26 Å` (`+6.90σ`), matching the 2021 and 2022 DESI epochs.

However, re-analyzing `findings/code/elg-55-wdj144819/elg55_bundle.json` shows that the headline **`+3.62σ` (`ΔC = +17.34 ± 4.79 Å`) morphological precession** is inflated by three methodological effects:

1. **`use_mask = False` Included `BRIGHTSKY`-Flagged Pixels in 2010 SDSS:** In `verify_elg55.py` (lines 186–190, 224–226), `c_2010` is evaluated with `use_mask = False`, pulling in **`11/11` (`100%`) `BRIGHTSKY` (`bit 23`, `and_mask = 8388608`) pixels on `8664.52 Å`** and **`3/11` on `8500.35 Å`** inside `[-300, +460] km/s`. Only `8544.44 Å` has `0/11` masked pixels in 2010.
2. **Unequal Velocity Bin Widths Bias `C = (BLUE + RED) - 2 × MID`:** The intervals `BLUE [-300,-120]` (`180 km/s`), `MID [-120,+160]` (`280 km/s`), and `RED [+160,+460]` (`300 km/s`) satisfy `2 × 280 = 560 km/s > 180 + 300 = 480 km/s`, creating a negative offset in unnormalized raw EWs even for a flat profile.
3. **Resolution Difference (`SDSS BOSS R ~ 2,100` vs `DESI z-arm R ~ 4,600`) & Sideband/Binning Sensitivity:** Convolving the combined 2021+2022 DESI `8544.44 Å` spectrum to SDSS BOSS resolution (`σ_kern = 54 km/s`) partially fills in the central trough.

## Quantitative Sensitivity Table (Strictly Unmasked `mask == 0`)

| Test on `elg55_bundle.json` | Significance | Notes |
| :--- | :--- | :--- |
| Author headline (`all 3 lines, use_mask=False, raw unequal-width EW`) | `+3.62σ` | Pulls in `11/11` `BRIGHTSKY` `8664 Å` + `3/11` `8500 Å` |
| Width-normalized clean `8544 Å` (author asymmetric bins, resolution-matched) | `+3.04σ` | Sensitive to asymmetric bin center (`v_mid = +20 km/s`) |
| **Bin-free, resolution-matched pure-shape `χ²` (`8544 Å`, author sidebands `[-1300,-560]`)** | **`2.85σ`** (`χ² = 28.72 / 12`, `p = 0.0043`) | Model-independent (`α = 0.921`) |
| **Bin-free, resolution-matched pure-shape `χ²` (`8544 Å`, wide sidebands `[-1600,-700]`)** | **`2.38σ`** (`χ² = 24.55 / 12`, `p = 0.0171`) | Continuum-sideband sensitivity (`α = 0.730`) |
| Width-normalized clean `8544 Å` (**symmetric `v = 0` bins `[-360,-120]/[-120,+120]/[+120,+360]`**) | **`+1.14σ`** | Drops below `1.2σ` when centered on `v = 0` |

## Recommendation

Retain `ELG-55` as a strong discovery of a rare DBA white dwarf `Ca II` gaseous debris disk, while downgrading the 2010→2022 morphological precession from `+3.62σ` to a **tentative `~2.4–2.9σ` (`p = 0.004–0.017`) hint** pending a 4th epoch spectrum at matched resolution.
