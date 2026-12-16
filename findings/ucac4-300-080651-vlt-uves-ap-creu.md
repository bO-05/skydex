---
id: ucac4-300-080651-vlt-uves-ap-creu
name: "UCAC4 300-080651"
batch_count: null
short_description: "Sharp-lined rare-earth-strong Ap (CrEu-type) spectrum in public ESO VLT/UVES archive data (PI S. Borisov)"
claim: "Public ESO VLT/UVES Phase-3 spectra (Program 111.2558.001, PI S. Borisov) show that UCAC4 300-080651 (Gaia DR4 6211905552047583488) has a confirmed sharp-lined, rare-earth-strong Ap (CrEu-type) spectrum with 7/10 independent Mashonkina Pr III lines verified (0/4 ordinary controls); first-discovery priority, magnetic field, single-star status, and rapid pulsations are NOT claimed."
claim_type: classification
kind: chemically-peculiar-ap-star
known_host: true
moving: false

discoverer: "Project Aletheia (@0100001001101111)"
discovered_date: "2026-12-14"

viewer: figure

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: null
  figure: "findings/assets/ucac4-300-080651-vlt-uves-ap-creu/ucac4_300_proof_chart.webp"
  figure_caption: "Real ESO VLT/UVES spectra of UCAC4 300-080651 vs normal control HD 40136 and known Ap control HD 69013, alongside independent 94-shift and 10-line Mashonkina Pr III stress tests (Program 111.2558.001, PI S. Borisov)."

coords:
  ra_deg: 225.667232
  dec_deg: -30.089570
  epoch_mjd: 60183.00827669

identifiers:
  - "UCAC4 300-080651"
  - "Gaia DR4 6211905552047583488"
  - "TIC 75612175"
  - "GALAH 170407004601116"
  - "2MASS J15024010-3005237"

summary_rows:
  - label: audited class
    value: "Ap (CrEu-type)"
    dim: "sharp-lined, rare-earth-strong; subtype provisional"
  - label: 15-window REE
    value: "11 / 15 hits · 1,306.5 mA"
    dim: "vs 787.7 mA max across 94 remote velocity shifts"
  - label: Nd III + Pr III
    value: "876.8 mA at rest"
    dim: "vs 396.2 mA max remote shift (0/94 beat rest)"
  - label: 10 extra Pr III
    value: "7 / 10 hit · 687.2 mA"
    dim: "Mashonkina 2009 table; 397.3 mA remote max; 0/4 controls"

reproduce:
  command: "python3 findings/code/ucac4-300-080651-vlt-uves-ap-creu/reproduce_summary.py"
  files:
    - path: findings/code/ucac4-300-080651-vlt-uves-ap-creu/reproduce_summary.py
      label: Verify audited VLT/UVES rare-earth sums, 10 extra Pr III lines, and replay profiles
    - path: findings/code/ucac4-300-080651-vlt-uves-ap-creu/spectra_replay_data.json
      label: Extracted normalized VLT/UVES line profiles (Nd III 5845, Pr III 6160, Eu II 6645; 54 KB)
  repo: null
  data_inputs: "Public ESO VLT/UVES Phase-3 FITS files ADP.2023-09-25T11:45:32.366 (red) & ADP.2023-09-25T11:45:32.376 (blue), Program 111.2558.001 / 0111.D-0046(A), PI S. Borisov (doi:10.18727/archive/50)."

credit:
  observed_by: "PI S. Borisov, ESO VLT/UVES Program 111.2558.001 / 0111.D-0046(A)"
  measured_by: "Project Aletheia (with independent zero-shared-code Codex hostile audit)"
  found_by: "Project Aletheia (@0100001001101111)"

data:
  survey: "ESO VLT/UVES Phase-3 Science Archive"
  release: "ADP.2023-09-25T11:45:32.366 & ADP.2023-09-25T11:45:32.376 (observed 2023-08-27, released 2024-08-27)"
  usage_rules: "Public ESO Phase-3 archive (doi:10.18727/archive/50). Credit PI S. Borisov and Program 111.2558.001; no first-discovery priority claimed."

known_check:
  date: "2026-12-14"
  sources: ["Renson & Manfroid (III/260)", "Skiff (B/mk)", "SIMBAD", "VizieR", "ESO telbib", "arXiv", "OpenAlex", "Crossref", "Zenodo", "SkyDex"]
  result: "NOVELTY_UNCHECKED: Star is cataloged in SIMBAD (no spectral type) with GALAH DR2/DR3 entries; zero prior Ap classifications located in Renson, Skiff, SIMBAD, ESO telbib, arXiv, OpenAlex, Crossref, Zenodo, or SkyDex. Authorized NASA ADS full-text search returned HTTP 405/401, and we emailed PI S. Borisov on 2026-12-14 to check prior or in-preparation work; no first-discovery priority is claimed."

