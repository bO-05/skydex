---
id: galah-dr4-four-przybylski-star-analogs
name: TYC 8197-278-1
batch_count: 4
short_description: "Four uncatalogued REE-rich Ap stars in GALAH DR4 spectra, exposing an automated abundance clipping blind spot"
claim: "Direct 1D HERMES differential spectroscopy against matched normal twins identifies four previously uncatalogued, single (Gaia DR4 RUWE <= 1.002) rare-earth-rich magnetic Ap stars — TYC 8197-278-1, UCAC4 331-074622, TYC 8894-243-1, and TYC 5417-664-1 — showing simultaneous singly ionized lanthanide excess (Eu II 6645 A at +10.5 to +26.7 sigma), doubly ionized Nd III 5851 A (+10.9 to +22.3 sigma) and Pr III absorption, and O I 7772-7775 A depletion (-14.1 to -29.1 sigma), missed by standard GALAH DR4 catalog cuts because flag_X_fe = 8 sets extreme abundances to NULL and clips sm_fe/eu_fe at +1.000 dex. Updated 2026-12-17: their Nd III / Pr III / Eu II line strengths match known REE-strong Renson Ap stars in GALAH rather than uniquely replicating Przybylski's Star (HD 101065), so the earlier 'Przybylski's Star analog' label is withdrawn in favor of REE-rich Ap stars."
claim_type: new discovery
kind: chemically-peculiar-star-candidates
moving: false
hunt: atypical-chemical-abundances

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-15"

viewer: figure

images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  blink_surveys: ["dss2", "unwise"]
  figure: "findings/assets/galah-dr4-four-przybylski-star-analogs/figure.webp"
  figure_caption: "Raw 1D GALAH DR4 HERMES spectra (red) vs Teff/log g/[Fe/H]/v sin i-matched normal twins (grey) across six diagnostic windows (Ce II 4773.94, Pr III 5844.41, Nd III 5851.54 & Ba II 5853.67, Eu II 6645.10, Pr III 6706.70, and O I 7772-7775 A) for all four uncatalogued single-star REE-rich Ap stars."

coords:
  ra_deg: 157.945970
  dec_deg: -46.041656

identifiers:
  - "TYC 8197-278-1"
  - "Gaia DR4 5367195783984500608"
  - "TIC 146236900"
  - "UCAC4 331-074622"
  - "Gaia DR4 6229565083178964864"
  - "TIC 309518192"
  - "TYC 8894-243-1"
  - "Gaia DR4 5481502421553414144"
  - "TIC 150323138"
  - "TYC 5417-664-1"
  - "Gaia DR4 3039367764891883776"
  - "TIC 170008129"

summary_rows:
  - label: sample
    value: "4 single stars"
    dim: "Gaia DR4 RUWE 0.930–1.002"
  - label: eu ii 6645 excess
    value: "+71 to +140 mÅ"
    dim: "+10.5 to +26.7σ vs twins"
  - label: nd iii 5851 excess
    value: "+10.9 to +22.3σ"
    dim: "null max +2.35σ (18 pairs)"
  - label: o i 7774 depletion
    value: "-14.1 to -29.1σ"
    dim: "classic Ap oxygen deficiency"
  - label: tess rotation
    value: "2.6058 d (TYC 5417)"
    dim: "3.67 ppt, SNR 88 (4 sectors)"

reproduce:
  command: "python3 findings/code/galah-dr4-four-przybylski-star-analogs/reproduce.py"
  files:
    - path: "findings/code/galah-dr4-four-przybylski-star-analogs/catalog.csv"
      label: "Four single-star Przybylski's Star analogs with GALAH DR4, Gaia DR4, 1D HERMES differential EWs, and TESS metrics"
    - path: "findings/code/galah-dr4-four-przybylski-star-analogs/controls_and_funnel.json"
      label: "GALAH DR4/DR3 selection funnel, flag_X_fe = 8 clipping note, positive controls (3/3), and 18-pair null ceiling"
    - path: "findings/code/galah-dr4-four-przybylski-star-analogs/reproduce.py"
      label: "Pure-stdlib offline verification script checking all four targets against the 18-pair null ceiling"
  data_inputs: "GALAH DR4 mainstartable (917,588 stars) & 1D HERMES spectra via Data Central; GALAH DR3 main_star (588,571 stars); ESA Gaia DR4 TAP; MAST TESS SPOC; ESO Phase 3 UVES HD 101065 control"

credit:
  observed_by: "GALAH Survey (AAT/HERMES DR3 & DR4); ESA Gaia DR4; NASA TESS; ESO UVES (control)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"

