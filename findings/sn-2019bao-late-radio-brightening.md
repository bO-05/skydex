---
id: sn-2019bao-late-radio-brightening
name: Candidate late radio brightening at the position of SN 2019bao
short_description: "Candidate late radio brightening at SN 2019bao: VLASS 3 GHz detection by 6.8 yr; sustained rise seen by ASKAP VAST"
claim: >-
  Candidate late radio brightening at the position of SN 2019bao is evident in a VLASS 3 GHz detection by 6.77 yr after
  the ZTF report (3.866 ± 0.151 mJy/beam on 2025-12-04) and an independent, sustained ASKAP VAST rise at 887.5 MHz (2026
  April, July and September mean 1.388 ± 0.131 mJy/beam against a 2023-2025 baseline of 0.326 ± 0.126 mJy/beam).
claim_type: new discovery
kind: radio-brightening-candidate
moving: false
known_host: true
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-15"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 120
  survey: legacy
  blink_surveys: ["ps1", "legacy"]
  scale_label: '30" (~7.3 kpc)'
  figure: null
  figure_caption: null

coords:
  ra_deg: 157.3271667
  dec_deg: 6.1227222
  epoch_mjd: null

identifiers:
  - SN 2019bao
  - ZTF19aaknate

summary_rows:
  - label: VLASS 3 GHz, 2025-12-04
    value: "3.866 ± 0.151 mJy/beam (25.6σ formal)"
    dim: "pixel value at our search position; epoch-flux estimate 3.50 ± 0.15; unresolved"
  - label: VLASS 3 GHz, earlier epochs
    value: "undetected: −0.003, −0.215, 0.497 mJy/beam"
    dim: "2017-11 (before the SN), 2020-08, 2023-01 (2.18σ); onset unknown"
  - label: ASKAP VAST 887.5 MHz, 2026 level
    value: "1.388 ± 0.131 mJy/beam"
    dim: "April, July, September 2026 mean (May excluded); 1.06 ± 0.18 above the 2023-2025 baseline (5.85σ formal)"
  - label: ASKAP VAST, 2026-05-28
    value: "2.600 ± 0.195 mJy/beam"
    dim: "5.3σ above the April/July mean; median field-source peak ratio 0.974 that epoch; cause unresolved"
  - label: ASKAP EMU 943.5 MHz, 2026-01-20/21
    value: "0.789 ± 0.054 and 0.761 ± 0.049 mJy/beam"
    dim: "two images one day apart; they agree (0.38σ)"
  - label: Apparent two-point index, 0.94-3 GHz
    value: "+1.29 to +1.37 (± 0.07)"
    dim: "47 d apart, unequal beams; possible variability at 0.9 GHz weakens any two-point inference"
  - label: Published early limits (2019)
    value: "< 0.21, < 0.092, < 0.093, < 0.261 mJy"
    dim: "AMI-LA 15.5 GHz, days 9/16/40/187 (Sfaradi et al. 2025, Table 2)"
  - label: Host offset
    value: "49.0″ (11.9 kpc projected) from the UGC 5687 centre"
    dim: "outer disk; host flagged AG? in SIMBAD; centre ≤ 0.397 mJy/beam in all four VLASS epochs"

viewer_data:
  export_pill: "Candidate late radio brightening at SN 2019bao: VLASS 3 GHz by 6.8 yr; sustained ASKAP VAST rise"
  plot:
    mode: timeseries
    title: "SN 2019bao position (Type IIb, UGC 5687): radio values at the position"
    x_label: Year
    y_label: Value at the SN position (mJy/beam)
    invert_y: false
    x_min: 2017.5
    x_max: 2026.9
    y_min: -0.6
    y_max: 4.4
    y_ref: 0
    annotations:
      - x: 2025.925
        y: 4.15
        text: "VLASS 3 GHz 3.866 mJy/beam (2025-12-04)"
        align: right
      - x: 2026.404
        y: 2.95
        text: "VAST 2026-05-28: 5.3σ above the April/July mean (cause unresolved)"
        align: right
      - x: 2019.3
        y: 1.2
        text: "2019, days 9-187: AMI-LA 15.5 GHz 3σ limits 0.092-0.261 mJy (Sfaradi et al. 2025)"
        align: left
    series:
      - label: VLASS 3 GHz (Quick Look, value at position)
        color: "#257de0"
        style: points
        points:
          - [2017.903, -0.003, 0.13]
          - [2020.602, -0.215, 0.156]
          - [2023.064, 0.497, 0.228]
          - [2025.925, 3.866, 0.151]
      - label: ASKAP VAST 887.5 MHz (measured epochs except 2026-05-28)
        color: "#f47230"
        style: line+points
        points:
          - [2023.508, 0.206, 0.190]
          - [2024.695, 0.434, 0.198]
          - [2025.179, 0.385, 0.315]
          - [2025.492, 0.737, 0.212]
          - [2025.725, 1.088, 0.233]
          - [2025.881, 0.773, 0.210]
          - [2026.053, 0.606, 0.254]
          - [2026.251, 1.266, 0.255]
          - [2026.563, 1.274, 0.207]
          - [2026.733, 1.623, 0.227]
      - label: ASKAP VAST 2026-05-28 (excursion, cause unresolved)
        color: "#b5412a"
        style: points
        points:
          - [2026.404, 2.600, 0.195]
      - label: ASKAP EMU 943.5 MHz
        color: "#00b894"
        style: points
        points:
          - [2026.053, 0.789, 0.054]
          - [2026.056, 0.761, 0.049]

