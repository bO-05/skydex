---
id: tic-651059545-eclipse-candidate
name: "TIC 651059545 (WDJ030317.61-420658.71)"
short_description: "A dip repeats every 108 minutes near a white dwarf. Is it an eclipse?"
claim: "Four TESS sectors and both ATLAS bands show a candidate eclipse every 108.036 minutes near TIC 651059545, with the source still unresolved."
claim_type: new discovery
status: candidate
kind: white-dwarf-eclipse-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: legacy
  blink_surveys: ["legacy", "dss2"]
  scale_label: "60 arcsec field centred on the white dwarf"
coords:
  ra_deg: 45.823642584
  dec_deg: -42.116367978
  epoch_mjd: null
identifiers:
  - "TIC 651059545"
  - "Gaia DR3 4851800979770492544"
  - "WDJ030317.61-420658.71"
  - "GALEX J030317.5-420658"
summary_rows:
  - label: TESS interval
    value: "108.0358 min"
    dim: "Four sector timings spanning 4,205 cycles"
  - label: Ground recovery
    value: "ATLAS c depth 0.989 ± 0.014 and o depth 0.965 ± 0.037"
    dim: "Fixed TESS timing, errors from leaving out one season at a time"
  - label: Blending
    value: "Only 2.4–4.8% of the TESS aperture light disappears"
    dim: "The white dwarf is a plausible host. A different eclipsing binary could mimic the signal."
viewer_data:
  export_pill: "TESS and ATLAS • candidate eclipse every 108 minutes • host uncertain"
  plot:
    mode: scatter
    title: "ATLAS flux around TESS-predicted dip times"
    x_label: "Minutes from predicted dip centre"
    y_label: "Flux relative to each band's baseline"
    x_min: -9
    x_max: 9
    y_min: -0.24
    y_max: 1.45
    y_ref: 1
    highlight_x: [-1.65, 1.65]
    legend_pos: bottom-right
    annotations:
      - x: 0
        y: 0.48
        text: "Core window"
        align: center
    series:
      - label: "ATLAS c (30 s bins, formal errors)"
        color: "#007A87"
        style: points
        points:
          - [-8.75, 0.9882, 0.0474]
          - [-8.25, 0.9292, 0.0379]
          - [-7.75, 0.9697, 0.0224]
          - [-7.25, 1.0763, 0.0388]
          - [-6.75, 0.9772, 0.0212]
          - [-6.25, 0.9337, 0.0292]
          - [-5.75, 1.0039, 0.021]
          - [-5.25, 0.9709, 0.0212]
          - [-4.75, 0.9502, 0.0206]
          - [-4.25, 0.903, 0.0324]
          - [-3.75, 0.9617, 0.0308]
          - [-3.25, 0.9793, 0.0207]
          - [-2.75, 0.7675, 0.0202]
          - [-2.25, 0.4755, 0.0378]
          - [-1.75, 0.2792, 0.0183]
          - [-1.25, 0.014, 0.0314]
          - [-0.75, 0.0254, 0.0247]
          - [-0.25, -0.0157, 0.0208]
          - [0.25, -0.0005, 0.0245]
          - [0.75, -0.0136, 0.0329]
          - [1.25, 0.0185, 0.0227]
          - [1.75, 0.142, 0.0198]
          - [2.25, 0.5045, 0.0261]
          - [2.75, 0.9411, 0.0329]
          - [3.25, 1.0337, 0.0313]
          - [3.75, 0.9876, 0.0248]
          - [4.25, 0.9862, 0.0177]
          - [4.75, 1.0234, 0.0385]
          - [5.25, 0.992, 0.0189]
          - [5.75, 1.0128, 0.021]
          - [6.25, 1.0533, 0.0216]
          - [6.75, 1.0438, 0.0186]
          - [7.25, 1.0138, 0.0207]
          - [7.75, 0.9506, 0.0325]
          - [8.25, 1.0593, 0.0335]
          - [8.75, 1.0031, 0.0265]
      - label: "ATLAS o (30 s bins, formal errors)"
        color: "#CE5318"
        style: points
        points:
          - [-8.75, 1.2519, 0.0276]
          - [-8.25, 0.9563, 0.0355]
          - [-7.75, 0.9665, 0.0225]
          - [-7.25, 0.9674, 0.024]
          - [-6.75, 0.9293, 0.0277]
          - [-6.25, 0.9753, 0.0234]
          - [-5.75, 0.8624, 0.0221]
          - [-5.25, 0.9351, 0.0338]
          - [-4.75, 0.8985, 0.0245]
          - [-4.25, 1.0467, 0.0374]
          - [-3.75, 0.9436, 0.0228]
          - [-3.25, 0.9629, 0.0337]
          - [-2.75, 0.8281, 0.0306]
          - [-2.25, 0.5017, 0.021]
          - [-1.75, 0.1641, 0.0269]
          - [-1.25, -0.0004, 0.022]
          - [-0.75, 0.0305, 0.0232]
          - [-0.25, 0.0253, 0.0205]
          - [0.25, 0.2053, 0.0283]
          - [0.75, -0.0709, 0.0303]
          - [1.25, 0.0194, 0.022]
          - [1.75, 0.1323, 0.027]
          - [2.25, 0.6041, 0.0269]
          - [2.75, 0.8721, 0.02]
          - [3.25, 1.0483, 0.0255]
          - [3.75, 0.957, 0.0284]
          - [4.25, 0.932, 0.0275]
          - [4.75, 0.9754, 0.0274]
          - [5.25, 0.9495, 0.022]
          - [5.75, 0.97, 0.0199]
          - [6.25, 0.9761, 0.0228]
          - [6.75, 0.9227, 0.0255]
          - [7.25, 0.9426, 0.0246]
          - [7.75, 1.0292, 0.0299]
          - [8.25, 1.0257, 0.0294]
          - [8.75, 0.9407, 0.0345]