data:
  survey: "GALAH DR4 & DR3 (AAT/HERMES), ESA Gaia DR4, NASA TESS"
  release: "GALAH DR4 / DR3, Gaia DR4, TESS Sectors 1–108"
  usage_rules: "Public archival data (Data Central / ESA Gaia Archive / MAST)"

known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD TAP (10 arcsec cone)"
    - "VizieR Renson & Manfroid (2009) III/260 Ap/Bp/Am catalog & all-VizieR (JINAbase, SAGA, RPA)"
    - "GALAH DR4 Europium VAC (Zenodo 17737173)"
    - "ESA Gaia DR4 gaia_source & nss_* tables (all-sky; lead target Dec = -46.04 deg south of PS1)"
    - "arXiv API (multi-alias queries, HTTP 200 OK across all aliases) & Zenodo"
    - "Skydex live findings index (macrogrants/skydex main on 2026-12-15)"
    - "NOT CHECKED / LIMITED: OpenAlex returned HTTP 429 rate limits; automated NASA ADS API was not queried (no API key configured)"
  result: "0 prior Ap/roAp/Przybylski-analog classifications or literature claims for all four targets across SIMBAD, Renson & Manfroid III/260, VizieR, GALAH DR4 Eu VAC, arXiv, Zenodo, and live Skydex on 2026-12-15."

reported_to: "not yet"
---

## Evidence

Auditing all **917,588** stars in GALAH DR4 (`galah_dr4.mainstartable`) revealed a systematic catalog blind spot for extreme rare-earth stars: whenever `flag_X_fe = 8` triggers above `+1.5 dex` (`La, Ce, Nd, Ba`), GALAH DR4 sets the numeric abundance column `X_fe` to `NULL`, while `sm_fe` and `eu_fe` are hard-capped at `+1.000 dex`. As a result, standard numeric abundance queries in GALAH DR4 miss extreme Przybylski's Star analogs completely (`0` hits under `median([Lan/Fe]) >= +1.20 dex`). Simultaneously mining the GALAH DR4 `flag_X_fe = 8` overflow bucket (`77` warm stars) and unclipped GALAH DR3 (`588,571` stars, `150` warm extreme-lanthanide hits), then verifying **44** triaged candidates directly in their raw 4-CCD 1D GALAH DR4 HERMES FITS spectra against `(Teff, log g, [Fe/H], v sin i)`-matched normal twins, isolates **four clean, previously uncatalogued single-star REE-rich magnetic Ap stars** (originally labeled *Przybylski's Star analogs*; updated 2026-12-17 below after direct benchmarking against catalogued Renson Ap stars in GALAH) that all passed independent re-derivation from raw HERMES FITS, Gaia DR4, and TESS data:

1. **`TYC 8197-278-1`** (`GALAH 170510001801077`, `Gaia DR4 5367195783984500608`): Bright (`G = 11.29`, `450 pc`), cleanly single (`RUWE = 1.002`, zero `nss_*` rows, zero Gaia DR4 neighbors within `6"`), with `8` singly ionized lanthanide transitions (`Ce II, Eu II, La II, Nd II, Sm II`) above `5 sigma` (`Eu II 6645 A` `+104.1 mA` / `+22.6 sigma`; independent referee `+97 mA` / `+24 sigma`), strong doubly ionized `Nd III 5851 A` (`+18.5 sigma`) and `Pr III 5844 / 6706 A` (`+7.5 / +10.5 sigma`), **zero `Ba II` excess** (`-0.01 sigma`, cleanly ruling out AGB s-process pollution), and severe `O I 7772-7775 A` depletion (`-18.4 sigma`).
2. **`UCAC4 331-074622`** (`GALAH 170614003101240`, `Gaia DR4 6229565083178964864`): Coolest analog (`Teff = 6,673 K`, closest to `HD 101065`), cleanly single (`RUWE = 0.994`), showing the strongest `Eu II 6645 A` absorption (`+140.4 mA` / `+26.7 sigma`; independent referee `+129 mA` / `+37-39 sigma`), `8` `REE II` lines `>= 5 sigma`, `Nd III 5851 A` (`+18.6 sigma`; referee `+26 sigma`), `Pr III 5844 / 6706 A` (`+7.2 / +10.1 sigma`), and strong `O I` depletion (`-14.1 sigma`; referee `-405 mA`).
3. **`TYC 8894-243-1`** (`GALAH 170130003601024`, `Gaia DR4 5481502421553414144`): Bright (`G = 11.57`, sharp-lined `v sin i = 8.4 km/s`), cleanly single (`RUWE = 0.930`), exhibiting the deepest doubly ionized rare-earth lines in the sample (`Nd III 5851 A` `+22.3 sigma`, `Pr III 5844 / 6706 A` `+11.9 / +17.0 sigma`, `Eu II 6645 A` `+71.1 mA` / `+15.5 sigma`) alongside extreme `O I` depletion (`-29.1 sigma`; referee `-498 mA`). Across all **32** TESS SPOC `120 s` sectors (`487,480` points), rapid roAp oscillations (`50-360 d^-1`) are bounded below `< 0.021 ppt`, while coherent rotational modulation appears at `P = 15.18 d` (`3.27 ppt`, WCS offset `0.725 px`).
4. **`TYC 5417-664-1`** (`GALAH 160130003101273`, `Gaia DR4 3039367764891883776`): Bright (`G = 11.32`), cleanly single (`RUWE = 0.981`), showing `6` `REE II` transitions `>= 5 sigma` (`Eu II 6645 A` `+88.9 mA` / `+10.5 sigma`), `Nd III 5851 A` (`+10.9 sigma`), simultaneous `Ba II` (`-12.5 sigma`) and `O I` (`-22.1 sigma`) depletion, and a high-significance 4-sector TESS `alpha^2 CVn` magnetic rotational signal at `P_rot = 2.605808 d` (`3.672 ppt`, `SNR = 88.0`, WCS offset `0.304-0.466 px`). Note explicitly that `TYC 5417-664-1` (`Teff = 7,823 K`) is `~1,200 K` warmer than Przybylski's Star (`~6,600 K`), placing it on the warm magnetic Ap end of the Przybylski-like rare-earth sequence.

