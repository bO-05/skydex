---
id: orthogon-ch33-gaia-deep-orbital-dark-remnants
name: Detached Closed-Orbit (P = 580.5 d) K4V/K5V + ~0.61-0.65 M_sun Warm White Dwarf Archival Candidate Gaia DR4 872222306365537152 (605 pc)
short_description: Isolated K-dwarf star at 605 pc orbits an unseen compact companion with strong deep ultraviolet excess.
claim: 'Previously unpublished Western-hemisphere eRASS:3 X-ray-quiet detached closed-orbit (P = 580.46 d, e = 0.1771) K4V/K5V + ~0.61-0.65 M_sun warm (~8,000-8,500 K) white dwarf binary archival candidate Gaia DR4 872222306365537152 (SDSS J073700.04+270250.8 / GALEX J073700.1+270250 / 2MASS J07370005+2702508 / AllWISE J073700.06+270250.9 / TIC 95008567; d = 605.1 pc): 100,000-draw FULL_CHOLESKY_12X12 Cov-MC sits +3.68 sigma (+4.47 to +4.71 sigma under SF11 dust E(B-V)=0.0356, 0/100,000 draws below A_III) above the Class III triple envelope with M_2 = 0.610-0.654 M_sun, paired with a co-located (sep = 0.606") 6.9-sigma deep GALEX MIS (6,614 s) + AIS NUV excess (+6.77s Stage-2 / +6.47s SF11; 197/200 twin K4V stars and 36/37 deep-MIS twins undetected), MPE eRASS:3 exact 3-sigma UL L_X < 1.85e+30 erg/s, clean 45-frame SPHEREx S3 & AllWISE W1/W2, and p_global(cum) = 1.50e-09.'
claim_type: archival candidate
kind: closed-orbit-k-dwarf-warm-white-dwarf-binary
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-16'
reported_to: not yet
viewer: data-plot
coords:
  ra_deg: 114.2502777
  dec_deg: 27.0474368
images:
  cutout: findings/assets/orthogon-ch33-gaia-deep-orbital-dark-remnants/ch33_deep_orbital_dark_remnants_plate.webp
  cutout_label: Broadband GALEX MIS NUV + SDSS + Gaia + 2MASS + AllWISE W1/W2 (UL-honest) + 45-frame SPHEREx D1-D6 SED matching K4V + ~8,500 K DA WD, empirical 200-star K4V twin control (197/200 & 36/37 deep-MIS undetected), 100k-draw FULL_CHOLESKY_12X12 M_1 sensitivity sweep, and Gaia DR4 P=580.5 d closed sky-projected orbit
  crosshair: false
identifiers:
- Gaia DR4 872222306365537152
- SDSS J073700.04+270250.8
- GALEX J073700.1+270250
- 2MASS J07370005+2702508
- AllWISE J073700.06+270250.9
- TIC 95008567
summary_rows:
- label: 12x12 Cholesky closed orbit
  value: P = 580.46 d, e = 0.177, M_2 = 0.610-0.654 M_sun
  dim: +3.68s (Stage-2) / +4.47-4.71s (SF11) above A_III; sig=23.2, gof=2.03, DR3 RUWE=1.96
- label: Deep GALEX MIS+AIS UV lock
  value: NUV = 22.647 +/- 0.157 AB (+6.47s SF11)
  dim: sep=0.606", 6.6 ks MIS + 472 s AIS; 197/200 twins & 36/37 deep-MIS twins undetected (FUV UL > 22 AB -> ~8.5k K WD)
- label: X-ray & activity quiescence
  value: eRASS:3 3s UL L_X < 1.85e+30 erg/s
  dim: MPE eRODat 0.2-2.3 keV < 4.21e-14 cgs; NON_VARIABLE; H-alpha +0.022 nm; SDSS/ASAS-SN/ZTF/VSX quiet
