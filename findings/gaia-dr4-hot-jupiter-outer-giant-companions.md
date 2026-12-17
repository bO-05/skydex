---
id: gaia-dr4-hot-jupiter-outer-giant-companions
name: "TOI-4201"
short_description: "3.0x Gaia DR4 acceleration excess around hot Jupiters, 10 raw-FoV-verified new companions, and 6 confirmed RV trends"
claim: "An all-sky Gaia DR4 astrometric census of 726/728 confirmed hot Jupiter (HJ) hosts (57 Kiefer+2021 upper-limit and >13 M_Jup contaminants purged) reveals a 3.00x excess of astrometric accelerations (6.17% vs 2.06%, p = 9.0e-4) and a 2.22x overall NSS companion excess (16.87% vs 7.61%, p = 6.8e-6, 4.4 sigma) over 1:1 (G, log d, BP-RP)-matched small-planet hosts (N = 486 each), alongside a 6.1x close-binary orbit suppression vs 5:1 matched field stars (p = 5.9e-12). Blindly recovering 15 known outer substellar companions (including WASP-132 d, ups And c/d, HD 217107 c, WASP-8 c), raw Gaia DR4 bit-15 FoV1/FoV2 epoch-astrometry vetting (cos >= 0.85, refocus-step and 2*psi vetoed, FAP = 0.005) establishes 10 brand-new outer-companion accelerators—led by M-dwarf HJ TOI-4201 (15.4 sigma, FoV cos = 0.985), misaligned subgiant TOI-1842 (10.1 sigma), planetary-regime TOI-4492 (6.5 sigma, M_min(5 AU) = 2.3 M_Jup, +2.8 sigma RVS drift), and young (<1 Gyr) TOI-1268 (5.3 sigma, M_min(5 AU) = 2.0 M_Jup)—plus 6 astrometrically confirmed RV trends and Tier-2 orbital planet candidate TOI-3693 (Gaia-ASOI-00980, P = 708.3 d, M_2,dark = 4.1 M_Jup, global FAP = 3.5%)."
claim_type: new discovery
kind: hot-jupiter-outer-giant-companions
uat:
  - "Hot Jupiters"
  - "Astrometric exoplanet detection"
  - "Exoplanet dynamics"
  - "Space astrometry"
moving: false
hunt: hot-jupiter-outer-giant-companions

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-hot-jupiter-outer-giant-companions/figure.webp"
  figure_caption: "A: Gaia DR4 companion incidence for 1:1 matched hot Jupiter (N=486) vs small-planet hosts (N=486) and 5:1 matched field stars (N=2,565), showing 3.00x acceleration excess, 2.37x wide-pair excess, and 6.1x close-binary suppression. B: Minimum companion mass loci M_min(r) for lead Gold discoveries, Silver orbit TOI-3693 (4.1 M_Jup at 1.49 AU), and blindly recovered positive controls. C: Raw Gaia DR4 bit-15 FoV1 vs FoV2 consistency gate separating all 10 Gold discoveries, 6 confirmed RV trends, and positive controls from rejected vetoes (TOI-4034 refocus step; TOI-4377, TOI-778, TOI-7041 FoV failures). D: Raw along-scan astrometric curvature projected along the acceleration vector for TOI-4201 (15.4 sigma) and TOI-1268 (5.3 sigma), matching identically in FoV1 and FoV2."

coords:
  ra_deg: 90.47473
  dec_deg: -13.46137
  epoch_mjd: 57936.375

identifiers:
  - "TOI-4201"
  - "Gaia DR4 2989451303786371968"
  - "TOI-1842"
  - "Gaia DR4 1480098965239150208"
  - "TOI-4492"
  - "Gaia DR4 1857593254128940288"
  - "TOI-1268"
  - "Gaia DR4 1048109222955337600"
  - "Qatar-9"
  - "TOI-3693"
  - "Gaia-ASOI-00980"

batch_count: 10

summary_rows:
  - label: matched HJ excess
    value: "3.00× accel (p=9.0e-4)"
    dim: "Any NSS 16.9% vs 7.6% SP (4.4σ); 6.1× close-binary drop vs field"
  - label: brand-new Gold
    value: "10 FoV-verified"
    dim: "cos_FoV 0.855–0.999, FAP=0.005; lead M-dwarf TOI-4201 (15.4σ)"
  - label: planetary regime
    value: "TOI-1268 & TOI-4492"
    dim: "M_min(5 AU)=2.0 & 2.3 M_Jup (<13 M_Jup out to 12.8 & 12.0 AU)"
  - label: controls & vetoes
    value: "15 pos. / 6 RV trends"
    dim: "WASP-132 d, HD 217107 c recovered; HAT-P-42, TOI-4034/4377/7041 vetoed"