reproduce:
  command: "python3 -I -B findings/code/tic-651059545-eclipse-candidate/verify.py"
  files:
    - path: findings/code/tic-651059545-eclipse-candidate/verify.py
      label: "Offline fits, depth errors, phase controls and viewer points"
    - path: findings/code/tic-651059545-eclipse-candidate/reduce.py
      label: "Optional archive reductions and TESS file hashes"
    - path: findings/code/tic-651059545-eclipse-candidate/target.json
      label: "Field offsets and TESS sector timing inputs"
    - path: findings/code/tic-651059545-eclipse-candidate/tess_moments.json
      label: "Sector and parity sums for paired aperture measurements"
    - path: findings/code/tic-651059545-eclipse-candidate/atlas_moments.csv
      label: "ATLAS weighted sums by phase bin and by seasonal window"
    - path: findings/code/tic-651059545-eclipse-candidate/atlas_scans.json
      label: "Seasonal timing grids and original band counts"
    - path: findings/code/tic-651059545-eclipse-candidate/hashes.txt
      label: "SHA-256 manifest for inputs and reduction code"
  data_inputs: "MAST TESS SPOC 120 s light curves for TIC 651059545 in S97 and S105–107. ATLAS reduced-image forced photometry at 45.82375, -42.11639 deg, MJD 57404–61388. Gaia DR3 and Legacy Surveys DR10 field checks. See Reproduce for queries and hashes."
credit:
  observed_by: "NASA TESS via MAST, Guest Investigator programs G08002 and G08062 in all four sectors. ATLAS and the University of Hawaiʻi forced-photometry service. ESA Gaia and DPAC. DESI Legacy Imaging Surveys DR10."
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "TESS SPOC, ATLAS, Gaia, Legacy Surveys"
  release: "TESS sectors 97, 105, 106 and 107. ATLAS c and o reduced images, 2016–2026. Gaia DR3. Legacy Surveys DR10 Tractor."
  usage_rules: >-
    The tables contain derived measurements. In bins with one ATLAS exposure, the sums preserve its flux and error. Survey data remain subject to provider terms. This work uses TESS data funded by the NASA Explorer Program
    and obtained from MAST at STScI (AURA, NASA contract NAS 5-26555, Ricker et al. 2015, Jenkins et al. 2016).
    NASA grants NN12AR55G, 80NSSC18K0284 and 80NSSC18K1575 supported ATLAS. We used the University of Hawaiʻi
    forced-photometry service (Tonry et al. 2018, Heinze et al. 2018, Smith et al. 2020, Shingles et al. 2021).
    We used ESA Gaia DR3 (Gaia Collaboration 2016, A&A 595, A1 and 2023, A&A 674, A1), processed by DPAC with funding from national institutions, particularly those participating in the Gaia Multilateral Agreement.
    Additional field positions and source classifications come from the DESI Legacy Imaging Surveys (Dey et al. 2019, AJ 157, 168). Full credits at https://www.cosmos.esa.int/web/gaia/credits and https://www.legacysurvey.org/acknowledgment/.
