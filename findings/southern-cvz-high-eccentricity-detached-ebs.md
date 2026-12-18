---
id: southern-cvz-high-eccentricity-detached-ebs
name: "Two Uncatalogued Southern CVZ High-Eccentricity Detached Eclipsing Binaries (e ~ 0.56-0.59)"
batch_count: 2
short_description: "Two isolated Gaia DR4 unsupervised dippers periodized in TESS QLP as 30.35 d and 18.29 d high-eccentricity EBs"
claim: "Multi-sector TESS QLP photometry (10-11 sectors) turns two periodless, isolated Gaia DR4 vari_unsupervised / ECL sources (absent from vari_eclipsing_binary and nss_multiplicity) into fully periodized Southern CVZ high-eccentricity detached eclipsing binaries: Gaia DR4 5193427626297133312 (TIC 369711521; P = 30.350240 d, sec_phase = 0.2047, |e cos w| = 0.4638, Kopal/Sterne e_est = 0.588) and Gaia DR4 5285815808809163392 (TIC 349268681; P = 18.285560 d, sec_phase = 0.7738, |e cos w| = 0.4301, Kopal/Sterne e_est = 0.559)."
claim_type: new discovery
status: candidate
kind: eccentric-eclipsing-binaries
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
    - src: "findings/assets/southern-cvz-high-eccentricity-detached-ebs/cutout_5193.webp"
      label: "Gaia DR4 5193427626297133312 (TIC 369711521; r6 = 0/0, r20 FR_sum = 0.036)"
    - src: "findings/assets/southern-cvz-high-eccentricity-detached-ebs/cutout_5285.webp"
      label: "Gaia DR4 5285815808809163392 (TIC 349268681; r6 = 0/0, r20 FR_sum = 0.099)"
  fov_arcsec: 36
  survey: dss2
  figure: "findings/assets/southern-cvz-high-eccentricity-detached-ebs/figure.webp"
  figure_caption: "TESS QLP phase-folded deep primary and strongly offset secondary eclipses for 5193427626297133312 (P = 30.35 d) and 5285815808809163392 (P = 18.29 d) from the Southern CVZ `vari_unsupervised` eccentric-EB sweep."
coords:
  ra_deg: 127.473218
  dec_deg: -84.311724
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5193427626297133312"
  - "TIC 369711521"
  - "Gaia DR4 5285815808809163392"
  - "TIC 349268681"
summary_rows:
  - label: "5193427626297133312 (TIC 369711521)"
    value: "P = 30.35024 d, |e cos w| = 0.4638"
    dim: "10/10 QLP sec; d1=46.6% d2=35.0%; e_est = 0.588; WCS 0.261 px"
  - label: "5285815808809163392 (TIC 349268681)"
    value: "P = 18.28556 d, |e cos w| = 0.4301"
    dim: "11 QLP sec (+33 unextracted TESSCut); d1=39.5% d2=31.3%; WCS 0.081 px"
  - label: "isolation & alias vetoes"
    value: "r6 = 0/0; P/2 & P/3 vetoed"
    dim: "r20 FR_sum = 0.036 & 0.099; AllWISE W1-W2 = -0.020 & -0.036"
reproduce:
  command: "python3 findings/code/southern-cvz-high-eccentricity-detached-ebs/reproduce.py"
  files:
    - path: findings/code/southern-cvz-high-eccentricity-detached-ebs/reproduce.py
      label: "Verify |e cos(omega)| geometry from measured secondary eclipse phases"
    - path: findings/code/southern-cvz-high-eccentricity-detached-ebs/targets_summary.csv
      label: "Orbital periods, eclipse counts/depths, alias vetoes, WCS offsets, and neighbour FR_sum"
  data_inputs: "ESA Gaia DR4 TAP (vari_unsupervised, vari_classifier_result); NASA MAST TESS QLP light curves & TESSCut TPFs; AllWISE"
credit:
  observed_by: "ESA Gaia; NASA TESS; WISE"
  measured_by: "Gaia DPAC (DR4 periodless vari_unsupervised & vari_classifier_result = ECL); MIT QLP; MAST TESSCut; AllWISE"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"
data:
  survey: "Gaia; TESS; WISE"
  release: "Gaia DR4; TESS QLP Cycles 1-7; AllWISE"
  usage_rules: "Public archival data only; no proprietary pixels used"
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD TAP, AAVSO VSX, Prsa+2022 TESS EB catalog, ASAS-SN, ATLAS, OGLE, Gaia DR3/DR4 vari_eclipsing_binary & nss_*"
    - "arXiv, Zenodo, and live macrogrants/skydex main (checked 2026-12-13 under both Gaia DR4 and TIC IDs)"
    - "Disclosure: automated NASA ADS API was not queried (no API key configured) and OpenAlex returned HTTP 429; SIMBAD + VSX + Prsa+2022 + arXiv + Zenodo + Skydex were checked directly"
  result: "Completely uncatalogued eclipsing binaries outside periodless Gaia DR4 vari_unsupervised / ECL flags (absent from DR4 vari_eclipsing_binary and nss_multiplicity)."
reported_to: "not yet"
---

## Evidence
Both binaries were discovered from periodless Gaia DR4 `vari_unsupervised` dipper flags (`vari_classifier_result = ECL`, `used_in_training = False`, absent from `gaiadr4.vari_eclipsing_binary` and `gaiadr4.nss_*`) and fully periodized in multi-sector NASA TESS QLP photometry:

