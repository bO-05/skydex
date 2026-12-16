---
id: vlass-j140953-2932-offnuclear-radio-transient
name: "VLASS J140953.82+293237.6"
short_description: "Candidate radio transient detected by VLASS and ASKAP, undetected in 2017, 2.7 arcsec from a dwarf galaxy's centre"
claim: "Candidate radio transient detected by VLASS and ASKAP: undetected by VLASS in 2017 (0.14 +- 0.12 mJy/beam at 3 GHz), then 1.97, 1.26 and 0.95 mJy/beam in 2020, 2023 and 2025 (noise-only rise 9.8 sigma, fade 5.3 sigma), and potentially contaminated fixed-position estimates of 2.0-3.3 mJy at 0.89-1.66 GHz in five ASKAP images from 2020-12 to 2024-11, at a position 2.73 +- 0.2 arcsec (adopted uncertainty) from the nucleus of the star-forming galaxy KISS F1410-6183 (z = 0.0737; 3.8 kpc if the source belongs to it). LoTSS (144 MHz) gives an upper limit, and ATLAS finds no secure optical counterpart."
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 30
  survey: legacy
  blink_surveys: []
  scale_label: '10" (14 kpc at z = 0.0737)'
  figure: null
  figure_caption: null
coords:
  ra_deg: 212.474365
  dec_deg: 29.543761
  epoch_mjd: null
identifiers:
  - "VLASS J140953.82+293237.6"
  - "KISS F1410-6183 (candidate host galaxy)"
  - "SDSS J140953.64+293237.3 (candidate host galaxy)"
  - "KISSR 468 (candidate host galaxy)"
summary_rows:
  - label: VLASS 3 GHz (mJy/beam)
    value: "0.14 -> 1.97 -> 1.26 -> 0.95"
    dim: "2017-10 (undetected) -> 2020-09 -> 2023-01 -> 2025-10; rise 9.8 sigma, fade 5.3 sigma (noise only)"
  - label: ASKAP (second instrument)
    value: "2.03-3.34 mJy at 0.89-1.66 GHz"
    dim: "5 images 2020-12 to 2024-11, S/N 8.3-14.4; fixed-position fits, potentially contaminated by neighbours; no ASKAP image before the rise in the data checked"
  - label: Offset from candidate host nucleus
    value: "2.73 +- 0.2 arcsec"
    dim: "Uncertainty adopted from the tie scatter. 3.8 kpc if associated with KISS F1410-6183 (z = 0.0737)"
  - label: Registered ASKAP position
    value: "0.42 arcsec from VLASS"
    dim: "6 images; 2-D distances 8.1 from the nucleus, 8.7 from the quasar candidate (correlated errors not modelled)"
  - label: Other bands
    value: "LoTSS < 0.36 mJy; no secure optical counterpart"
    dim: "144 MHz upper limit (fit + 3 sigma), 2019-10 effective; ATLAS median nightly 5-sigma depths c 20.37 / o 19.93 AB, with seasonal gaps"
  - label: 2022 mean R/age scenarios
    value: "~0.14-0.29c, illustrative scenarios"
    dim: "Assumes the host distance, one self-absorbed component, equipartition, filling factor 0.5 and launch in 2017.75-2019.5. Source-frame ages divide observer time by (1+z)."
viewer_data:
  export_pill: "Candidate radio transient: undetected in 2017, detected by VLASS and ASKAP 2020-2025"
  plot:
    mode: timeseries
    title: "VLASS J140953+2932: measured radio fluxes (VLASS threshold = 3 × rms, LoTSS limit = fit + 3σ, ASKAP fixed-position fluxes may include blends)"
    x_label: "Year (year + (day - 0.5)/365.25)"
    y_label: "Flux density (mJy; VLASS in mJy/beam)"
    invert_y: false
    x_min: 2017.3
    x_max: 2026.3
    y_min: 0.0
    y_max: 3.8
    series:
      - label: "VLASS 3 GHz, 3x3-box peak at the position (1-sigma)"
        color: "#1f2937"
        style: line+points
        points:
          - [2020.7132, 1.972, 0.143]
          - [2023.0589, 1.260, 0.117]
          - [2025.8172, 0.948, 0.129]
      - label: "VLASS 3 GHz 2017: undetected (3 × rms sensitivity threshold)"
        color: "#6b7280"
        style: points
        points:
          - [2017.7488, 0.361]
      - label: "ASKAP 1.37 GHz, fixed-position fit (1-sigma)"
        color: "#2563eb"
        style: points
        points:
          - [2021.0007, 2.347, 0.186]
          - [2024.9076, 2.148, 0.177]
      - label: "ASKAP 1.66 GHz, fixed-position fit (1-sigma)"
        color: "#16a34a"
        style: points
        points:
          - [2022.0068, 3.337, 0.231]
      - label: "ASKAP 0.89-0.94 GHz, fixed-position fit (1-sigma)"
        color: "#dc2626"
        style: points
        points:
          - [2022.2231, 2.032, 0.245]
          - [2024.0041, 2.513, 0.237]
      - label: "LoTSS 144 MHz at the position (upper limit = fitted flux + 3σ, 2019-10 effective)"
        color: "#9333ea"
        style: points
        points:
          - [2019.8008, 0.362]
