---
parent: hip-54639-wolf-365
id: gemini-north-speckle-2025
title: "Preliminary Gemini North speckle signal near 0.2″ on Wolf 365"
kind: follow-up
author: "Joel K (@JoelKronander)"
date: "2026-12-16"
summary: >-
  Archival Gemini North ‘Alopeke 832 nm speckle sequences from Feb 2025 show a repeatable peak near ~0.2″
  absent in reference stars, while 562 nm data are inconclusive; calibrated reduction and a second epoch are needed.
evidence:
  - label: "Data checked"
    value: "Gemini North ‘Alopeke (GN-2025A-Q-311, 18 Feb 2025, 6 red/blue sequences)"
  - label: "832 nm peak"
    value: "19.5–20.2 px (~0.19″–0.21″) in all 6 sequences; score 0.82 vs 0.07–0.26 in refs"
  - label: "562 nm check"
    value: "Inconclusive (1/6 sequences near predicted offset; corrected score 0.09)"
images:
  figure: "findings/followups/hip-54639-wolf-365/assets/gemini-north-speckle-2025/speckle.webp"
  figure_caption: >-
    Uncalibrated 832 nm fringe-response maps in detector coordinates across the six sequences; circles mark
    the repeatable mirror-symmetric offset pair near 20 pixels (~0.2″).
reproduce:
  command: "python3 findings/followups/hip-54639-wolf-365/code/gemini-north-speckle-2025/check.py"
  files:
    - path: "findings/followups/hip-54639-wolf-365/code/gemini-north-speckle-2025/check.py"
      label: "Verify derived table or refit original Gemini FITS cubes"
    - path: "findings/followups/hip-54639-wolf-365/code/gemini-north-speckle-2025/peaks.csv"
      label: "Detector offsets, reference comparisons, and wavelength checks"
  data_inputs: >-
    Public CADC Gemini North ‘Alopeke FITS cubes N20250218A0254–N20250218A0261 (r/b; PI Z. Hartman,
    GN-2025A-Q-311; reference programs GN-2025A-DD-101 and GN-2025A-Q-206).
---

*AI-assisted archival analysis (not yet independently peer-reviewed).*

## Abstract

Archival Gemini North ‘Alopeke speckle observations of Wolf 365 from 18 February 2025 show a repeatable 832 nm fringe peak near ~0.2″ across all six sequences that is absent in bracketing reference stars. Simultaneous 562 nm sequences are inconclusive, providing preliminary independent support for a close companion pending calibrated reduction and a second epoch.

## Plain language

High-speed "speckle" snapshots of Wolf 365 from the Gemini North telescope in Hawaii show a consistent ripple in red light pointing to a faint companion roughly 0.2 arcseconds away—an independent clue matching Gaia's curved path. Because the bluer images are inconclusive and only one night of data exists, a calibrated follow-up snapshot is needed to test whether the extra light moves along with Wolf 365 rather than sitting in the background.

## Introduction

Independent high-resolution imaging is needed to test whether the Gaia DR4 astrometric curvature and residual-image peak of HIP 54639 (Wolf 365) arise from a luminous close companion.

## Methods

We analyzed six pairs of public Gemini North ‘Alopeke 562 nm and 832 nm speckle cubes (1,000 × 60 ms frames each; MUGSHOTS program GN-2025A-Q-311) alongside bracketing reference stars HR 4281 and HR 4414. For each sequence we averaged frame Fourier power spectra, removed radial and low-order angular trends, and measured the peak fringe response between 5 and 32 pixels. We then mapped the red peak into the 562 nm frame using simultaneous image motion in HR 4281.

## Results

All six 832 nm sequences show their strongest off-center peak within one pixel of (−14, +14) pixels (radius **19.5–20.2 px**, or **~0.19″–0.21″** at nominal plate scales), with a combined response score of **0.987** (0.817 after reference subtraction) vs. 0.065 and 0.259 for the reference stars. In the 562 nm channel, only one of six sequences peaks within one pixel of the mapped offset and the reference-corrected combined score drops to 0.089, leaving the blue data inconclusive.

## Discussion & Conclusion

These exploratory red-channel scores strengthen the close-companion interpretation, though a persistent instrumental artifact or chance background star remains possible without the instrument team's calibrated reconstruction and sky-orientation solution. Because Wolf 365 moves ~0.77″/yr, a calibrated second epoch will cleanly test common proper motion and measure the companion's separation, position angle, and contrast.