1. **`Gaia DR4 5193427626297133312` (`TIC 369711521`, `G = 13.416`, `BP-RP = +0.954`):**
   - **Complete 10/10 QLP coverage (`66,647` pts, `2,285 d`):** Resolves `10` primary eclipses (`d1 = 46.6%`; the 10th primary at `BTJD 3875.78` is partial at `18%`, and excluding partials tightens `O-C` RMS from `27 min` to `3.4 min`) and `7` deeply offset secondary eclipses (`d2 = 35.0%`) at **`P_orb = 30.350240 d`**, **`sec_phase = 0.2047`** -> **`|e cos w| = 0.4638`**, photometric Kopal/Sterne **`e_est = 0.588`**.
   - **Alias, WCS, & crowding controls:** Direct cadence vetoes confirm `10` clean non-eclipses at `P/2` and `15` at `P/3`; difference-image WCS (`S94`) locks on-target at **`0.261 px`**; unfiltered Gaia DR4 neighbours are `r < 6"`: **`0/0`** (`FR_sum = 0.000`) and `r < 20"`: `2/3` (**`FR_sum = 0.0356`**); AllWISE `W1 - W2 = -0.020` confirms clean stellar photospheres.
2. **`Gaia DR4 5285815808809163392` (`TIC 349268681`, `G = 13.969`, `BP-RP = +0.822`):**
   - **11 QLP sectors (`14,937` pts, `875 d`):** Resolves `15` primary eclipses (`d1 = 39.5%`) and `15` offset secondary eclipses (`d2 = 31.3%`) at **`P_orb = 18.285560 d`**, **`sec_phase = 0.7738`** -> **`|e cos w| = 0.4301`**, photometric Kopal/Sterne **`e_est = 0.559`**.
   - **Alias, WCS, & crowding controls:** Direct cadence vetoes confirm `13` clean non-eclipses at `P/2` and `28` at `P/3`; NaN-masked difference-image WCS (`S32`) locks on-target at **`0.081 px`**; unfiltered Gaia DR4 neighbours are `r < 6"`: **`0/0`** (`FR_sum = 0.000`) and `r < 20"`: `4/4` (**`FR_sum = 0.099`**, `maxFR = 0.068`); AllWISE `W1 - W2 = -0.036`.
- **Selection funnel & controls:** Selected from `13,013` all-sky Gaia DR4 `vari_unsupervised` dippers -> `567` disjoint Southern targets absent from `nss_*` and `vari_eclipsing_binary`. Across `8` matched quiet TESS QLP negative controls, `0/8` yielded repeating EBs; `9/10` synthetic eccentric-EB injections and a known detached eclipsing-binary blind positive control were recovered cleanly.

## Measured
- Full coordinates, ephemerides, eclipse counts/depths, alias vetoes, WCS offsets, and `r < 6"` / `r < 20"` `FR_sum` values are bundled in `findings/code/southern-cvz-high-eccentricity-detached-ebs/targets_summary.csv`.

## Inferred
- Both systems are isolated, detached, strongly eccentric (`e >= 0.43-0.46` strictly from `|e cos w|`, with Kopal/Sterne photometric approximation `e_est ~ 0.56-0.59`) eclipsing binaries. Note that `e_est` derived from eclipse duration ratios uses the Kopal/Sterne approximation assuming `i ~ 90 deg`; exact `(e, omega, i)` and dynamical masses require joint RV + light-curve modeling.

## Confidence
- **Computed:** Exact multi-year QLP eclipse ephemerides, `P/2` & `P/3` non-eclipse vetoes, `0.08-0.26 px` WCS locks, `r < 6" = 0/0` isolation, and exact `|e cos w|` from secondary phase offsets.
- **Judgment call:** Photometric `e_est` (`i ~ 90 deg` approximation). Independently AI-refereed (`HOLDS`; not human peer-reviewed).

## Left out
- On `5285815808809163392`, **`33` additional TESSCut sectors (`S27-S98`, Cycles 3-7)** exist beyond the `11` QLP sectors analyzed here and were not yet extracted; extracting them extends the baseline to ~8 yr for apsidal precession (`d omega / dt`) and third-body ETV checks. Other binaries from the same sweep with caveats or lower eccentricities are omitted from this clean 2-target package.

## Open questions
- SB2 radial-velocity spectroscopy near periastron (`phase ~ 0.0-0.2`) to measure dynamical masses and exact `(e, omega)`.
- Extracting the `33` additional TESSCut sectors on `5285815808809163392` (`S27-S98`) to measure apsidal precession and search for tertiary ETVs.

## Reproduce
- Run `python3 findings/code/southern-cvz-high-eccentricity-detached-ebs/reproduce.py` to verify `|e cos w|` directly from the measured secondary eclipse phases in `targets_summary.csv`.
- Full QLP light curves, TESSCut TPFs, and Gaia DR4 `vari_unsupervised` rows are public via MAST and ESA Gaia TAP.

## Corrections
- **2026-12-17 (`TIC 369711521` `T0` table typo fixed):** Corrected `T0_btjd` for `Gaia DR4 5193427626297133312` (`TIC 369711521`) in `targets_summary.csv` from `1338.15` (off by `11.72 d` / `0.386` cycles) to **`1599.58635`** (`BTJD`), following the independent TESS QLP timing follow-up by `@carpati360` (`findings/followups/southern-cvz-high-eccentricity-detached-ebs/corrected-t0-timing-and-eccentricity.md`) and our direct re-verification on NASA MAST TESS QLP FITS (`S11–S13` deep `44%` primary eclipses at `BTJD = 1599.596, 1629.929, 1660.284`, matching `T0 = 1599.58635` to `Δφ < 0.0003`). Note also that `@carpati360`'s full eclipse-timing + width-ratio refinement gives slightly tighter photometric eccentricities (`e = 0.577` and `0.537`) vs our approximate Kopal/Sterne `e_est = 0.588` and `0.559`; both uncatalogued high-eccentricity detached binaries and their orbital periods are independently confirmed.