reported_to: "Emailed PI S. Borisov (ESO Program 111.2558.001) on 2026-12-14 to check prior/in-preparation work"
---

## Evidence

**Attribution & Priority Notice:** The spectra analyzed here are public ESO VLT/UVES Phase-3 products from **ESO Program `111.2558.001` (`0111.D-0046(A)`), PI S. Borisov** (`doi:10.18727/archive/50`, observed `2023-08-27`, released `2024-08-27`). We emailed **PI S. Borisov** on `2026-12-14` to check for any prior or in-preparation classification, and we explicitly **do NOT claim first-discovery priority**, nor a magnetic field, single-star status, or rapid pulsations.

Public ESO VLT/UVES Phase-3 spectra (`ADP.2023-09-25T11:45:32.366`, red `R = 42,310`, header `SNR = 71.43`; `ADP.2023-09-25T11:45:32.376`, blue `R = 40,970`, header `SNR = 17.81`) were measured independently from raw FITS files in a zero-shared-code Codex hostile audit:

- **15-window red rare-earth screen:** **`11/15` pass**, totaling **`1,306.5 mA`** at rest velocity (`+23.25 km/s` topocentric / `-5.13 km/s` barycentric) vs **`787.7 mA`** maximum across `94` remote velocity shifts (`|shift| >= 25 km/s` drawn from `[-500, +500] km/s`). At the 85th-percentile continuum, rest is `1,245.5 mA` vs `716.3 mA` remote max; dropping any single window leaves `>= 393 mA` margin over all `94` remote shifts.
- **7 core doubly-ionized `Nd III + Pr III` windows:** **`876.8 mA`** at rest vs **`396.2 mA`** maximum across all `94` remote shifts (**`0/94` remote shifts beat rest**, and `0/100` across all shifts).
- **10 independent extra `Pr III` lines (Mashonkina et al. 2009 Table 2, absent from original mask):** **`7/10` pass**, totaling **`687.2 mA`** vs **`397.3 mA`** remote maximum (`676.1 mA` all-100 max), while **`0/4` ordinary control stars** (`HD 40136`, `HD 129502`, `HD 33256`, `HD 114710`) score a single hit (`HD 101065` scores `10/10`).
- **Frame & air-wavelength verification:** Both files carry `TUCD1 = em.wl;obs.atmos` (air) and `SPECSYS = TOPOCENT`. Applying the air refractive index in either wrong direction (`~83 km/s`) collapses the 15-window score from `11` hits (`1,306.5 mA`) to `0` (`442.1 mA`) or `1` (`696.1 mA`), and treating the spectrum as already barycentric drops it to `4` hits (`666.4 mA`).

## Measured

- **Radial velocity & line width (31-line Fe mask, Paranal midpoint barycentric correction `-28.381 km/s`):** Observer `+23.25 km/s`, barycentric **`-5.13 km/s`** (consistent with GALAH DR3 `-5.310 km/s` / DR4 `-5.156 km/s`; note Gaia DR4 RVS lists `+11.805 +/- 4.282 km/s`, requiring repeat RV epochs). Fe mask FWHM **`12.04 km/s`**, fractional asymmetry `+0.028` (sharp-lined).
- **Key red windows (independent 92nd-pct continuum, `UCAC4 300-080651` vs normal control `HD 40136` vs known Ap control `HD 69013`):**
  - `Nd III 5294.113 A`: `153.6 mA` vs `8.1 mA` vs `171.9 mA`
  - `Nd III 6145.068 A`: `120.6 mA` vs `17.4 mA` vs `159.9 mA`
  - `Nd III 5845.020 A`: `112.4 mA` vs `4.4 mA` vs `131.6 mA`
  - `Pr III 5284.693 A`: `134.0 mA` vs `11.6 mA` vs `148.9 mA`
  - `Pr III 5299.993 A`: `120.7 mA` vs `8.2 mA` vs `120.3 mA`
  - `Pr III 6160.233 A`: `118.1 mA` vs `2.4 mA` vs `115.9 mA`
  - `Pr III 6090.010 A`: `117.3 mA` vs `4.6 mA` vs `120.6 mA`
  - `Eu II 6645.094 A`: `94.6 mA` vs `3.1 mA` vs `117.5 mA`
  - `Cr II 5237.329 A`: `130.8 mA` vs `70.1 mA` vs `125.7 mA`
