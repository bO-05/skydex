---
id: gaia-dr4-tess-long-period-eclipsing-binaries
name: "TIC 417641980"
batch_count: 176
short_description: "Eclipse periods of 11 to 232 days for 176 star pairs, pinned down with Gaia orbits"
claim: "176 binaries with Gaia DR4 orbits show eclipses in TESS full-frame images that repeat at the Gaia period, giving eclipse periods of 10.9 to 231.5 days (32 longer than 100 days); none had a published eclipse period that we could find."
claim_type: link
kind: "long-period eclipsing binaries (ephemerides)"
moving: false
uat: ["Eclipsing binary stars", "Detached binary stars", "Ephemerides", "Spectroscopic binary stars"]
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic)"
discovered_date: "2026-12-15"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Phase of the second eclipse predicted from Gaia's orbit"
    y_label: "Phase of the second eclipse measured in TESS"
    series:
      - label: "77 other stars with a second eclipse"
        points: [[0.504, 0.5074], [0.485, 0.4726], [0.576, 0.5846], [0.416, 0.4055], [0.68, 0.6551], [0.509, 0.5113], [0.673, 0.5154], [0.677, 0.6505], [0.644, 0.6347], [0.656, 0.6523], [0.27, 0.3274], [0.894, 0.887], [0.458, 0.4648], [0.734, 0.7381], [0.519, 0.5484], [0.245, 0.3085], [0.692, 0.716], [0.455, 0.4803], [0.807, 0.8063], [0.48, 0.4548], [0.732, 0.7488], [0.317, 0.3142], [0.45, 0.4613], [0.134, 0.1678], [0.696, 0.705], [0.388, 0.3379], [0.74, 0.7676], [0.406, 0.4662], [0.707, 0.6325], [0.713, 0.7826], [0.604, 0.6415], [0.726, 0.7391], [0.454, 0.4737], [0.276, 0.2759], [0.649, 0.6417], [0.729, 0.7242], [0.793, 0.7277], [0.348, 0.429], [0.358, 0.3705], [0.226, 0.3719], [0.502, 0.5001], [0.45, 0.4835], [0.287, 0.1994], [0.567, 0.606], [0.516, 0.5137], [0.685, 0.7076], [0.239, 0.2571], [0.542, 0.5558], [0.324, 0.3145], [0.47, 0.4708], [0.755, 0.7624], [0.59, 0.5754], [0.717, 0.6412], [0.338, 0.3786], [0.246, 0.2294], [0.328, 0.3116], [0.586, 0.5775], [0.444, 0.4239], [0.098, 0.1938], [0.534, 0.5326], [0.385, 0.3636], [0.355, 0.3539], [0.69, 0.6648], [0.711, 0.71], [0.207, 0.1601], [0.495, 0.4921], [0.239, 0.1792], [0.668, 0.6822], [0.282, 0.3811], [0.791, 0.7469], [0.407, 0.4209], [0.351, 0.2997], [0.445, 0.4535], [0.578, 0.5711], [0.172, 0.199], [0.583, 0.5888], [0.581, 0.6075]]
      - label: "TIC 417641980 (141.57 d)"
        points: [[0.528, 0.5217]]
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 317.455826
  dec_deg: 74.113352
  epoch_mjd: null
identifiers: ["TIC 417641980", "Gaia DR4 2276825802141655424"]
summary_rows:
  - label: "Stars"
    value: "176 (96 with 3+ eclipses or a repeated second eclipse, 80 with two eclipses)"
  - label: "Periods"
    value: "10.9 to 231.5 days; 65 longer than 50 d, 32 longer than 100 d"
  - label: "Lead star TIC 417641980"
    value: "141.57331 +/- 0.00057 d, 38% deep, second eclipse at phase 0.522 (Gaia 0.528)"
  - label: "Eclipse times"
    value: "678 (489 main, 189 second)"
reproduce:
  command: python3 findings/code/gaia-dr4-tess-long-period-eclipsing-binaries/check.py
  files:
    - path: findings/code/gaia-dr4-tess-long-period-eclipsing-binaries/check.py
      label: "Refits every period from the eclipse times and compares with Gaia"
    - path: findings/code/gaia-dr4-tess-long-period-eclipsing-binaries/catalog.csv
      label: "The 176 binaries: period, epoch, depths, second eclipse, Gaia values, earlier flags"
    - path: findings/code/gaia-dr4-tess-long-period-eclipsing-binaries/eclipse_times.csv
      label: "678 measured eclipse times"
  repo: "https://doi.org/10.5281/zenodo.25305276"
  data_inputs: "Gaia DR4 rvs_two_body_orbit and nss_two_body_orbit (ESA Gaia Archive); TESS QLP and TESS-SPOC full-frame image light curves (MAST)"
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (orbits); QLP and TESS-SPOC teams (light curves); eclipse times measured by Claude (Anthropic) for Dimitrios Kapsoulis"
  found_by: "Dimitrios Kapsoulis, with Claude (Anthropic). Many of these stars were flagged earlier as possible eclipses, usually without a period; see Known check and the earlier_flag column."
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4; TESS full-frame image light curves (QLP, TESS-SPOC)"
  usage_rules: "Public data; no proprietary pixels used"