reproduce:
  command: python3 -I findings/code/sn-2019bao-late-radio-brightening/verify.py
  files:
    - path: findings/code/sn-2019bao-late-radio-brightening/verify.py
      label: Standard-library script that recomputes selected numbers (S/N, baseline, sustained rise, May excursion, flux-scale check, index, distances, luminosities, sensitivity sizes, inventory counts)
    - path: findings/code/sn-2019bao-late-radio-brightening/radio_lightcurve.csv
      label: VLASS and ASKAP values at the position, rms, beams, CASDA cube ids, cutout hash prefixes and the role of each epoch
    - path: findings/code/sn-2019bao-late-radio-brightening/askap_new_epochs_2026-12-15.csv
      label: The five ASKAP images attempted in the second CASDA session (four measured, one access denied)
    - path: findings/code/sn-2019bao-late-radio-brightening/field_sources_15arcmin.json
      label: Field-source peaks (offsets only) in 15′ cutouts of five 2026 VAST epochs, for the flux-scale check
    - path: findings/code/sn-2019bao-late-radio-brightening/flux_scale_and_lc.py
      label: Standalone flux-scale and light-curve check (standard library; takes the JSON path as its argument)
    - path: findings/code/sn-2019bao-late-radio-brightening/vlass_alt_reductions.csv
      label: Other VLASS reductions (search pipeline, logged epoch-flux estimate, 3x3 maximum, Gaussian fits)
    - path: findings/code/sn-2019bao-late-radio-brightening/askap_image_inventory.csv
      label: All 45 ASKAP images listed at the position in CASDA, with what was done with each
    - path: findings/code/sn-2019bao-late-radio-brightening/vlass_nucleus.csv
      label: VLASS values at the UGC 5687 centre
    - path: findings/code/sn-2019bao-late-radio-brightening/early_limits_sfaradi2025.csv
      label: Published early AMI-LA 15.5 GHz upper limits, copied from Sfaradi et al. 2025 Table 2
    - path: findings/code/sn-2019bao-late-radio-brightening/sfaradi2025_table1_sn2019bao.csv
      label: The SN2019BAO row of Sfaradi et al. 2025 Table 1 (explosion date that sets the origin of their Table 2 days)
    - path: findings/code/sn-2019bao-late-radio-brightening/positions.csv
      label: SN, search and host-centre positions and nearby catalogued objects (SIMBAD, NED)
    - path: findings/code/sn-2019bao-late-radio-brightening/known_check_2026-12-15.json
      label: Literature, catalogue and Skydex lookups with query strings, counts, controls, errors and review scope
  repo: null
  data_inputs: >-
    VLASS Quick Look images, tile T12t16.J103009+063000, epochs 1.1/2.1/3.1/4.1 (CADC). ASKAP VAST and EMU image cutouts
    from CASDA (measured 2026-12-15): VAST cubes 159305, 410025, 468050, 499716, 526523, 553129, 585762, 609406, 620163,
    638383, 648909; EMU cubes 586889, 588601. No pixels are redistributed.

credit:
  observed_by: >-
    NRAO Karl G. Jansky Very Large Array Sky Survey (VLASS; Quick Look images served by CADC); CSIRO ASKAP
    (VAST and EMU surveys; image cutouts from CASDA, measured 2026-12-15). Early 15.5 GHz limits: AMI-LA (Sfaradi et al.
    2025). Optical discovery and classification: ZTF (discovery report 2019-02-25, classification 2019-03-05) and
    Padova-Asiago (classification 2019-03-03; redshift from ATel 12546 via SIMBAD). Positions: SIMBAD and NED.
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"

data:
  survey: "VLASS Quick Look (3 GHz); ASKAP VAST (887.5 MHz) and EMU (943.5 MHz)"
  release: >-
    VLASS epochs 1.1-4.1 Quick Look images (NRAO; CADC). ASKAP VAST and EMU images from the CSIRO ASKAP Science Data
    Archive (CASDA). ASKAP is part of the Australia Telescope National Facility, managed by CSIRO; the Murchison
    Radio-astronomy Observatory sits on Wajarri Yamaji Country. NRAO is a facility of the U.S. National Science Foundation
    operated under cooperative agreement by Associated Universities, Inc.
  usage_rules: >-
    Public archival data. This entry carries only our own forced measurements (numbers, field-source offsets and file hash
    prefixes), not survey pixels; the left panel uses Skydex's live optical cutout. Third-party values (AMI-LA limits from
    Sfaradi et al. 2025; positions and redshift from SIMBAD and NED) are quoted with attribution. VLASS Quick Look images
    are preliminary products; we adopt a 10% flux-scale systematic for them.

