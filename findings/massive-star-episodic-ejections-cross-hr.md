---
id: massive-star-episodic-ejections-cross-hr
name: "THA 34-2"
batch_count: 15
short_description: "15 episodic mass ejections across WR, LBV, yellow and red supergiants with calibrated rates"
claim: "A unified 11-year Gaia DR4, ZTF DR24, and NEOWISE-R screen of 6,071 massive stars across five Local Group galaxies identifies 15 vetted episodic dust-obscuration and S Doradus mass-ejection events spanning Wolf-Rayet stars, LBVs/cLBVs, yellow/K supergiants, and unclaimed luminous RSGs—led by a previously unreported 2.90 mag April 2022 carbon-dust eclipse in WC9d star THA 34-2—and measures completeness-calibrated occurrence rates spanning two orders of magnitude across the upper HR diagram."
claim_type: new discovery
kind: massive-star-episodic-ejection
known_host: true
moving: false
hunt: episodic-mass-ejections-massive-stars
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"
uat:
  - "Wolf-Rayet stars"
  - "Luminous blue variable stars"
  - "Red supergiant stars"
  - "Circumstellar dust"
  - "Stellar mass loss"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: "10\" (~0.18 pc at THA 34-2, d = 3.73 kpc)"
  figure: "findings/assets/massive-star-episodic-ejections-cross-hr/figure.webp"
  figure_caption: "Multi-facility episodic mass ejections across the upper HR diagram (2014–2025): (a) lead WC9d THA 34-2 April 2022 Δg=+2.90 / Δr=+2.15 mag carbon-dust eclipse and 2025 recurrence; (b) fast 12–19 d ZTF DR24 eclipses in WC8 WR 122-1 and WC9d WR 121; (c) 11-yr M31 LBV ATO J011.3608+41.8350 S Dor cycle (+1.44 mag 2023–2025 collapse) and Galactic LBV WS1 2.28 mag NEOWISE-R excursion; (d) single-episode Gaia DR4 dimmings in yellow/K and unclaimed red supergiants; (e) opposite color and Gaia DR4 Epoch XP spectral polarity separating dust/TiO cooling (+/+) from LBV S Dor expansion and O-star unmasking (-/-); (f) 16,000-trial completeness-calibrated occurrence rates across massive-star classes."

coords:
  ra_deg: 271.21845
  dec_deg: -20.63018
  epoch_mjd: null

identifiers:
  - "THA 34-2"
  - "Hen 3-1578"
  - "Gaia DR4 4070884386721226240"
  - "WR 122-1"
  - "IPHAS J190015.86+000517.3"
  - "Gaia DR4 4265816429591726848"
  - "WR 121"
  - "Gaia DR4 4258284534415364224"
  - "WR 112"
  - "Gaia DR4 4094789697991379712"
  - "ATO J011.3608+41.8350"
  - "Gaia DR4 375299533725244544"
  - "UCAC2 3729120"
  - "Gaia DR4 5864989022016713728"
  - "[MG73] 59"
  - "Gaia DR4 4657658321911656192"
  - "PMMR 10"
  - "Gaia DR4 4689022505240770560"
  - "SV* HV 916"
  - "Gaia DR4 4658825831450924288"
  - "W61 7-8"
  - "Gaia DR4 4657685569188021120"
  - "SP77 45-62"
  - "Gaia DR4 4660263614715890816"

summary_rows:
  - label: lead WC9d eclipse
    value: "THA 34-2 (Hen 3-1578)"
    dim: "ZTF Δg=+2.90, Δr=+2.15, A_g/A_r=1.38 (Apr 2022)"
  - label: rare WC8 cloud
    value: "WR 122-1 (Sept 2023)"
    dim: "12 d eclipse, Δg=+0.53 (40σ), A_g/A_r=1.22"
  - label: M31 LBV 11-yr cycle
    value: "ATO J011.3608+41.8350"
    dim: "Gaia+ZTF 2019–2022 peak, +1.44 mag collapse to 2025"
  - label: spectral polarity
    value: "Gaia DR4 Epoch XP"
    dim: "+5% to +126% dust/TiO vs -8.6% to -13.3% S Dor/WC+O"
  - label: WC8–9 dust rate
    value: "6.5%–9.1% yr⁻¹"
    dim: "ZTF & Gaia agree to 1σ after 3.4× cadence calibration"
  - label: WN dust upper limit
    value: "<1.10% yr⁻¹ (95% CL)"
    dim: "0 optical dust eclipses across 356 WN2–9 stars"