known_check:
  date: "2026-12-16"
  sources: ["VSX", "GCVS", "SIMBAD", "VizieR TESS eclipsing-binary catalogues (Prsa 2022, IJspeert 2021 and 2024, Gao 2025, Green 2023, Beck 2024, Fetherolf 2023, Triple-9)", "TOI list", "ASAS-SN", "ATLAS", "ZTF", "Gaia DR3 and DR4 variability tables", "SB9", "Tey et al. 2023 labels", "Kostov et al. 2025", "Zenodo: 1,171 records read in full", "GitHub: 215 astronomy projects, plus code search for 52 of the 176 stars", "Skydex repository, all files, by TIC and Gaia DR4 ID"]
  result: "No earlier eclipse period found for any of the 176. 128 are among the unchecked eclipse-like signals of Kostov et al. 2025 (no period); the Planodia search found signals with a different period for 28; single eclipses of TIC 380035972 and 321327920 are in the projects oddball-worlds and eclipses-by-appointment. 26 stars of the starting 202 were dropped: 5 failed checks and 21 were already reported, 4 of them independently by Tekulapally (Zenodo 25226268, 15 Dec 2026). The only catalogue match was a ZTF variable at TIC 301991413 with a 0.502 d period, which is not the eclipse period. Zenodo files over 200 MB were not read, and GitHub's limits stopped the code search after 52 stars."
reported_to: "Zenodo doi:10.5281/zenodo.25305276 (2026-12-16, not peer reviewed)"
---

## Evidence
- Each star has a Gaia DR4 orbit (rvs_two_body_orbit or nss_two_body_orbit) and at least two eclipses in TESS full-frame image light curves that repeat at the Gaia period.
- No missing eclipses: every TESS observation that covers a predicted eclipse shows it.
- Alias test: the next possible count of orbits between eclipses gives a period at least 15 sigma from Gaia's for every star.
- The second eclipse, where seen (78 stars, 55 of them twice or more), falls where Gaia's orbit puts it: median difference 0.017 of an orbit, 62 within 0.05, largest 0.16 (the plot). Gaia's orbit was not fitted to the TESS data.
- The TESS period is within one standard error of Gaia's for 100 stars and within two for 155; the largest difference is 3.1.
- The dips come from the star's own position in TESS images, within the limits of TESS's large pixels.

## Measured
- 176 periods and reference times with errors, depths, durations, and the phase, depth and duration of the second eclipse where seen (catalog.csv).
- 678 eclipse times with errors, including a 2 minute allowance (eclipse_times.csv). Times are BJD - 2457000 (TDB).
- Lead star TIC 417641980 (G = 13.9): P = 141.57331 +/- 0.00057 d from 3 main eclipses; depth 38%; second eclipse at phase 0.522, where Gaia predicts 0.528 (e = 0.39).

## Inferred
- These are eclipsing binaries whose eclipses belong to the Gaia orbit. This assumes the eclipses and the orbit come from the same pair of stars; for 15 stars a close neighbour cannot be ruled out from TESS images alone, although the period match argues against it.
- No masses or sizes were derived.

## Confidence
Judgment call: high for the 96 support-A stars (three or more main eclipses, or the second eclipse seen at least twice); good for the 80 support-B stars (two main eclipses, relying on the Gaia period to fix the count of orbits between them).

## Left out
- Of the 202 starting stars, 5 failed the checks and 21 were already reported with a period; all are listed with reasons in removed.csv in the Zenodo record.
- The list holds only the clearest cases from a wider search and only stars with Gaia orbits; it is not complete and should not be used for statistics.
- Five stars (TIC 137161559, 215301435, 267031437, 412353208, 447613110) have eclipses up to 22 minutes early or late; their errors were enlarged. Depths include light from neighbouring stars.
- The project transit-trials reports no dips at Gaia's period for TIC 173554691, 190679641, 219400358, 251008185, 288539328 and 440456003; the eclipse times we measured for them are in eclipse_times.csv.

## Open questions
- Spectra or more photometry would give masses and sizes for these long-period pairs, which are rare among well-measured eclipsing binaries.
- No professional astronomer has checked this. The search, analysis and text were produced by Claude (Anthropic) at the author's direction.

## Reproduce
`python3 findings/code/gaia-dr4-tess-long-period-eclipsing-binaries/check.py` (standard library only) refits every period from the attached eclipse times and recomputes the agreement with Gaia quoted above. Light-curve measurement and the image checks are described in the Zenodo note.

## Corrections
None.
