---
parent: gaia-dr4-accreted-halo-ctoi-census
id: ctoi-tess-asteroid-straylight-refutation
title: 'Raw TESS TPFs & JPL Horizons refute all 3 single-transit CTOIs as stray light and passing asteroids'
kind: correction
author: "Joel Kronander (@JoelKronander)"
date: "2026-12-16"
summary: >-
  Raw TESS light curves, 2-min TPFs, and TESS-centric JPL Horizons ephemerides refute all 3 single-transit
  CTOIs: CTOI-233190203.01 is flagged stray light, while CTOI-434307868.01 and CTOI-62632191.01 are
  background-mask asteroids (7811) Zhaojiuzhang and (445) Edna.
images:
  figure: findings/followups/gaia-dr4-accreted-halo-ctoi-census/assets/ctoi-tess-asteroid-straylight-refutation/figure.webp
  figure_caption: >-
    Raw TESS background and TPF audit for the three single-transit CTOIs: (A) Sector 15 straylight flood
    in CTOI-233190203.01; (B–C) SPOC dips mirroring background spikes that vanish under asteroid-free
    background subtraction, with 11×11 unsubtracted TPF SNR maps matching JPL Horizons tracks for
    (7811) Zhaojiuzhang and (445) Edna.
reproduce:
  command: python3 findings/followups/gaia-dr4-accreted-halo-ctoi-census/code/ctoi-tess-asteroid-straylight-refutation/verify_offline.py
  files:
    - path: findings/followups/gaia-dr4-accreted-halo-ctoi-census/code/ctoi-tess-asteroid-straylight-refutation/verify_offline.py
      label: Zero-network verifier for straylight, clean-background re-extraction, and Horizons asteroid tracks
    - path: findings/followups/gaia-dr4-accreted-halo-ctoi-census/code/ctoi-tess-asteroid-straylight-refutation/audit_data.json
      label: Derived 11×11 TPF difference/SNR maps, aperture masks, light curves, and Horizons tracks
  data_inputs: >-
    Public MAST TESS light curves and 2-min TPFs (TIC 233190203 S15, TIC 434307868 S33, TIC 62632191 S35);
    JPL Horizons TESS-centric (@-95) ephemerides; ESA Gaia DR4 TAP.
evidence:
  - label: Review status
    value: AI-assisted archival analysis (not yet independently peer-reviewed)
  - label: CTOI-233190203.01 (S15)
    value: 14/14 in-transit TESS-SPOC cadences QUALITY=4096 (STRAYLIGHT, 6× BKG surge); QLP sector BKG peak
  - label: CTOI-434307868.01 (S33)
    value: Main-belt asteroid (7811) Zhaojiuzhang (+14.7σ on BKG mask; 0/6 target px dim; clean BKG erases dip)
  - label: CTOI-62632191.01 (S35)
    value: Main-belt asteroid (445) Edna (+60.1σ on BKG mask; 0/4 target px dim; clean BKG erases dip)
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Raw TESS light curves, 2-minute Target Pixel Files, and TESS-centric JPL Horizons ephemerides refute all three highlighted single-transit CTOIs in `gaia-dr4-accreted-halo-ctoi-census` as background-subtraction artifacts rather than astrophysical transits. CTOI-233190203.01 falls entirely inside flagged Earth/Moon stray light, while CTOI-434307868.01 and CTOI-62632191.01 are produced by main-belt asteroids (7811) Zhaojiuzhang and (445) Edna crossing the SPOC background masks.

## Plain language

Space telescopes like TESS measure the sky brightness around a star and subtract it out; when scattered sunlight or a passing asteroid suddenly brightens those background pixels, over-subtracting the background creates a fake dip that looks just like a transiting planet. Inspecting the raw TESS pixel movies and asteroid orbits shows that all three single-transit planet candidates in this halo survey were created by Earth/Moon stray light or two known main-belt asteroids photobombing the background.

## Introduction

Single-transit TESS candidates around metal-poor halo stars require raw pixel-level background and Solar System moving-body checks before they can be attributed to long-period planets.

## Methods

We examined raw MAST TESS-SPOC, SPOC 2-minute, and QLP light curves (`QUALITY`, `SAP_BKG`) alongside unsubtracted (`FLUX + FLUX_BKG`) 11×11 Target Pixel File difference images for CTOI-233190203.01 (S15), CTOI-434307868.01 (S33), and CTOI-62632191.01 (S35). For both SPOC events we tracked moving excess light across three time slices, queried TESS-centric (`@-95`) JPL Horizons ephemerides, and re-extracted light curves using asteroid-free background pixels (`r ≥ 7`). We also checked Gaia DR4 metallicity for the remaining candidate CTOI-272575113.01.

## Results

In CTOI-233190203.01, **14/14 in-transit TESS-SPOC cadences** carry `QUALITY = 4096` (`STRAYLIGHT`, 6× background surge, zero finite PDCSAP), while unmasked QLP `SAP_BKG` reaches its entire-sector maximum during the dip. In CTOI-434307868.01 and CTOI-62632191.01, **0/6 and 0/4 target pixels dim** while moving point sources cross the SPOC background masks (**+14.7σ** and **+60.1σ**), matching TESS-centric JPL Horizons tracks for **(7811) Zhaojiuzhang** (V = 16.7, 0.17–0.37 px match) and **(445) Edna** (V = 14.5, 0.30–0.31 px match). Re-extracting both light curves with asteroid-free background pixels completely eliminates both dips, leaving slight brightening from the asteroids' PSF wings.

## Discussion & Conclusion

With all three pre-existing single-transit CTOIs refuted as background artifacts—and Gaia DR4 confirming Splash-like metallicity (`[M/H] ≈ −0.3` to `−0.5`) for CTOI-272575113.01—the parent census's 11,473-star kinematic sample and `TOI-324.01` eclipsing-binary confirmation remain intact while the transiting accreted-halo planet tally stands at zero. Checking `SAP_BKG`, `QUALITY` flags, and passing asteroids on unsubtracted TPFs is essential whenever vetting single-transit TESS dips.
