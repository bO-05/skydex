---
parent: elg-52-bhoi085-072
id: bhoi072-chandra-cx187
title: "BHOI-072 (IRAS 17339-2821): missed 0.43\" Chandra hard X-ray source 2CXO J173707.2-282323 (CX187, L_X ~ 1e32 erg/s)"
kind: correction
author: "@SinatrasC, with Paradigma Discovery Well"
date: "2026-12-14"
summary: "BHOI-085 (FY Car) holds with zero X-ray detections, but BHOI-072 (IRAS 17339-2821) matches hard Chandra source 2CXO J173707.2-282323 (CX187) at 0.43\" (78% 2-7 keV, L_X = 0.85-1.16e32 erg/s) atop a verified raw DR4 orbit (Δχ² = 7,750), pointing to a SyXB or hard symbiotic."
evidence:
  - label: "BHOI-085 (FY Car) holds"
    value: "Zero X-ray counterparts across Chandra CSC 2.0, 4XMM-DR13, 2SXPS, and eRASS1; minor missed RV Tauri dust reference Lloyd Evans (1985, MNRAS 217, 493)"
  - label: "Chandra match (0.43\")"
    value: "2CXO J173707.2-282323 = CXOGBS J173707.2-282323 (CX187; Jonker+2011/2014, 12 ACIS-I cts, ObsID 10015) matched to IRAS 17339-2821 in Wevers+2016 (MNRAS 458, 4530) at 0.43\" (inside 1.34\"×1.06\" 95% ellipse, likelihood L=2,110.5; no other Gaia star <2.85\")"
  - label: "Hard X-ray luminosity"
    value: "CSC 2.0 Flux_b = 4.575e-14 (F_avg,b = 6.249e-14) erg/s/cm², 77.7% in hard 2-7 keV (Flux_h = 3.557e-14, Flux_s = 0.00, HR_hs = +0.999) → L_X,obs = 0.85-1.16 × 10³² erg/s at d = 3.945 kpc (unabsorbed ~1.5-2.5 × 10³² erg/s at A_G = 4.17)"
  - label: "Raw DR4 orbit verified"
    value: "Direct refit of 52 raw Gaia DR4 EpochAstrometryGoldenSample transits (456 AL CCD obs) collapses 5-param χ² = 8,003.7 to 254.1 at P = 1,466.4 d (Δχ² = 7,749.6, a0 = 0.822 mas, i = 22.6°), confirming the M2 = 3.03 M☉ orbit is real"
  - label: "Additional literature"
    value: "Also listed in Karambelkar et al. (2024, PASP 136, 084201; TOI 2457) and Gaia DR3 LPV (2023A&A...674A..15L)"
images:
  figure: "findings/followups/elg-52-bhoi085-072/assets/bhoi072-chandra-cx187/figure.webp"
  figure_caption: "Sub-arcsecond Chandra match (0.43\" inside 95% error ellipse, no other Gaia star <2.85\"), CSC 2.0 78% hard 2-7 keV flux breakdown (L_X ~ 10³² erg/s), and raw Gaia DR4 EpochAstrometryGoldenSample orbital refit (Δχ² = 7,750)."
reproduce:
  command: "python3 findings/followups/elg-52-bhoi085-072/code/bhoi072-chandra-cx187/verify_elg52_followup.py"
  files:
    - path: "findings/followups/elg-52-bhoi085-072/code/bhoi072-chandra-cx187/verify_elg52_followup.py"
      label: "Offline verifier recomputing Chandra CSC 2.0 luminosities, hard-band fraction, and raw Gaia DR4 transit orbit Δχ²"
    - path: "findings/followups/elg-52-bhoi085-072/code/bhoi072-chandra-cx187/bhoi072_chandra_astro.json"
      label: "Frozen Chandra CSC 2.0 / Wevers+2016 catalog parameters and 52 raw Gaia DR4 EpochAstrometryGoldenSample transit measurements"
  data_inputs: "Chandra Source Catalog 2.0 (IX/57/csc2master); Jonker+2011/2014 & Wevers+2016 (Galactic Bulge Survey); Karambelkar+2024 (J/PASP/136/H4201); Gaia DR4 EpochAstrometryGoldenSample (CDN77)"
---

## Summary