known_check:
  date: "2026-12-15"
  sources:
    - "NASA ADS (read-only, 21:16 UTC): full:\"2019bao\" 5 (ZTF discovery report, ZTF and Padova-Asiago classification reports, Fremling et al. 2026 HST sample, one unrelated); full:\"2019bao\" AND radio 1 (Fremling et al. 2026, no radio data); full:\"ZTF19aaknate\" 2; full:(VLASS OR ASKAP OR VAST OR EMU) AND full:\"2019bao\" 1 (Fremling et al. 2026). Control full:\"SN 2014C\" AND radio 167."
    - "ADS ERRORS: object:\"SN 2019bao\" and object:\"UGC 5687\" returned HTTP 400 (17:06 and 21:39 UTC), and so did the control object:\"SN 2014C\"; this path tested nothing."
    - "ADS host searches: full-text \"UGC 5687\" 831 and with radio 511 are INCONCLUSIVE (loose token matching, not reviewed); abs:\"UGC 5687\" 38, partially reviewed by title; none of the reviewed titles concerns a transient; coordinate tokens 0."
    - "ADS full text did not return Sfaradi et al. 2025 (2025ApJ...979..189S), whose SN2019BAO rows appear only in its machine-readable Table 1 and 2 files. It was found through SIMBAD's bibcode list and those rows were read directly."
    - "arXiv API (metadata only, by name): 2019bao 0, ZTF19aaknate 0, \"UGC 5687\" 0. Control \"SN 2014C\" 24."
    - "OpenAlex: ERROR (HTTP 429, keyless daily budget exhausted) for all queries including the control; not a non-match."
    - "Zenodo API (metadata, by name): 2019bao 0, ZTF19aaknate 0, \"UGC 5687\" 0. Control \"SN 2014C\" 3."
    - "SIMBAD (CfA mirror TAP): 10″ cone SN 2019bao only; 60″ cone adds UGC 5687 (Z 37-49, otype AG?) at 49.0″. SN 2019bao bibcodes (7): 2019ATel12546, 2020RNAAS...4..243T, 2021MNRAS.501.5797B, 2023MNRAS.520..684G, 2023MNRAS.520.4356N, 2025ApJ...979..189S, 2025A&A...702A.128G. Sfaradi et al. 2025 was read for its SN 2019bao rows (early limits only); the other six were screened by title only. Control ident SN 2014C recovered."
    - "NED TAP: 10″ cone SN 2019bao only; 60″ cone 22 objects, none typed as a radio source. Control cone on SN 2014C recovered."
    - "TNS object page 2019bao: SN IIb, z 0.01188, host UGC05687, discovered 2019-02-24 (ZTF); no radio comment. Control page 2014C recovered."
    - "VSX (VizieR): 0 within 30″ (not a star; run for completeness); control RR Lyr recovered. Gaia DR4 NSS and ExoFOP-TESS: not applicable."
    - "Skydex: merged findings 0 hits by name or position; open PRs 197 scanned (650 finding files), 0 hits, 0 errors; closed unmerged PRs 80 scanned, 0 hits for SN 2019bao."
    - "Web search (SN 2019bao radio; 2019bao VLASS/ASKAP/rebrightening; ZTF19aaknate): no radio report of SN 2019bao among the results returned. GitHub code search, by name: 2019bao 132, ZTF19aaknate 66 (first page reviewed only: catalogues, spectra, templates, observing plans); 2019bao VLASS 0; 2019bao ASKAP 0; 2019bao radio 6 (all inspected; none reports radio from SN 2019bao)."
    - "Gaps: Rose et al. 2024 (VAST pilot late-time supernovae): arXiv text does not name SN 2019bao, but its machine-readable supplement was not checked. Sanchez Fleming 2026 AAS abstract (ZTF Bright Transient Survey x VLASS epochs 1-3): names no SN 2019bao, but its object list is unpublished, and its window predates the 3 GHz detection here."
  result: >-
    SN 2019bao is a catalogued Type IIb supernova. The only published radio data we found are early AMI-LA 15.5 GHz
    upper limits at days 9-187 (Sfaradi et al. 2025). In these sources, with these queries, on 2026-12-15, we found no
    public report of radio emission from SN 2019bao and no report of the 2025-2026 brightening. Two lookup paths failed
    (ADS object: and OpenAlex), and two gaps remain (Rose et al. 2024 supplement; the Sanchez Fleming object list).

reported_to: "not yet"
---

## Evidence