reproduce:
  command: "python3 findings/code/massive-star-episodic-ejections-cross-hr/reproduce.py"
  files:
    - path: "findings/code/massive-star-episodic-ejections-cross-hr/reproduce.py"
      label: "Zero-network stdlib verifier for extinction laws, LBV/NEOWISE excursions, and occurrence rates"
    - path: "findings/code/massive-star-episodic-ejections-cross-hr/catalog_15.csv"
      label: "Machine-readable catalog of the 15 vetted cross-HR-diagram episodic mass-ejection events"
    - path: "findings/code/massive-star-episodic-ejections-cross-hr/controls_6.csv"
      label: "Six blindly recovered WC9 and LBV positive-control benchmarks"
    - path: "findings/code/massive-star-episodic-ejections-cross-hr/rates_cross_class.csv"
      label: "Completeness-calibrated empirical occurrence rates across massive-star evolutionary classes"
    - path: "findings/code/massive-star-episodic-ejections-cross-hr/completeness_matrix.csv"
      label: "16,000-trial Gaia DR4 vs. ZTF DR24 synthetic injection-recovery completeness grid"
    - path: "findings/code/massive-star-episodic-ejections-cross-hr/lightcurves_showcase.json"
      label: "Compact Gaia DR4, ZTF DR24, and NEOWISE-R light-curve extracts for key discoveries"
    - path: "findings/code/massive-star-episodic-ejections-cross-hr/results.json"
      label: "Summary JSON of census denominators, lead metrics, and calibrated rates"
  repo: null
  data_inputs: "ESA Gaia DR4 public TAP & CDN77 VOParquet (gaia_source, vari_summary, vari_long_period_variable, EpochPhotometry, XpEpochSpectrumGoldenSample); IRSA ZTF DR24 (2018–2025 g/r light curves); IRSA NEOWISE-R Single Exposure (2014–2024 W1/W2); 2MASS Point Source Catalog; SIMBAD CfA; Neugent et al. (2012); Yang et al. (2020)."

credit:
  observed_by: "ESA Gaia mission (DR4), Zwicky Transient Facility (ZTF DR24), NASA NEOWISE-R, and 2MASS."
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + ZTF DR24 + NEOWISE-R + 2MASS"
  release: "Gaia DR4 (2026); ZTF DR24; NEOWISE-R (2014–2024)"
  usage_rules: "Public open-access ESA Gaia DR4 and NASA/IPAC IRSA archives."

known_check:
  date: "2026-12-17"
  sources:
    - "SIMBAD CfA (bibcode, title, otype, and spectral-type audit)"
    - "arXiv API, OpenAlex, and web literature search for every flagship target"
    - "ESA Gaia DR4 crowding (<5 arcsec neighbor check), RUWE, vari_eclipsing_binary, and LPV chemical_type"
    - "ALeRCE/ZTF alert stream, ASAS-SN Variable Stars, ATLAS Heinze+2018, OGLE OCVS, and SPICY YSO catalogs"
    - "All five prior Skydex episodic-mass-ejections-massive-stars submissions (30 arcsec and Gaia ID dedup)"
  result: "Zero overlap across all 1,342 existing Skydex findings. Six benchmarks (WR 104, WR 106, WR 76, AG Car, HR Car, R127) were recovered blindly and held out as positive controls. THA 34-2 coincides with raw ZTF alert stream IDs (ZTF18abfoldu, ZTF25abtyofg) with no prior published dimming/eclipse report; none of the 15 flagship events have prior literature reports."

reported_to: "not yet"
---

## Plain-language summary

Massive stars near the ends of their lives occasionally hurl out dense shells of gas and carbon dust that suddenly dim their light, as Betelgeuse did in 2019–2020. Screening 6,071 massive stars across five Local Group galaxies over 11 years of Gaia DR4, ZTF, and NEOWISE data, we uncover 15 previously unreported episodic mass-ejection events—led by a 2.90-magnitude carbon-dust eclipse in Wolf-Rayet star THA 34-2—and measure how often these eruptions occur across evolutionary classes.

## Introduction

Prior searches focused largely on Gaia DR4 Red Supergiant (RSG) dimmings during 2014–2020 and isolated extragalactic LBV eruptions, leaving Wolf-Rayet (WR) stars, LBVs/cLBVs, yellow supergiants (YSGs), and post-2020 eclipses unmapped in a unified census. Measuring calibrated occurrence rates across the upper HR diagram tests whether episodic dust condensation and S Doradus eruptions are driven by evolutionary stage, carbon chemistry, or binary wind collisions.

## Methods

