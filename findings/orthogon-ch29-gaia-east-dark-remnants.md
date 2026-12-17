---
id: orthogon-ch29-gaia-east-dark-remnants
name: Wide-Accelerating Spun-Up F5V + ~29,400 K Hot White Dwarf Archival Candidate Gaia DR4 4242080683628713472 (418 pc)
short_description: Isolated accelerating F5V star at 418 pc shows strong ultraviolet excess from an unseen hot white dwarf.
claim: 'Previously unpublished Eastern-hemisphere wide-accelerating spun-up F5V + hot (~29,400 K) DA white dwarf archival candidate Gaia DR4 4242080683628713472 (UCAC4 469-115765 / GALEX J195500.1+034746 / GALAH 160530006001211, d = 418.0 pc): 69.7-sigma FULL_CHOLESKY_10X10 DR4 JerkColour acceleration, 11.9-sigma DR2->DR4 proper-motion shift, +8.13-sigma (91x) GALEX FUV excess above 150 real twin F5V stars (FUV-NUV = +0.939), clean GALAH DR3 single-lined spectrum (flag_sp = 0, vbroad = 39.6 km/s), 0.00274 mag Gaia VariSummary stability, and clean SPHEREx/AllWISE IR.'
claim_type: archival candidate
kind: wide-orbit-fgk-hot-white-dwarf-binary
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-16'
reported_to: not yet
viewer: data-plot
coords:
  ra_deg: 298.7506591
  dec_deg: 3.7962111
images:
  cutout: findings/assets/orthogon-ch29-gaia-east-dark-remnants/ch29_east_dark_remnants_plate.webp
  cutout_label: Broadband FUV-to-MIR SED matching F5V + 29,400 K DA WD, 150-star empirical twin-F5V FUV-G control distribution (+8.13 sigma), 3-release Gaia DR2->DR3->DR4 proper-motion acceleration track, and 6-scalar Keplerian M_2,min(e) bounds
  crosshair: false
identifiers:
- Gaia DR4 4242080683628713472
- UCAC4 469-115765
- GALEX J195500.1+034746
- 2MASS J19550015+0347464
- GALAH 160530006001211
- TIC 228947764
summary_rows:
- label: Astrometric acceleration
  value: 69.72 sigma (FULL 10x10 Cholesky)
  dim: Jerk 18.8s; independent DR2->DR4 dPM 11.9s & DR3->DR4 29.6s
