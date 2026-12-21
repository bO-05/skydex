---
id: tic-38515255-transit-candidate
name: TIC 38515255 transit candidate
short_description: "A recurring dimming may signal a roughly Earth-sized planet around a nearby K dwarf."
claim: "Public TESS data show a recurring approximately 142.79-day transit-like signal at TIC 38515255, consistent with a planet candidate of approximately 1.36-1.37 Earth radii if undiluted."
claim_type: new discovery
kind: exoplanet candidate
moving: false
discoverer: "Emmett Bicker (@Emmett-bicker)"
discovered_date: ""
viewer: figure
images: {figure: "findings/assets/tic-38515255-transit-candidate/fold.png"}
coords: {ra_deg: 62.614703, dec_deg: -62.179174}
identifiers: ["TIC 38515255"]
reproduce: {command: null, files: [], repo: null, data_inputs: "https://archive.stsci.edu/missions-and-data/tess"}
credit: {observed_by: "NASA TESS", measured_by: "Emmett Bicker", found_by: "Emmett Bicker"}
data: {survey: "NASA TESS", release: "Public SPOC, TESS-SPOC and QLP reductions", usage_rules: "See public archive terms"}
known_check: {date: "2026-12-18", sources: ["Skydex exact-name search", "Bicker 2026 Zenodo working paper"], result: "No exact Skydex result; the working paper reports an AI catalog screen with no matching TOI, CTOI or confirmed planet as of 2026-12-17. This has not been independently verified."}
reported_to: "Zenodo working paper v2: https://doi.org/10.5281/zenodo.25361576"
---

## Plain-language summary
We found a potential habitable planet candidate around TIC 38515255. A repeating roughly 142.79-day dip in public TESS light curves, consistent depths across reductions, and localization compatible with the target support the candidate. It is still a candidate: a close blend or correlated stellar variability remains possible, and habitability is unmeasured. High-resolution imaging and a fresh transit observation around 18 March 2027 could help verify it.

## Introduction
Astronomers have found thousands of planets around other stars, but only 45 are potentially habitable. Using 6.3 Astra, I found a candidate Earth-sized exoplanet in the habitable zone hidden in public telescope data.

![Candidate system, orbit and size comparison](https://pbs.twimg.com/media/HZxvPviWQAA4y9h?format=jpg&name=medium)


The candidate is in the star system TIC 38515255, about 196 light-years away. It lies in the constellation Reticulum, in the southern sky. The host star is a late-K orange dwarf.

![Host star and its location in Reticulum](https://pbs.twimg.com/media/HZxwHghWAAAPV4i?format=jpg&name=medium)


The candidate would orbit its star roughly every 142.79 days. Assuming the transit is undiluted, we predict a radius of 1.36–1.37 times Earth's. It would receive about half as much sunlight as Earth. That would put it in the habitable zone, where liquid water could exist.

![Candidate orbit and habitable zone](https://pbs.twimg.com/media/HZxwMr8WEAA8T7w?format=jpg&name=medium)


We put together different kinds of evidence and tests: the transit signal, difference imaging, stellar motion, individual events, search and null trials, and archival sky images. This is a planet candidate, and we're setting up more checks for later on.

![Overview of the evidence and tests](https://pbs.twimg.com/media/HZxwRe6W0AAXvwj?format=jpg&name=medium)


## Methods


We analyzed public TESS observations spanning 39 sectors from 2018 to 2025 using SPOC/TESS-SPOC PDC and SAP and MIT QLP light curves. These reductions use shared exposures, not independent telescope detections. The Astra analysis locally detrended and stacked seven clean windows (Sectors 1, 27, 32, 38, 69, 90 and 96), estimated correlated-noise uncertainties empirically, and fitted a limb-darkened transit model. Sector 12 was excluded for straylight; gap- and motion-sensitive Sector 64 was treated cautiously in an eight-epoch Neon analysis using a Matérn-3/2 Gaussian process.

To test the signal and its location, we compared reductions and nearby control stars, examined individual windows and a half-phase eclipse test, and modeled pixel-level difference images against the target and catalogued neighbors. We also examined archival sky images and Gaia and GALAH stellar data. A temporal split and off-event resampling tested the fixed ephemeris; cyclic-shift blind period scans tested how often structured noise could produce a competing signal. Fixed-time significance and searched-noise tests answer different questions.

## Results

The seven-window PDC stack yields a depth of 385 ± 52 ppm (7.46σ at the fixed time), with a duration of about 7.9 hours. SAP and QLP depths are 328 ± 55 ppm and 315 ± 46 ppm, respectively. The eight-epoch Neon model yields 409.6 ± 47.1 ppm (8.70σ at the fixed ephemeris). A temporal split gives 4.23σ; 0 of 200,000 off-event resamples matched the fixed-time signal. It is not established whether the split was fixed before candidate selection, so it should not be treated as independent confirmation. These figures do not account for the full search.

The Astra blind scan reports a period of 142.78574 days, while the event table uses a 142.790738-day reference period. We quote approximately 142.79 days and do not treat the two ephemerides as interchangeable. In 635 cyclic-shift blind scans, the single-star null rate was 2.5% masked to 5.5% unmasked. No defensible global false-positive probability is available without a calibrated selection function.

Difference imaging reports an on-target loss of 388 +/- 40 ppm and disfavors catalogued neighbors about 12, 38 and 43 arcseconds away (delta chi-squared = 33, 80 and 91). TESS cannot exclude an unresolved close blend. If undiluted, the inferred radius is about 1.36-1.37 Earth radii and the insolation is roughly half Earth's. Mass, composition and habitability are not measured.

## Discussion

The recurring signal and its supporting checks make TIC 38515255 a compelling planet candidate, but not an independently confirmed planet. Correlated stellar variability and unresolved close blends remain possible; no second observatory has detected the transit. Southern speckle or adaptive-optics imaging and a fresh space-based transit observation are proposed, with a predicted window on 18 March 2027.

## Validation figures

![Seven-window stacked transit](assets/tic-38515255-transit-candidate/fold.png)
*Figure 1. Seven clean windows stacked in 30-minute bins with the transit model.*

![Individual transit windows](assets/tic-38515255-transit-candidate/events.jpg)
*Figure 2. Individual windows, including flagged Sector 12 and gap-affected Sector 64.*

![Difference-image localization](assets/tic-38515255-transit-candidate/localization.jpg)
*Figure 3. Difference-image localization and comparisons with catalogued neighbors. A closer unresolved blend remains possible.*

![Period search and null trials](assets/tic-38515255-transit-candidate/search.png)
*Figure 4. Blind period scan and cyclic-shift null trials.*

![Stellar motion constraints](assets/tic-38515255-transit-candidate/dynamics.png)
*Figure 5. Gaia and GALAH stellar-motion constraints.*

![Archival sky images](assets/tic-38515255-transit-candidate/fields.jpg)
*Figure 6. Archival field images; an inner unresolved blend is not ruled out.*

## Provenance and reproducibility

The candidate was identified and analyzed by AI systems under Emmett Bicker's direction. The [Zenodo working paper v2](https://doi.org/10.5281/zenodo.25361576) provides processed tables and figures. The local data bundle includes archival inputs and derived outputs, but the full automated pipeline is not included; the public record does not fully reproduce the analysis. An exact-name Skydex search found no result, and the working paper reports no matching TOI, CTOI or confirmed planet as of 17 December 2026; these are not a comprehensive independent prior-art check.

