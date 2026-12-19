---
id: vlass-j213155-1048-radio-brightening
name: "VLASS J213155.48−104842.8"
short_description: "VLASS (3 GHz) and ASKAP RACS (1367.5 MHz) found this compact radio source brighter in 2023–2025 than in 2017–2020."
claim: >-
  Independent VLASS and ASKAP RACS measurements show a candidate radio brightening at VLASS J213155.48−104842.8.
  At 3 GHz, VLASS measured 0.349 ± 0.128 mJy/beam in November 2017, 0.244 ± 0.166 mJy/beam in October 2020,
  1.344 ± 0.139 mJy/beam in March 2023 and 1.882 ± 0.161 mJy/beam in September 2025.
  Each later measurement exceeded each earlier one by 5.08–7.47σ.
  At 1367.5 MHz, ASKAP RACS measured 0.448 ± 0.184 mJy/beam in December 2020 and 2.278 ± 0.189 mJy/beam
  in December 2024, an increase of +1.830 ± 0.264 mJy/beam (6.93σ).
  ASKAP EMU detected the source at 2.022 ± 0.033 mJy/beam (943.5 MHz, June 2025) and ASKAP FLASH
  at 2.265 ± 0.068 mJy/beam (855.5 MHz, December 2025).
  Values use bilinear interpolation at a fixed position. Uncertainties reflect local map noise alone.
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-17"
viewer: data-plot
images:
  cutout: null
  survey: legacy
  fov_arcsec: 36
coords:
  ra_deg: 322.98115654
  dec_deg: -10.81187945
  epoch_mjd: null
identifiers:
  - "VLASS J213155.48-104842.8"
  - "RACS_2128-12_4763"
  - "RACS_2129-09_3893"
  - "Legacy DR10 10995399439419864"
summary_rows:
  - label: "VLASS · 3 GHz"
    value: "0.244 ± 0.166 to 1.344 ± 0.139 mJy/beam"
    dim: "October 2020 to March 2023. VLASS also measured 0.349 ± 0.128 in November 2017 and 1.882 ± 0.161 in September 2025."
  - label: "ASKAP RACS · 1367.5 MHz"
    value: "0.448 ± 0.184 to 2.278 ± 0.189 mJy/beam"
    dim: "December 2020 to December 2024. The increase was 6.93σ (bilinear, map noise only)."
  - label: "ASKAP RACS · 887.5 and 943.5 MHz"
    value: "0.796 ± 0.238, 1.218 ± 0.200, 2.001 ± 0.213 mJy/beam"
    dim: "April 2019 and April 2022 (887.5 MHz), January 2024 (943.5 MHz)"
  - label: "ASKAP EMU and FLASH · 943.5 and 855.5 MHz"
    value: "2.022 ± 0.033 and 2.265 ± 0.068 mJy/beam"
    dim: "June 2025 (EMU) and December 2025 (FLASH). EMU agrees with RACS-low3 at 943.5 MHz (0.10σ)."
  - label: "Optical source"
    value: "Legacy DR10 10995399439419864"
    dim: "Galaxy, r 20.07, photometric z 0.46 ± 0.18, 0.27 arcsec from the radio position"