reproduce:
  command: "python3 findings/code/gaia-dr4-hot-jupiter-outer-giant-companions/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-hot-jupiter-outer-giant-companions/reproduce.py
      label: Pure-stdlib verification script (exact Fisher tests, mass loci, and FoV gates)
    - path: findings/code/gaia-dr4-hot-jupiter-outer-giant-companions/vetted_hj_accelerators.csv
      label: 29 raw-epoch-audited Gaia DR4 JerkColour HJ hosts (10 Gold, 6 RV trends, 10 controls, 3 vetoes)
    - path: findings/code/gaia-dr4-hot-jupiter-outer-giant-companions/vetted_hj_orbits.csv
      label: 10 raw-epoch-audited Gaia DR4 orbital HJ hosts (Silver TOI-3693, positive controls, and vetoes)
    - path: findings/code/gaia-dr4-hot-jupiter-outer-giant-companions/summary.json
      label: Sample counts, matched control statistics, and TOI-3693 global look-elsewhere audit
  repo: null
  data_inputs: "NASA Exoplanet Archive (ps default_flag=1 and pscomppars); ESA Gaia DR4 gaia_source, nss_acceleration_astro, nss_two_body_orbit(/supp), nss_masses(/supp), nss_resolved_pair, rv_combined_orbital_solutions, gaia_exoplanet_candidates, nss_orbital_alternative_validation_criteria_k1_a0, and DataLink EPOCH_ASTROMETRY & EPOCH_PARAMETERS_RVS_SINGLE."

credit:
  observed_by: "ESA Gaia Mission (Data Release 4) and NASA Exoplanet Archive"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4 + NASA Exoplanet Archive"
  release: "Gaia DR4 public release (NSS + raw epoch astrometry/RVS) and NASA Exoplanet Archive (2026-12-16)"
  usage_rules: "Public archival data; cite ESA/Gaia/DPAC and the NASA Exoplanet Archive."

known_check:
  date: "2026-12-17"
  sources:
    - "NASA Exoplanet Archive ps (default_flag=1) and pscomppars"
    - "Gaia DR3 nss_two_body_orbit and nss_acceleration_astro"
    - "Knutson+2014, Ngo+2015/2016, Bryan+2016, Moutou+2013, Ikwut-Ukwa+2022, Korth+2024, Grieves+2025, Heidari+2026"
    - "Skydex internal catalog (0 prior submissions on hot-jupiter-outer-giant-companions)"
  result: "15 known outer substellar companions recovered strictly as blind positive controls; 6 published RV trends astrometrically confirmed in 2D; HAT-P-42 excluded as a known Ngo+2015 AO binary; all 10 Gold accelerators and Silver TOI-3693 have no prior published outer companion."

reported_to: "not yet"
---

## Plain-language summary

Hot Jupiters orbit perilously close to their stars, and many theories propose that unseen outer giant planets or brown dwarfs scattered them inward. Using Gaia DR4 star-tracking astrometry across 726 confirmed hot Jupiter hosts, we find three times more accelerating outer companions than around matched small-planet hosts and verify 10 brand-new accelerating systems—led by M-dwarf hot Jupiter TOI-4201 and planetary-regime candidates TOI-1268 and TOI-4492.

## Introduction

Whether hot Jupiters (`P ≤ 10 d`) migrate smoothly through protoplanetary disks or via high-eccentricity tidal migration excited by distant perturbers remains a key test of giant-planet formation (Dawson & Johnson 2018; Knutson et al. 2014; Zink & Howard 2023). Gaia DR3 contained zero `nss_acceleration_astro` solutions among hot Jupiter hosts; Gaia DR4's five-year baseline and 9-parameter `JerkColour` solutions open all-sky astrometric sensitivity to `~3–30 AU` companions.

## Methods