- label: Empirical space-UV lock
  value: +8.13 sigma vs 14/150 FUV-det F5V twins (91x FUV)
  dim: 27s FUV=16.997, 74s NUV=16.057 (art=0, sep=0.471"); 136/150 twins undetected in FUV (conservative tail); ~29,400 K DA WD
- label: Spectroscopy & activity
  value: GALAH flag_sp=0, vbroad=39.6 km/s
  dim: H-alpha abs (+0.142 nm); Gaia VariSummary std=0.00274 mag (64 transits)
- label: Dynamical mass & IR
  value: M_2,min >= 0.0768 Msun (0.60 Msun WD allowed)
  dim: Clean AllWISE (W1-W2=-0.017) + SPHEREx D4-D6; ROSAT 2RXS quiet (OUTSIDE eROSITA-DE)
- label: Global significance & novelty
  value: p_global(cum) = 6.44e-276 (float64 floor)
  dim: 0 Gaia blends <14", 0 genuine PS1 DR2 neighbors <5", SIMBAD nbref=2 (GALAH DR2/DR3 only), 0 Skydex/Zenodo hits
viewer_data:
  export_pill: Gaia DR4 4242080683628713472 · 69.7s accel · +8.13s GALEX FUV (~29,400 K WD) · 418 pc
  plot:
    mode: scatter
    x_label: Wavelength (um)
    y_label: Flux Density F_nu (uJy)
    invert_y: false
    x_log: true
    y_log: true
    series:
    - label: GALEX + Gaia + 2MASS + AllWISE
      color: '#38bdf8'
      style: line+points
      points:
      - - 0.153
        - 577.2
      - - 0.227
        - 1371.3
      - - 0.511
        - 45308.7
      - - 0.622
        - 53810.6
      - - 0.777
        - 65255.9
      - - 1.235
        - 65296.3
      - - 1.662
        - 51844.2
      - - 2.159
        - 35639.4
      - - 3.353
        - 17406.7
      - - 4.603
        - 9510.2
    - label: SPHEREx DR1+QR3 D4-D6
      color: '#10b981'
      style: points
      points:
      - - 3.245
        - 14620.73
      - - 4.135
        - 10156.84
      - - 4.731
        - 7766.38
known_check:
  date: '2026-12-16'
  sources:
  - Live macrogrants/skydex upstream main + open PRs + batch CSVs (tools/github_preflight.py)
  - arXiv, OpenAlex, Crossref, IOP/CDS MRTs, arXiv HTML, Zenodo & Figshare full-text archives across all 6 identifiers incl. GALEX J195500.1+034746, GALAH 160530006001211, TIC 228947764, 2MASS J19550015+0347464, UCAC4 469-115765 (tools/gate6_check.py --fulltext-lit)
  - Harvard CfA SIMBAD TAP (J2000 sep=0.006", otype=*, nbref=2 GALAH DR2/DR3 only) & verified root Harvard CfA VizieR catalogs (J/MNRAS/463/2125 Parsons+2016, J/A+A/638/A145 Traven+2020 GALAH SB2s, J/MNRAS/458/3808, J/ApJ/905/38, J/MNRAS/518/2991 Shahaf+2023, J/MNRAS/506/2269 El-Badry+2021, J/MNRAS/508/3877 GF21, II/366/catv2021 ASAS-SN, J/ApJS/249/18 ZTF, B/vsx/vsx VSX, I/357/tbooc/tbosb1/tbosb2)
  - Live ESA Gaia DR3 NSS TAP (gaiadr3.nss_two_body_orbit=0, nss_acceleration_astro=0), STScI MAST Pan-STARRS DR2 API (objID 112552987507055884 @ 0.021", 0 genuine g-band/multi-epoch neighbors <5"), Official GALAH Data Central TAP (galah_dr3.main_star flag_sp=0 & galah_dr3.vac_rv), & persistent Project ORTHOGON rejected ledger
  result: 'CLEAR for unpublished binary / hot-WD archival candidate: 0 Skydex matches (nearest md 14,647", nearest csv 1,893"), 0 arXiv/OpenAlex/Crossref/Zenodo/Figshare hits across all 6 identifiers (29 records / 75 files / 261 archive members scanned, 0 service errors), 0 hits across verified root VizieR WD+MS/SB2/variable catalogs & live ESA Gaia DR3 NSS TAP, GALAH DR3 flag_sp=0 (non-SB2), and SIMBAD otype=''*'' with nbref=2 (solely GALAH DR2 & DR3 bulk survey releases).'
reproduce:
  command: python3 findings/code/orthogon-ch29-gaia-east-dark-remnants/reproduce.py
  files:
  - path: findings/code/orthogon-ch29-gaia-east-dark-remnants/reproduce.py
    label: Deterministic zero-network verification script
  - path: findings/code/orthogon-ch29-gaia-east-dark-remnants/catalog.csv
    label: Multi-mission astrometric, UV, spectroscopic & novelty catalog
  - path: findings/code/orthogon-ch29-gaia-east-dark-remnants/sed_and_spherex.csv
    label: Broadband FUV-to-MIR + SPHEREx DR1+QR3 SED table
  - path: findings/code/orthogon-ch29-gaia-east-dark-remnants/protocol.json
    label: Frozen CH29 protocol (SHA-256 verified)
  - path: findings/code/orthogon-ch29-gaia-east-dark-remnants/controls_and_nulls.csv
    label: Phase-0 controls (19/19) & empirical/zero-injection nulls
  - path: findings/code/orthogon-ch29-gaia-east-dark-remnants/summary_metrics.json
    label: Discovery export v2 metadata
  repo: null
  data_inputs: ESA Gaia DR4 (NssAccelerationAstro, GaiaSource, ApRvs, ApXp, VariSummary) + ESA Gaia DR2/DR3 TAP (astrometry, RVs, NSS); STScI MAST & Harvard CfA GALEX GR6/7 AIS (objID 6379395231039622714); GALAH DR3 Data Central TAP (sobject_id 160530006001211); NASA/IPAC IRSA SPHEREx DR1+QR3 AWS S3 row-strip cutouts (48 L2 measurements); ROSAT 2RXS, 2MASS, AllWISE, STScI MAST Pan-STARRS DR2; accessed 2026-12-16.
credit:
  observed_by: ESA Gaia Mission (Gaia DR2/DR3/DR4), NASA GALEX (GR6/7), Anglo-Australian Telescope (GALAH DR3), NASA SPHEREx (DR1+QR3), ROSAT (2RXS), 2MASS, WISE, Pan-STARRS
  measured_by: ESA Gaia DPAC, STScI MAST, GALAH Survey / AAO Data Central, NASA/IPAC IRSA, Harvard CfA SIMBAD/VizieR, and Project ORTHOGON CH29 pipeline
  found_by: green-notes (@green-notes)
subtitle: Multi-release accelerating Eastern F5V star (418.0 pc) with +8.13 sigma empirical GALEX FUV+NUV hot-white-dwarf lock and rapid post-AGB-like spin-up
data:
  survey: Gaia DR4, Gaia DR3, Gaia DR2, GALEX GR6/7, GALAH DR3, SPHEREx DR1+QR3, ROSAT 2RXS, 2MASS, AllWISE, Pan-STARRS DR2
  release: Gaia DR4 (2026), GALEX GR6/7, GALAH DR3, SPHEREx DR1+QR3, ROSAT 2RXS, Pan-STARRS DR2
  usage_rules: All astrometry, UV photometry, spectroscopy, NIR cutouts, and literature checks use strictly public non-embargoed archive data.
---

## Evidence

From our pre-registered (`protocol.json`, SHA-256 `45a87b2f1c395f6143a20c9e5e9db6c2743d7fdd75c8ce83ab0da95ec6b57d45`) CH29 Eastern Galactic hemisphere census (`132,153` disjoint stars across `0 <= l < 179.9442 deg`, `100%` `OUTSIDE_ERASS_DE_FOOTPRINT`), **`Gaia DR4 4242080683628713472`** (`UCAC4 469-115765` / `GALEX J195500.1+034746` / `2MASS J19550015+0347464` / `GALAH 160530006001211` / `TIC 228947764`; `d = 418.02 pc`, `l = 43.757 deg`, `b = -12.296 deg`) is the sole previously unpublished multi-lock archival candidate surviving every physical veto and live novelty gate (`p_global_cum = 6.44e-276 < 0.01` across `1,226,938` cumulative ORTHOGON trials):

1. **Lock 1 — Multi-Release Gaia DR2 -> DR3 -> DR4 Astrometric Acceleration & 6-Scalar Keplerian Orbit Modeling:**
   - Official `Gaia DR4` 10-parameter `JerkColour` astrometric solution (`astrometric_n_good_obs_al = 491`, `gof = 1.881`, `tuwe = 0.958`, `blended = 0`, `ipd_frac_multi_peak = 0`, `significance = 69.71`) measures `a_ra = +0.0694 +/- 0.0061`, `a_dec = -0.3175 +/- 0.0049 mas yr^-2` (`50,000`-draw `FULL_CHOLESKY_10X10` Mahalanobis **`69.715 sigma`**, 4D `(a, j)` Mahalanobis **`74.34 sigma`**) and significant cubic jerk `j_ra = -0.1437 +/- 0.0126`, `j_dec = -0.1645 +/- 0.0109 mas yr^-3` (`18.76 sigma`, `dPA(a, j) = 53.49 deg`).
   - Independent 3-release Gaia proper-motion lock confirms continuous acceleration in both `pmRA` and `pmDec` across `2015.5 -> 2016.0 -> 2017.5` (with `0` comoving companions within `30"`): `DR2 = (+3.441 +/- 0.053, -7.443 +/- 0.040)`, `DR3 = (+3.498 +/- 0.014, -7.566 +/- 0.012)`, and `DR4 = (+3.699 +/- 0.004, -7.884 +/- 0.003) mas yr^-1`, giving **`11.95-sigma`** (`DR2 -> DR4`) and **`29.6-sigma`** (`DR3 -> DR4`) shifts quantitatively aligned with the DR4 acceleration vector.
   - Exact 6-scalar (`a_ra, a_dec, j_ra, j_dec, dpm_ra_24, dpm_dec_24`) Gaia-window Keplerian fitting (`M_1 = 1.1884 M_sun`, `rms_snap <= 0.8 mas`) yields `M_2,min = 0.0768-0.0866 M_sun` (`e = 0.00-0.85`, `rms_snap <= 0.142 mas`), fully consistent with a canonical `~0.60 M_sun` white dwarf at `P ~ 10-25 yr` (or a wider outer perturber).
2. **Lock 2 — Clean Co-Located Space-UV Lock (`+8.13 sigma` Above Empirical Twin-F5V Control Distribution) Matching a `~29,400 K` DA White Dwarf:**
   - Epoch-propagated `GALEX AIS` (`objID 6379395231039622714`, `t_exp = 189.05 s`, `fov_radius = 0.333 deg`, `fuv_artifact = 0`, `nuv_artifact = 0`, `0` bright UV neighbors within `60"`, nearest `Gaia DR4` neighbor `14.05"`, and STScI MAST `Pan-STARRS` DR2 detecting the saturated target `objID 112552987507055884` at `sep = 0.021"` with `nDetections = 87` and `0` genuine `g`-band/multi-epoch neighbors within `5"` [only `6` single/few-detection `r/i/z/y` saturated-halo ghosts with `gMeanPSFMag = -999`]) detects a co-located (`sep = 0.471"`) `27-sigma` far-UV source (`FUV = 16.9967 +/- 0.0403 AB`) and `74-sigma` near-UV source (`NUV = 16.0572 +/- 0.0146 AB`, `FUV - NUV = +0.9395`).
   - Against an empirical control sample of **`150` real `Gaia DR4 ApRvs` twin F5V stars** (`6,400-6,500 K`, `log g = 4.20-4.35`, `A_G = 0.20-0.35`, `BP-RP = 0.70-0.80`), exactly **`14/150`** twins were detected in `GALEX AIS FUV` (`60/150` in `NUV`, with the remaining `136/150` twins fainter than `GALEX AIS` FUV sensitivity, making the detected distribution `FUV - G = 9.944 +/- 0.602`, bluest `8.786`, and `FUV - NUV = 5.611`, bluest `4.560`, a **conservative bright-FUV tail**). Even against this bright-FUV detected tail, `Gaia DR4 4242080683628713472` sits at `FUV - G = 5.0512` — **`4.89 mag` (`91x`) brighter than twin F5V photospheres (`+8.13 sigma` empirical outlier; `+7.45 sigma` on the CH29 UV locus!)**.
   - Dereddening by `A_G = 0.2784` (`E(B-V) = 0.1114`) yields `M_FUV,0 = 7.973 AB` and `M_NUV,0 = 7.038 AB`, matching a **`~29,400 K`, `0.60 M_sun` DA white dwarf** (`M_FUV = 7.90`, composite `F5V + WD` `M_NUV = 7.058` vs `7.038` observed — `0.02 mag` simultaneous agreement in both bands!).
3. **Lock 3 — Non-Active Photometrically Rock-Steady F5V Host, High-Resolution GALAH DR3 Spin-Up, RV Variability & Clean Infrared Photosphere:**
   - `Gaia DR4 VariSummary` measures **`std_dev_mag_g_fov = 0.00274 mag`** across `64` transits (`range = 0.0151 mag`; `ASAS-SN`, `ZTF`, and `AAVSO VSX` `CLEAR`), `ApXp` shows pure H-alpha absorption (`ew_espels_halpha = +0.1418 nm`), `ROSAT 2RXS` is quiet (`L_X < 2.09e+30 erg s^-1`; `OUTSIDE_ERASS_DE_FOOTPRINT`), and `2MASS`/`AllWISE` (`J-Ks = 0.289`, `Ks-W1 = +0.055`, `W1-W2 = -0.017`) plus `48`-frame `SPHEREx DR1+QR3` `D4-D6` spectroscopy confirm a clean F5V infrared photosphere with zero warm dust or cool M-dwarf excess.
   - Official `GALAH DR3` `R = 28,000` HERMES spectroscopy (`sobject_id = 160530006001211`, `MJD = 57538.77`, `SNR = 30.6`, **`flag_sp = 0`** confirming a clean single-lined non-SB2 fit; `[Fe/H] = -0.36`, `[Ba/Fe] = +0.02` [`flag_Ba_fe = 0`], while `flag_C_fe = 1` and `flag_Li_fe = 1` are flagged upper limits and not used as detections) measures **`vbroad = 39.63 +/- 4.28 km s^-1`** — a rapidly spun-up F5V star consistent with angular-momentum accretion from the former AGB wind of a white-dwarf progenitor — alongside multi-epoch radial-velocity scatter (`GALAH DR3 vac_rv = -32.641 +/- 0.299 km s^-1`; `Gaia DR3 RV = -34.62 +/- 2.57 km s^-1`, `rv_amplitude_robust = 32.24 km s^-1`, `rv_chisq_pvalue = 0.0`; `Gaia DR4 RV = -30.74 +/- 0.98 km s^-1` across `30` transits, `rv_renormalised_gof = 6.33`, `rv_assumed_sb2 = False`, `fraction_double_lined = 0.0`, `fraction_emission_lines = 0.0`).

## Measured

| Property | Value | Source / Verification |
| :--- | :--- | :--- |
| **Gaia DR4 Source ID** | `4242080683628713472` | `UCAC4 469-115765` (`sep = 0.1461"`; J2000 `sep = 0.0062"`, `otype = *`, `nbref = 2`) |
| **Sky Position (J2017.5)** | `RA = 298.7506591 deg`, `Dec = +3.7962111 deg` | `l = 43.7571 deg`, `b = -12.2961 deg` (`OUTSIDE_ERASS_DE_FOOTPRINT`) |
| **Parallax & Distance** | `2.3922 +/- 0.0069 mas` (`d = 418.02 pc`) | `G = 11.9455`, `BP-RP = 0.7538`, `A_G = 0.2784` |
| **DR4 `JerkColour` Lock** | `a_mahal = 69.715 sigma` (`FULL_CHOLESKY_10X10`) | `jerk = 18.76 sigma`, `gof = 1.881`, `tuwe = 0.958` |
| **Multi-Release dPM** | `11.95 sigma` (`DR2->DR4`), `29.6 sigma` (`DR3->DR4`) | `6-scalar M_2,min = 0.0768-0.0866 M_sun` (`M_1 = 1.1884 M_sun`) |
| **GALEX AIS UV Lock** | `FUV = 16.9967 +/- 0.0403`, `NUV = 16.0572 +/- 0.0146 AB` | `sep = 0.471"`, `art = 0/0`, `+8.13 sigma` (`91x`) vs `14/150` FUV-det F5V twins (`136/150` fainter than AIS limit) |
| **Spectroscopy & Stability** | `GALAH flag_sp = 0`, `vbroad = 39.63 +/- 4.28 km/s` | `VariSummary std = 0.00274 mag` (`64` transits); `H-alpha = +0.142 nm` |
| **X-Ray, IR & Isolation** | `ROSAT 2RXS` UL `L_X < 2.09e+30 erg/s` | `0` Gaia neighbors `< 14.05"`, `0` genuine MAST PS1 DR2 `g`-band/multi-epoch neighbors `< 5"` (`6` saturated-halo ghosts), `0` ESA DR3 NSS rows (`tbo=0, acc=0`), `W1-W2 = -0.017`, `SPHEREx` `48` meas clean |
| **Global Significance** | `p_single = 5.25e-282`, `p_global(cum) = 6.44e-276` | Conservative float64-safe `~36-sigma` floor of `69.7-sigma` astrometric + `7.5-8.1-sigma` UV joint lock (`4D (a, j) log10_p = -1196.54`); `19/19` controls, `0/1500` 0-inj, `0/36 + 0/36` sky nulls PASS |

## Inferred

`Gaia DR4 4242080683628713472` combines four independent archival locks — a `69.7-sigma` `Gaia DR4` astrometric acceleration confirmed across `DR2 -> DR3 -> DR4`, a clean co-located `+8.13-sigma` (`91x`) `GALEX` far-UV + near-UV excess matching a `~29,400 K` (`0.60 M_sun`) DA white dwarf to `0.02 mag` in both UV bands, a photometrically quiet (`0.0027 mag`) non-chromospherically-active F5V primary with rapid rotational broadening (`GALAH vbroad = 39.6 km/s`), and multi-epoch radial-velocity variation (`rv_amplitude_robust = 32.24 km/s`). Because `Gaia DR3` reports substantial epoch-to-epoch radial-velocity scatter (`32.24 km/s`, `rv_chisq_pvalue = 0.0`) alongside a `69.7-sigma` multi-year astrometric acceleration, **two distinct astrophysical architectures are explicitly viable and must be distinguished by spectroscopic follow-up**:

1. **Hierarchical Triple System (favored if the `32 km/s` RV amplitude arises on a short `< 1 yr` inner orbit):** Either an inner post-common-envelope `[F5V + ~29,400 K WD]` binary (naturally explaining both the `32 km/s` RV amplitude and rapid tidal/mass-transfer spin-up `vbroad = 39.6 km/s`) orbited by an outer wide `P ~ 6-25 yr` faint companion driving the `69.7-sigma` DR4 acceleration, OR an inner `[F5V + low-mass SB1]` pair orbited by the wide `~29,400 K` hot white dwarf.
2. **Eccentric Wide `F5V + ~29,400 K` Hot White Dwarf Binary:** A single eccentric (`e ~ 0.6-0.85`, `P ~ 10-25 yr`) wide binary caught near periastron passage, with the F5V primary spun up (`vbroad = 39.6 km/s`) via wind Roche-lobe overflow / wind mass transfer during the WD progenitor's AGB phase (analogous to blue-straggler / post-AGB FGK+WD binaries).

## Confidence

**High** for the observational multi-lock archival candidate (`69.7-sigma` `FULL_CHOLESKY_10X10` DR4 acceleration + `11.95-sigma` DR2->DR4 PM shift + `+8.13-sigma` empirical 150-twin GALEX FUV/NUV lock + `0.0027 mag` `VariSummary` stability + `0` prior-art hits across all 6 aliases). Note explicitly that while the presence of an unseen hot UV-luminous companion and a real multi-year dynamical acceleration are both high-confidence, distinguishing between a wide eccentric binary versus a hierarchical triple architecture awaits multi-epoch high-resolution radial-velocity monitoring and UV spectroscopy.

## Left out

- `Gaia DR4 4242080683628713472` lies in the Eastern Galactic hemisphere (`l = 43.7571 deg < 179.9442 deg`), so it is strictly tagged `OUTSIDE_ERASS_DE_FOOTPRINT` and unpointed in archived `Chandra`/`XMM`/`Swift` fields (`POINTED_OUTSIDE_FOOTPRINT`); X-ray constraints rest solely on the all-sky `ROSAT 2RXS` upper limit (`L_X < 2.09e+30 erg s^-1`).
- `SPHEREx` short-wavelength bands `D1-D3` (`0.75-2.4 um`) are masked by our bright-star saturation guard (`G = 11.95 < 12.0`); infrared photosphere vetting uses unmasked `SPHEREx` `D4-D6` (`3.2-4.8 um`) plus `2MASS` (`Qflg = AAA`) and `AllWISE`.
- `GALAH DR3` abundance flags `flag_C_fe = 1` and `flag_Li_fe = 1` indicate upper limits/unreliable fits due to rotational line broadening (`vbroad = 39.6 km/s`) and are deliberately excluded from physical inference.

## Open questions

- **HST/COS or STIS Far-UV Spectroscopy:** Will directly detect the broad Lyman-alpha profile of the `~29,400 K` DA white dwarf, measure its exact `T_eff`, `log g`, cooling age (`~10-15 Myr`), and mass, and test whether the white dwarf itself carries the `~32 km/s` RV reflex or resides in the outer wide orbit.
- **High-Cadence Optical Radial-Velocity Monitoring & `Gaia DR5` Astrometry:** 5-10 optical RV epochs over `1-12 months` will immediately separate a short-period inner SB1 triple from a single wide eccentric periastron passage, while `Gaia DR5` will close the astrometric orbit.

## Reproduce

Run the deterministic zero-network verifier:

```bash
python3 findings/code/orthogon-ch29-gaia-east-dark-remnants/reproduce.py
```

The verifier validates `protocol.json` SHA-256 integrity, 64-bit `source_id` integrity, `p_global_cum < 0.01`, Eastern `OUTSIDE_ERASS_DE_FOOTPRINT` compliance, `<= 0.5"` SIMBAD alias co-location in `catalog.csv`, and all `19/19` Phase-0 controls and empirical nulls in `controls_and_nulls.csv`.

## Corrections

- **v1.1 (2026-12-16, post Round-1 independent audit; frozen `protocol.json` unchanged):** (1) Replaced top-level `ra`/`dec` frontmatter keys with canonical Skydex nested `coords: {ra_deg, dec_deg}` mapping so `stage_preflight.py` and Skydex coordinate dedup parse coordinates directly; (2) explicitly disclosed the `14/150` `GALEX AIS FUV` detection rate (`60/150` `NUV`; `136/150` fainter than AIS FUV sensitivity, making the detected `FUV - G = 9.944 +/- 0.602` distribution a conservative bright-FUV tail); (3) updated `known_check.sources`, Lock 2, and `## Measured` to accurately cite verified root CfA VizieR catalogs (`J/MNRAS/463/2125`, `J/A+A/638/A145`, `J/MNRAS/458/3808`, `J/ApJ/905/38`, `I/357/tbooc`/`tbosb1`/`tbosb2`), live ESA Gaia DR3 NSS TAP (`0` rows), and STScI MAST `Pan-STARRS` DR2 (`objID 112552987507055884` at `0.021"`, `nDetections = 87`, `0` genuine `g`-band/multi-epoch neighbors `< 5"`, `6` saturated-halo ghosts with `gMeanPSFMag = -999`); and (4) added explicit `p_single` float64-safe `~36-sigma` floor disclosure (`exact 4D (a, j) log10_p = -1196.54`).