**Caveats first.**
- **What is claimed.** A radio source at the position of SN 2019bao that brightened late. Whether the emission comes from the supernova, and what powers it, is not established; see Inferred.
- **Onset unknown.** There is no secure 3 GHz detection through 3.91 yr. The source is detected by 6.77 yr. Its onset is unknown: the +2.18σ pixel value at 3.91 yr allows an earlier start.
- **May 2026 excursion.** On 2026-05-28 VAST measured 2.600 ± 0.195 mJy/beam. That is 1.33 ± 0.25 mJy/beam (5.3σ formal) above the mean of the April and July 2026 epochs, which sit about two months either side of it. A constant level fitted to April-September 2026 gives χ² = 28.2 for 3 degrees of freedom.
  - The May field-source median of 0.974 (MAD 0.026) argues against the roughly twofold field-wide gain increase needed to explain May.
  - Local gain errors or sidelobe residuals remain possible. For scale, the May excess is 1.49% of the 89.184 mJy/beam peak of the brightest field source, 8.87′ away. This shows how small an artefact would suffice; it does not establish one.
  - One point bracketed by gaps of 56 and 58 days establishes neither intrinsic variability nor a timescale. Possible causes, none tested:
    - refractive interstellar scintillation of a compact source (not modelled; timescale and frequency dependence left open);
    - a short intrinsic flare;
    - an imaging artefact at this position in that epoch.
  - The claim does not rest on the May point, and none of this affects the May-excluded rise.
- **Blending at ASKAP resolution.**
  - ASKAP beams are 14.1-20.4″ × 12.5-15.0″. NED lists three catalogued objects near the SN:
    - an untyped WISE source at 10.1″, within one beam;
    - an SDSS galaxy-type source at 17.6″;
    - an SDSS star-type source at 21.2″.

    The last two are about one beam width or more away. Their nature is not established.
  - Host emission inside the beam could produce the 0.326 ± 0.126 mJy/beam baseline. A steady host term cancels in a difference of epochs only if the beams, spatial filtering and gains match. They do not, so any cancellation is approximate. We did not run a matched-beam test.
  - Separate unresolved emitters, including a foreground variable source, could contribute in different bands.
- **Positions.**
  - ASKAP: the peak offsets from our search position are 0.8-4.3″ in the detected epochs, and up to 8.2″ in the low-S/N baseline epochs. We did not verify ASKAP centroid uncertainties or image registration.
  - VLASS (beam 2.1-3.6″): the epoch-4.1 source is unresolved. Its fitted centroid is 0.14″ from our search position, which is 0.1665″ from the SIMBAD SN position. That gives a nominal upper bound of 0.31″ from the SN. We did not register this field to Gaia.
- **Selection bias.** The position and the discovery flux were both picked from VLASS epoch 4.1 itself, which can bias the discovery flux upward. Neither this nor the positional caveats invalidates the pixel changes.
- **Flux scales.**
  - VLASS Quick Look: we adopt a 10% systematic. In epoch 4.1, steady neighbouring sources had a flux ratio of 0.95.
  - ASKAP, 2026 field-source check:
    - We requested 15′-radius cutouts of five 2026 VAST epochs and used the full returned cutouts, including corners, so sources reach 17.5′ from the target.
    - Sources were taken at least 20″ from the target in the May reference epoch and matched across epochs within 8″.
    - The 15 sources present in all five epochs give median ratios to their all-epoch median of 1.000 (January), 1.059 (April), 0.974 (May), 0.999 (July) and 1.000 (September).
    - A strict 15′ circle keeps 10 sources and gives 0.972 for May.
    - We did not check the earlier VAST epochs or EMU this way.
  - ASKAP errors here are image rms only.
- **Noise model and tests not done.**
  - All S/N values are formal: the pixel value divided by a robust rms (1.4826 × MAD), assuming independent noise. Differences between epochs also assume independent errors.
  - We did not run random-aperture forced photometry, split-data images, or a search-wide null test.
  - Calibration and imaging artefacts remain a caveat. The epoch-4.1 VLASS checks found no edge, flux-scale or sidelobe signature.
- **Archive coverage.**
  - CADC lists four VLASS epochs for this tile (1.1-4.1, checked 2026-12-15).
  - CASDA lists 45 ASKAP images at the position. We measured 13 of them; three were access-denied. See Left out.
- **Earlier radio data exist.** Sfaradi et al. (2025) list AMI-LA 15.5 GHz non-detections in 2019. These are not the first radio observations of SN 2019bao.
- **Host flag.** SIMBAD flags the host UGC 5687 as AG? (possible active nucleus). Its catalogued nucleus is 49″ away and spatially separate.

**The sustained ASKAP rise (main result).** All values are at the same search position, with the same estimator, in mJy/beam.
- **Baseline:** three VAST 887.5 MHz epochs (2023-07-05, 2024-09-11, 2025-03-07) give an inverse-variance mean of 0.326 ± 0.126.
- **2026 level:** the April, July and September 2026 epochs (1.266 ± 0.255, 1.274 ± 0.207, 1.623 ± 0.227) average 1.388 ± 0.131.
- **Rise:** 1.062 ± 0.182 (5.85σ formal). Dropping any one baseline epoch gives 4.55-5.66σ; dropping any one late epoch gives 4.63-5.59σ.
- **Scope.** The 2026 level rests on three elevated samples spanning 176 days (2026-04-02 to 2026-09-25), plus one discrepant visit in May.
  - We chose the May exclusion and the April/July comparison window after seeing the data.
  - The 5.85σ rise and the 5.26σ May contrast are therefore local to those choices. Neither includes any allowance for selection or correlated systematics.
  - Excluding May, a constant fits the three late epochs (χ² = 1.60 for 2 degrees of freedom).