known_check:
  date: "2026-12-15"
  sources:
    - "Search log for 2026-12-15 US Eastern time, centred on 45.82364, -42.11637 deg. The GALEX alias comes from the SIMBAD lookup by the Skydex checker. Earlier reports are identified separately below."
    - "GitHub macrogrants/skydex main 1af6ec4c2057839a3f2b41cc7e47498e595ac8a5 matched local HEAD. Searched tracked findings text including follow-ups for 651059545, 4851800979770492544, 030317…4206 and sexagesimal variants. No hit. Great-circle scan of 975 frontmatter positions found none within 60 arcsec. Files without coordinates and positions buried in batches have only the text check."
    - "Rechecked GitHub main c3bec998adeef51530f6209a84b0f58279859ba8 using the tracked tree plus all changes since 1af6ec4c. No matching IDs, J-name stem, sexagesimal variants or nearby decimal coordinate pairs in findings text including follow-ups. None of 976 frontmatter positions within 60 arcsec. Entries without positions have only the text check."
    - "GitHub open PRs, both results pages (199 records). Same numeric IDs, J-name stem and nearby decimal coordinate pairs in returned metadata, no hit. No diff search."
    - "GitHub issue search in macrogrants/skydex, closed PR titles and bodies for 651059545 OR 4851800979770492544 OR 030317. No hits. Partial coverage only, with no search of comments, diffs or closed PR coordinates."
    - "CfA VizieR, 60 arcsec. J/MNRAS/508/3877/maincat identifies the known white dwarf WDJ030317.61-420658.71 (Gentile Fusillo et al. 2021). B/vsx/vsx empty with Algol recovered at 47.04222, +40.95565. Prša et al. 2022 J/ApJS/258/16 returned no row. Gaia DR3 I/358/veb and vclassre empty here and for Algol, so those controls were inconclusive."
    - "ESA Gaia DR3 gaia_source TAP within 60 arcsec returned the target and three neighbours, all with phot_variable_flag NOT_AVAILABLE. Legacy Surveys DR10 viewer Tractor box ±12 arcsec on each axis shows closer faint sources. SIMBAD TAP and coordinate interface returned HTTP 404 for the 60 arcsec field."
    - "Villanova TESS EB catalog. The homepage with a tic parameter did not resolve the query. /search_results?tic=651059545 returned an empty table, while control TIC 100100827 returned its entry."
    - "ExoFOP-TESS https://exofop.ipac.caltech.edu/tess/target.php?id=651059545 lists the TIC and Gaia DR3 ID. Observing Notes 0 on direct recheck after a failed web fetch. No TOI, CTOI or files listed. No TIC match in the CTOI CSV. The bulk TOI download timed out. Empty notes cannot rule out prior eclipsing-binary work."
    - "MIT TESS full and GI 2-minute sector lists for 97, 105, 106, 107 include the TIC. The initial wp-content/uploads and relative list URLs failed, public/target_lists/2m succeeded. HEASARC cycle 8 lists match G08002 and G08062 in each sector, no match in G08082. These are target selections."
    - "arXiv API, OpenAlex and Zenodo. Quoted OR search for 651059545, 4851800979770492544, J030317.5-420658 or the pair 45.82364 AND -42.11637, then WDJ030317.61-420658.71 (arXiv also J030317 AND 420658). No records returned. Text matching and Boolean parsing can miss aliases and tables."
    - "Web search for 651059545 with TESS eclipsing white dwarf TIC, 4851800979770492544 with eclipse or binary, and J030317.5-420658 or J030317.67-420658.9 with eclipses found no relevant report. No new ADS search."
    - "Skydex online checker at the precise coordinates. SIMBAD 30 arcsec returned GALEX J030317.5-420658 (WD*), Gaia DR3 15 arcsec recovered the source ID. Empty cones for Gaia DR4 BH candidates (20 arcsec), DR3/DR4 NSS orbits and DR4 exoplanets (15 arcsec), NASA confirmed exoplanets (30 arcsec), VSX (20 arcsec) and ALeRCE/ZTF (15 arcsec). OpenAlex exact TIC and Gaia DR3 phrases returned no works. SkyBoT skipped for this stationary source."
    - "NED TAP objdir within 6 arcsec returned WISEA J030317.62-420658.5 at 0.6 arcsec. Direct check found blank prefphytype and z. The checker supplies Extragalactic as a fallback label. No evidence here for a galaxy identification. Quoted WISEA name returned no results in arXiv, Zenodo or OpenAlex. The Skydex J-name stem check includes this name."
    - "Algol and TIC 100100827 were controls for catalogue lookups only. Coverage gaps include the SIMBAD bibliography, WDS, SB9 and a search of neighbouring stars for variability at P and 2P. Submission-day coverage remains open."
    - "Earlier checks (author-reported, unverified). The 2026-12-13 SIMBAD bibliography reportedly listed four white-dwarf studies. A 2026-12-14 ADS full-text search with reported positive controls found no match for the Gaia DR3 or TIC IDs, GALEX alias, exact J-names, J030317* 4206* or WDJ/SDSSJ variants. A separate undated comparison reported no match to Cavalier et al. (2026, arXiv:2606.03850). The underlying returns are unavailable."
  result: "The white dwarf and its selection for TESS observations are known. The completed checks found no earlier eclipse report. Priority remains open, especially for a blended source."