reproduce:
  command: "python3 -I -B findings/code/vlass-j140953-2932-offnuclear-radio-transient/verify.py"
  files:
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/verify.py
      label: "Standard-library checks of table-derived contrasts, slopes, centroid means, spectral fits, ATLAS nights and NEOWISE target statistics. Summarizes the precomputed field control."
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/vlass_epochs.csv
      label: "VLASS Quick Look per-epoch 3x3-box peak, annulus MAD rms, S/N and flux-scale ratios"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/vlass_flux_scale_neighbours.csv
      label: "Four compact peaks selected in VLASS epoch 2.1 for the flux scale (scatter from scaled MAD)"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/vlass_two_source_fit.csv
      label: "Two-position VLASS fit (radio position + quasar candidate 3.3 arcsec south), errors from 200 random positions"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/askap_forced_phot.csv
      label: "ASKAP fixed- and free-position beam fits on 7 CASDA images (one without coverage), 300 blank fits for flux errors and 60 injections for unregistered centroid errors"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/askap_registered_centroids.csv
      label: "ASKAP registered positions (orientation-corrected run): shifts, offsets from VLASS, nucleus and quasar candidate, covariances"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/askap_registration_v2.json
      label: "Full registration log: FIRST references, references accepted per image with their offsets, shifts, target fits, error model"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/reg_centroid_v2.py
      label: "Upstream registration script (astropy/scipy; needs the public CASDA cutouts and the FIRST catalogue)"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/lotss_forced.json
      label: "LoTSS DR3 144 MHz forced point-source fits at the radio position, nucleus and quasar candidate"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/atlas_nightly.csv
      label: "ATLAS server forced photometry at the radio position: nightly weighted means per band after cuts"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/neowise_target_exposures.csv
      label: "NEOWISE-R single exposures of the WISE blend (IRSA, 5 arcsec cone), all rows"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/neowise_field_control_v2.csv
      label: "NEOWISE field-source control: exact AllWISE IDs, magnitudes without errors dropped for field and target alike (33 sources + the target blend; precomputed table)"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/neowise_field_control_v2.py
      label: "Standard-library script that builds the field control from the unbundled IRSA field-exposure table (neowiser_p1bs_psd nominal 3 arcmin radius, W1 13-16.5; the 10 arcsec target exclusion is applied in the script)"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/neowise_w1_limits.csv
      label: "NEOWISE W1 per-season limits from the original analysis (reproduced by verify.py)"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/neowise_w2_limits.csv
      label: "Provisional W2 limits from the original analysis. The verifier checks every row and reports the revised maximum after dropping two censored magnitudes."
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/sdss_host_lines.csv
      label: "SDSS 2006-02-28 nuclear spectrum: MPA-JHU line fluxes, BPT class, stellar mass and SFR"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/context.json
      label: "Positions, Gaia tie, host and quasar-candidate data, catalogue values, model settings and recorded results"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/skydex_merged_xm_j140953.py
      label: "Tracked Skydex position and alias scan. Remote comparison optional."
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/skydex_merged_xm_j140953.log
      label: "Local tracked search at 26503cd6, with counts of exclusions and missing sparse text assets"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/neowise_field_control_v2.txt
      label: "Field and target results, including missing errors, exact windows and both variants"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/ztf_companion_qso_seasons.txt
      label: "Rounded ZTF companion seasons. See neowise_ztf_rechecks.txt for the corrected row accounting."
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/neowise_ztf_rechecks.py
      label: "Rechecks target limits and counts rows in the public ZTF light curve and rounded seasons"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/neowise_ztf_rechecks.txt
      label: "NEOWISE seasonal limits and ZTF accounting from the original inputs"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/skydex_cone_j140953.py
      label: "Fresh 30 arcsec search of tracked top-level Markdown and code CSV coordinates in the clone"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/skydex_cone_j140953.log
      label: "Target, exclusion count, parse counts, misses, errors and matches for the fresh extraction"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/open_pr_scan.log
      label: "Original multi-object scan of open PRs. Only the name search and file counts are used."
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/closed_pr_scan.py
      label: "J140953 closed PR name check and historical receipt reader"
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/closed_pr_scan.log
      label: "Closed unmerged PRs, name hits recounted from the historical receipt. Unrelated rows redacted."
    - path: findings/code/vlass-j140953-2932-offnuclear-radio-transient/known_check_2026-12-15.json
      label: "Novelty queries and receipts of 2026-12-15: hit counts, errors, positive controls, Skydex searches and a prior-sample manifest"
  repo: null
  data_inputs: "Public archives: CADC VLASS Quick Look tile T18t19.J140852+293000 (epochs 1.1/2.1/3.1/4.1, Stokes I); CASDA ASKAP Stokes-I images SB20531, SB20532, SB35223, SB38488, SB56529, SB57004, SB68563 (9 arcmin cutouts) and the RACS-mid/high/low2 catalogues; ASTRON LoTSS DR2/DR3 catalogues and DR3 mosaic HP-773; ATLAS forced-photometry server (difference images, MJD 57240.28-61388.63 after cuts); IRSA NEOWISE-R single exposures, AllWISE and the ZTF light-curve service; SDSS DR16 photometry and DR19 MPA-JHU tables; VizieR FIRST (2014Dec17), NVSS, Gaia DR3, Pan-STARRS1 DR1, Milliquas v8, 2RXS, 1RXS, 4XMM-DR11, CSC 2.1, 2SXPS; HEASARC pointing tables. Survey images are not redistributed. The VLASS stamp table, the ASKAP fitting library and the Gaia-tie match list are not in this bundle."

credit:
  observed_by: "NRAO Karl G. Jansky Very Large Array Sky Survey (VLASS; Quick Look images via CADC); CSIRO ASKAP (RACS and later epochs via CASDA); LOFAR Two-metre Sky Survey (LoTSS DR2/DR3, ASTRON); ATLAS; WISE/NEOWISE-R and AllWISE (NASA/IPAC IRSA); ZTF (IRSA); SDSS (DR16, DR19/MPA-JHU); VLA FIRST and NVSS; ESA Gaia DR3; Pan-STARRS1; ROSAT, XMM-Newton, Chandra and Swift archives (HEASARC, VizieR)"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"

data:
  survey: "VLASS Quick Look (3 GHz); ASKAP RACS-mid/high/low2 and later CASDA epochs (0.89-1.66 GHz); LoTSS DR2/DR3 (144 MHz); ATLAS forced photometry (c, o); NEOWISE-R and AllWISE (W1, W2); ZTF (g, r); FIRST, NVSS; SDSS DR16/DR19; X-ray catalogues"
  release: "VLASS QL epochs 1.1 (2017-10-01), 2.1 (2020-09-17), 3.1 (2023-01-22), 4.1 (2025-10-26) from CADC; CASDA scheduling blocks 20531, 20532 (RACS-mid, MJD 59214.006, 2020-12-31), 35223 (2022-01-03), 38488 (2022-03-23), 56529 (2024-01-02), 57004 (2024-01-08), 68563 (2024-11-27); RACS-mid DR1, RACS-high DR1, RACS-low2 catalogues; LoTSS DR2 and DR3; ATLAS forced photometry; NEOWISE-R 2014-01 to 2024-06; ZTF public light curves; FIRST 2014Dec17; NVSS; SDSS DR16 and DR19 (MPA-JHU)"
  usage_rules: "All inputs are public archive data. No survey pixels are redistributed here; the bundle holds derived measurements and public catalogue extracts only, and Skydex shows its own live optical cutout. Acknowledge NRAO/CADC for VLASS, CSIRO/CASDA for ASKAP, ASTRON/LOFAR for LoTSS, the ATLAS project, NASA/IPAC IRSA for WISE, NEOWISE and ZTF, and SDSS."