The May point is not used in any of this. Between 2025-06-29 and 2026-01-20, VAST reads 0.737, 1.088, 0.773 and 0.606 (mean 0.804 ± 0.113).

For comparison only: the May 2026 point minus the baseline is 2.274 ± 0.232 (9.80σ formal). Given the May excursion, we do not use that figure as the headline.

**EMU 943.5 MHz.** Two images one day apart: 0.789 ± 0.054 (2026-01-20, 14.6σ formal) and 0.761 ± 0.049 (2026-01-21, 15.5σ formal). They agree (0.38σ). Both peaks are 1.1″ from the search position. Same-day EMU and VAST differ by 0.70σ.

**VLASS image check.** We measured all four Quick Look epochs at our search position.
- 1.1 (2017-11-26, before the SN): −0.003 ± 0.13 mJy/beam.
- 2.1 (2020-08-08): −0.215 ± 0.156, undetected.
- 3.1 (2023-01-24): 0.497 ± 0.228 (2.18σ), undetected.
  - The 3 × 3 local maximum is 0.68 mJy/beam (3.0σ before any trials correction).
  - A separate 2-D Gaussian fit gives 0.81 mJy/beam, 1.08″ away, with FWHM 3.6 × 1.2″ against a 2.4 × 2.3″ beam.
- 4.1 (2025-12-04): 3.866 ± 0.151 (25.6σ formal).
  - The Gaussian fit gives 4.01 mJy/beam, 0.14″ away, with FWHM 2.9 × 2.6″ against a 3.5 × 2.2″ beam.
  - Epoch 4.1 minus epoch 3.1 at the pixel: 3.369 ± 0.273 mJy/beam (12.3σ formal).

Two other estimates of the same images:
- search pipeline: 0.031, −0.124, 0.374 and 3.598 mJy/beam (search score 23.52);
- a logged epoch-flux estimate for 4.1: 3.50 ± 0.15 mJy/beam.

The tile edge is at least 500 pixels away. The nearest source of 10 mJy/beam or more in epoch 4.1 is 21.6 mJy at 8.9′.

**How it was found.** A blind search of VLASS Quick Look images for sources that change between epochs flagged a source absent in epochs 1.1-3.1 and present in 4.1, coinciding with SN 2019bao. In the same pass the pipeline recovered two published radio transients without being told where they were:
- VT J154843.06+220812.6 (Somalwar et al. 2022);
- AT 2018cqh = ZTF18abtgunq (Zhang et al. 2024).

Our standing TNS (10″ cone) and RACS-catalogue checks for that pass reported their positive controls recovered; our log does not name the control objects.

**The galaxy nucleus.** The catalogued centre of UGC 5687 is 49.0″ from the SN (SIMBAD; 48.9″ in NED), which is 11.9 kpc projected. In every VLASS epoch the value there is at most 0.397 mJy/beam (2.5σ). FIRST has no source within 5′ (the nearest is 1.18 mJy at 311″), and NVSS has none within 15″. This rules out the catalogued nucleus. It does not rule out other sources along the line of sight.

## Measured

Values are at our search position, in mJy/beam. Errors are image rms only, and S/N values are formal.

| Date | Observer-frame years since ZTF report | Instrument and band | Value | rms | S/N |
|---|---:|---|---:|---:|---:|
| 2017-11-26 | −1.25 | VLASS 1.1, 3 GHz | −0.003 | 0.13 | −0.02 |
| 2020-08-08 | 1.45 | VLASS 2.1, 3 GHz | −0.215 | 0.156 | −1.38 |
| 2023-01-24 | 3.91 | VLASS 3.1, 3 GHz | 0.497 | 0.228 | 2.18 |
| 2023-07-05 | 4.36 | ASKAP VAST, 887.5 MHz | 0.206 | 0.190 | 1.08 |
| 2024-09-11 | 5.54 | ASKAP VAST, 887.5 MHz | 0.434 | 0.198 | 2.19 |
| 2025-03-07 | 6.03 | ASKAP VAST, 887.5 MHz | 0.385 | 0.315 | 1.22 |
| 2025-06-29 | 6.34 | ASKAP VAST, 887.5 MHz | 0.737 | 0.212 | 3.48 |
| 2025-09-22 | 6.57 | ASKAP VAST, 887.5 MHz | 1.088 | 0.233 | 4.67 |
| 2025-11-18 | 6.73 | ASKAP VAST, 887.5 MHz | 0.773 | 0.210 | 3.68 |
| **2025-12-04** | **6.77** | **VLASS 4.1, 3 GHz** | **3.866** | **0.151** | **25.60** |
| 2026-01-20 | 6.90 | ASKAP VAST, 887.5 MHz | 0.606 | 0.254 | 2.39 |
| **2026-01-20** | **6.90** | **ASKAP EMU, 943.5 MHz** | **0.789** | **0.054** | **14.61** |
| **2026-01-21** | **6.90** | **ASKAP EMU, 943.5 MHz** | **0.761** | **0.049** | **15.53** |
| **2026-04-02** | **7.10** | **ASKAP VAST, 887.5 MHz** | **1.266** | **0.255** | **4.96** |
| 2026-05-28 | 7.25 | ASKAP VAST, 887.5 MHz (excursion) | 2.600 | 0.195 | 13.33 |
| **2026-07-25** | **7.41** | **ASKAP VAST, 887.5 MHz** | **1.274** | **0.207** | **6.15** |
| **2026-09-25** | **7.58** | **ASKAP VAST, 887.5 MHz** | **1.623** | **0.227** | **7.15** |