An independent archival audit of **ELG-52** confirms that the **`Gaia-BHOI-085` (`FY Car`)** BH-impostor classification holds up cleanly: zero X-ray counterparts exist across Chandra CSC 2.0, 4XMM-DR13, 2SXPS, and eRASS1 (with one minor missed RV Tauri dust reference, `Lloyd Evans 1985, MNRAS 217, 493`).

However, for the second target **`Gaia-BHOI-072` (`Gaia DR4 4060423843624457728` = `IRAS 17339-2821`)**, CfA SIMBAD, CfA VizieR (`IX/57/csc2master`), and raw Gaia DR4 `EpochAstrometryGoldenSample` data reveal a **major missed high-energy counterpart** that directly challenges classifying `Gaia-BHOI-072` as a benign dusty post-AGB + main-sequence BH impostor:

1. **Sub-Arcsecond Chandra Hard X-Ray Counterpart (`2CXO J173707.2-282323` = `CXOGBS J173707.2-282323` = `CX187`):**
   - Detected in the **Chandra Galactic Bulge Survey** (`Jonker et al. 2011, ApJS 194, 18`; `Jonker et al. 2014, ApJS 210, 18`: `12` ACIS-I counts, `ObsID 10015`) and directly matched to `IRAS 17339-2821` in `Wevers et al. (2016, MNRAS 458, 4530)` at an offset of **`0.43"`** (inside Chandra's `1.34" × 1.06"` 95% error ellipse, optical counterpart likelihood **`L = 2,110.5`**, with **no other Gaia source within `2.85"`**).
   - **Hard `2–7 keV` Spectrum & Luminosity (`CSC 2.0`):** Broad-band (`0.5–7.0 keV`) `Flux_b = 4.575 × 10⁻¹⁴` (`[2.17, 6.98] × 10⁻¹⁴`, `F_avg,b = 6.249 × 10⁻¹⁴ erg s⁻¹ cm⁻²`), with **`77.7%` in the hard `2.0–7.0 keV` band** (`Flux_h = 3.557 × 10⁻¹⁴`, `Flux_m = 1.624 × 10⁻¹⁴`, **`Flux_s = 0.00`**, `HR_hs = +0.999`, `HR_ms = +0.999`).
   - At `ELG-52`'s exact Gaia DR4 distance `d = 3.945 kpc`, this corresponds to **`L_X,obs = 0.85–1.16 × 10³² erg s⁻¹`** (`L_X,2-7 keV = 6.62 × 10³¹ erg s⁻¹`), and an **unabsorbed `L_X ~ 1.5–2.5 × 10³² erg s⁻¹`** after accounting for the high Galactic extinction (`A_G = 4.17 mag`, `N_H,Gal = 6.13 × 10²¹ cm⁻²`).
2. **Raw Gaia DR4 `EpochAstrometryGoldenSample` Orbit Verified:** Direct refitting of 52 raw Gaia DR4 transits (`456` good AL CCD observations) collapses the 5-parameter single-star `χ²` from `8,003.7` to `254.1` at `P = 1,466.4 d` (**`Δχ² = 7,749.6`**, recovering `a_0 = 0.822 mas`, `i = 22.6°`), confirming the orbital wobble is astrometrically real.
3. **Additional Missed Literature:** `IRAS 17339-2821` is also cataloged as `TOI 2457` (`lc-pri = G`, `col-pri = 2-a`) in Karambelkar et al. (2024, PASP 136, 084201) and as a Gaia DR3 LPV (`2023A&A...674A..15L`).

## Astrophysical Implication

Ordinary dusty post-AGB / RV Tauri binaries with non-compact A/F main-sequence companions (like `Gaia-BHOI-085 = FY Car`, which is X-ray undetected) do not emit `~10³² erg s⁻¹` of hard (`2–7 keV`) X-rays. Pairing `Gaia-BHOI-072`'s verified `1,466.4 d` astrometric orbit (`M_2,astro = 3.03 [2.33, 4.02] M_☉`, `i = 23.5°`) and dusty evolved donor (`L_IR/L_* = 1.02`) with **`0.43"` hard Chandra emission (`CX187`)** strongly elevates `Gaia-BHOI-072` as a candidate **Symbiotic X-Ray Binary (SyXB — wind-accreting neutron star or quiescent black hole)** or **hard-X-ray δ-type symbiotic white dwarf**. Optical/NIR spectroscopy testing for symbiotic emission (`He II 4686`, `Hα`, `[O III]`) and multi-epoch RVs are required before dismissing `Gaia-BHOI-072` as a BH impostor.