We cross-matched `6,071` confirmed massive stars (`1,719` WR, `87` LBV/B[e]SG, `1,168` BSG, `847` YSG, `2,250` RSG across MW, LMC, SMC, M31, M33) to Gaia DR4 (`5,615` matched; `4,680` in `vari_summary`), streamed CDN77 `EpochPhotometry` and `2,450` `XpEpochSpectrumGoldenSample` spectra, pulled 10-year IRSA NEOWISE-R (`2014–2024`), and swept all `185` unsaturated Northern MW WC/WNL, LBV/B[e]SG, and YSG stars in ZTF DR24 (`2018–2025.8`, `catflags=0`, stellar PSF bounds). We applied eclipsing-binary, Cepheid, carbon-AGB (`chemical_type != 'C'`), `<5"` neighbor, `RUWE`, SPICY YSO, ASAS-SN, OGLE OCVS, and NEOWISE saturation (`W2 < 5.5`) vetoes, rejecting `Hen 3-938`, `LS 1351`, `[BE74] 574`, and multi-cycle pulsators, and ran `16,000` synthetic injection-recovery trials to calibrate Gaia vs ZTF cadence completeness.

## Results

The detector blindly recovered `6/6` benchmarks (`WR 104`, `WR 106`, `WR 76`, `AG Car`, `HR Car`, `R127`; held out in `controls_6.csv`) and established `15` vetted events (`catalog_15.csv`). Lead discovery **`THA 34-2`** (`Hen 3-1578`, WC9d, $d = 3.73\text{ kpc}$)—quiet in Gaia DR4—plunged by $\Delta g = +2.90\text{ mag}$ and $\Delta r = +2.15\text{ mag}$ in April 2022 (`MJD 59670–59696`, $A_g/A_r = 1.379$, $\Delta(g-r) = +0.844\text{ mag}$, matching amorphous carbon dust, plus a `2025-03-16` $\Delta g = +0.58$ recurrence). Gaia DR4 Epoch XP (`330–1050 nm`) cleanly separates single-star dust/TiO dimmers (`+/+`, XP $\Delta\mathrm{RB} = +5.1\%$ to $+126\%$) from LBV S Doradus expansion and `WR 112` WC8+O6/7 O-star unmasking (`-/-`, $\Delta\mathrm{RB} = -8.6\%$ to $-13.3\%$):

| Lead / Class Highlight (15 total in `catalog_15.csv`) | Host / SpType | Yr | Amp | Color / XP $\Delta\mathrm{RB}$ | Key Result |
|---|---|---|---:|---|---|
| **`THA 34-2`** / **`WR 122-1`** / **`WR 121`** (WR) | MW WC9d/WC8 | 2022–25 | `2.90`/`0.53`/`0.79` | $A_g/A_r=1.38/1.22$ | Post-2020 ZTF carbon-dust eclipses (`12–23+ d`) |
| **`WR 112`** / **`WR 98a`** (WR) | MW WC8+O/WC8-9 | 2015–16 | `0.70`/`0.35` *(G)* | `-8.6%` / `+5.1%` | First optical+XP O-unmasking vs reddened dips |
| **`ATO J011.3608+41.8350`** / **`WS1`** (LBV) | M31 / MW LBV | 2014–25 | `1.44` *(r)* / `1.03` *(G)* | `-0.16` / $\Delta W2=2.28$ | 11-yr M31 S Dor collapse; WS1 NEOWISE spike |
| **`WRAY 17-96`**, **`V481 Sct`**, **`WRAY 16-137`** | MW cLBV/LBV | 2015–24 | `0.65–0.93` *(G)* | `-8.7%` to `-13.3%` | Optical+XP S Doradus confirmations |
| **`[MG73] 59`**, **`PMMR 10`** (YSG); `3` LMC RSGs | LMC/SMC G1–M3.5 | 2015–19 | `0.33–0.76` *(G)* | `+11.2%` to `+126%` | Single-episode YSG/K-SG & unclaimed RSG dips |

After correcting ZTF's `3.38×` cadence advantage (`47.0%` vs Gaia `13.9%` for `15–30 d` clouds), ZTF (`6.54% yr⁻¹`) and Gaia (`9.10% yr⁻¹`) agree within $1\sigma$ on an intrinsic `WC8–WC9` rate of `~7–8% yr⁻¹`, $\ge 7\times$ above `WN2–WN9` (`0/356`, `<1.10% yr⁻¹` at 95% CL), `~3×` above LBV/cLBV (`2.49% yr⁻¹`), and `~150×` above `F/G/K` YSG/K-SG (`0.05% yr⁻¹`).

## Discussion

Small counts ($k = 2\text{--}10$) carry `~40–65%` Garwood uncertainties, and `THA 34-2` emerged from solar conjunction already `1.96 mag` below baseline in `zr` (true minimum likely deeper than `2.90 mag`). Optical photometry cannot distinguish stochastic wind clumps from inclined colliding-wind binary plumes; radial-velocity monitoring and monitoring around early 2028 (`~2.95 yr` after the March 2025 recurrence) will test whether `THA 34-2` is a `~3 yr` colliding-wind binary, while Rubin LSST 3-day cadence (`C > 70%`) will measure `WC8` cloud rates across the Southern Galactic plane.