- label: Isolation & SPHEREx IR
  value: 0 Gaia (<10"), 0 PS1 DR2 (<6"), 0 SDSS (<6")
  dim: 2 PS1 halo ghosts filtered; 45-frame SPHEREx D1-D6 clean; W1-W2 = -0.071 (W3/W4 = U UL)
- label: Global significance & novelty
  value: p_global(cum) = 1.50e-09 (< 0.01)
  dim: 0 Skydex (nearest md 11,305"), 0 SIMBAD (<5"), 0 DR3 NSS, 0 VizieR WD/binary, 0 arXiv/Zenodo/Figshare hits across all 8 aliases
viewer_data:
  export_pill: Gaia DR4 872222306365537152 · P=580.5 d · M2=0.61-0.65 Msun · +6.47s/+6.77s GALEX MIS NUV · 605 pc
  plot:
    mode: scatter
    x_label: Wavelength (um)
    y_label: Flux Density F_nu (uJy)
    invert_y: false
    x_log: true
    y_log: true
    series:
    - label: GALEX MIS NUV + SDSS + Gaia + 2MASS + AllWISE W1/W2
      color: '#38bdf8'
      style: line+points
      points:
      - - 0.227
        - 3.17
      - - 0.355
        - 38.76
      - - 0.477
        - 388.0
      - - 0.511
        - 548.98
      - - 0.622
        - 938.57
      - - 0.777
        - 1573.58
      - - 1.235
        - 2308.28
      - - 1.662
        - 2781.63
      - - 2.159
        - 2009.7
      - - 3.353
        - 1022.16
      - - 4.603
        - 531.36
    - label: SPHEREx DR1+QR3 D1-D6 (45 meas)
      color: '#10b981'
      style: points
      points:
      - - 0.905
        - 1816.23
      - - 1.412
        - 2401.08
      - - 1.871
        - 1969.26
      - - 3.09
        - 953.74
      - - 4.152
        - 564.23
      - - 4.565
        - 525.19
known_check:
  date: '2026-12-16'
  sources:
  - Live macrogrants/skydex upstream main + 203 open PRs + 157,894 batch CSV rows (tools/github_preflight.py)
  - arXiv, OpenAlex, Crossref, IOP/CDS MRTs, arXiv HTML, Zenodo (19 records / 75 files / 261 archive members) & Figshare (10 records) across all 8 aliases incl. Gaia DR4/DR3 872222306365537152, SDSS J073700.04+270250.8, GALEX J073700.1+270250, 2MASS J07370005+2702508, AllWISE J073700.06+270250.9, TIC 95008567 (tools/gate6_check.py --fulltext-lit)
  - Harvard CfA SIMBAD TAP (0 matches < 5"), Harvard CfA VizieR WD/binary/variable catalogs (J/MNRAS/508/3877 GF21, J/MNRAS/463/2125 Parsons+2016, J/MNRAS/518/2991 Shahaf+2023, J/MNRAS/506/2269 El-Badry+2021, J/A+A/638/A145, J/MNRAS/467/1414, J/A+A/638/A131, II/366/catv2021 ASAS-SN, J/ApJS/249/18 ZTF, B/vsx/vsx VSX, I/357/tbooc/tbosb1/tbosb2 Gaia DR3 NSS)
  - STScI MAST Pan-STARRS1 DR2 (objID 140451142502607526 @ 0.083", 0 genuine neighbors < 6", 2 halo ghosts filtered), SDSS DR16 (V/154/sdss16, class=6 clean=1), Gaia DR4 variability tables (0 hits), & persistent Project ORTHOGON rejected ledger
  result: 'CLEAR for unpublished closed-orbit K4V/K5V + warm white dwarf archival candidate: 0 Skydex matches (nearest md 11,304.9", nearest csv 3,242.2"), 0 arXiv/OpenAlex/Crossref/Zenodo/Figshare hits across all 8 identifiers (0 service errors), 0 SIMBAD matches within 5", 0 Gaia DR3 NSS or DR4 variability hits, and 0 VizieR WD+MS/binary catalog matches.'
reproduce:
  command: python3 findings/code/orthogon-ch33-gaia-deep-orbital-dark-remnants/reproduce.py
  files:
  - path: findings/code/orthogon-ch33-gaia-deep-orbital-dark-remnants/reproduce.py
    label: Deterministic zero-network verification script
  - path: findings/code/orthogon-ch33-gaia-deep-orbital-dark-remnants/catalog.csv
    label: Multi-mission astrometric, Cov-MC, X-ray, UV & novelty catalog
  - path: findings/code/orthogon-ch33-gaia-deep-orbital-dark-remnants/sed_and_spherex.csv
    label: Broadband NUV-to-MIR + SPHEREx DR1+QR3 SED table (AllWISE UL-honest)
  - path: findings/code/orthogon-ch33-gaia-deep-orbital-dark-remnants/protocol.json
    label: Frozen CH33 protocol (SHA-256 verified)
  - path: findings/code/orthogon-ch33-gaia-deep-orbital-dark-remnants/controls_and_nulls.csv
    label: Phase-0 controls (20/20) & empirical/zero-injection nulls
  - path: findings/code/orthogon-ch33-gaia-deep-orbital-dark-remnants/summary_metrics.json
    label: Discovery export v2 metadata (zero double-counting)
  repo: null
  data_inputs: ESA Gaia DR4 (NssTwoBodyOrbit, NssMasses, GaiaSource, ApXp, SpuriousSignal) + Gaia DR2/DR3 TAP; MPE eRASS:3 DR2 + live eRODat exact 3-sigma UL server; STScI MAST GALEX GR6/7 MIS (6,613.6 s NUV / 3,408.6 s FUV) & AIS; STScI MAST Pan-STARRS1 DR2; SDSS DR16; NASA/IPAC IRSA SF11 Dust & SPHEREx DR1+QR3 AWS S3 cutouts (45 L2 measurements); 2MASS & AllWISE via Harvard CfA VizieR; accessed 2026-12-16.
credit:
  observed_by: ESA Gaia Mission (Gaia DR2/DR3/DR4), MPE SRG/eROSITA (eRASS:3 DR2), NASA GALEX (GR6/7 MIS+AIS), SDSS (DR16), Pan-STARRS1 (DR2), NASA SPHEREx (DR1+QR3), 2MASS, WISE
  measured_by: ESA Gaia DPAC, MPE eRODat, STScI MAST, NASA/IPAC IRSA, Harvard CfA SIMBAD/VizieR, and Project ORTHOGON CH33 pipeline
  found_by: green-notes (@green-notes)
subtitle: Detached 605 pc Western eRASS:3 X-ray-quiet K4V/K5V star in a 580.5-day Gaia DR4 orbit around a ~0.61-0.65 M_sun companion with deep GALEX MIS+AIS NUV excess
data:
  survey: Gaia DR4, Gaia DR3, Gaia DR2, eROSITA DR2 (eRASS:3), GALEX GR6/7, SDSS DR16, Pan-STARRS1 DR2, SPHEREx DR1+QR3, 2MASS, AllWISE
  release: Gaia DR4 (2026), eROSITA DR2 (eRASS:3), GALEX GR6/7, SDSS DR16, Pan-STARRS1 DR2, SPHEREx DR1+QR3
  usage_rules: All astrometry, X-ray upper limits, UV/optical/IR photometry, SPHEREx cutouts, and novelty checks use strictly public non-embargoed archive data.
---

## Evidence

From our pre-registered (`protocol.json`, SHA-256 `e51dca9703522bdf4d940317d9fd4edc9d7b278b354f94083ac40430385324e9`) CH33 all-sky deep closed-orbital census (`505,578` disjoint `Gaia DR4 Orbital` binaries across `500 < d <= 1,500 pc`), **`Gaia DR4 872222306365537152`** (`SDSS J073700.04+270250.8` / `GALEX J073700.1+270250` / `2MASS J07370005+2702508` / `AllWISE J073700.06+270250.9` / `TIC 95008567`; `d = 605.07 pc`, `l = 192.5436 deg`, `b = +21.3397 deg`, Western `IN_ERASS_DE_WEST`) is the sole previously unpublished multi-lock archival candidate surviving every physical veto, cumulative look-elsewhere bound (`p_global_cum = 1.50e-09 < 0.01` across `2,008,540` cumulative ORTHOGON trials), and live novelty gate across all `8` aliases:

1. **Lock 1 — `100,000`-Draw `FULL_CHOLESKY_12X12` Closed-Orbit Astrometry (`P = 580.463 d`, `M_2 = 0.610-0.654 M_sun`) & `M_1` Sensitivity:**
   - Official `Gaia DR4 NssTwoBodyOrbit` (`solution_type = 'Orbital'`, `P = 580.463 d`, `e = 0.1771`, `gof = 2.032`, `significance = 23.20`, `blended = 0`, `ipd_frac_multi_peak = 0`, `rv_assumed_sb2 = False`, `astro_circ_freq_fap = -50.37` remaining `-47.76` after K35 scan-angle subtraction with `astro_scanangle_sig35 = 1.58`, `Gaia DR3 RUWE = 1.956` with `non_single_star = 0` and `DR3->DR4` proper-motion wobble confirming the `1.59 yr` orbit) yields a dark photocenter orbit (`fluxratio_lower = fluxratio_upper = 0.0` in `NssMasses`).
   - Exact `100,000`-draw `FULL_CHOLESKY_12X12` covariance MC gives `AMRF = 0.6439 +/- 0.0329` vs `A_III,dust = 0.5229` (`+3.68 sigma`, `frac_below_a3 = 0.00006`, `M_2 = 0.6095 [0.5641, 0.6577] M_sun` at official `nss_masses` `M_1 = 0.5903 M_sun`).
   - Independent `M_1` & dust sensitivity sweep using the true high-latitude IRSA SF11 reddening (`b = +21.34 deg`, `E(B-V) = 0.0356`, `A_G = 0.089`, `M_G = 7.343`) strengthens the triple-envelope excess across all physically consistent K4V/K5V primary masses: **`+4.47 sigma`** (`0/100,000` below `A_III`, `M_2 = 0.610 M_sun`) at `M_1 = 0.590`, **`+4.71 sigma`** (`0/100,000`, `M_2 = 0.654 M_sun`) at CMD K5V `M_1 = 0.680`, and **`+4.03 sigma`** (`M_2 = 0.673 M_sun`) at CMD K4V `M_1 = 0.720 M_sun`.
2. **Lock 2 — Dual-Survey Deep `GALEX MIS` + `AIS` Co-Located NUV Excess & Empirical `200`-Star Twin-K4V/K5V Control:**
   - Epoch-propagated STScI MAST `GALEX GR6/7` deep `MIS` imaging (`GALEX J073700.1+270250`, `nuv_exptime = 6613.6 s`, `fuv_exptime = 3408.6 s`, `fov_radius = 0.3062 deg`, `fuv_artifact = 0`, `nuv_artifact = 0`) provides our formal Lock-2 detection: a co-located (`sep = 0.606" <= 2.0"` at epoch `2007.0`; `0.631"` at exact MIS epoch `2005.03`) `6.9-sigma` near-UV source at **`NUV = 22.6467 +/- 0.1568 AB`**, while undetected in the `3,408.6 s` `MIS FUV` exposure (`FUV > ~22.0 AB`). Independent shallow `472.1 s` `GALEX AIS` imaging (`GALEX J073659.9+270253`) shows a flux-consistent `2.9-sigma` source (`NUV = 22.457 +/- 0.373 AB`, `0.5-sigma` agreement; noted as ancillary only because its low-SNR `2.9-sigma` centroid in the `5.3"` PSF sits at `sep = 2.92"` at `2007.0` / `2.88"` at `2004.10`, outside the frozen `2.0"` UV co-location cap).
   - Against the `K4V/K5V` photospheric locus (`(NUV - G)_0 = 9.583 +/- 0.515` at `BP-RP_0 = 1.4533`), the observed dereddened color `(NUV - G)_0 = 6.102` represents a **`+6.47-sigma`** (`+6.77-sigma` Stage-2) near-UV excess!
   - Against an empirical control sample of **`200` real `Gaia DR4` non-variable twin K4V/K5V stars** (`G = 15.8-16.8`, `BP-RP = 1.45-1.55`, `|b| > 20 deg`, `RUWE < 1.15`; evaluated via `uv_hot_wd.summarize_galex_twin_control`), **`197/200` (`98.5%`) are completely undetected in `GALEX NUV`** (`0/200` in FUV), and among **`37` deep-MIS-exposed twins** (`nuv_exptime >= 1,000 s`), **`36/37` (`97.3%`) remain undetected**, with the sole detected deep-MIS twin at `NUV - G = 8.159` (`1.85 mag` / `5.5x` fainter in NUV than `Gaia DR4 872222306365537152` at `NUV - G = 6.305`).
   - At `d = 605.07 pc` (`DM = 8.909`, `E(B-V) = 0.0356`), the dereddened absolute magnitude **`M_NUV,0 = 13.446 AB`** (with `M_FUV,0 > 12.8 AB`) quantitatively matches a **`~8,000-8,500 K`, `~0.61-0.65 M_sun` warm DA white dwarf** (whose `u ~ 22.0 AB` adds `~0.14 mag` to the `SDSS u = 19.929` primary).
3. **Lock 3 — Live MPE `eRASS:3` Exact `3-Sigma` X-Ray Quiescence, Multi-Survey Stability & Clean Optical/SPHEREx Photosphere:**
   - Live MPE `eRODat` exact `3-sigma` upper limits (`0.2-2.3 keV`: `< 4.21e-14 erg s^-1 cm^-2`, **`L_X < 1.85e+30 erg s^-1`**; `2.3-5.0 keV`: `< 5.38e-13 cgs`), `Gaia DR4 phot_variable_flag = NON_VARIABLE`, `ApXp H-alpha = +0.0224 nm` (absorption), `6`-epoch `SDSS DR16` photometric stability (`g = 17.421-17.447`, `class = 6`, `clean = 1`), and `ASAS-SN`/`ZTF`/`VSX` `CLEAR` argue against strong flaring/RS CVn coronal activity.
   - `0` `Gaia DR4` neighbors within `10"`, `0` genuine STScI MAST `Pan-STARRS1 DR2` neighbors within `6"` (`objID 140451142502607526` at `0.083"`, `nDetections = 94`, `2` saturated-halo ghosts filtered via `filter_ps1_dr2_halo_ghosts`), `0` `SDSS DR16` neighbors within `6"`, clean `2MASS` (`J = 14.598, H = 13.915, Ks = 13.802`) + `AllWISE` (`W1 = 13.703, W2 = 13.774, W1-W2 = -0.071`; `W3`/`W4` have `ph_qual = U` and are strictly quarantined as non-detection upper limits) + `45`-frame lossless S3 `SPHEREx DR1+QR3` `D1-D6` spectrum (`SPHEREX_PHOTOSPHERE_CLEAN`, `FEATURELESS_CONTINUUM`, `sw_guard = CLEAN`, `d4_guard = CLEAN`) rule out a luminous M-dwarf or equal-mass stellar companion.

## Measured

| Property | Value | Source / Verification |
| :--- | :--- | :--- |
| **Gaia DR4 Source ID** | `872222306365537152` | `SDSS J073700.04+270250.8` / `GALEX J073700.1+270250` / `2MASS J07370005+2702508` / `AllWISE J073700.06+270250.9` / `TIC 95008567` |
| **Sky Position (J2017.5)** | `RA = 114.2502777 deg`, `Dec = +27.0474368 deg` | `l = 192.5436 deg`, `b = +21.3397 deg` (`IN_ERASS_DE_WEST`) |
| **Parallax & Distance** | `1.6527 +/- 0.0443 mas` (`d = 605.07 pc`) | `G = 16.3415`, `BP-RP = 1.5010`, `E(B-V)_SF11 = 0.0356` |
| **DR4 Closed Orbit** | `P = 580.463 d`, `e = 0.1771` | `gof = 2.032`, `sig = 23.20`, `DR3 RUWE = 1.956`, `DR3 NSS = 0/0/0` |
| **`12x12` Cholesky Mass** | `M_2 = 0.610 [0.564, 0.658] M_sun` | `+3.68s` (Stage-2) / `+4.47s` (SF11) / `+4.71s` (`M_1=0.68`, `M_2=0.654 M_sun`) |
| **GALEX MIS+AIS NUV Lock** | `NUV = 22.6467 +/- 0.1568 AB` (`6.9 sigma`) | `sep = 0.606"`, `art = 0/0`, `+6.47s` SF11 (`+6.77s` S2); `197/200` twins & `36/37` deep-MIS twins undetected |
| **eRASS:3 X-Ray & Activity** | `F_X(0.2-2.3 keV) < 4.21e-14 cgs`, `L_X < 1.85e+30 erg/s` | Live MPE `eRODat` `3-sigma` UL; `NON_VARIABLE`, `H-alpha = +0.022 nm`, `ASAS-SN`/`ZTF`/`VSX` `CLEAR` |
| **Isolation & SPHEREx IR** | `0` Gaia (`<10"`), `0` genuine PS1 (`<6"`), `0` SDSS (`<6"`) | `2` PS1 halo ghosts filtered; `SPHEREx` `45` meas `D1-D6` clean; `W1=13.703, W2=13.774` (`W3/W4 = U` UL) |
| **Global Significance** | `p_single = 7.48e-16`, `p_global(cum) = 1.50e-09` | `< 0.01` across `2,008,540` cumulative ORTHOGON trials; `0` prior-art hits across all `8` aliases |

## Inferred

`Gaia DR4 872222306365537152` combines a clean `580.5-day` closed `Gaia DR4` astrometric orbit whose `100,000`-draw `FULL_CHOLESKY_12X12` companion mass (`0.610-0.673 M_sun`, `+3.68` to `+4.71 sigma` above the Class III triple envelope with `fluxratio = 0`) lands directly at the canonical carbon-oxygen white dwarf mass peak, an isolated `K4V/K5V` optical/NIR/MIR/`SPHEREx` photosphere with zero luminous companion excess, `eRASS:3` X-ray quiescence (`L_X < 1.85e+30 erg/s`), and a co-located (`0.606"` at `2007.0`; `0.631"` at exact MIS epoch `2005.03`) deep `GALEX MIS` near-UV detection (`M_NUV,0 = 13.45 AB`, absent in `98.5%` of `200` twin K4V stars and `97.3%` of `37` deep-MIS twins) matching a **`~8,000-8,500 K` warm DA white dwarf**.

**Explicit Astrophysical Caveat (Two Viable UV Interpretations):** Because the `3,408.6 s` `GALEX MIS FUV` band is undetected (`FUV > ~22.0 AB`, `M_FUV,0 > 12.8 AB`) and `2/163` non-MIS twin K4V stars in our `200`-star empirical control exhibited detected `NUV - G = 6.17-6.68`, two scenarios remain open for the near-UV flux — both sharing the same underlying `K4V/K5V + ~0.61-0.65 M_sun` detached white dwarf binary architecture:
1. **Warm `~8,000-8,500 K` DA White Dwarf (favored):** Directly explains both `M_NUV,0 = 13.45 AB` and the `FUV > 22.0 AB` non-detection alongside the `0.61-0.65 M_sun` `12x12` astrometric companion mass and `NON_VARIABLE` / H-alpha-absorption / `eRASS:3`-quiet host.
2. **Cooler (`< 7,500 K`) White Dwarf + Mild Chromospheric NUV Activity:** The `~0.61-0.65 M_sun` astrometric companion is a slightly cooler white dwarf (`+4.0-4.7 sigma` above `A_III` on SF11 dust alone), while part or all of the `NUV = 22.65 AB` flux arises from mild non-flaring chromospheric emission (e.g., tidal/wind spin-up of the K4V host) below the `eRASS:3` soft X-ray threshold.

## Confidence

**High** for the unpublished detached `K4V/K5V + ~0.61-0.65 M_sun` white dwarf astrometric binary archival candidate (`+3.68` to `+4.71 sigma` `FULL_CHOLESKY_12X12` orbit, `0` Gaia/PS1/SDSS blends, `45`-frame `SPHEREx` photosphere lock, `eRASS:3` exact `3-sigma` UL, `0` prior-art hits across all `8` aliases); **Moderate-to-High** for assigning the co-located `GALEX MIS+AIS` `NUV = 22.65 AB` excess specifically to a `~8,000-8,500 K` WD cooling photosphere vs residual host chromospheric emission pending blue/NUV spectroscopy.

## Left out

- `AllWISE W3` (`12.305`, `ph_qual = U`) and `W4` (`8.836`, `ph_qual = U`) are catalog non-detection upper limits and are strictly excluded from detected SED photometry.
- No ground-based blue/UV spectrum (`LAMOST`, `APOGEE`, `SDSS` spectroscopy) exists yet for `Gaia DR4 872222306365537152`; Gaia DR4 reports `radial_velocity = 50.98 +/- 11.20 km/s` across `51` faint `G = 16.34` RVS transits, consistent with expected faint-end RVS precision plus `~10-15 km/s` orbital motion.
- If `M_1` were pushed all the way to the unphysically high `ApXp mass_flame = 0.777 M_sun` (`> 0.1 M_sun` heavier than a `BP-RP_0 = 1.45, M_G = 7.34` K4V/K5V dwarf), the `12x12` triple-envelope excess drops to `+2.77 sigma` (`M_2 = 0.700 M_sun`); spectroscopic `Teff`/`log g`/`[Fe/H]` will pin down `M_1` to `< 3%`.

## Open questions

- Blue optical (`3200-5000 A`) or space-UV (`HST/COS` or `STIS`) spectroscopy will measure the Ca II H&K chromospheric index (`log R'_HK`) and directly detect the warm white dwarf's Balmer/Lyman-alpha continuum, unambiguously separating the `~8,500 K` WD vs cooler-WD + chromosphere scenarios.
- Multi-epoch radial-velocity monitoring over a single `580.5 d` cycle will independently measure `K_1` and refine the dynamical white dwarf mass `M_2` to `< 0.02 M_sun`.

## Reproduce

Run the deterministic zero-network verifier:

```bash
python3 findings/code/orthogon-ch33-gaia-deep-orbital-dark-remnants/reproduce.py
```

The verifier validates `protocol.json`'s canonical SHA-256 hash, checks `catalog.csv` (`64-bit` exact `source_id`, `500-1,500 pc` shell, `FULL_CHOLESKY_12X12`, `galex_sep_arcsec <= 2.0"`, `p_global_cum < 0.01`), enforces `AllWISE` upper-limit honesty in `sed_and_spherex.csv`, and confirms all `20/20` Phase-0 controls and empirical nulls in `controls_and_nulls.csv`.

## Corrections

None.
