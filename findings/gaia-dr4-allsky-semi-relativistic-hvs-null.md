---
id: gaia-dr4-allsky-semi-relativistic-hvs-null
name: "Whole-Sky Gaia DR4 Semi-Relativistic HVS Null (Σ_95 < 7.27×10⁻⁵ deg⁻²)"
short_description: "240.0M-star whole-sky Gaia DR4 + 84.3M RVS + spectral SHS audit blindly recovers D6-1/2/3 and tightens Σ_95 by 1.69×"
claim: "A four-channel whole-sky semi-relativistic hypervelocity star (v > 1,000 km/s) search across 240,015,948 clean Gaia DR4 astrometric stars (41,253 deg^2), 84,325,724 Gaia DR4 RVS spectra, local DESI/APOGEE/LAMOST/SDSS spectra, and Roman commissioning baselines blindly recovers D6-3 (2,725 km/s, #1), D6-1 (1,694 km/s, #2), and D6-2 (1,015 km/s, #5), eliminates every nominal outlier via all_source_rvs (rv_mad = 69-883 km/s), SpuriousSignal (33 artifacts), raw parallax_over_error >= 5, and DESI +/-1,500 km/s grid-wall forensics, yielding 0 novel non-D6 stars >= 1,000 km/s and tightening the all-sky 95% CL surface-density upper limit by 1.69x to Sigma_95 < 7.27e-5 deg^-2 (G <= 18.5)."
claim_type: null-result
kind: semi-relativistic-hvs-null-limit
uat:
  - "Hypervelocity stars"
  - "Supermassive black holes"
  - "Proper motions"
  - "Milky Way Galaxy"
moving: false
hunt: semi-relativistic-hvs

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-allsky-semi-relativistic-hvs-null/figure.webp"
  figure_caption: "Top-left: 84.3M Gaia DR4 RVS stars showing 0 detections >= 1,000 km/s and 7/7 high-velocity outliers refuted by all_source_rvs. Top-right: 240.0M clean Gaia DR4 astrometric stars blindly recovering D6-3, D6-1, and D6-2 while vetoing 33 SpuriousSignal artifacts and parallax-bias-inflated stars. Bottom-left: All 62 local spectral hits (DESI +/-1,500 km/s grid wall, APOGEE visit-flip binary, LAMOST/SDSS < 560 km/s). Bottom-right: Upgraded whole-sky 95% CL limit (7.27e-5 deg^-2) compared to prior Skydex limits and Guillochon & Loeb forecasts."

identifiers:
  - "D6-1 (Gaia DR4 5805243926609660032)"
  - "D6-2 (Gaia DR4 1798008584396457088)"
  - "D6-3 (Gaia DR4 2156908318076164224)"

summary_rows:
  - label: clean Gaia stars
    value: "240.0M"
    dim: "full 41,253 deg² sky (G ≤ 18.5)"
  - label: blind controls
    value: "D6-3, D6-1, D6-2"
    dim: "recovered #1, #2, #5 all-sky"
  - label: novel ≥1,000 km/s
    value: "0 survivors"
    dim: "33 SpuriousSignal + 7 RVS + 62 spec vetoed"
  - label: 95% CL limit
    value: "< 7.27×10⁻⁵ deg⁻²"
    dim: "1.69× tighter than |b|>20° RVS limit"

reproduce:
  command: "python3 findings/code/gaia-dr4-allsky-semi-relativistic-hvs-null/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-allsky-semi-relativistic-hvs-null/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/gaia-dr4-allsky-semi-relativistic-hvs-null/summary.json
      label: Four-channel census, blind control recoveries, and Sigma_95 bound
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSource (2.0B stars), GaiaSourceWithRv (84.3M), all_source_rvs, SpuriousSignal, DESI DR1 MWS, APOGEE DR17, LAMOST DR11, SDSS DR19, and Roman L4 metadata"

credit:
  observed_by: "ESA Gaia Mission (DR4), DESI, SDSS/APOGEE, LAMOST, and NASA Roman WFI"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + DESI/APOGEE/LAMOST/SDSS"
  release: "ESA Gaia DR4 whole-sky release and public spectroscopic surveys"
  usage_rules: "Public archival data; cite ESA Gaia DR4 and spectroscopic surveys."

known_check:
  date: "2026-12-16"
  sources:
    - "Prior Skydex euclid-sdssv-gaia-dr4-shs-null-limits"
    - "SIMBAD"
    - "Shen+2018 D6 catalog"
  result: "Extends prior |b| > 20 deg Gaia DR4 RVS limit to the full 41,253 deg^2 astrometric sky (1.69x tighter); D6-1/2/3 recovered strictly as blind positive controls."

reported_to: "not yet"
---

## Evidence