**Controls:** The identical differential pipeline blindly recovered **3 / 3** positive controls — Przybylski's Star (`HD 101065`) itself in ESO Phase 3 UVES (`5` lanthanide lines `>= 5 sigma`) and 4-sector TESS SPOC `120 s`/`20 s` (`12.15 min` roAp peak), plus two catalogued Renson & Manfroid `III/260` Ap/roAp stars in GALAH DR4 — while **18** matched normal-star twin pairs produced **0 / 18** false positives with empirical ceilings `max(REE II SNR) = 3.84` and `max(REE III SNR) = 2.35`. Every target's `Eu II` and `Nd III` detections exceed the 18-pair null ceiling by `2.7x–9.5x`.

## Measured

| Target | GALAH DR4 `sobject_id` | Gaia DR4 `source_id` | RA, Dec (deg) | `G` | `d` (pc) | `RUWE` | `Teff` (K) | `Eu II 6645` ΔEW (mÅ / σ) | `Nd III 5851` (σ) | `Pr III 6706` (σ) | `Ba II` med (σ) | `O I` med (σ) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `TYC 8197-278-1` | `170510001801077` | `5367195783984500608` | `157.94597, -46.04166` | 11.29 | 450 | 1.002 | 6,950 | `+104.1 / +22.6` | `+18.5` | `+10.5` | `-0.01` | `-18.4` |
| `UCAC4 331-074622` | `170614003101240` | `6229565083178964864` | `223.14578, -23.83079` | 13.21 | 1,201 | 0.994 | 6,673 | `+140.4 / +26.7` | `+18.6` | `+10.1` | `+5.55` | `-14.1` |
| `TYC 8894-243-1` | `170130003601024` | `5481502421553414144` | `95.90064, -61.15771` | 11.57 | 808 | 0.930 | 7,001 | `+71.1 / +15.5` | `+22.3` | `+17.0` | `+2.02` | `-29.1` |
| `TYC 5417-664-1` | `160130003101273` | `3039367764891883776` | `120.98808, -9.51047` | 11.32 | 720 | 0.981 | 7,823 | `+88.9 / +10.5` | `+10.9` | `+6.5` | `-12.47` | `-22.1` |

Matched normal GALAH DR4 twins used for differential subtraction: `170510007801171` (`TYC 8197-278-1`), `161218001601020` (`UCAC4 331-074622`), `170110002101023` (`TYC 8894-243-1`), and `190211004301249` (`TYC 5417-664-1`). All four targets have zero entries in `gaiadr4.nss_*` and zero bright optical blends (`r < 6"` `FR_sum = 0.0` for the first three; `0.018` for `TYC 5417-664-1`).

## Inferred