- **Time origin.** Age zero is the ZTF discovery report date, 2019-02-25.
  - Separately, the Sfaradi et al. (2025) Table 1 machine-readable row is `SN2019BAO IIb 24 02 2019 51.3 N This work`, i.e. UT day/month/year of explosion 24 February 2019. Their Table 2 times are days since that explosion date.
  - TNS gives the discovery as 2019-02-24.
- **Position.** The search position is 0.1665″ from the SIMBAD SN position. All ASKAP values were measured at that search position.
- **New epochs.** The 2026-01-21, 04-02, 07-25 and 09-25 images were measured on 2026-12-15 from CASDA cutouts. VAST 2024-01-14 was access-denied and was not measured.
- **Published early limits.** Sfaradi et al. 2025, Table 2, AMI-LA 15.5 GHz, 3σ: < 0.21 mJy (day 9), < 0.092 (day 16), < 0.093 (day 40), < 0.261 (day 187). Counted from their Table 1 explosion date, those days fall on 2019-03-05, 03-12, 04-05 and 08-30.
- **Apparent two-point index.** EMU 943.5 MHz (2026-01-20) to VLASS 3 GHz (2025-12-04), 47 days apart with unequal beams:
  - +1.288 ± 0.070 with the 3.50 ± 0.15 epoch-flux estimate;
  - +1.374 ± 0.068 with the 3.866 pixel value.

  A 10% flux-scale error adds ± 0.086.

## Inferred

Everything here depends on stated assumptions, starting with the assumption that the emission belongs to SN 2019bao. None of it is measured.

- **Luminosity, if the source is at the SN distance.** Assume a flat ΛCDM cosmology (H0 = 70 km/s/Mpc, Ωm = 0.3) and z = 0.011885, which give D_L = 51.37 Mpc and 0.2432 kpc per arcsecond. Assume also that the source is unresolved, so mJy/beam can be read as mJy. Then:
  - **3.036 GHz emitted, 2025-12-04:** L_ν = 1.09 × 10^28 to 1.21 × 10^28 erg/s/Hz. The range is the spread between the two estimators.
  - **898 MHz emitted, 2026 late level:** L_ν = (4.33 ± 0.41) × 10^27 erg/s/Hz for the full level of 1.388 ± 0.131 mJy/beam (image noise only). Host contamination remains possible. The change over the baseline alone corresponds to (3.31 ± 0.57) × 10^27 erg/s/Hz under the same assumptions.

  For scale, Stroh et al. (2021) tabulate the Type IIb SN 2009fi at 1.17 × 10^28 erg/s/Hz about 10 years after explosion.
- **Two-point spectrum.** Suppose the source is a single emitter and variability between 2025-12-04 and 2026-01-20 is negligible.
  - The positive apparent index is then consistent with absorption, if the intrinsic synchrotron spectrum declines with frequency. It does not establish absorption by itself.
  - It sets no floor on the optically thick slope.
  - Possible variability at 887.5 MHz (the single May excursion) weakens this two-point inference further.
  - Within the proposed scenario of a self-absorbed shock running into circumstellar material (CSM), a turnover falling below 3 GHz is a hypothesis these data cannot test.
  - Under the same no-variability assumption, an unabsorbed pulsar-wind nebula (flat spectrum) would be disfavoured.
- **Sensitivity tests for size.** These use a single zone (Chevalier 1998), equipartition (ε_e = ε_B), filling factor 0.5, and optically thick and thin indices of +2.5 and −1. The speed is the radius divided by the observer-frame time, 6.77 yr (about 6.69 yr in the SN frame).

  | Assumed peak | Predicted 3 GHz flux | Radius | R / t |
  |---|---:|---:|---:|
  | 3 GHz, 4 mJy | 4.00 mJy | 5.4 × 10^16 cm | 2,500 km/s |
  | 2 GHz, 4 mJy | 2.67 mJy | 8.1 × 10^16 cm | 3,800 km/s |
  | 1 GHz, 4 mJy | 1.33 mJy | 1.6 × 10^17 cm | 7,500 km/s |
  | 2.07 GHz, 5.61 mJy (EMU and VLASS pixel joined as if simultaneous) | 3.866 mJy | 9.1 × 10^16 cm | 4,300 km/s |

  The peak has not been measured, so **the data do not bound the size or the speed.**
