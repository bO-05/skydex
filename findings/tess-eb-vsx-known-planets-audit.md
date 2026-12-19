---
id: tess-eb-vsx-known-planets-audit
name: "10 known planets listed as eclipsing binaries in the TESS EB catalogue and VSX"
batch_count: 10
short_description: "Ten known planets sit in two eclipsing-binary catalogues, so a planet search that trusts them throws them away"
claim: "The TESS EB catalogue (Prša et al. 2022, MAST v1.0) lists 7 known planets as eclipsing binaries, 6 at the planet period and twice the period for TrES-2 b. The live catalogue flags 5 of the 7 \"Ambiguous\", which marks an uncertain period, not a planet. Planet searches that cross-match it should exclude \"Ambiguous\" entries and check the period ratio, and should also match against planet lists, since TOI-216 c and TOI-157 b carry no flag. VSX gives EB types to Kepler-471 b, Kepler-491 b and Kepler-63 b, and a filter on VSX types that begin with E also takes EP (planetary transit), which has 1,755 rows."
claim_type: catalogue audit
kind: catalogue audit
uat:
  - Eclipsing binary stars
  - Exoplanet catalogs
  - Catalogs
moving: false

discoverer: "Maxim Brochin (@brochin5671)"
discovered_date: "2026-12-17"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null

coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null

identifiers: ["TIC 440777904", "TIC 140691463", "TIC 399860444", "TIC 25155310", "TIC 55652896", "TIC 271893367", "TIC 232612416", "TIC 268604331", "TIC 158388163", "TIC 299158887"]

summary_rows:
  - label: TESS EB catalogue, known planets
    value: "7 (6 at the planet period and twice the period for TrES-2 b)"
  - label: TESS EB live flag
    value: "5 of 7 'Ambiguous', 2 unflagged"
    dim: "no flag marks a planet"
  - label: VSX entries with an EB type on known planets
    value: "3 (Kepler-471 b and Kepler-491 b as EA at twice the period, Kepler-63 b as E)"
  - label: VSX rows with type EP
    value: "1,755"
  - label: planets lost in one search
    value: "5 of 41 known planets in the second test half (TESS EB), 2 more (VSX)"

viewer_data:
  plot:
    mode: scatter
    x_label: Planet period (d)
    y_label: Catalogue period (d)
    series:
      - label: TESS EB catalogue v1.0
        points: [[3.35524,3.3565037],[2.0845435,2.0845385],[2.47063,4.9411561],[3.28883,3.2887910],[34.525528,34.5183353],[5.857487,5.8574622],[4.3601561,4.3601328]]
      - label: VSX, EB types
        points: [[5.014235,10.028413],[4.225385,8.451159],[9.434151,9.434156]]

reproduce:
  command: null
  files: []
  repo: "https://github.com/Brochin5671/tess-transit-search-2026"
  data_inputs: "MAST HLSP tess-ebs catalogue hlsp_tess-ebs_tess_lcf-ffi_s0001-s0026_tess_v1.0_cat.csv. tessebs.villanova.edu search_results?tic=<TIC>. VizieR B/vsx/vsx. NASA Exoplanet Archive pscomppars and ExoFOP TOI list."

credit:
  observed_by: "NASA TESS mission (light curves behind both catalogues)"
  measured_by: "Maxim Brochin (analysis with Claude via Claude Code)"
  found_by: "Maxim Brochin"

data:
  survey: "TESS EB catalogue, AAVSO VSX"
  release: "TESS EB v1.0 (sectors 1 to 26) and live version of 2026-12-17. VSX as served by VizieR on 2026-12-15."
  usage_rules: "Public catalogues."

known_check:
  date: "2026-12-17"
  sources: ["Skydex repository and pull requests", "Prša et al. 2022 (arXiv:2110.13382)", "tessebs.villanova.edu", "arXiv", "OpenAlex", "Zenodo"]
  result: "No Skydex finding covers known planets in these catalogues. The finding vultur-eb-catalogue-purity uses the Prša catalogue as a control and counts TIC 399860444 (TrES-2 b) as a credible eclipse. I found no mention of known planets in the text of Prša et al. (2022). arXiv, OpenAlex and Zenodo searched 2026-12-17, with no match. Terms: \"TESS eclipsing binary catalog known planets\", \"TESS EB catalog planets\", \"eclipsing binary catalogue contamination exoplanets veto\", \"VSX planetary transit EP eclipsing binary\" and \"tessebs ambiguous\". Controls: arXiv and OpenAlex found TIC 271893367 (TOI-150) and TOI-216, and Zenodo found TIC 398268505. Papers that use the catalogue, like ExoMiner++, were not read."

reported_to: "not yet"
---

## Plain-language summary
Planet searches often throw away a signal when a star is listed as an eclipsing binary, two stars
that block each other's light. I found ten well-known planets listed as eclipsing binaries in two
standard catalogues, so a search that trusts them rejects real planets.

## Introduction
A transit search that I ran used EB catalogues as a veto, and it missed 14 of 41 known planets in
its test sample. Half of those misses traced back to catalogue entries for known planets.

## Methods
I matched the TESS EB catalogue (MAST v1.0) and VSX to the NASA Exoplanet Archive and the TOI list
within 42 arcsec and compared periods. I read the live TESS EB catalogue page of each planet, the
catalogue columns and the VSX type definitions, and searched the text of Prša et al. (2022).

## Results
The TESS EB catalogue lists HAT-P-24 b, TOI-157 b, TrES-2 b, WASP-126 b, TOI-216 c, TOI-150 b and
TOI-1248 b. Six match the planet period. TrES-2 b is listed at twice its period, with two transits
as equal "eclipses" half an orbit apart. The v1.0 table has no flag column. The live catalogue marks
5 of the 7 "Ambiguous", a triage class for EBs whose period is uncertain, and marks TOI-216 and
TOI-157 not at all. In VSX, type EP means "Stars showing planetary transits", yet a filter on types
that begin with E includes it. Separately, VSX gives types EA or E to Kepler-471 b, Kepler-491 b
and Kepler-63 b.

## Discussion
These are a handful of planets among thousands of catalogue rows, so the catalogues stay useful,
but an automatic veto loses real planets. Match against TOI and planet lists before a catalogue
entry rejects a transit, read the live "Flags" column, and select VSX EB types by main type,
leaving out EP. I did not audit the whole TESS EB catalogue against all TOIs, which is the next
check.