known_check:
  date: "2026-12-15"
  sources:
    - "NASA ADS full text, 19 queries (J-names incl. the tied-position name, host names KISS F1410-6183 / KISSR 468 / KISSB 154 / SDSS names, the LoTSS source name, the quasar candidate's Gaia id, coordinate wildcards): 0 hits except 1 unrelated wildcard hit (2008AstBu..63..299K, binary-galaxy catalogue); controls VT J1548+2208 -> 3, J190132.9+145808 -> 30, AT2018hyz -> 102"
    - "arXiv API (metadata: titles, abstracts, comments, journal references; not full text), 5 queries: 0; control AT2018hyz -> 8"
    - "OpenAlex exact phrase, 5 queries: 0; control AT2018hyz -> 134"
    - "Zenodo records API: ERROR, HTTP 403 rate-limit page on all 7 initial calls (including the control) and on all 4 retries at 21:49 UTC; not a no-match"
    - "SIMBAD (CfA TAP), 60 arcsec cone: only KISS F1410-6183 (EmG, 2.7 arcsec). Its full bibliography is 6 papers (2001AJ....121...66S, 2002AJ....123.1292S, 2005AJ....130.2584S, 2015MNRAS.454.3722S, 2017A&A...599A..71D, 2022A&A...666A.186D), none about a radio source; control M87 cone returns M87"
    - "NED TAP, 30 arcsec cone: host SDSS J140953.64+293237.3 (z 0.0737), the WISE blend WISEA J140953.78+293235.1 (NED lists z 0.805; origin not checked) and one other galaxy; no transient; control M87 cone returns objects"
    - "TNS public cone, 30 arcsec: 0 (control AT 2018hyz returned TDE 2018hyz; this cone missed known transients in earlier tests, so a 0 is weak)"
    - "ALeRCE ZTF alerts, 15 arcsec: 0 (control AT 2018hyz -> ZTF18acpdvos)"
    - "AAVSO VSX via VizieR, 30 arcsec: 0 rows on the retry at 21:49 UTC with control RR Lyr returned (initial control and intervening retries timed out); not expected to apply"
    - "Gaia DR4 NSS: not applicable (no stellar counterpart)"
    - "The 24-sample manifest includes three name-only checks and partial catalogues. Its output digest cannot establish target inclusion or matches. We draw no negative conclusion from it."
    - "Skydex at 26503cd6, fresh 30 arcsec cone at 212.474365 +29.543761 deg. The first numeric pairs in 906 of 1,151 top-level Markdown files (including template) and 143,065 CSV pairs from 2,608 files give 143,971 positions including repeats. No cone or Markdown alias hit. No read errors. Only tracked files enter either local scan. The log counts untracked exclusions, missing columns, 738 invalid pairs and one short row."
    - "Expanded local scan at 26503cd6. Among 13,814 selected text files, 192,127 recognized pairs including repeats gave no hit within 600 arcsec. No alias or coordinate-text hits or read errors. The log counts 2,599 unparsed table rows, 12 omitted sparse text assets and 67 untracked exclusions. The separate 22:36 UTC historical counts through 3453ff4407b8 include versions and repeats (195,195 pairs, no hit within 600 arcsec). The remote comparison was not repeated."
    - "Logged Skydex PR name check for J140953 found no hit in 650 changed Markdown files from 197 open PRs or 183 from 80 closed unmerged PRs. Four hits were redacted as unrelated unpublished work. The lead lists are unavailable, so inclusion in the 10 arcsec position search is unverified. No PR cone result claimed."
    - "Web search and GitHub code search on the J-names and host names (KISS F1410-6183, KISSR 468, KISSB 154, SDSS J140953.6+293237, J1409+2932): no independent report found"
  result: "The completed searches above found no independent report of this candidate radio variability. A separate CfA mirror lookup (author-reported, unverified) following a VizieR timeout places the candidate host in Sartori et al. (2015) as a mid-infrared-selected AGN candidate in low-mass galaxies (VizieR J/MNRAS/454/3722, 0.44 arcsec; Stern and Jarrett WISE criteria both flagged), which predates the VLASS detection and is discussed below."

reported_to: "not yet"
---

## Evidence

**Read these limits first.**

- **What is and is not shown.** The variability is measured. The host association, the physical nature and the expansion speed are not. A chance foreground variable, an unrelated AGN or another background source at the radio position remains possible. The 3.8 kpc figure assumes the source is in KISS F1410-6183.
- **Neighbours and blends.**
  - Within 3.4 arcsec of the radio position lie:
    - the candidate host's nucleus (2.73 arcsec west);
    - a Gaia DR3 quasar candidate 3.33 arcsec south (1453089278503345152, G = 20.55, classifier probability 0.998), which is 3.91 arcsec from the nucleus. Its Gaia redshift (about 0.87) is low-confidence. NED lists z = 0.805 only for the WISE blend WISEA J140953.78+293235.1 (1.08 arcsec from the quasar candidate, 2.55 arcsec from the radio position); we did not check where that redshift comes from;
    - a faint SDSS DR16 child object 0.86 arcsec west (SDSS J140953.78+293237.3). It is flagged unclean, and its odd model magnitudes (u 20.2, r 24.9 +- 1.9) suggest a deblending artefact or a knot. We found no spectrum there in the SDSS DR19 data checked. The DESI query failed.
  - *VLASS* (2.5 arcsec beam) was fitted at two positions (the radio position and the quasar candidate) with a circular beam broadened by 15 % and no term for the nucleus. The quasar candidate is not detected in any epoch (|S/N| <= 1.11).
  - *ASKAP* (beams 6-27 arcsec), *LoTSS* (6 arcsec) and *WISE* (6 arcsec) blend all of these sources. The ASKAP fluxes are therefore potentially contaminated estimates, not upper bounds: blending can raise a fixed-position amplitude and misregistration can lower it (SB20531: 2.347 mJy fixed, 2.500 mJy free-position, both with the header beam fixed). The RACS catalogue entries carry multi-component (mid, high) or quality (mid, low2) flags. RACS-mid lists 4.0 +- 0.8 mJy integrated against 2.35 +- 0.25 mJy peak. The RACS-high (1.66 GHz) catalogue position lies 1.12 arcsec from the quasar candidate using `dec` (1.60 with `dec_corr`), so contamination is possible. We cannot rank the images by contamination.
- **ASKAP coverage checked.** Among the CASDA images and RACS catalogues we checked, none predates the rise; the earliest ASKAP image is 2020-12. FIRST (1993, 5 arcsec beam, catalogue threshold about 1 mJy) and NVSS (45 arcsec beam, nominal catalogue threshold 2.5 mJy) list no source here. Their beams and thresholds differ from ASKAP's, so we do not quote a brightening factor from them.
- **VLASS photometry.**
  - All values are from Quick Look images. Each is the brightest pixel in a 3x3 box at the position (mJy/beam), which assumes an unresolved source and favours positive noise.
  - The rms is 1.4826 x MAD in a 60-180 arcsec annulus.
  - Four compact neighbour peaks (selected as > 15 sigma in epoch 2.1, isolated, < 15 arcmin) give flux-scale ratios of 0.905 +- 0.088 (2017), 1.021 +- 0.035, 1.001 +- 0.029 and 1.002 +- 0.042 (each peak divided by its four-epoch median, then median and 1.4826 x MAD across the four neighbours).
  - Residual sidelobes and pointing or flux-scale errors beyond these are not modelled. Repeated detections in three epochs argue against a single bad image.