reported_to: "not yet"
---

## Evidence

**Read these limits first.**

- The repeat interval is well supported. The source of the dip is unresolved. The pipeline estimates that most light in the TESS aperture comes from other sources, and ATLAS measures flux at a fixed position.
- A deep dip alone cannot establish totality, a companion type or a mass. The orbit could take twice the interval if alternate events are similar.
- The sector times come from folded data. The ATLAS timing template fits several seasons poorly, especially 2022. Its precision depends on the template and weights. Formal plot error bars can substantially understate the scatter. We give no precision forecast or bound on period change.

**A repeatable dip in two surveys.** We fitted a line to the four TESS sector times, then used the rounded TESS period and epoch to align the ATLAS observations. Both ground-based bands reach their minima near the predicted centre. The timing stayed fixed for this comparison. We estimated the out-of-dip flux separately in each band.

**Post-selection phase control.** In a three-minute window centred on the prediction, the weighted flux is 0.004 of baseline in c and 0.031 in o. We compared each with 30 disjoint windows of the same width centred at ±9, ±12, …, ±51 minutes. None was as faint in either band. The faintest controls gave 0.929 and 0.921. This comparison shares baselines and samples a selected period. It supplies no survey-wide false-alarm probability.

**Persistence.** Leaving out each contributing season in turn and re-estimating the baseline gives core depths of 0.982–0.995 in c and 0.952–1.000 in o. The signal also appears in the uncorrected TESS aperture flux in every sector.

## Measured

