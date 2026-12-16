---
parent: hip-54639-wolf-365
id: gemini-north-speckle-2025
title: "A possible companion to Wolf 365 in archival Gemini North speckle data"
kind: follow-up
author: "Joel K (@JoelKronander)"
date: "2026-12-16"
summary: "All six 832 nm sequences from 18 February 2025 show a repeatable feature at roughly 0.2″. The blue data are inconclusive. This preliminary analysis supports a companion, but a calibrated reduction and a second epoch are needed to test common motion."
evidence:
  - label: "Gemini North ‘Alopeke"
    value: "MUGSHOTS · GN-2025A-Q-311 · one epoch"
  - label: "832 nm peak radius"
    value: "19.45–20.16 pixels across six sequences"
  - label: "562 nm check"
    value: "One of six strongest peaks near the predicted position"
images:
  figure: "findings/followups/hip-54639-wolf-365/assets/gemini-north-speckle-2025/speckle.webp"
  figure_caption: "Red-channel fringe maps in detector coordinates. Circles mark the same two offsets in each panel. A single candidate can produce both mirror peaks. The colors show an uncalibrated score on a common scale."
reproduce:
  command: "python3 findings/followups/hip-54639-wolf-365/code/gemini-north-speckle-2025/check.py"
  files:
    - path: "findings/followups/hip-54639-wolf-365/code/gemini-north-speckle-2025/check.py"
      label: "Check the table or refit the original Gemini FITS cubes"
    - path: "findings/followups/hip-54639-wolf-365/code/gemini-north-speckle-2025/peaks.csv"
      label: "Detector offsets, comparison stars, wavelength checks and reference corrections"
  data_inputs: "Public Gemini North ‘Alopeke files N20250218A0254 through N20250218A0261, each with suffix r.fits and b.fits. Source sequences 0255–0260. See CADC access below."
---

## Findings

**There is a repeatable signal in observations independent of Gaia.** Zachary Hartman’s MUGSHOTS survey observed Wolf 365 with ‘Alopeke at Gemini North on 18 February 2025. The twelve [archival science files](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT%20o.observationID%2Co.proposal_id%2Co.proposal_pi%2Co.target_name%2Co.instrument_name%2Cp.productID%2Cp.dataRelease%20FROM%20caom2.Observation%20AS%20o%20JOIN%20caom2.Plane%20AS%20p%20ON%20p.obsID%3Do.obsID%20WHERE%20o.collection%3D%27GEMINI%27%20AND%20o.observationID%20BETWEEN%20%27N20250218A0255%27%20AND%20%27N20250218A0260%27) identify Gaia DR3 3817965105665685504, the probable counterpart of Gaia DR4 3817965105666070016. The pointing agrees with the proper-motion prediction to within 0.5″. Six simultaneous pairs of 562 and 832 nm sequences span about six minutes, all at one epoch.

**Red channel, 832 nm.** In all six sequences the strongest off-center peak between 5 and 32 pixels lies within one pixel of (−14, +14) or its mirror. The peak radius spans 19.45–20.16 pixels. This range describes scatter across sequences. The first three and last three each give the same combined peak at (−13.5, +14.0) pixels. The two symmetric peaks arise because the Fourier power loses the quadrant information.

**Comparison stars.** HR 4281 and HR 4414 were observed immediately before and after Wolf 365. Their strongest peaks occur elsewhere. At (−14, +14) the response scores are 0.065 and 0.259 compared with 0.987 for Wolf 365. Subtracting the mean normalized reference pattern leaves 0.817 there. The peak persists with either reference alone and in two separate spatial frequency ranges. These stars were brighter and observed at different detector gains. The scores measure fringe response only. They cannot establish a flux ratio or detection probability.

**Blue channel, 562 nm.** Simultaneous image motion in HR 4281 maps the red peak to approximately (+14.7, +14.6) blue pixels. In an exploratory 12–32 pixel search, the strongest peak fell within one pixel of that prediction in only one of six sequences. At the predicted location the combined score fell from 0.236 to 0.089 after reference correction. I consider the blue evidence inconclusive.

## Interpretation and next test

The [published red scale](https://www2.gemini.edu/instrumentation/alopeke-zorro/capability) of 10.95 mas per pixel gives about 0.21″. The nominal FITS header scale gives about 0.19″. **Use roughly 0.2″ as a search guide.** The [run calibration](https://www2.gemini.edu/instrumentation/alopeke-zorro/calibrations) and reconstruction are needed for separation and position angle. No sky alignment with Gaia is established. The earlier Gaia residual peak at 148.5 mas was a different measurement.

The red result strengthens the close-companion interpretation. A persistent instrumental effect or an unrelated star remains possible. I have not verified the [instrument team’s reduction](https://www2.gemini.edu/instrumentation/alopeke-zorro/data-reduction). A calibrated contrast curve and a second epoch would be particularly helpful. The primary moves approximately 0.77″ per year relative to a stationary background source.

## Reproduce

The listed command summarizes the derived table with Python 3, NumPy and SciPy. To refit the raw data, install Astropy and append `--fits-dir DIR` with the 16 FITS files from the [Canadian Astronomy Data Centre](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/gemini/) in DIR. Each file contains 1,000 frames of 60 ms. The public file pattern is `https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/GEMINI/N20250218A0255r.fits`, changing the sequence number and channel as listed above.

For each sequence I averaged the Fourier power of background-subtracted frames with tapered edges, normalized the radial profile and removed broad angular modes 0, 2 and 4. The transform of the weighted residual power gives a fringe response on a half-pixel grid. Scores in the table are the dimensionless response multiplied by 100. The chosen filters, search ranges and reference corrections are exploratory.

## Credits

Independent AI-assisted analysis by Joel K. Observations from the International Gemini Observatory, operated by NSF’s NOIRLab, and the NASA ‘Alopeke/Zorro speckle team. Credit MUGSHOTS PI Zachary Hartman (GN-2025A-Q-311), the teams of GN-2025A-DD-101 and GN-2025A-Q-206 for the comparison data, and the CADC for archive access. This follow-up reports a preliminary reanalysis of their observations.
