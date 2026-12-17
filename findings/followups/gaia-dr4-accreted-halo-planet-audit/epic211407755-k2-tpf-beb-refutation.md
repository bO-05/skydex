---
parent: gaia-dr4-accreted-halo-planet-audit
id: epic211407755-k2-tpf-beb-refutation
title: 'K2 TPF difference imaging refutes EPIC 211407755.01 as a BEB on its 4.8″ neighbor'
kind: follow-up
author: "Joel Kronander (@JoelKronander)"
date: "2026-12-16"
summary: >-
  K2 C5/C16/C18 Target Pixel File difference images localize all five transits of EPIC 211407755.01 onto
  the unrelated 4.8″ thin-disk neighbor Gaia DR4 598958581274116608 (13.5σ combined; 180° roll-flip verified).
images:
  figure: findings/followups/gaia-dr4-accreted-halo-planet-audit/assets/epic211407755-k2-tpf-beb-refutation/figure.webp
  figure_caption: >-
    K2 Campaigns 5, 16 (180° rolled), and 18 cubic-roll difference images for EPIC 211407755.01. Top: out-of-transit
    flux with target, 4.8″ neighbor, measured transit centroid, and on-target synthetic injection control;
    bottom: difference-image SNR maps peaking on the neighbor pixels in all three campaigns.
reproduce:
  command: python3 findings/followups/gaia-dr4-accreted-halo-planet-audit/code/epic211407755-k2-tpf-beb-refutation/verify_offline.py
  files:
    - path: findings/followups/gaia-dr4-accreted-halo-planet-audit/code/epic211407755-k2-tpf-beb-refutation/verify_offline.py
      label: Zero-network verifier for C5/C16/C18 centroids, roll-flip alignment, and undiluted neighbor depth
    - path: findings/followups/gaia-dr4-accreted-halo-planet-audit/code/epic211407755-k2-tpf-beb-refutation/tpf_diff_audit.json
      label: Derived 5×5 K2 C5/C16/C18 pixel maps, Gaia DR4 properties, and injection/null controls
  data_inputs: >-
    Public MAST K2 Target Pixel Files (C5, C16, C18 for EPIC 211407755) and ESA Gaia DR4 TAP
    (598958585569477120 and 598958581274116608).
evidence:
  - label: Review status
    value: AI-assisted archival analysis (not yet independently peer-reviewed)
  - label: Off-target shift
    value: 2.8″–4.2″ toward the 4.8″ neighbor across C5, C16, and C18 (13.5σ combined; cos = 0.998–1.000)
  - label: 180° roll-flip check
    value: Row offset flips sign (+0.14/+0.18 px in C5/C18 → −0.15 px in C16), matching neighbor WCS
  - label: Contaminant nature
    value: Unrelated d ≈ 953 pc thin-disk K/M dwarf (Gaia DR4 598958581274116608); undiluted eclipse ~6.5%–11%
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Pixel-level difference imaging across all three K2 Target Pixel Files (Campaigns 5, 16, and 18) localizes the 36.085 d transit signal of EPIC 211407755.01 onto the unrelated 4.8″ WSW background star Gaia DR4 598958581274116608 at 13.5σ combined significance. The centroid offset reverses sign identically during K2's 180° spacecraft roll flip in Campaign 16, refuting EPIC 211407755.01 as an accreted-halo planet and completing a 4-for-4 refutation of the Sun et al. (2026) candidates.

## Plain language

When a space telescope's pixels blend two nearby stars together, an eclipsing pair of background stars can imitate a small planet crossing the brighter star. By mapping exactly which pixels dim during all five transits of EPIC 211407755.01—including after Kepler rotated upside down between campaigns—we show that the dip actually happens on a fainter unrelated Milky Way star 4.8 arcseconds away, not on the ancient halo star.

## Introduction

Joshua Wolk's Gaia DR4 audit cleared EPIC 211407755 of a spurious radial-velocity flag but highlighted its 4.8″ neighbor (Gaia DR4 598958581274116608, G = 17.91) as the main unresolved false-positive risk for the Sun et al. (2026) candidate EPIC 211407755.01.

## Methods

We analyzed raw MAST K2 Target Pixel Files across all three campaigns covering all five transits (C5, C16, and C18), fitting a cubic spacecraft-roll plus linear-time model per pixel to out-of-transit cadences before stacking in-transit difference images. We compared the measured difference centroids against the Gaia DR4 vector to the 4.8″ neighbor in both normal (C5/C18) and 180°-rolled (C16) orientations. We validated the procedure with synthetic on-target PSF transit injections and 35 shifted-epoch out-of-transit null tests.

## Results

Every campaign places the transit directly on the neighbor pixels (**+30.1σ** in C5, **+16.4σ** in C16, **+10.7σ** in C18 vs. −0.8σ to +4.4σ on the target pixel), shifting the centroid by **2.8″–4.2″** (**13.5σ combined**, vector cosine **0.998–1.000**). During C16's 180° roll flip, the measured row offset reverses sign identically to the neighbor's sky vector (+0.14/+0.18 px → −0.15 px), whereas all three synthetic on-target injections cleanly recover EPIC 211407755. Accounting for the ΔG = 3.50 mag dilution, the signal corresponds to a **~6.5%–8.9% mean (~11% peak) eclipse** on the unrelated d ≈ 953 pc thin-disk K/M dwarf Gaia DR4 598958581274116608.

## Discussion & Conclusion

This pixel-level localization refutes EPIC 211407755.01 as a background eclipsing binary, leaving zero surviving transiting halo planets among the four Sun et al. (2026) candidates. Seeing-limited ground-based photometry resolving the 4.8″ pair during one predicted 36.085 d eclipse (`T₀ = 2457160.243 BJD`) can directly record the ~10% dip on the neighbor alone.