The white dwarf catalogued by [Gentile Fusillo et al. (2021)](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/508/3877) has Gaia DR3 G = 17.95 at ICRS 45.823643°, −42.116368° (epoch 2016.0). ATLAS measured the field 0.30 arcsec from that reference position, without a moving aperture. Earlier white-dwarf work includes [Jiménez-Esteban et al. (2018)](https://svocats.cab.inta-csic.es/wdw1/), [Gentile Fusillo et al. (2019)](https://doi.org/10.1093/mnras/sty3016) and [Vincent et al. (2024)](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A%2BA/682/A5). The historical SIMBAD associations for those studies are author-reported, unverified.

[Gaia DR3](https://doi.org/10.1051/0004-6361/202243940) shows brighter stars at 28.7 and 41.6 arcsec, with G = 14.02 and 15.97. No other Gaia source brighter than G = 19 lies within 9 arcsec. The deeper [Legacy Surveys](https://doi.org/10.3847/1538-3881/ab089d) DR10 Tractor catalogue has point-source fits at 2.325, 6.042 and 8.138 arcsec and a round exponential fit at 8.814 arcsec. Separations use catalogue positions without proper-motion propagation.

### TESS

Each timing input represents a sector fold. BTJD is BJD_TDB minus 2457000. O−C is observed minus calculated time. SAP is the pipeline aperture flux. PDCSAP includes the pipeline crowding correction. CROWDSAP is the estimated target fraction of the aperture light.

| Sector | Cycle | Mid-time (BTJD) | Input error (s) | O−C (s) | CROWDSAP | Paired cycles | SAP depth (%) | PDCSAP depth |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 97 | 320 | 3960.009749 | 1 | −0.10 | 0.029 | 554 | 2.37 ± 0.06 | 0.832 ± 0.022 |
| 105 | 3757 | 4217.870181 | 3 | +2.86 | 0.056 | 247 | 4.78 ± 0.17 | 0.859 ± 0.030 |
| 106 | 4117 | 4244.879134 | 3 | +3.59 | 0.054 | 217 | 4.70 ± 0.15 | 0.886 ± 0.027 |
| 107 | 4525 | 4275.489165 | 3 | −5.58 | 0.036 | 233 | 3.48 ± 0.17 | 0.956 ± 0.044 |

The weighted timing fit gives **P = 0.0750248466 ± 0.0000000103 d** and **T₀ = BJD_TDB 2461031.508429 ± 1.48 s** at cycle 1273. The fit spans 4,205 cycles. We scaled both errors by √(5.816/2). The original timing extraction, as documented by the author, fitted a cadence-averaged trapezoid with free sector baseline, amplitude and shift. It scanned shifts from −6 to +6 minutes in 2 s steps and imposed a 1 s floor on timing errors. The verifier starts with those fitted times and their approximate errors. It assumes the cycle assignments and a constant interval.

We measured depths anew from the 120 s SPOC files. Each cycle contributes its mean flux within one minute of centre and the mean of its flanks 5.5–15 minutes away. Depth is one minus the ratio of the two means across cycles. Errors propagate the paired sample covariance assuming independent cycles. Residual trends, dilution errors and uncertainty in phase are outside these errors. This finite-cadence measurement need not equal a fitted instantaneous depth.

**New even/odd comparison.** We split cycles by parity relative to T₀ and recomputed each depth and its error within each sector. The largest absolute difference across SAP and PDCSAP was 1.19 standard errors in sector 106 SAP (4.88% even, 4.52% odd). We added the two variances assuming independent cycles. Similar depths leave a 2P orbit possible.

### ATLAS

We used inverse-variance means in the core (within 1.65 minutes) and baseline (more than 5.5 minutes away). The wider ±2.75 minute window includes ingress and egress. The plot shades only the core. Each plotted point represents a 30 s phase bin within nine minutes of centre, with a formal error at fixed baseline. The bars can substantially understate the observed scatter, especially in o.

| Band | Full / core samples | Baseline samples | Baseline (µJy) | Core (µJy, formal) | Core χ² / dof | Fraction lost |
|---|---:|---:|---:|---:|---:|---:|
| c | 38 / 20 | 770 | 252.99 | 2.72 ± 2.49 | 36.0 / 19 | 0.989 ± 0.014 |
| o | 170 / 100 | 2702 | 191.51 | 6.61 ± 1.76 | 920.9 / 99 | 0.965 ± 0.037 |

Depth errors are delete-one-season jackknife estimates over 10 c and 11 o seasons. The 2016 o data enter the depth estimate with one core and three baseline samples despite failing the timing cut. The 2017 c season contributes only 28 baseline samples to the jackknife. These errors describe sensitivity to season selection. In particular, the o measurements scatter far more than their formal errors predict. The residual core light cannot be assigned to a companion.

### Seasonal timing

The following separate fit measures ATLAS shifts relative to T₀ = 2461031.508429 BJD_TDB and P = 0.0750248466 d. A season is a 365.25 d bin starting from MJD 57389. The 2016 bin had only one sample inside ±2.75 minutes, below the minimum of three.

| Season | O−C minimum (min) | Accepted grid intervals (min) |
|---|---:|---|
| 2017 | −0.65 | [−0.79, −0.38] ∪ [−0.01, +0.36] |
| 2018 | +0.36 | [−0.05, +0.61] |
| 2019 | +0.08 | [+0.04, +0.12] |
| 2020 | −0.14 | [−0.22, −0.06] |
| 2021 | +0.01 | [−0.04, +0.05] |
| 2022 | −0.01 | [−0.58, +0.57] |
| 2023 | −0.12 | [−0.28, +0.15] |
| 2024 | −0.01 | [−0.04, +0.02] |
| 2025 | −0.15 | [−0.23, −0.08] |
| 2026 | −0.24 | [−0.30, −0.18] |

For timing alone we normalized each band by its median beyond absolute phase 0.08, added 0.05 fractional noise in quadrature and used samples within 15 minutes of centre. The fixed unit-depth trapezoid has widths of 5.5 and 3.3 minutes and five sub-samples per 30 s integration. Those widths are model inputs. We scanned ±4 minutes in 0.01 minute steps, accepting Δχ² up to the larger of one and the minimum reduced χ².

We fitted the minima versus approximate cycle at each season's median MJD, weighting by inverse squared half-span of the full accepted set. These half-spans are approximate weights, especially for the disconnected 2017 set. All seasonal timing precision is conditional on the fixed template and these weights. The intercept is −6.23 ± 1.75 s (formal). The slope gives P = 0.075024842687 d. Scaling by √(15.804/8) raises the formal period error from 1.113 to 1.564 × 10⁻⁹ d. The nominal χ² tail of 0.045 depends on treating those weights as Gaussian errors. Combining this slope with the original TESS epoch would omit the fitted intercept. Predictions require a joint fit with epoch–period covariance, clock, cadence and template uncertainties.

## Inferred

The depth of the ground-based dip favours an eclipse of the dominant optical source near the ATLAS position. Neither survey isolates the white dwarf securely.

An eclipse of the white dwarf by a cool companion is plausible. A blended eclipsing binary could produce the dips and invalidate the white-dwarf assignment. Two similar eclipses per orbit would make the orbital period 2P, twice the measured repeat interval. Non-eclipsing variability and occultation by material also remain possible. We infer no companion type, mass or evolutionary outcome and cannot exclude two white dwarfs.

## Confidence

The dip persists in uncorrected TESS aperture flux (SAP) and recurs at the predicted phase in both ATLAS bands. This weakens a single-instrument explanation and gives us high confidence in recurrent dimming. TESS pointing changes can alter the mix of stars in the aperture. ATLAS seeing, sky subtraction and changing contamination at the fixed position can bias the depth. Correlated noise can inflate the apparent precision, and sampling aliases can confuse the period. The source and physical mechanism remain uncertain.

## Left out

- TESS retained 30,177/39,335, 13,957/19,915, 11,998/20,484 and 13,258/20,656 cadences in sector order after requiring QUALITY = 0 and finite time, SAP and PDCSAP. The depth comparison also requires a core sample and at least three flank samples on each side in the same cycle.
- ATLAS retained 3,857 of 4,304 rows. We dropped 43 c and 404 o rows failing one or more cuts. We required err = 0, 0 < duJy < 200, mag5sig > 18 and chi/N < 10,000.
- A constant out-of-dip flux fits poorly in both ATLAS bands. With the quoted errors, χ²/dof is 2,557/769 in c and 97,264/2,701 in o. Even with the 0.05 fractional noise floor, the seasonal trapezoid fails badly. Minimum χ²/dof reaches 741.8/62 in 2018, **32,403.5/139 in 2022** and 1,413.8/113 in 2023. Rescaling the slope error cannot repair these fits.
- Historical TESS pixel matches, model comparisons, a null odd/even result and a secondary non-detection are author-reported, unverified. The author reported a possible brightening at phase 0.5 but never fitted it. Only the sector 97 out-minus-in image was illustrated. We lack per-sector centroid uncertainties and complete test logs. The new parity comparison above uses the bundled cycle sums.
- The superseded ATLAS test is author-reported, unverified. In each band 0/500 overlapping phase offsets gave a dip as deep. This count gives no Gaussian significance. The 30 disjoint controls above are a separate post-selection comparison.
- There is no documented blind pipeline benchmark or complete search trial record. The calculations here check a selected candidate. They cannot measure search completeness or establish priority.

## Open questions

**Stress test — which source loses light?** Obtain fast, resolved imaging through repeated dips with adjacent baseline frames. Register the images to the Gaia field at the observing epoch and fit the point-spread function to baseline-minus-dip images. Use field stars to estimate registration and centroid errors. The white-dwarf hypothesis predicts that the missing light will coincide with its propagated position. Repeated localization on a resolved neighbour with the white dwarf excluded by the positional uncertainties and constant through the dip would falsify that assignment. An unresolved centroid would leave the question open.

## Reproduce

From the repository root, run the offline verifier with Python 3.10 or later. Add `--plot` for the exact viewer arrays.

```bash
python3 -I -B findings/code/tic-651059545-eclipse-candidate/verify.py
```

The verifier uses only the Python standard library. It checks SHA-256 digests, fits the supplied sector timings, computes paired depths and even/odd contrasts, compares phase windows, checks constant baselines and recomputes the jackknife. It reads the full seasonal χ² curves to recover the minima, intervals and linear fit. In `atlas_moments.csv`, season zero denotes an independent half-minute binning of the same data. Other rows aggregate by season and window. Never add the two representations together.

**Optional upstream checks.** From a scratch directory use the path to the attached `reduce.py`. The script writes derived tables in the working directory.

- `python3 -I -B reduce.py tess` fetches the four [MAST TESS](https://archive.stsci.edu/missions-and-data/tess) SPOC light curves in memory from the public STScI mirror. Exact filenames and SHA-256 values are in `FILES`. This rebuilds the paired depth inputs. The sector timing records in `target.json` are a separate input from the original TESS analysis of 2026-12-13. Its intermediate detrended series and timing scans are unavailable.
- Request [ATLAS forced photometry](https://fallingstar-data.com/forcedphot/) on reduced images at RA 45.82375°, Dec −42.11639°, MJD 57404–61388, both filters. The original CSV from 2026-12-14 has SHA-256 `6cd312761e9af67ae29112ae534a8dc90e1bfa0c8e809f1025413ff5f3da3fe5`. For a whitespace-delimited return, the script converts runs of whitespace to commas, preserving header names (including `chi/N`) and row order. It strips leading header comment marks. Run `python3 -I -B reduce.py atlas input.csv` with Astropy installed. The conversion assumes MJD values are UTC exposure midpoints and uses the geocentre for the light-travel correction to BJD_TDB. Archive revisions, text formatting and time conversions can change values or hashes. The bundled moments and scans use the original folded phases (folded CSV SHA-256 `5ad44eaf20612b6d4fc62815debec63486453730f5bbd169bc151a38cb39b93e`). Supplying that CSV as a final argument bypasses the time conversion after checking row alignment. During drafting, a fresh conversion of the original input CSV with Astropy 8.0.3 and NumPy 2.5.1 reproduced the weighted sums exactly and all reported timing results at the displayed precision.
- To check `target.json`, query Gaia DR3 `gaia_source` within 60 arcsec and the [Legacy Surveys viewer](https://www.legacysurvey.org/viewer/) ls-dr10 Tractor box extending 12 arcsec each way about 45.82364°, −42.11637°. The offsets are east and north in arcsec relative to the precise Gaia position, with RA differences multiplied by cos(Dec). The NED position comes from the cone in the search log.

## Corrections

No post-publication changes.