- **One coasting example.** Take 10^4 km/s with 3 GHz optically thin. This gives R = 2.1 × 10^17 cm, a peak near 1.16 GHz at about 10 mJy, and about 5.9 mJy at 943.5 MHz, against 0.789 measured. That disfavours this specific example only. Slower coasting, at about 4,300 km/s, matches the illustrative two-point solution.
- **Alternatives that remain:**
  - CSM interaction of SN 2019bao;
  - a background or projected variable active nucleus;
  - another transient in the host disk;
  - separate emitters in different bands;
  - interstellar scintillation (one possible cause of the May excursion);
  - an absorbed pulsar-wind nebula;
  - an off-axis jet.

  The 49″ separation rules out only the catalogued nucleus. These alternatives rule out a unique attribution to the supernova or to CSM interaction.

## Confidence

**Formal significance (computed, image noise only):**
- the VLASS 4.1 detection at the position, 25.6σ;
- the EMU detections, 14.6σ and 15.5σ;
- the sustained VAST rise without the May point, 5.85σ (4.55-5.66σ when dropping any one baseline epoch).

**By judgment:** these are probably real astrophysical emission at this position, because two separate instruments see it and three VAST samples spanning 176 days in 2026 stay elevated. One discrepant May visit is unexplained. The May exclusion and the comparison windows were chosen after seeing the data. The link to SN 2019bao and the cause remain open. No probability here is computed.

## Left out

**ASKAP images listed in CASDA at this position (45).** Full list in `askap_image_inventory.csv`; MHz values there are rounded to whole MHz.

| Family | Listed | Image measured | Access denied | Catalogue only | Not measured |
|---|---:|---:|---:|---:|---:|
| VAST 887.5 MHz | 22 | 11 | 3 (2024-01-14, 2024-03-15, 2026-11-22) | 8 (VAST DR1 table: no source within 15″) | 0 |
| EMU 943.5 MHz | 2 | 2 | 0 | 0 | 0 |
| RACS (887-1655 MHz, 2021-01 to 2024-11) | 13 | 0 | 0 | see below | 13 |
| FLASH (pilot, undated; 2023-07-15) | 2 | 0 | 0 | 0 | 2 |
| Solar-field (2025-09-07, 15-36″ resolution) | 6 | 0 | 0 | 0 | 6 |

- **Second session.** The VAST epochs of 2026-04-02, 07-25 and 09-25 and EMU 2026-01-21 were measured on 2026-12-15 in a second CASDA session. VAST 2024-01-14 was denied there and is not a null. With that, every accessible VAST and EMU image from mid-2025 onward has been measured. VAST 2026-11-22 is still embargoed.
- **How the baseline was chosen.** We requested four earlier VAST epochs, roughly six months apart: 2023-07-05, 2024-03-15, 2024-09-11 and 2025-03-07. The 2024-03-15 epoch was denied, leaving three. This rule was not written down before measurement. The May exclusion and the April/July comparison window are also retrospective.
- **Image-selection scope.**
  - First session: VAST from mid-2025, EMU 2026-01-20, and the four baseline requests.
  - Second session: five cutouts were attempted; four were measured and one was denied.
  - For the other eight DR1-era VAST epochs we stopped at catalogue checks, and we did not cut out the RACS, FLASH or solar-field images. The reasons for those choices were not recorded.
- **VLASS diagnostics not used in the claim.** The E1 and E2 3×3 peak values at the position (0.13 and 0.18 mJy/beam) are non-detections, and the median neighbour-source ratios for E1–E4 are 0.99, 1.01, 1.07 and 0.95. They are listed as diagnostics only.
- **Failed and incomplete searches.** The literature lookups that failed or are incomplete are listed under `known_check`: the ADS object: errors, OpenAlex HTTP 429, the unchecked Rose et al. 2024 supplement and the unpublished Sanchez Fleming object list.
- **Catalogue-only checks.**
  - The VAST DR1 tables (11 epochs, 2023-06-13 to 2025-05-02) list no source within 15″. The noise is 0.19-0.34 mJy/beam, as 10′-neighbourhood medians. Three of these epochs were also image-measured.
  - The RACS component catalogues (low1, low2, mid, high) list nothing within 15″, at 10′-neighbourhood median noise of 0.17-0.37. The 943 MHz images of 2023-12/2024-01 and the 1367 MHz images of 2024-10/11 have no catalogue check here.
  - A footprint listing alone establishes neither usable coverage nor a null.
- **Not claimed.**
  - The VLASS 3.1 values.
  - The individual interim VAST points (2.4-4.7σ formal).
  - Any physical reading of the May 2026 excursion.