viewer_data:
  export_pill: "VLASS and ASKAP RACS both found the compact radio source brighter in 2023–2025 than in 2017–2020. The same-frequency RACS increase was 6.93σ."
  plot:
    mode: timeseries
    title: "Radio brightness at the fixed position by telescope and band"
    x_label: "Observation start (MJD, UTC)"
    y_label: "Bilinear value at the position (mJy/beam)"
    y_ref: 0
    y_min: -0.2
    y_max: 2.8
    series:
      - label: "VLASS 3 GHz"
        color: "#2963b9"
        style: points
        points:
          - [58080.093, 0.349, 0.128]
          - [59145.156, 0.244, 0.166]
          - [60020.772, 1.344, 0.139]
          - [60939.206, 1.882, 0.161]
      - label: "RACS 1367.5 MHz (mid, mid2)"
        color: "#d5741c"
        style: points
        points:
          - [59211.326, 0.448, 0.184]
          - [60658.368, 2.278, 0.189]
      - label: "RACS-high 1655.5 MHz"
        color: "#be502c"
        style: points
        points:
          - [59607.255, 1.038, 0.184]
      - label: "RACS 887.5 MHz (low1, low2)"
        color: "#6854a1"
        style: points
        points:
          - [58603.931, 0.796, 0.238]
          - [59684.962, 1.218, 0.200]
      - label: "ASKAP 943.5 MHz (RACS-low3, EMU)"
        color: "#008575"
        style: points
        points:
          - [60317.299, 2.001, 0.213]
          - [60832.664, 2.022, 0.033]
      - label: "ASKAP FLASH 855.5 MHz"
        color: "#8a6d1f"
        style: points
        points:
          - [61031.282, 2.265, 0.068]
reproduce:
  command: "python3 -I -B findings/code/vlass-j213155-1048-radio-brightening/verify.py"
  files:
    - path: findings/code/vlass-j213155-1048-radio-brightening/verify.py
      label: "Standard-library verifier: significances, differences, gain-term variants, control medians, separations, plot points; optional re-measurement of archive cutouts"
    - path: findings/code/vlass-j213155-1048-radio-brightening/measurements.json
      label: "Per-epoch measurements: value, local rms, estimator, annulus, beam, DATE-OBS, product or cube ID, cutout SHA-256"
    - path: findings/code/vlass-j213155-1048-radio-brightening/archive.json
      label: "Archive retrieval steps, review beam fits, VLASS and RACS field controls, RACS catalogue rows, counterparts, ancillary results"
    - path: findings/code/vlass-j213155-1048-radio-brightening/searches.json
      label: "Novelty and archive search records"
    - path: findings/code/vlass-j213155-1048-radio-brightening/manifest.json
      label: "SHA-256 digests of the bundled inputs"
    - path: findings/code/vlass-j213155-1048-radio-brightening/followup_census.csv
      label: "Derived census of the 81 later CASDA products attempted and 2 not tried: status, product, date, band, values, cutout SHA-256"
  data_inputs: >-
    CADC VLASS Quick Look Stokes I tile T08t33.J213009-103000, epochs 1.1, 2.1, 3.1 and 4.1, fetched with
    caom2ops/sync (CIRCLE 322.98115654 −10.81187945 0.16). CASDA Stokes I continuum images of the Rapid ASKAP
    Continuum Survey covering the position, cut out with radius 90 arcsec at the same centre, and 81 further
    CASDA products attempted at 100 arcsec radius, including 60 of 62 standard Stokes I images (VAST, VAST pilot,
    engineering VAST, EMU, FLASH, guest observations), 20 VAST pilot Q/U images and one P248 cube; two REJECTED VAST
    images were skipped. Outcomes and available hashes are in followup_census.csv. Names, cube IDs and SHA-256
    digests of the 24 measured ASKAP cutouts are in measurements.json; the SB69300 Selavy component table
    (catalogue-39075) was read after authenticated CASDA staging; request details are in archive.json.
credit:
  observed_by: "VLA Sky Survey (VLASS, NRAO) and CSIRO ASKAP RACS, EMU and FLASH teams"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS and ASKAP (RACS, EMU, FLASH)"
  release: "VLASS Quick Look epochs 1.1–4.1 via CADC. RACS-low1, mid, high, low2, low3 and mid2, EMU (SB74303) and FLASH (SB80558) continuum images via CASDA; RACS AS110 catalogues and the RACS-low3 source catalogue."
  usage_rules: >-
    Only derived measurements and code are attached; no image pixels are redistributed. Obtain the original
    images from the archives under their survey terms. The National Radio Astronomy Observatory is a facility
    of the National Science Foundation operated under cooperative agreement by Associated Universities, Inc.
    We used the Canadian Astronomy Data Centre and the CSIRO ASKAP Science Data Archive. ASKAP is part of the
    Australia Telescope National Facility. This work uses data from Inyarrimanha Ilgari Bundara, the CSIRO
    Murchison Radio-astronomy Observatory. We acknowledge the Wajarri Yamaji People as Traditional Owners and
    native title holders of the Observatory site. Optical identification uses the DESI Legacy Imaging Surveys
    DR10 and Gaia DR3; infrared values use AllWISE and NEOWISE (IRSA); optical light curves and difference
    images use ZTF (IRSA); X-ray catalogue checks use HEASARC.
