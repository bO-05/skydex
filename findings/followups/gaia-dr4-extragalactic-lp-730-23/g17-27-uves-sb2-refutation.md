---
parent: gaia-dr4-extragalactic-lp-730-23
id: g17-27-uves-sb2-refutation
title: 'VLT/UVES spectra refute G 17-27 as a q=0.98 SB2 twin and expose a Gaia RVS 26 km/s blind spot'
kind: correction
author: "Joel Kronander (@JoelKronander)"
date: "2026-12-16"
summary: >-
  Two archival R=107,200 VLT/UVES spectra refute G 17-27 (Gaia-ASOI-04471) as a q=0.982, f=0.902 SB2
  twin whose lines swap across 0.565 orbits, exposing a Gaia RVS <26 km/s blended-SB2 blind spot.
images:
  figure: findings/followups/gaia-dr4-extragalactic-lp-730-23/assets/g17-27-uves-sb2-refutation/figure.webp
  figure_caption: >-
    R=107,200 VLT/UVES SB2 refutation of G 17-27 and Gaia RVS blind-spot proof: (A–B) double-lined atomic
    profiles swapping across 0.565 orbits (q=0.982, f=0.902), (C) collapse to −0.20 km/s when convolved to
    Gaia RVS resolution, and (D) twin velocity splittings placing 4/6 parent candidates inside the RVS blind spot.
reproduce:
  command: python3 findings/followups/gaia-dr4-extragalactic-lp-730-23/code/g17-27-uves-sb2-refutation/verify_offline.py
  files:
    - path: findings/followups/gaia-dr4-extragalactic-lp-730-23/code/g17-27-uves-sb2-refutation/verify_offline.py
      label: Zero-network verifier for UVES 2-Gaussian SB2 swap, RVS convolution, and blind-spot table
    - path: findings/followups/gaia-dr4-extragalactic-lp-730-23/code/g17-27-uves-sb2-refutation/audit_data.json
      label: Derived 8-line stacked UVES and RVS-convolved profiles plus 6-star blind-spot parameters
  data_inputs: >-
    ESO Phase 3 VLT/UVES spectra of G 17-27 (083.D-0638(B), April & August 2009, R=107,200);
    ESO/CADC archive sweep across all 6 parent hosts; ESA Gaia DR4 TAP.
evidence:
  - label: Review status
    value: AI-assisted archival analysis (not yet independently peer-reviewed)
  - label: Direct SB2 swap
    value: 8 sharp lines split cleanly (1G→2G Δχ² = 378 & 926); primary swaps +165.2 → +155.4 km/s over 0.565 P
  - label: Twin parameters
    value: q = 0.982 ± 0.029, flux ratio f = 0.902 → predicted a_phot = 0.17–0.18 mas (matches Gaia 0.197 mas)
  - label: Gaia RVS blind spot
    value: Convolved to RVS (FWHM 26 km/s), the 20 km/s swap collapses to −0.20 km/s; affects 4/6 parent candidates
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Two archival R = 107,200 VLT/UVES spectra refute the halo brown-dwarf candidate G 17-27 (Gaia-ASOI-04471) as a double-lined (SB2) near-equal-mass M-subdwarf twin (q = 0.982 ± 0.029, flux ratio f = 0.902) whose lines swap across half an orbital cycle. Convolving these spectra to Gaia RVS resolution (FWHM ≈ 26 km/s) collapses the 20 km/s twin swap into a −0.20 km/s shift, exposing a fundamental blended-SB2 blind spot affecting four of the six candidates in the parent batch.

## Plain language

Two nearly identical stars orbiting closely together can tug their combined center of light by almost nothing—mimicking the tiny astrometric wobble of a brown dwarf or giant planet—while blurring into a single unmoving spectral line at Gaia's modest spectroscopic resolution. Much sharper archival spectra from the Very Large Telescope cleanly split G 17-27's absorption lines into twin stars trading places over half an orbit, proving it is a binary star and showing why several sister candidates require similar high-resolution checks.

## Introduction

Following Joshua Wolk's discovery of archival VLT/UVES spectra for G 17-27 (`Gaia-ASOI-04471`), we tested whether this flagged 15 M_Jup halo brown-dwarf candidate is instead a photocenter-canceling equal-mass binary.

## Methods

We barycentrically and telluric-corrected both public ESO Phase 3 R = 107,200 VLT/UVES red-arm spectra of G 17-27 (April and August 2009, separated by 137.8 d = 0.565 of the 244.1 d Gaia orbit) and fitted single- vs. double-Gaussian profiles to an eight-line stack of isolated atomic lines. We convolved those exact UVES stacks to Gaia RVS resolution (R = 11,500, FWHM = 26 km/s) to test whether RVS could detect the binary. Finally, we calculated predicted twin velocity splittings (`K₁ + K₂`) across all six candidates in the parent batch and searched ESO and CADC archives for additional high-resolution spectra.

## Results

All eight atomic lines split cleanly into two nearly equal stars (1G→2G Δχ² = 378 and 926), with the deeper primary swapping from +165.2 to +155.4 km/s and the secondary from +155.4 to +165.5 km/s, giving **q = 0.982 ± 0.029**, **f = 0.902**, and **γ = +160.4 km/s**. This near-exact mass–flux cancellation predicts **a_phot = 0.17–0.18 mas**, matching Gaia DR4's 0.197 mas wobble without any dark substellar companion. Convolving the UVES spectra to Gaia RVS resolution collapses the 20 km/s swap into one line shifting by only **−0.20 km/s**, placing **4 of 6 parent candidates** (G 17-27, LP 730-23, LP 888-25, LP 576-37) plus ASOI-05725 inside the `K₁ + K₂ < 26 km/s` blended-SB2 blind spot.

## Discussion & Conclusion

While two epochs alone cannot rule out an inner equal-mass binary orbited by a 244 d tertiary, G 17-27 is definitively refuted as a single-star halo brown-dwarf host, and no public high-resolution spectra exist in ESO or CADC archives for the other five parent targets. Confirming the remaining candidates requires 1–2 epochs of R ≥ 40,000 spectroscopy near quadrature to resolve or rule out 10–19 km/s double-lined twins.