- **Noise estimates.**
  - The ASKAP flux errors are the scaled MAD of 300 blank fixed-position fits per image with coverage. The unregistered free-position centroid errors in `askap_forced_phot.csv` come from 60 injections of a beam-shaped source. The LoTSS errors come from 151 random windows, and the VLASS two-position errors from 200 random positions.
  - The registered ASKAP positions come from separate astrometric fits (below): free position, fixed header beam, registered to compact FIRST sources. Their errors combine Condon (1997) beam-based terms, the registration scatter and a 0.3 arcsec floor. Correlations between epochs (shared reference sources, shared floor) are not modelled.
- **Archive depth and coverage.**
  - *ATLAS:* the median nominal nightly 5-sigma depths are c 20.37 and o 19.93 AB, over 239 c and 856 o nights between MJD 57240.28 and 61388.63. The coverage has seasonal gaps: four gaps longer than 60 d intersect the 2017-10 to 2020-09 onset window, two of them wholly inside (MJD 58351-58461, 110 d; 58721-58821, 100 d); the other two overlap it by 66 d and 2 d. Three intersections exceed 60 d after clipping to MJD 58027-59109.
  - *LoTSS:* one effective epoch (2019-10). The mosaic mixes observations from 2017-02 to 2020-10.
  - *VLASS:* four epochs, 2017-10 to 2025-10.
  - *NEOWISE:* ends in 2024-06. No usable AllWISE multi-epoch rows were found.
  - *X-ray:* no useful constraint in the searches made. No source lies within 60 arcsec in 2RXS, 1RXS, 4XMM-DR11, CSC 2.1 or 2SXPS (control cones return 5-94 sources), no Swift, XMM-Newton, Chandra or ROSAT pointing centre lies within 15 arcmin, and the field is outside eRASS1-DE. Empty cones and pointing-centre searches do not give a flux limit.
  - *Optical spectra:* none at the radio position in the SDSS DR19 records checked; DESI DR1 could not be checked (service error).
  - *General caveats:* seeing changes, chance foreground variables, flux lost to miscentring and the different sensitivity of each survey to extended emission all affect the multi-survey comparisons. None of them removes the VLASS contrasts.
  - *ZTF:* forced photometry at the radio position was not run.

**What the data show.**

1. **VLASS variability.**
   - 2017-10-01: 0.142 +- 0.120 mJy/beam (S/N 1.18; max |pixel| within 3 arcsec 1.84 sigma).
   - 2020-09-17: 1.972 +- 0.143; 2023-01-22: 1.260 +- 0.117; 2025-10-26: 0.948 +- 0.129.
   - Noise-only contrasts are 9.80 sigma for the 2017-2020 rise and 5.33 sigma for the 2020-2025 fade (two-position fit: 10.05 and 6.00). The last step alone, 2023 to 2025, is 1.80 sigma.
   - The 2020 peak is 4.94 times the 2017 sensitivity threshold (3 × rms) after correcting the 2017 flux scale, or 4.84 times if both epochs are corrected. This is a ratio to a nominal threshold, not a formal bound.
2. **Second instrument.**
   - ASKAP fixed-position fits (header beam) at the radio position give 2.35 +- 0.19 (1.367 GHz, 2020-12-31), 3.34 +- 0.23 (1.655 GHz, 2022-01-03), 2.03 +- 0.25 (0.887 GHz, 2022-03-23), 2.51 +- 0.24 (0.943 GHz, 2024-01-02) and 2.15 +- 0.18 mJy (1.367 GHz, 2024-11-27). Their S/N is 8.3-14.4.
   - A field-edge image (2024-01-08) gives 3.03 +- 0.78 mJy (S/N 3.9).
   - At the same band (1.367 GHz) the change from 2020-12 to 2024-11 is only 0.77 sigma.
3. **Registered ASKAP positions.**
   - Each of the six images with coverage was fitted with a free position and the fixed header beam, and registered to 6-7 compact FIRST sources. The beam orientation was corrected in this version (see Corrections).
   - Over 6 images the mean position is 0.42 arcsec from the Gaia-tied VLASS position (2-D distance 1.48, chi-square tail p = 0.33). It is 2.31 arcsec from the nucleus (2-D distance 8.13) and 3.24 arcsec from the quasar candidate (8.67). Without the field-edge image: 0.39, 2.35 and 3.19 arcsec (1.31, 8.09, 8.48).
   - If the 0.3 arcsec floor is treated as fully shared between images, the 6-image distances fall to 1.06, 5.93 and 7.04.
   - Per image, the offset from VLASS is 0.25-1.47 arcsec, and 3.01 arcsec for the field-edge image.
4. **Position.**
   - The raw VLASS position (212.4742308, +29.5437779) was tied to Gaia DR3 with 8 compact VLASS sources in the same tile. VLASS minus Gaia is -0.42 arcsec in RA and +0.06 arcsec in Dec, with a scatter of about 0.15 arcsec.
   - The tied position is 2.728 arcsec from the Pan-STARRS nucleus at PA 83 deg. The +-0.2 arcsec uncertainty is an adopted value based on the tie scatter, not a fitted error.
   - The eight matches were not logged, so the tie cannot be re-checked from this bundle.
5. **Apparent spectral slopes** (each assumes the flux was constant between the two dates; errors are noise only):
   - +0.80 +- 0.22 between 0.887 and 1.655 GHz (ASKAP, 79 d apart, beams 27 x 12 vs 12 x 6 arcsec);
   - -0.22 +- 0.14 between 1.367 and 3 GHz (105 d apart, 2020);
   - -1.64 +- 0.19 between 1.655 and 3 GHz (384 d apart, 2022/23);
   - -1.04 +- 0.20 between 1.367 and 3 GHz (333 d apart, 2024/25).

   A turnover moving to lower frequency is inferred from these slopes, not measured.
6. **Model comparison** (8 detections with a 5 % flux-scale floor; ASKAP values treated as uncontaminated detections):
   - one self-absorbed synchrotron component with a smoothly drifting turnover: chi-square 9.79 for 4 dof (nominal p = 0.044);
   - a steady optically thin host plus a fading transient: 32.79/4. The 2017 sensitivity threshold of 0.36 mJy/beam excludes the model’s 0.97 mJy component at 3 GHz if it is compact and steady at this position. Fainter components and extended emission resolved out by VLASS remain possible.
   - a fading power law with a changing index: 26.80/4.
   - **Without the 1.655 GHz point** (1.12 arcsec from the quasar candidate with catalogue `dec`, 1.60 with `dec_corr`), the three give 2.10/3, 7.83/3 and 4.70/3, so the evolving power law is then also acceptable. The preference for a turnover rests largely on that one image.