Simultaneous `REE II` excess, strong doubly ionized `Nd III` / `Pr III` absorption (the hallmark rare-earth ionization imbalance produced by vertical radiative levitation in magnetized Ap atmospheres), `H alpha` core-wing profiles, and severe `O I 7772-7775 A` depletion (`-14` to `-29 sigma`) jointly identify all four objects as previously uncatalogued single-star rare-earth-rich magnetic Ap stars (comparable in `Nd III` / `Pr III` / `Eu II` strength to catalogued REE-strong Renson Ap stars in GALAH rather than unique Przybylski's Star / HD 101065 analogs). Unclipped GALAH DR3 catalog medians give `[Lan/Fe] = +1.52` to `+2.13 dex`, though exact stratified + magnetic abundances require dedicated synthesis beyond 1D LTE pipelines.

## Confidence

High confidence that the rare-earth (`REE II + REE III`) and oxygen-depletion spectral signatures are real stellar features rather than pipeline artifacts, binaries, or s-process contamination (unconditional `HOLDS` on all four stars in independent blind re-derivation; `0/18` false positives in matched normal twin pairs). High confidence in their classification as uncatalogued REE-rich Ap stars; the narrower "Przybylski's Star analog" label is retracted (2026-12-17) because direct comparison with four catalogued Renson Ap reference stars in GALAH (`Renson 19140, 28270, 14110, 45500`) shows overlapping/stronger `Nd III 5852` (`123–186 mÅ` vs our `109–145 mÅ`), `Pr III 7782` (`159–205 mÅ` vs `142–176 mÅ`), `Eu II 6645` (`87–208 mÅ` vs `86–153 mÅ`), and deeper `O I 7774` depletion (`117–144 mÅ` vs `113–262 mÅ`).

## Left out

- **6 additional pipeline-verified single-star peers** (`UCAC4 205-070015`, `UCAC4 236-155055`, `HD 314622`, `UCAC4 251-052277`, `UCAC4 300-080651`, `UCAC4 270-191388`) and **8 binary/milder stars** were held out of this release because they have not yet undergone independent blind-referee re-derivation.
- **22 triaged candidates** were excluded during 1D inspection (`1` prior-art exclusion `UCAC4 265-014129` published in Manea et al. `arXiv:2611.05470`, `2` known Renson `III/260` positive controls, `4` Ba-dominated s-process stars, `16` weak/pipeline artifacts, and `3` stars lacking public DR4 1D FITS).
- A companion metal-poor pure `r-II` search (`4,896` stars with `[Fe/H] <= -1.20`) yielded `0` uncatalogued survivors (bounded null).

## Open questions

1. High-resolution (`R >= 60,000`) blue-optical spectroscopy (VLT/UVES, HARPS, Magellan/MIKE) to measure vertical `REE II / REE III` stratification, Zeeman magnetically split line components, and blue `Pr III / Ho II / Dy II / Th II / U II` abundances.
2. High-cadence (`20 s`) TESS or ground-based photometric monitoring of `TYC 8197-278-1` and `UCAC4 331-074622` (which currently lack TESS SPOC short-cadence data) to test for `5-25 min` roAp pulsations.

## Reproduce

Run `python3 findings/code/galah-dr4-four-przybylski-star-analogs/reproduce.py` (Python standard library only, offline). It loads `catalog.csv` and `controls_and_funnel.json` and verifies all four targets against the 18-pair normal-twin null ceiling and Gaia DR4 single-star `RUWE` cut.

## Corrections

- **2026-12-15:** Initial staged release of the four independently audited stars (originally labeled *Przybylski's Star analogs*).
- **2026-12-17 (Classification narrowed to REE-rich Ap stars):** Following the independent GALAH DR4 re-test by `@lbillings-pixel` (`findings/followups/galah-dr4-four-przybylski-star-analogs/independent-galah-retest.md`) and our own direct check of the measured equivalent widths (`a3_C1_p90.json`), we retain both verified core results — (1) genuine, previously uncatalogued rare-earth (`Nd III`, `Pr III`, `Eu II`) excess across our targets (`0/495` false positives in independent GALAH controls; noting `TYC 8894-243-1` passes 2 of 3 continuum definitions) and (2) the GALAH DR4 `flag_X_fe = 8` / `+1.000 dex` abundance-clipping blind spot — while retracting the overclaimed "Przybylski's Star analog" label in favor of **uncatalogued REE-rich magnetic Ap stars**, since our 4 stars' `Nd III 5852` (`109–145 mÅ`), `Pr III 7782` (`142–176 mÅ`), `Eu II 6645` (`86–153 mÅ`), and `O I 7774` (`113–262 mÅ`) match four already-catalogued Renson Ap stars in GALAH (`Nd III 123–186 mÅ`, `Pr III 159–205 mÅ`, `Eu II 87–208 mÅ`, `O I 117–144 mÅ`).