- **Measurement method and storage.**
  - **ASKAP:** no FITS files were kept. The cutouts (2′ radius for the light curve; 15′ radius requested for the field-source check, with the full returned cutout used, corners included) were measured in the browser:
    - SIN-projection WCS to the target pixel;
    - the value at that pixel, and the peak within half a beam;
    - robust rms (1.4826 × MAD) from pixels at least 30″ (or at least 2 beams) away; which rule applied to each cutout was not recorded.

    Only the numbers, field-source offsets and SHA-256 prefixes were kept.
  - **VLASS:** the robust rms (1.4826 × MAD) uses finite pixels 30-120″ from the rounded target pixel and at least 30″ from the galaxy centre.
- **CADC epoch check.** The first epoch-completeness check hit a retired endpoint (HTTP 404) and silently wrote empty files. The rerun against the registry found exactly four epochs.
- **Corrected internal errors.**
  - Early search labels put the SN about 2″ from the nucleus. The correct offset is 49.0″.
  - Early fitted VLASS offsets (0.38″ in epoch 4.1, 1.36″ in epoch 3.1) came from a rounding bug; the corrected values are 0.14″ and 1.08″.
  - An internal note had cited Fremling et al. (2026) as support for interaction. That paper lists SN 2019bao as an HST F275W non-detection: limit 26.02 AB (70% injection-recovery) at day 1,221, mid-2022, before the secure radio detections. Its authors also report an inconclusive 2-4σ late WISE residual for SN 2019bao, which they explicitly do not count as a secure infrared detection. We treat the paper as neutral. We did not read its WISE table row or appendices in full.
- **Other leads in the same ASKAP check** (not part of this entry):
  - SN 2025shf:
    - shallow VAST non-detections at the field edge (3σ 1.5-1.75 mJy/beam);
    - a WALLABY image that was blank at the target (outside the valid area);
    - FLASH visits on 2026-01-12 and 2026-03-25 denied, and on 2026-02-20 and 2026-11-22 not attempted.
  - AT 2021gzb: its RACS cutout was blank (outside the valid mosaic).

## Open questions

**One stress test.** Take a simultaneous multi-band epoch: VLA 1-12 GHz (L, S, C and X bands) within days of an ASKAP VAST or EMU epoch. Repeat it 3-6 months later.
- **Expected under the proposed self-absorbed shock (single-zone SSA, CSM-interaction) scenario:**
  - a peaked spectrum with its turnover below 3 GHz;
  - a positive index below the turnover (up to +2.5 for a single zone; the apparent two-point +1.3 sets no floor);
  - an index of about −1 above the turnover;
  - a turnover that moves lower between epochs.

  Only within that scenario does the measured peak give the radius, R = 4.0 × 10^14 (F_p/mJy)^(9/19) (D/Mpc)^(18/19) (ν_p/5 GHz)^−1 cm. Inferred lists sensitivity tests.
- **Would challenge this model** (without refuting every form of interaction), any one of:
  - a flat spectrum (|α| ≲ 0.3 from 1 to 12 GHz);
  - no change between epochs;
  - at VLA resolution, extended emission tracing the host disk instead of a point source at the SN.
- **Would favour free-free absorption by ionised CSM over self-absorption:** a low-frequency slope steeper than +2.5.

**A VAST cadence test of the May excursion.** Take repeated ASKAP epochs at much shorter spacing than the present ~2-month gaps, ideally alongside simultaneous higher-frequency points. This tests whether excursions recur and how they depend on frequency.
- A single excursion can be mimicked by a flare or an artefact.
- Without a scattering and source-size model, we leave the expected scintillation timescale and frequency dependence open.

**Other checks.**
- Measure VAST 2026-11-22 once it is public, and any later ASKAP epochs.
- Get any further 3 GHz measurement.
- Take an optical spectrum to look for Hα from interaction.
- Take an X-ray observation.
- Search for a background active nucleus at the position.

## Reproduce

Run `python3 -I findings/code/sn-2019bao-late-radio-brightening/verify.py` from the repository root. It uses the standard library only and finishes in under a second. It reads the bundled tables and recomputes selected numbers:
- per-epoch S/N and ages;
- the baseline, the sustained 2026 level and rise (with leave-one-out), and the May excursion and χ²;
- the field-source flux-scale ratios;
- the apparent index;
- the distance, separations and luminosities;
- the sensitivity sizes;
- the ASKAP inventory counts;
- the AMI-LA dates.

The fixed assumptions are set in one parameter block at the top of the script.

The standalone check `python3 -I findings/code/sn-2019bao-late-radio-brightening/flux_scale_and_lc.py findings/code/sn-2019bao-late-radio-brightening/field_sources_15arcmin.json` reproduces the flux-scale ratios, the 5.85σ sustained rise, the 5.26σ May excursion and χ² = 28.2/3.

To remeasure from the archives:
- VLASS: fetch Quick Look tile T12t16.J103009+063000 (epochs 1.1-4.1) from CADC.
- ASKAP: fetch the CASDA cube ids in `radio_lightcurve.csv` and `askap_image_inventory.csv`.
- Apply the estimators described in Left out.

## Corrections

None since first posting.