From NASA Exoplanet Archive (`ps` `default_flag=1` cross-checked against `pscomppars`), we compiled all `728` confirmed hot Jupiter hosts (`P ≤ 10 d`, `0.25 ≤ M_p ≤ 13 M_Jup` or `R_p ≥ 0.70 R_Jup`), purging `57` Kiefer+2021 upper-limit and `>13 M_Jup` contaminants; `726` matched Gaia DR4. Because Gaia DR4 nullifies `gaia_source.parallax` for most accelerating sources, we matched in `(G, log d, BP-RP)` using effective distances against `486` 1:1 small-planet-only hosts (`R < 4 R_⊕`, `M < 0.1 M_Jup`) and `2,565` 5:1 field stars without parallax-null bias. For `38` orbital and single-star (`sy_snum=1`, `blended=0`) acceleration hosts, we audited raw DataLink `EPOCH_ASTROMETRY`, empirically verified Gaia's `bit 15` FoV flag (`47/47` flips on `1.775 h` pairs), and required independent FoV1/FoV2 agreement (`cos ≥ 0.85`), 2018-12-03 refocus-step survival, `2ψ` harmonic survival, `200`-trial permutation `FAP = 0.005`, and single-transit RVS vetting.

## Results

Against 1:1 matched small-planet hosts (`N = 486` each), hot Jupiters show a `3.00×` acceleration excess (`30` vs `10`; `6.17%` vs `2.06%`, Fisher `p = 9.0×10⁻⁴`), a `2.37×` wide-pair excess (`45` vs `19`, `p = 5.4×10⁻⁴`), and a `2.22×` total NSS excess (`82` vs `37`, `p = 6.8×10⁻⁶`, `4.4σ`), while close astrometric binary orbits are `6.1×` suppressed versus 5:1 field stars (`1.56%` vs `9.51%`, `p = 5.9×10⁻¹²`). We blindly recover `15` known outer substellar companions (including `WASP-132 d`, `ups And c/d`, `HD 217107 c`, `WASP-8 c`, `WASP-67 c`, `KELT-20` BD), confirm `6` published RV trends in 2D (`TOI-559`, `TOI-1408`, `WASP-34`, `HIP 91258`, `WASP-10`, `HD 63454`), and verify `10` brand-new Gold accelerators (`FAP = 0.005`; `5` additional Gold systems—`HATS-22`, `WASP-46`, `HATS-63`, `TOI-6016`, `TOI-2842`—in `vetted_hj_accelerators.csv`):

| Host (Gaia DR4 ID) | `d` (pc) | `σ_DR4` | `M_min(3/5 AU)` | `r_<13Mj` | `Δχ²₉` (`|step`) | `cos_FoV7` | Context / RVS |
|---|---:|---:|---|---:|---:|---:|---|
| **`TOI-4201`** (`2989451303786371968`) | `189.8` | `15.4` | `6.9 / 19.2 M_J` | `4.1 AU` | `352.4` (`79.5`) | `0.985` | M-dwarf HJ; `j_snr=3.9` |
| **`TOI-1842`** (`1480098965239150208`) | `229.1` | `10.1` | `4.2 / 11.5 M_J` | `5.3 AU` | `139.2` (`77.5`) | `0.987` | Misaligned; flat RVS |
| **`Qatar-9`** (`510924885858585216`) | `215.8` | `7.3` | `2.3 / 6.5 M_J` | `7.1 AU` | `70.3` (`40.3`) | `0.925` | K-dwarf USP HJ |
| **`TOI-4492`** (`1857593254128940288`) | `143.4` | `6.5` | `0.8 / 2.3 M_J` | `12.0 AU` | `70.6` (`45.3`) | `0.993` | `5.9 M_J` HJ; `2.8σ` RVS |
| **`TOI-1268`** (`1048109222955337600`) | `110.2` | `5.3` | `0.7 / 2.0 M_J` | `12.8 AU` | `40.4` (`28.3`) | `0.995` | `<1 Gyr` HJ; flat RVS |

## Discussion

Raw vetting rejected `TOI-4034` (refocus-step collapse `Δχ² = 93.4 → 9.7`), `TOI-4377`, `TOI-778`, and `TOI-7041` (`cos_FoV = 0.32–0.75`), while literature checks excluded AO binary `HAT-P-42` (Ngo+2015). Full-orbit candidate `TOI-3693` (`Gaia-ASOI-00980`, `P = 708.3 d`, `i = 89.7°`, `M_2,dark = 4.1 M_Jup`, `p_dark = 0.991`, `cos_FoV = 0.898`) is held at Silver due to its `2.0–3.5%` global periodogram `FAP` (`gold_sample=false`), testable with 2–3 RV epochs (`K_1 ≈ 94 m/s`). Because acceleration alone allows either giant planets inside `~4–13 AU` or faint M dwarfs at `~12–30 AU`, multi-year RV and high-contrast imaging follow-up of `TOI-4201`, `TOI-1842`, `TOI-4492`, and `TOI-1268` will uniquely determine companion masses.