known_check:
  date: "2026-12-17"
  sources:
    - >-
      Dates use US Eastern time; full records in searches.json. Skydex findings at commit
      6358617b66c359536a15bcce7da69387070f0bf1 (all 14,981 text files under findings, including code directories)
      were scanned for J213155, J2131−1048, 213155−1048, 21:31:55, 21 31 55, 322.981, Legacy DR10 10995399439419864,
      Gaia DR3 6893096955854970624, J213155.76, RACS_2128-12_4763 and RACS_2129-09_3893, and for any decimal RA/Dec
      pair within 60 arcsec. No match; positive controls at VLASS J064749.29−154331.6 and VLASS J093308 returned their
      entries. An independent screen of the public Skydex listings (search guide, index, sitemap, GitHub tree
      96eaed98, ten VLASS pages, five VLASS catalogues; 2,796 parsed coordinate pairs) found no alias and no position
      within 60 arcsec; it covers text and paths, not every attachment.
    - >-
      Skydex checker, final runs (2026-12-16 from 23:18 EST): no internal duplicate; SIMBAD clear within 30
      arcsec; no Gaia DR4 black hole candidate within 20 arcsec, DR3/DR4 NSS
      orbit or DR4 planet within 15 arcsec, confirmed exoplanet within 30 arcsec, VSX variable within 20 arcsec or
      ALeRCE/ZTF object within 15 arcsec. Gaia DR3 returned 6893096955854970624 (G 17.39, 3.6 arcsec) and
      6893096955854262016 (G 15.35, 6.0 arcsec). The checker's NED TAP query still timed out; the NED object
      search below succeeded. The literature lookup was skipped (no standard designation). Run 1 (about 19:29)
      returned SIMBAD HTTP 404 and a NED timeout; reruns at 19:31–19:36 returned VSX HTTP 404.
    - >-
      TNS: the first scripted queries (30 arcsec target cone and an AT 2022lri control) both returned errors. The
      directly documented 60 arcsec anonymous CSV cone returned only a header, while the same query at AT 2021jve,
      run alongside, returned AT 2021jve. Browser-agent name and 60 arcsec cone searches returned header-only CSVs;
      there the AT 2022lri name control succeeded, while the cone controls timed out or were rate-limited. A separately
      reported retry gave an empty 30 arcsec target cone with a working AT 2022lri cone control.
    - >-
      NASA ADS full text: full:"J213155" full:"−104842", full:"J213155-104842", full:"J2131-1048" and
      full:"J2131.0-1048" OR full:"J2131.8-1048" OR full:"J2131.9-1048" returned zero records; the field control
      full:"J210144" returned three. Neighbouring seconds returned one SPHEREx ultracool-dwarf library whose source
      puts the fragments on unrelated rows (e.g. J213154.43−011939.3). On 2026-12-16, exact-phrase searches for seven
      name forms ("J2131-1048", "J2131−1048", "J2131-104", "J213155-1048", "J213155.4", "J213155.5", "2131-1048")
      returned no records. The 11 records matching both fragments of the split search full:"J2131" full:"−1048"
      were screened by title, subject and catalogue context: catalogues of bright radio, blazar, X-ray and γ-ray
      sources, a QSO absorption catalogue, an SU UMa dwarf-nova survey, two galaxy-cluster papers (the VENUS list's
      only J2131 cluster lies at Dec −40.3°) and nuclear data. Screening found none concerning this position, but the positions behind every hit were not
      established. Separately, full:"J2131-10" returned one record (a z = 6.45 quasar at Dec −44°), and the B1950-style fragment
      full:"2129-110" returned four non-astronomical records (language processing, mathematics, nuclear physics).
      arXiv all-fields searches returned zero; Zenodo returned zero once, then HTTP 403, so no fresh
      Zenodo negative is claimed.
    - >-
      SIMBAD CDS failed; the CfA mirror returned no object within 60 arcsec, none within 130 arcsec in a 0.1° cone,
      and no identifier matching J2131-104. In a 0.5° SIMBAD cone the nearest radio source is NVSS J213159−104646 at
      about 132 arcsec. Survey catalogues place a radio neighbour 130–132 arcsec away (GLEAM 130.42, NVSS 130.5,
      RACS-mid 131.05, TGSS 131.78, RACS-low1 132.49 arcsec), plausibly that source; RACS-low2 and low3 have
      components at 1.34 and 2.23 arcsec. VSX (VizieR B/vsx/vsx, IDIA mirror, about 19:57) returned no variable within
      130 arcsec; the same query at 1800 arcsec returned 43 rows (nearest 152.2 arcsec) as a positive control; the CfA
      mirror returned a query error and the CDS mirror an HTML error page. NED near-position search (1 arcmin, 2026-12-16 23:31 EST):
      18 objects, none with a redshift; nearest WISEA J213155.76−104843.2 (UvS) at 4.3 arcsec, consistent with the blended
      neighbour in Confidence; next an IrS at 21.2 arcsec; the only galaxy, WISEA J213152.05−104853.5, at 51.6 arcsec.
    - >-
      Published samples checked by position, no match within 60 arcsec: 25 coordinate extracts from 24 papers,
      including VLASS TDEs (arXiv 2310.03791), VLASS fast transients (2506.04522), RACS TDEs (2407.12097), the VAST
      pilot (2406.08371), VAST extragalactic DR1 (2602.22739; nearest 16,349 arcsec) and the Gordon et al. VLASS
      variables subset (2508.00976), whose epoch 1/2 selection is insensitive to this pattern. 22 VAST DR1 catalogue
      tables have no entry nearby. These checks use parsable tables and can miss supplements.
    - >-
      Posting-day searches, 2026-12-17 00:00–00:27 EST (earlier searches 2026-12-16): live Skydex main (commit
      e78d8a77) code search for
      J213155, J2131-1048, 2131-10, 322.981 and the Legacy, Gaia and WISEA IDs returned nothing (control VLASS
      303); PR title/body search (open and closed) found none (control VLASS 36); changed files of all 167 open
      PRs and the 36 VLASS- and 23 RACS-titled PRs had only unrelated numeric matches. OpenAlex search and full
      text: zero for the J-names, WISEA name, Gaia and Legacy IDs and J2131-10; 322.981 matched 16 unrelated works
      (one an IBIS catalogue source at Dec +36°). DataCite (Zenodo's DOI registry): zero for the same names and
      IDs (6 of the 13 OpenAlex strings; control VLASS 250). The arXiv API query for J213155 returned zero; the other
      arXiv queries hit HTTP 429 or no response, and both Zenodo routes (API, web search) returned HTTP 403 (TEMP);
      OpenAlex and DataCite are partial substitutes, and the 2026-12-16 arXiv (0) and Zenodo (0, then 403)
      results stand. GitHub-wide code and issue/PR search (00:26 EST) for J213155.48, J213155-104842, J2131-1048,
      RACS_2128-12_4763, RACS_2129-09_3893, "322.981 -10.812", "322.9812 -10.8119" and the Legacy and Gaia IDs: zero
      each (control VLASS 519 issues). General web searches for the J-name, both RACS IDs and the decimal position
      found no mention. ExoFOP has little relevance to a radio claim.
  result: >-
    The galaxy, the WISE source, the Gaia star and two RACS catalogue components were known. No previous report
    of this variability found in the searches listed. Zenodo and most arXiv queries failed on 2026-12-17, the
    substitute indexes are partial and indexing is incomplete, so priority is provisional. Refresh these checks if posting later.
reported_to: "not yet"
---

## Evidence

**VLASS (3 GHz).** The VLA measured 0.349 ± 0.128 mJy/beam in 2017 and 0.244 ± 0.166 in 2020, followed by 1.344 ± 0.139 in 2023 and 1.882 ± 0.161 in 2025. Each later value exceeded both earlier values by **5.08–7.47σ** (bilinear, local map noise only).

**ASKAP RACS (1367.5 MHz).** ASKAP independently measured 0.448 ± 0.184 mJy/beam on 2020-12-28 and 2.278 ± 0.189 on 2024-12-14. The same-frequency increase was **+1.830 ± 0.264 mJy/beam** (6.93σ, bilinear, local map noise only).

**Position and flux.** The 2023/2025 VLASS fits lie 0.44/0.13 arcsec from Legacy DR10 galaxy 10995399439419864 and 3.77/3.65 arcsec from Gaia DR3 6893096955854970624 (parallax 3.853 ± 0.108 mas) after projecting the star to the radio epochs. Simultaneous fits give 1.53/1.95 mJy/beam at the galaxy and −0.14/−0.15 at the star. Six primary RACS image peaks lie 1.26–2.59 arcsec from the radio position.

**Other ASKAP bands.** RACS detected the source at 887.5 MHz (2022) and 943.5 MHz (2024). The weak forced measurement at 1655.5 MHz was 5.6 times local noise. EMU measured 2.022 ± 0.033 mJy/beam at 943.5 MHz on 2025-06-06, agreeing with RACS-low3 at 943.5 MHz (0.10σ). FLASH measured 2.265 ± 0.068 mJy/beam at 855.5 MHz on 2025-12-22.

**Catalogues.** RACS-low2 (1.321 ± 0.212 mJy/beam, 1.34 arcsec), the unscaled [RACS-low3 catalogue](https://doi.org/10.25919/632w-cs51) (2.241 ± 0.239, 2.23 arcsec) and the 2024 SB69300 Selavy table (2.461 ± 0.179, 0.74 arcsec) each list a single unflagged component. RACS-low1, mid and high list none within 129 arcsec.

## Measured

At the fixed position, we report bilinear (primary) and nearest-pixel values in mJy/beam. S/N uses local noise (1.4826 × MAD) or, in parentheses, median catalogue noise within 10 arcmin.

| Date | Survey, MHz | Cube | Bilinear | Nearest | S/N (cat.) |
|---|---|---|---:|---:|---:|
| 2017-11-23 | VLASS 1.1, 3000 | — | 0.349 ± 0.128 | 0.309 | 2.7 |
| 2019-04-30 | RACS-low1, 887.5 | 19549 | 0.796 ± 0.238 | 0.814 | 3.3 (1.9) |
| 2020-10-23 | VLASS 2.1, 3000 | — | 0.244 ± 0.166 | 0.265 | 1.5 |
| 2020-12-28 | RACS-mid, 1367.5 | 77861 | 0.448 ± 0.184 | 0.461 | 2.4 |
| 2022-01-28 | RACS-high, 1655.5 | 353974 | 1.038 ± 0.184 | 1.120 | 5.6 (4.3) |
| 2022-04-15 | RACS-low2, 887.5 | 425347 | 1.218 ± 0.200 | 1.219 | 6.1 |
| 2023-03-17 | VLASS 3.1, 3000 | — | 1.344 ± 0.139 | 1.465 | 9.7 |
| 2024-01-08 | RACS-low3, 943.5 | 264934 | 2.001 ± 0.213 | 2.056 | 9.4 |
| 2024-12-14 | RACS-mid2, 1367.5 | 554320 | 2.278 ± 0.189 | 2.236 | 12.0 |
| 2025-06-06 | EMU, 943.5 | 489156 | 2.022 ± 0.033 | 2.047 | 60.8 |
| 2025-09-21 | VLASS 4.1, 3000 | — | 1.882 ± 0.161 | 1.948 | 11.7 |
| 2025-12-22 | FLASH, 855.5 | 579066 | 2.265 ± 0.068 | 2.191 | 33.3 |

## Inferred

Both telescopes show the brighter state. We report ASKAP changes per band and use cross-band comparisons only as checks. The 943.5 MHz measurement (2024) exceeded the 887.5 MHz values (2019, 2022) by 3.77σ and 2.68σ, respectively. Assuming a field-like spectrum, the excess is 4.44σ relative to the 2020 value at 1367.5 MHz scaled by the field ratio.

## Confidence

- **Timing.** At 887.5 MHz, the marginal 2019 value differs from 2022 by 1.36σ. It allows earlier low-level emission but establishes neither a 2019 baseline nor a steady rise. The 2023–2025 VLASS change is inconclusive (2.53σ, fits 1.61σ). EMU and FLASH sampled two 2025 epochs after the rise, leaving the onset and intervening variability unsampled. Beams and bands differ (low3 to FLASH 1.18σ without spectral correction). Both use ASKAP and add no third telescope.
- **Uncertainties.** Pixel contrasts use local map noise at a variability-selected position (no pixel-correlation, beam or trials terms). Fit contrasts use shifted-filter scatter. The 4.44σ test adds field scatter. The 10%/15% flux errors are illustrative per-epoch terms. Contrasts sharing an epoch are dependent. Early values are signed.
- **Repeat measurements.** Five earlier in-browser flux values agree within 0.006 mJy/beam (low3 noise differs by 0.030). DR products and convolved copies are correlated and differ by ≤ 0.24 times the quadrature noise. Catalogue fits provide a third extraction without adding epochs.
- **VLASS calibration.** Quick Look peaks run low by about 15% in epoch 1.1 and 8% later ([NRAO guide](https://science.nrao.edu/vlass/data-access/vlass-epoch-1-quick-look-users-guide)). Adding 10% or 15% flux errors gives 4.25–5.48σ or 3.54–4.47σ, respectively. Nearest pixels give 5.54–7.99σ and review beam fits 5.49–6.78σ. Six supplied control fits give median E4/E1 and E4/E2 ratios of 1.04 and 1.09 (four compact controls 1.14 and 1.06, one ratio 1.60). The controls disfavour a several-fold common gain change but allow one of 10–20%.
- **ASKAP calibration.** Nearest pixels give +1.774 mJy/beam (6.72σ). With 10%/15% terms, bilinear values give 5.20/4.19σ and nearest pixels 5.08/4.10σ. Catalogue controls end at RACS-low3 (low2-to-low3 median 0.896). Without 1367.5 MHz controls, a local December 2024 defect, misregistration or beam-dependent blend could mimic part of the contrast.
- **Image quality.** Five primary RACS images have GOOD quality. No rating was supplied for low1. Edge cube 253058 (UNCERTAIN) agrees (0.21σ). Two guest edge fields (rms 0.59–0.94) are uninformative.
- **Source identification.** VLASS disfavours the Gaia star. Review imaging disfavours a sidelobe or resolved double, though an unresolved blend remains possible. E4 positional scales and registration scatter (≤ 0.59 arcsec) leave a nuclear location unconfirmed. Chance alignment remains possible. ASKAP beams blend both objects, leaving stellar flaring possible there.
- **Other surveys.** ZTF has one catalogue epoch. Its 29 usable difference stamps (none in 2025, approximate PSFs) show no convincing flare. Sparse sampling, reference light and blending prevent ruling one out. NEOWISE’s 21 blended visits show no obvious large change but cannot isolate the galaxy or exclude a flare. Pre-rise NVSS/TGSS pixels are insignificant (TGSS scale unverified). X-ray, quasar and 4FGL catalogue searches yield no secure association.
- **ATLAS forced photometry.** From 2019-11 to 2026-12, no bin reaches |z| = 5. The 37 c bins span z −1.73 to +3.18 and the 60 o bins span z −2.33 to +2.53. No optical change accompanies the radio rise at ATLAS depth. Four o bins in 2015–2016 show an early offset of −8.7 to −18.3. No c bin in 2015–2026 reaches |z| = 5. We queried the server on 2026-12-17 and applied cuts err = 0, 0 < duJy ≤ 200, chi/N ≤ 3 and mag5sig ≥ 17.5. We used 30-day inverse-variance bins with ≥ 3 points and floored errors at 1.4826 × MAD/√n.
- **Cause unknown.** Possibilities include a variable [AGN](https://doi.org/10.3847/0004-637X/818/2/105), [refractive scintillation](https://academic.oup.com/mnras/article/482/2/2484/5136431), a [delayed TDE outflow](https://arxiv.org/abs/2308.13595) and an energetic explosion. At b = −40.5°, a [point-source prescription](https://doi.org/10.1088/1538-3873/adf7dc) gives 3 GHz modulation of 0.51–0.68 for an assumed 6–10 GHz transition. Modulation is lower for finite sources. Repeated excursions are possible. No redshift or decay distinguishes these explanations. Onset and peak remain undated.

## Left out

- **CASDA coverage.** Of 81 later products attempted (60 of 62 standard Stokes I, 20 Q/U, one P248 cube), 4 were valid, 72 blank at the position (VAST 24, VAST pilot 44, engineering 2, guests 2), 4 inaccessible and 1 unreadable. No useful VAST limit follows. All four guest fields are UNCERTAIN. Six RACS images are blank there.
- **Access and selection.** CASDA refused access to VAST SB55907, SB56000, SB64774 and EMU SB64938. ObsCore flags these REJECTED. We did not try VAST SB59412/59474, also REJECTED.
- **Other coverage.** SDSS, DESI DR1 (nearest fibre 47.5 arcsec) and 6dFGS provide no spectroscopic redshift. No listed X-ray pointing lies within 20 arcmin (Swift 34–38.6 arcmin). The position falls outside eROSITA-DE, leaving no useful simultaneous X-ray limit. FIRST and LoTSS lack coverage.
- **Exclusions.** We excluded 30 of 59 ZTF stamps (edge-truncated, invalid or padded) and replaced the shared-pixel VLASS extraction with per-image WCS.
- **Analyses not done.** POSSUM 3-D cubes, common-beam RACS re-imaging, raw/highres/lowres/diffuse variants, Stokes V and further pilot Q/U remain untested.

## Open questions

Does the 1367.5 MHz RACS increase survive beam matching and registration? Convolve SB20453 and SB69300 to a common beam, register on ≥ 3 compact local controls and compare the target difference with zero and with an injected +1.830 mJy/beam compact source. Include map, control and calibration errors. A result consistent with zero that excludes the injection would challenge the RACS amplitude while leaving the VLASS change intact. A smoothed-image null alone cannot distinguish misregistration, low sensitivity or a smaller rise.

## Reproduce

`findings/code/vlass-j213155-1048-radio-brightening/verify.py` checks digests, selected radio arithmetic and the plot block. It reads stored fits, controls and ancillary values without recomputing them and skips prose and tables. `--images DIR` re-measures the 28 products listed in `archive.json`.

References include Lacy et al. (2020), McConnell et al. (2020), Hale et al. (2021) and [Duchesne et al.](https://arxiv.org/abs/2311.12369).

## Corrections

None before first posting.