7. **Controls and nulls.**
   - *Additional controls (author-reported, unverified):* a negated-sky (mirror) run of the same search over this tile shows no event within 3 arcsec, and seeded repeats of other tiles were bit-exact. These are local checks, not a blind recovery test of the VLASS search. A targeted look-up in the RACS catalogues finds the published transient AT 2019ijn (0.3-1.1 arcsec).
   - *Nulls at or near the position (bounded by each survey's depth and search radius):* the quasar candidate's position in all four VLASS epochs; LoTSS at the radio position; the X-ray catalogue cones; Milliquas v8 (15 arcsec) and Gaia DR3 galaxy candidates (8 arcsec), as recorded in the search log.

## Measured

| Facility | Date | Frequency | Beam (arcsec) | Flux | Note |
|---|---|---|---|---|---|
| FIRST | 1993 | 1.4 GHz | 5 | no catalogue source | threshold about 1 mJy; local rms 0.14 mJy |
| NVSS | 1993-96 | 1.4 GHz | 45 | no catalogue source | nominal catalogue threshold 2.5 mJy |
| VLASS 1.1 | 2017-10-01 | 3 GHz | 2.68 x 2.24 | 0.14 +- 0.12 mJy/beam | undetected, 3 × rms sensitivity threshold 0.36 mJy/beam |
| LoTSS DR2 | 2019-10-20 | 144 MHz | 6 | no catalogue source within 69.8 arcsec | rms 0.094 mJy/beam |
| LoTSS DR3 | 2019-10 effective | 144 MHz | 6 | 0.03 +- 0.11 mJy (with a nucleus term) | fitted flux + 3σ = 0.362 mJy |
| VLASS 2.1 | 2020-09-17 | 3 GHz | 2.72 x 2.30 | 1.97 +- 0.14 mJy/beam | S/N 13.8 |
| ASKAP SB20531 | 2020-12-31 | 1.367 GHz | 16.2 x 8.6 | 2.35 +- 0.19 mJy | S/N 12.6 |
| ASKAP SB35223 | 2022-01-03 | 1.655 GHz | 12.4 x 6.3 | 3.34 +- 0.23 mJy | S/N 14.4 |
| ASKAP SB38488 | 2022-03-23 | 0.887 GHz | 27.4 x 11.9 | 2.03 +- 0.25 mJy | S/N 8.3 |
| VLASS 3.1 | 2023-01-22 | 3 GHz | 2.71 x 2.20 | 1.26 +- 0.12 mJy/beam | S/N 10.8 |
| ASKAP SB56529 | 2024-01-02 | 0.943 GHz | 22.0 x 11.2 | 2.51 +- 0.24 mJy | S/N 10.6 |
| ASKAP SB57004 | 2024-01-08 | 0.943 GHz | 24.0 x 10.9 | 3.03 +- 0.78 mJy | field edge; omitted from the spectral models and the plot |
| ASKAP SB68563 | 2024-11-27 | 1.367 GHz | 15.5 x 7.9 | 2.15 +- 0.18 mJy | S/N 12.1 |
| VLASS 4.1 | 2025-10-26 | 3 GHz | 2.50 x 2.33 | 0.95 +- 0.13 mJy/beam | S/N 7.4 |

**Optical.**
- ATLAS difference-image forced photometry at the radio position kept 4,211 of 4,969 exposures after the cuts in `context.json` (see Reproduce). We find **no secure optical counterpart**, but the photometry is not flat:
  - Three nights reach |S/N| >= 5, all in o: MJD 58513 (-6.07 sigma), 60375 (+7.65 sigma) and 60827 (-5.14 sigma). The +7.65-sigma night drops to +3.18 sigma without its single 149 +- 16 uJy exposure.
  - The calendar-year means for 2016-2026 are not constant: chi-square 33.76/10 (c) and 86.84/10 (o) using the rounded nightly table. MJD 60310 falls on 2024-01-01.
  - The 2020-21 mean exceeds the 2018-19 mean by +3.57 +- 1.10 uJy (c) and +4.43 +- 0.87 uJy (o).
  - Template offsets, correlated noise and host light could all produce this, and we do not interpret it.

**Infrared.** NEOWISE-R measures the 6 arcsec blend of the host, the quasar candidate and the radio position; 141 of 377 exposures survive the quality cuts in `neowise_field_control_v2.py` before the per-band error requirement.
- *Nominal W1 brightening of the blend, origin uncertain.* The selected MJD [58285, 59400) window (2018-06-16 up to 2021-07-05, 43 exposures) minus [0, 58027) (before 2017-10-01, 48 exposures) gives -0.0763 +- 0.0261 mag (2.92 sigma nominal). We compare mean exposure fluxes and propagate their standard errors.
  - The selected start omits three good exposures from the June visit. MJD [58284, 59400) gives -0.0776 +- 0.0255 mag (3.04 sigma). Including January 2018 with [58100, 59400) gives -0.0614 +- 0.0251 mag (2.44 sigma). Exposures within visits can be correlated and calibration drift is possible.
  - With exact AllWISE IDs and the same cuts for field and target, 1 of 33 controls brightened at least as much (field median +0.0206 mag). The June and January variants give 0 of 33 and 1 of 33 respectively. Of the 2,650 field W1 magnitudes in the main comparison, we dropped the 18 that lacked errors. Thirty controls are fainter than the blend. These ranks are descriptive.
  - The blend's centroid moved by (-0.02 +- 0.07, -0.10 +- 0.11) arcsec (E, N). The radio position lies 0.80 arcsec east and 2.42 arcsec north of the blend position. We see no significant shift toward the radio position. This test cannot identify the source of the change.
  - The rounded ZTF season table for the quasar candidate gives g means of 19.60 in 2018 and 19.87 in 2025. Galaxy light 3.91 arcsec away blends into the photometry, so apparent changes may depend on seeing. We omit the variability statistic because binning and clipping are incompletely documented (Left out).
  - Possible sources of the W1 change: the transient, the quasar candidate or the host.
- *W2 shows no significant change in the selected [58285, 59400) versus [0, 58027) comparison.* Dropping magnitudes without errors in both samples gives -0.0304 +- 0.0439 mag (0.69 sigma) for the blend. Of 2,642 field magnitudes in the main comparison, 1,361 lack errors, affecting all 33 controls. The field median is -0.0524 mag and 19 of 33 brightened at least as much. Detection-only selection can also bias this comparison. The original W2 statistics are provisional. We withdraw the drift inference, which would require signed fluxes or a censored-data analysis.

**Host spectrum.** The SDSS fibre on the nucleus (2006-02-28, before the transient) gives z = 0.07369, log [NII]/Halpha = -0.992 +- 0.021 and log [OIII]/Hbeta = +0.396 +- 0.014 (BPT class 1, star-forming). That is no optical AGN signature in this fibre. The fibre does not cover the radio position.

## Inferred

- **Distance.** For z = 0.07369, D_L is 333 Mpc (flat Lambda-CDM, H0 = 70, Omega_m = 0.3; 1.40 kpc per arcsec), or 344 Mpc (H0 = 67.7, Omega_m = 0.31; used in the radius below). If the source is in the galaxy, the projected offset is 3.8 kpc.
- **Host properties.** MPA-JHU medians give a stellar mass of about 2.3e9 solar masses and an SFR of 1.3 solar masses per year. Neither interval is available here. Assuming the total SFR traces distributed star formation at 333 Mpc, the original estimates at 1.4 GHz were about 0.15 mJy with Murphy et al. (2011) and 0.2 mJy with Bell (2003) (author-reported, unverified). The calibration branch, IMF conversions and spectral corrections were not recorded. These are rough scales only.
- **Host AGN status is unresolved.**
  - A separate CfA mirror result for Sartori et al. (2015) (author-reported, unverified) lists the host (0.44 arcsec) as a mid-infrared-selected AGN candidate in low-mass galaxies; both the Stern and Jarrett WISE criteria are flagged.
  - The WISE photometry is one blend: its position is 2.84 arcsec from the nucleus and 1.08 arcsec from the quasar candidate. A three-point flux-weighted centroid approximation (point sources at the nucleus, the quasar candidate and the radio position, for an extended galaxy) puts about 70 % of the W1 light on the quasar candidate. That does not settle the classification.
  - The nuclear fibre has star-forming BPT ratios. This does not rule out obscured activity or classify the radio position.
- **Radio luminosities.** Both estimates assume association with the candidate host at 333 Mpc. We use L_nu = 4 pi D_L^2 S / (1+z) at emitted frequency (1+z) nu_obs.
  - At observed 3 GHz (emitted 3.22 GHz), the superseded VLASS 2020 pipeline difference flux of 1.79 mJy gives 2.21e29 erg/s/Hz. It has no separate error column.
  - At observed 1.66 GHz (emitted 1.78 GHz), the RACS-high catalogue peak of 2.93 +- 0.35 mJy gives (3.62 +- 0.43) × 10^29 erg/s/Hz before blending uncertainty.
- **Infrared and optical limits.**
  - The nominal per-season 3-sigma limits on any brightening of the blend after 2017-10 are nuLnu(3.4 um) up to about 1.33e42 erg/s, and nuLnu(4.6 um) up to 1.32e42 erg/s after dropping two censored W2 magnitudes (provisional original maximum 1.38e42). These assume 333 Mpc.
  - The ATLAS median depths correspond to absolute magnitudes of about -17.2 (c) and -17.7 (o) per night, before K-correction or extinction.
- **Size and speed: conditional and illustrative.**
  - *Assumptions:*
    - the source is associated with the host;
    - its emission is one synchrotron self-absorbed component with the Chevalier (1998) eq.-1 shape (p = 3), with equipartition (epsilon_e = epsilon_B) and a filling factor of 0.5 (Chevalier eq. 13);
    - the smooth drift fitted to non-simultaneous, possibly blended fluxes describes it.
  - *Fitted parameters:* the fit's nu_p is the frequency where the optical depth is 1. It falls from 1.52 GHz (2020.7) to 1.23 (2022.0), 0.89 (2024.0) and 0.67 GHz (2025.8), while F_p = S(nu_p) stays near 2.6 mJy (its decline time hit the 200-yr fit bound). The spectral maximum lies at 1.1365 nu_p and 1.029 F_p, i.e. about 1.40 GHz in 2022.
  - *Radius:* in 2022.0, R is about 6.5e17 cm with (nu_p, F_p), or 5.8e17 cm with the spectral maximum. The nearby-source scaling uses observed F_p and nu_p directly. Using the luminosity convention above scales the flux term by (1+z)^(-9/19) and the inverse frequency term by (1+z)^(-1), giving a radius factor (1+z)^(-28/19) of about 0.90. This extra factor is outside the quoted speed range.
  - *Mean-speed scenarios (2022 radius / age):* dividing R by the time since an assumed launch gives 0.16c (onset 2017.75) and 0.27c (2019.5) in observer time, or 0.17c and 0.29c after correcting the time (only) to the source frame. With the spectral-maximum radius these are 11 % lower. Across these conventions that is about 0.14-0.29c, i.e. mildly relativistic, if the distance, geometry and launch assumptions hold. At 2022.0 the smooth fit itself grows at dR/dt of about 0.11c (observer time).
  - An onset as late as 2020.5 would need 2.63c to reach the model radius at the first detection, so we do not quote it. Radio emergence need not date the launch.
  - The model applies only after onset: extrapolated back to 2017.75 it predicts 2.82 mJy at 3 GHz, against the 0.14 measured.
  - Free-free absorption by dense surrounding gas can also produce a peaked, drifting spectrum without fast expansion; it was not tested.
- **Interpretations, in our order of preference (judgement, not computed):**
  1. A radio transient in the host's disc: a circumstellar-interacting or relativistic supernova, or an off-axis jet.
  2. A tidal disruption away from the galaxy centre.
  3. Variability of an AGN in the host nucleus. This is disfavoured by the offset and the nuclear spectrum, but the mid-infrared AGN flag is unresolved and obscured activity is possible.
  4. An unrelated background or chance foreground radio variable at the radio position. VLASS fits the quasar candidate's position separately and finds no significant flux there, but another object at the radio position is not excluded.

  Recurrent variability, a jet knot, or propagation effects such as scintillation are not excluded either. None of these removes the measured variability.

## Confidence

- **High (judgement)** that the radio source varied: 9.8-sigma rise, 5.3-sigma fade, three VLASS detections and ASKAP detections at a consistent registered position.
- **Moderate** that it is offset from the nucleus by about 2.7 arcsec. The Gaia-tied VLASS offset is not independently re-checkable here, and the ASKAP distances omit correlated errors.
- **Low to moderate** on the host association, the nature, and any expansion speed.
- The probabilities quoted are nominal: they use the stated measurement errors (with a 5 % flux-scale floor in the model fits, and registration and floor terms in the positions) and no correction for search trials.

## Left out

- **ASKAP images:** SB20532 (no coverage). SB57004 (field edge, S/N 3.9) was fitted and is kept in the 6-image position mean, but is left out of the plot and the spectral models. The ASKAP fluxes are unregistered fixed-position fits, even though the image frames shift by up to about 3 arcsec.
- **RACS catalogue positions.** For mid, high and low2 the separations from VLASS are 3.57, 2.75 and 0.98 arcsec using `dec`, or 4.04, 2.12 and 0.64 arcsec using `dec_corr`. RACS-high is 1.12 or 1.60 arcsec from the quasar candidate, respectively. We use the registered image fits for localization.
- **LoTSS:**
  - DR2 has no source within 69.8 arcsec.
  - DR3 has ILTJ140953.69+293235.4 (0.571 +- 0.194 mJy total) 2.89 arcsec from the radio position, between the nucleus and the quasar candidate. Its deconvolved major axis is 7.5 +- 2.6 arcsec. Extended emission can bias the point-source decomposition.
  - Forced fits at the radio position give 0.253 +- 0.089 (point alone), 0.029 +- 0.111 (with a nucleus term, correlation -0.60) and -0.086 +- 0.128 mJy (with nucleus and quasar terms). The limit uses the second fit on a mixed-epoch mosaic (fitted flux + 3σ = 0.029 + 3 × 0.111 = 0.362 mJy). Neither the possible extension nor the RACS coordinate choice affects the VLASS contrasts.
- **Missing coverage:** RACS-low1 (2019/20) has no catalogue coverage of this field in DR1, so among the data checked there is no ASKAP point before the rise. The X-ray searches give no useful constraint (Evidence).
- **Superseded values:**
  - the VLASS pipeline difference fluxes (0.05, 1.79, 1.15, 0.80 mJy), except in one luminosity line;
  - an earlier 2.29 arcsec offset, which was the eastward component of the raw (untied) separation of 2.32 arcsec;
  - an earlier field-star result for NEOWISE ("3 of 9"), which merged IDs, and a first rebuild that kept W2 magnitudes without errors (22 of 33); see Corrections;
  - an earlier summary statement that every ASKAP image lies within 1.4 arcsec of VLASS, which left out the field-edge image.
- **Checks not done, failed or inconclusive:**
  - ZTF forced photometry at the radio position. For the quasar candidate, all 830 public rows have zero flags. Excluding 66 rows from field 1673 leaves 347 g and 417 r in field 628. The rounded half-year table contains 343 g and 414 r, with four g and three r omissions of unknown cause. The singleton 2025.5 r season lacks an error, leaving 756 measurements in seasons with errors. The original bin edges and clipping rule are undocumented.
  - zero usable AllWISE multi-epoch rows;
  - The ATLAS excursions and yearly offsets and the seeing-sensitive ZTF changes remain inconclusive. The 2016-2026 annual comparison omits five surviving o exposures on three nights in 2015, when there were no c data. See Reproduce for the exposure cuts.
  - For the NEOWISE blend, the nominal W1 brightening has uncertain origin. W2 shows no significant change in the selected comparison (Measured). With the same exposure cuts and per-band error requirement, MJD >=59549 minus [0, 58027) gives W1 -0.045 +- 0.028 and W2 -0.031 +- 0.045 mag, both inconclusive.
  - An inverse-variance constant fit to all 21 corrected W2 seasonal magnitudes gives chi-square 33.02/20 (nominal p = 0.034). Correlations, censoring and multiple tests preclude inferring drift.
  - DESI DR1 (service error, not retried);
  - Zenodo (HTTP 403 on 7 initial calls and 4 retries);
  - the VizieR Sartori query timed out. The separate CfA mirror result is author-reported, unverified. The SIMBAD join failed before a successful object search, and VSX timeouts preceded the successful retry (known_check).
  - the original Gaia-tie match list (not logged). The target-specific PR scan was incomplete, and the 24-sample cross-match output was unavailable (known_check).
  - free-free absorption fits;
  - a blind injection-recovery test of the VLASS search.
- **Not claimed:** the physical nature, the host association, precise SSA parameters, and any X-ray property.

## Open questions

**Test the extrapolation with near-contemporaneous radio measurements from about 0.4 to 10 GHz.** Use VLA L through X bands plus a low-frequency P-band or uGMRT measurement. Localize the variable component at subarcsecond resolution in the high-frequency bands. At 0.4 GHz even 1 arcsec requires a baseline of about 155 km (wavelength divided by angle), beyond those setups. Model the nucleus, quasar candidate and extended emission in each coarser beam, or bound their contributions. Blending can mimic a peak. If those bounds allow both a peak and a power law, the test is inconclusive.

The smooth single-component model in `verify.py` makes these predictions for 2027.0.
- nu_p = 0.55 GHz, with the spectral maximum near 0.62 GHz at about 2.55 mJy;
- about 1.4, 0.72, 0.36 and 0.22 mJy at 1.5, 3, 6 and 10 GHz;
- a slope of -1.0 from 3 to 10 GHz;
- a compact source at the Gaia-tied position.

The 0.8 and 1.2 GHz boundaries and the 2-3 mJy peak range below are illustrative decision thresholds. Compare the measurements and contamination bounds with the prediction for the actual epoch. One spectrum tests the shape. Repeat matched observations to measure a drift or establish steadiness.
- **Consistent with the extrapolation.** A maximum below about 0.8 GHz at 2-3 mJy would fit this scenario. Inferring size still requires the distance, geometry, equipartition and single-component SSA assumptions. A speed also needs an age.
- **Inconsistent with the extrapolation.** A maximum above about 1.2 GHz, a flat spectrum at the 2020-2025 flux level or a 3 GHz flux above 1.26 mJy (the 2023 value) would challenge the prediction if the differences exceed the uncertainties and possible blending.
- **Points to free-free absorption** (no fast outflow needed): a low-frequency cutoff much steeper than nu^2.5.
- **Refutes the offset from the nucleus:** locating the same variable component on the nucleus at sub-arcsecond resolution. Identification requires consistent flux evolution and spectrum. A detection at the quasar candidate could be another source. Even if it is the same variable component, that position is itself off-nuclear and would revise the localization and possible association.

**Other checks:**
- an optical spectrum at the radio position, including the SDSS child object 0.86 arcsec away;
- X-ray/UV (Swift);
- a spectrum of the quasar candidate;
- ZTF forced photometry at the radio position, 2018-2021.

## Reproduce

Run `python3 -I -B findings/code/vlass-j140953-2932-offnuclear-radio-transient/verify.py`. It uses the standard library only. It recomputes these derived summaries from the bundled tables:
- VLASS flux-scale ratios (from the neighbour table), contrasts and threshold ratios;
- ASKAP slopes and same-band change, from the fixed-position fluxes (with a parity check of the stored S/N column);
- registration means, both samples and with the floor shared, by combining the per-image rows of `askap_registered_centroids.csv` (the per-image fits themselves come from `reg_centroid_v2.py`);
- the LoTSS limit (from the stored fit results);
- the SSA fit, the alternative models and the drop-one variants, the radius conventions, the mean-speed scenarios, dR/dt and the 2027.0 extrapolation;
- the luminosities;
- the ATLAS outliers, calendar-year chi-square and gaps;
- the NEOWISE target seasons, limits (with a parity check against the two limit tables), selected and late offsets, W2 constant fit and centroid, recomputed from the target exposures;
- a summary of the precomputed field-control table;
- the host line ratios.

It takes the image-level measurements and the Gaia tie as given. The earlier registration was run with `reg_centroid_v2.py` (astropy/scipy) on the public CASDA cutouts and the FIRST catalogue; the bundled registration record is `askap_registration_v2.json`. For `first.tsv` use the CfA VizieR ASU-TSV service, FIRST 2014Dec17 (`VIII/92/first14`), all columns sorted by distance within 600 arcsec of 212.47423 +29.54378 deg, maximum 200 rows. The 2026-12-14 response (SHA-256 `92640ae11cf2354eff3d35dc2dfc08da78ccda5e3c5d848afb6dd01cc0598ced`) and its CSV extract `first_2014dec17_10arcmin.csv` (SHA-256 `11ad74590640b9114394f40a0c9831281e0dbad85ce248e47140bfe3c0e9ce19`) are not bundled.

The NEOWISE field control comes from `neowise_field_control_v2.py`, run on `neowise_field_exposures.csv` (26,016 rows, retrieved 2026-12-15, SHA-256 `0de0522a9bb98f15e4834f3d5f3dfcddd375d7f28497cb13b2d96cb99de31651`, not bundled). The IRSA TAP NEOWISE-R single-exposure `neowiser_p1bs_psd` cone has a nominal radius of 3 arcmin around 212.4741 +29.5431 deg with W1 13-16.5 per exposure. It includes the target. Eight rows are beyond 180 arcsec from the printed centre (maximum 180.078 arcsec). None contributes to the 33 controls. The script excludes separations <=10 arcsec locally and requires >=80 good exposures per field ID. The 5 arcsec target input is bundled as `neowise_target_exposures.csv`. The field log includes the window variants.

The separate `neowise_ztf_rechecks.py` reads the target file and bundled `ztf_companion_qso_seasons.txt`. It skips the raw row comparison unless supplied with `ztf_companion_qso_lc.csv` (not bundled, SHA-256 `68f8028b0b8e25f3568434dc97a67dc3f5da605e8f01272cc4ff636e6f3c5caf`). The IRSA ZTF light-curve service query on 2026-12-15 used the public light-curve table, a cone around 212.47430 +29.54284 deg, g and r, all epochs. The cone radius and release number were not recorded.

The bundled `atlas_nightly.csv` is a reduction of the ATLAS forced-photometry server's difference-image table for the radio position (212.474365 +29.543761 deg, o and c, MJD 57000 through retrieval on 2026-12-14, no server-side cuts). The input `atlas_fp_diff_MJD57240-61389.csv` is not bundled (SHA-256 `cabe54c7a094f0cbbb7cc9c39a3f0e4e329e5bea5897aa3f0954e61cff276ac5`). We require err = 0, 0 < duJy < 100, chi/N < 5 and mag5sig > 18.5 (`context.json`). The VLASS stamp table for the two-position fit, the ASKAP fitting library for the fixed-position fluxes and the Gaia-tie match list are unavailable here.

For the local cone, run `python3 -I -B findings/code/vlass-j140953-2932-offnuclear-radio-transient/skydex_cone_j140953.py .` from a clean clone at the logged revision with the script available. It uses the standard library and read-only git commands. Run `skydex_merged_xm_j140953.py .` the same way for the expanded local scan. Both exclude untracked files. Only counts and target information are reported. Other rows were redacted as unrelated unpublished work. The historical comparison in `known_check_2026-12-15.json` also included sparse assets and later changes. Repeating that search requires gh and `--remote --compare-to=3453ff4407b8`.

The archived PR logs support file counts and name checks only. We ran `closed_pr_scan.py --receipt` on the original private multi-object log, correcting its mislabeled closed listing. This rechecks the logged hits only. A new `--live` search requires gh and may cover a different set of PRs.

**References:**
- Salzer et al. 2001 (2001AJ....121...66S); Salzer et al. 2002 (2002AJ....123.1292S); Salzer et al. 2005 (2005AJ....130.2584S) (KISS);
- 2020ApJS..249....3A (host redshift);
- Sartori et al. 2015 (2015MNRAS.454.3722S);
- Chevalier 1998 (ApJ 499, 810);
- Condon 1997 (PASP 109, 166);
- Bell 2003 (ApJ 586, 794);
- Murphy et al. 2011 (ApJ 737, 67);
- Kauffmann et al. 2003 (MNRAS 346, 1055);
- Kewley et al. 2001 (ApJ 556, 121);
- Stern et al. 2012 and Jarrett et al. 2011 (WISE AGN criteria, as applied by Sartori et al.).

## Corrections

- 2026-12-15, before posting (independent review):
  - **NEOWISE field control:** the first version grouped exposures by AllWISE ID read as 64-bit floats, which merged 149 field sources into 19. With exact IDs, 1 of 33 field sources (not 3 of 9) changed as much as the blend in W1. We report a nominal W1 brightening of the blend, origin uncertain. A first rebuild treated W2 magnitudes without errors as detections; with the same rule for field and target, W2 shows no significant change in the selected window relative to baseline and the field-drift reading is withdrawn.
  - **ASKAP registration:** the first version fitted each image with the beam's major axis mirrored about north (PA -BPA instead of +BPA for images whose x axis increases westward). The corrected fit moves the mean offsets from 0.50/2.23/3.27 to 0.42/2.31/3.24 arcsec. The registration record includes the accepted reference fits, shifts and error covariances.
  - **Other changes:**
    - spectral-slope labels and epoch gaps added;
    - the 2020.5 onset dropped;
    - SSA scales relabelled;
    - "no optical transient" replaced by "no secure optical counterpart" with the calendar-year test;
    - FIRST/NVSS brightening bound removed;
    - host association made conditional;
    - Sartori et al. (2015) AGN flag added;
    - dates corrected: SDSS 2006-02-28, RACS-mid 2020-12-31;
    - ASKAP fluxes described as potentially contaminated estimates, X-ray and archive nulls bounded, speeds labelled as 2022 radius/age scenarios.