- **Channel A (`84,325,724` Gaia DR4 RVS stars; `28,817,165` clean):** `0` stars with `|RV| >= 1,000 km/s` (hard RVS pipeline window). Live `gaiadr4.all_source_rvs` auditing killed `7/7` extreme/high-SNR outliers (`rv_mad = 68.9-882.9 km/s`, `CCF_max = 0.055-0.094`, plus Mira `IRAS 18281-2327`).
- **Channel B (`240,015,948` clean all-sky Gaia DR4 astrometric stars):** Blindly recovered known Type Ia supernova survivors **`D6-3`** (`2,725.2 km/s`, #1 all-sky), **`D6-1`** (`1,693.6 km/s`, #2), and **`D6-2`** (`1,014.7 km/s`, #5). Enforcing raw `parallax_over_error >= 5` (eliminating `2` low-SNR `2.14-3.59 sigma` bias-inflated stars) and `SpuriousSignal astro_scanangle_f2 < 3` (vetoing `33` artifacts) leaves `0` novel non-D6 stars at `v_tan >= 1,000 km/s` (and `16` stars in the `800-900 km/s` halo/subdwarf tail).
- **Channel C (`62` local `|RV| >= 500 km/s` spectral hits):** All `47` `DESI_DR1_MWS` hits either have `sigma_RV >= 30 km/s` (`39/47`) or slam into the `+/-1,500 km/s` RVS grid wall; APOGEE `2M17531191-2857284` flips `+706 / -770 km/s` across visits; all LAMOST/SDSS hits are `< 560 km/s`.
- **Channel D (Roman L4 baselines):** Commissioning baselines (`13.2-66.7 d`) are too short for standalone `v_tan` SHS searches below `50-100 mas/yr` without 10-year Gaia/PS1/VVV anchors.

## Measured

| Channel | Sample Size | Blind Controls Recovered | Novel `>= 1,000 km/s` | Key Veto Mechanism |
|---|---:|---|---:|---|
| Gaia DR4 RVS | `84,325,724` (`28.82M` clean) | — | `0` | `|RV| < 1,000` window + `all_source_rvs` (`rv_mad = 69-883 km/s`) |
| Gaia DR4 Astrometry (`41,253 deg^2`) | `240,015,948` (`G <= 18.5`) | `D6-3`, `D6-1`, `D6-2` (#1/#2/#5) | `0` | Raw `plx/sigma >= 5` + `SpuriousSignal f2 < 3` (`33` vetoed) |
| DESI/APOGEE/LAMOST/SDSS | `62` hits `>= 500 km/s` | — | `0` | DESI `+/-1,500` wall, `sigma_RV >= 30`, APOGEE visit flip |

## Inferred

With `N_obs = 0` novel non-D6 stars across the full `41,252.96 deg^2` sky (`G <= 18.5`, median distance `1.25-2.15 kpc`, `p90` `2.07-5.54 kpc`), the Poisson 95% CL surface-density upper limit is **`Sigma_95 < 7.27 x 10^-5 deg^-2`** — `1.69x` tighter than the prior `|b| > 20 deg` Gaia DR4 RVS limit (`1.23e-4 deg^-2`) and `4,050x` tighter than the Euclid DR1 `10.2 deg^2` limit (`0.295 deg^-2`), approaching the Guillochon & Loeb (`~2e-5 deg^-2`) forecast.

## Confidence

High: blind #1/#2/#5 recovery of all three canonical `D6` stars proves sensitivity to `v_tan = 1,000-2,700 km/s` across the entire sky.

## Left out

Two low-SNR parallax stars (`5955383545057770240`, `5832036108757831168`, raw `plx/sigma = 3.59` and `2.14`, both `< 830 km/s` Galactocentric), `33` `SpuriousSignal` artifacts, `7` `all_source_rvs` CCF-noise spikes, and `62` bad/sub-threshold spectral hits were vetoed and excluded.

## Open questions

- Extending proper-motion + multi-epoch spectroscopy deeper than `G = 18.5` with Rubin LSST and multi-year Roman baselines will be required to cross below the `~2 x 10^-5 deg^-2` theoretical SMBH-merger SHS floor.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/gaia-dr4-allsky-semi-relativistic-hvs-null/reproduce.py
```

Attached files:
- `findings/code/gaia-dr4-allsky-semi-relativistic-hvs-null/reproduce.py` — Pure-stdlib verification script
- `findings/code/gaia-dr4-allsky-semi-relativistic-hvs-null/summary.json` — Four-channel census, blind control recoveries, and Sigma_95 bound

**Data inputs:** ESA Gaia DR4 GaiaSource (2.0B stars), GaiaSourceWithRv (84.3M), all_source_rvs, SpuriousSignal, DESI DR1 MWS, APOGEE DR17, LAMOST DR11, SDSS DR19, and Roman L4 metadata.

## Corrections

- `2026-12-16`: Initial submission.