- **10 extra Mashonkina et al. (2009) `Pr III` windows:** `4910.82` (`66.6 mA`), `4929.12` (`64.5 mA`), `5844.41` (`75.4 mA`), `5998.97` (`80.5 mA`), `6053.00` (`89.9 mA`), `6195.62` (`120.7 mA`), `6500.04` (`41.0 mA`), `6616.46` (`54.8 mA`), `6692.25` (`32.8 mA`), `6706.70` (`60.9 mA`) — total `687.2 mA`, `7/10` pass.

## Inferred

- **Audited descriptive classification:** **`UCAC4 300-080651` is a sharp-lined, rare-earth-strong chemically peculiar A star with an Ap (CrEu-type) spectrum.** Multiple `Nd III` and `Pr III` features are strong, with prominent `Eu II` and `Cr II` and probable `Ce II`. The subtype is provisional.
- **Explicit non-claims:** We do **NOT** claim first-discovery priority, a measured surface magnetic field (extra blue-wing width on `Fe II 6149.258 A` of `16.54 km/s` vs `13.43 km/s` on `6147.741 A` can also be reproduced without Zeeman splitting by a blue-wing blend such as `Sm II 6149.060 A`), single-star status (one UVES epoch cannot exclude a low-amplitude/long-period companion and Gaia DR4 RVS differs), rapid pulsations, or a match to Przybylski's Star.

## Confidence

- **Descriptive Ap (CrEu-type) spectral appearance:** High (independently verified across 94 remote velocity shifts, 85th/92nd-percentile continua, and `7/10` out-of-sample Mashonkina `Pr III` lines with `0/4` hits on ordinary controls).
- **First-discovery priority, magnetic field, single-star status, and abundances:** **NOT established / open** pending authorized NASA ADS full-text search, PI S. Borisov reply, synthetic spectrum modeling, repeat RVs, and spectropolarimetry.

## Left out

- **Transparent frozen-rule disclosure:** The original frozen detector's literal species-count tie-breaker (`n_sp > n_shift_150`) evaluated `4 > 4 = False` at `+150 km/s` (where 6 weaker displaced windows touched 4 species totaling `460.23 mA` vs `1,154.50 mA` at rest) and returned `KILLED_NO_RARE_EARTH_EXCESS`. That raw locked result is preserved verbatim; the audited Ap (CrEu-type) spectral classification rests on the retrospective 100-shift stress test and the 10 new Mashonkina `Pr III` lines verified independently by Codex.
- **Blue-arm windows (`Eu II 3819/3724`, `Gd II 3768`, `Dy II 3531`):** Treated as supporting evidence only because no matched blue-arm control spectra were included and nearby blends complicate attribution.

## Open questions

1. **Priority confirmation:** Complete authorized NASA ADS full-text search and await PI S. Borisov's response regarding ESO Program `111.2558.001`.
2. **Full synthetic spectrum modeling:** Element-by-element radiative transfer varying Fe, Cr, Ti, Si with and without lanthanides to derive calibrated abundances and account for individual blends.
3. **Repeat radial velocities & spectropolarimetry:** Obtain multi-epoch RVs to resolve the Gaia DR4 (`+11.80 +/- 4.28 km/s`) vs UVES/GALAH (`-5.1 km/s`) discrepancy, and high-resolution spectropolarimetry (`R >= 80,000`) to test for a magnetic field.

## Reproduce

- Run `python3 findings/code/ucac4-300-080651-vlt-uves-ap-creu/reproduce_summary.py` (Python standard library only) to verify the audited rare-earth window totals, 10 extra Mashonkina `Pr III` lines, and real normalized line profiles in `spectra_replay_data.json`.
- Public ESO Science Archive Phase-3 FITS files (`doi:10.18727/archive/50`, Program `111.2558.001`, PI S. Borisov):
  - Red: `ADP.2023-09-25T11:45:32.366` (SHA-256 `a8d7a88e8569f07de7c2abee3308b715a29b3bd5034e53d2e90ace5e3a64e4af`)
  - Blue: `ADP.2023-09-25T11:45:32.376` (SHA-256 `ab76957fc1694e0e3fe929f0b2761468585c64725e08a2320649af3f23358e8e`)

## Corrections

- `2026-12-14`: Initial SkyDex classification submission incorporating all Codex hostile-audit scope repairs, prominent PI S. Borisov / ESO Program `111.2558.001` attribution, explicit disclosure of the frozen `4==4` tie-breaker, and explicit non-claim of priority, magnetism, singleness, or rapid pulsations.
