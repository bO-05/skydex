---
id: orthogon-w9b-jwst-halo-ultracool-dwarfs
name: Two Unpublished Milky Way Halo Cool M-Dwarfs / Metal-Poor Subdwarfs Discovered in Public JWST NIRSpec PRISM Spectra (JADES-GS-35950 & CAPERS-COSMOS-82667)
short_description: Two unpublished Milky Way halo cool M-dwarfs previously misclassified as distant galaxies
claim: 'A pre-registered blind search of 17,199 valid public JWST NIRSpec CLEAR/PRISM (0.6-5.3 um) spectra across 7 extragalactic programs (jw06368 CAPERS Cycle 3, jw04233 RUBIES, and jw01180/1181/1286/1287/3215 JADES) — validated blindly on held-out UNCOVER jw02561 (2/2 published brown dwarfs recovered across 1,007 spectra with 0 false positives) — blindly recovers 5 previously published JWST cool/substellar dwarfs (Hainline+24, Tu+25) and isolates two genuinely unpublished Milky Way halo cool M-dwarfs / metal-poor M-subdwarfs that remain misclassified as high-redshift galaxies in SIMBAD: (1) Three-Lock confirmed M6-M7 / sdM6-sdM8 halo dwarf JADES-GS-35950 (JWST J033226.26-274830.6, F150W=25.04 AB, H2O-K2=0.741 [M6.4], F150-F444=-0.95, J-K_V=+0.73, d~5.11-12.82 kpc, |Z|~4.16-10.43 kpc, SIMBAD [BIB2006] CDFS-2262548303 z=6.9235), locked by triple H2O + CO 4.6 um absorption (Delta chi^2=+4765.0, error-inflated F-test p_global,F=7.50e-30), diffraction-limited JWST NIRCam F150W
  PSF (FWHM=0.0744", e=0.068, 6-fold spikes, 0/36 offset null), and 10.9sigma (14.5sigma full-box) 11.8-yr HST-to-JWST radial proper motion (3.28+/-0.30 mas/yr -> halo v_tan~80-199 km/s) anchored to 12 field galaxies; and (2) Two-Lock confirmed Cycle-3 CAPERS outer-halo metal-poor M5-M7 / sdM5-sdM7 dwarf CAPERS-COSMOS-82667 (JWST J100032.42+021329.0, F150W=26.67 AB, H2O-K2=0.741 [M6.4], F150-F444=-1.02, blue H2-CIA J-K_V=+0.57, d~10.81-27.16 kpc, |Z|~7.25-18.22 kpc, SIMBAD COSMOS2020 Classic 844577 z=3.2744), locked by PRISM H2O+CO absorption (Delta chi^2=+123.7, red_chi2=1.25, p_global,F=1.20e-13) and isolated circular NIRCam F150W PSF (FWHM=0.072", e=0.006, 0/36 offset null).'
claim_type: archival candidate
kind: milky-way-halo-cool-m-subdwarf
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-14'
reported_to: not yet
viewer: data-plot
images:
  cutout: findings/assets/orthogon-w9b-jwst-halo-ultracool-dwarfs/w9b_halo_ultracool_dwarfs_plate.webp
  cutout_label: 'Two unpublished Milky Way halo cool M-dwarfs / metal-poor subdwarfs (JADES-GS-35950 & CAPERS-COSMOS-82667): JWST NIRSpec CLEAR/PRISM 0.8-5.0 um H2O+CO spectra vs blackbody null, raw JWST NIRCam F150W & HST F160W cutouts, 11.8-yr HST->JWST proper-motion anchor vs 12 GOODS-S field galaxies, and diffraction-limited NIRCam PSF separation'
  crosshair: false
coords:
  ra_deg: 53.1094183
  dec_deg: -27.8084953
  epoch_mjd: null
identifiers:
- JADES-GS-35950
- JWST J033226.26-274830.6
- CAPERS-COSMOS-82667
- JWST J100032.42+021329.0
summary_rows:
- label: JADES-GS-35950 (Three-Lock)
  value: M6-M7 / sdM6-8 · 10.9σ PM
  dim: d~5.11-12.82 kpc (|Z|~4.16-10.43 kpc, v_tan~80-199 km/s), µ=3.28±0.30 mas/yr
- label: CAPERS-82667 (Two-Lock)
  value: M5-M7 / sdM5-7 · d~11-27 kpc
  dim: Outer halo |Z|~7.25-18.22 kpc, J-K_V=+0.57 (H2 CIA), FWHM=0.072" (e=0.006), SIMBAD z=3.27
- label: Molecular H2O+CO lock
  value: Δχ²=+4765 & +123.7
  dim: Error-inflated F-test p_global,F(17,199) = 7.50e-30 & 1.20e-13
- label: Parent PRISM survey
  value: 17,199 spectra (7 progs)
  dim: 5/5 published cool/substellar dwarfs blindly recovered (Hainline+24, Tu+25) + 2/2 UNCOVER; 0/36 NIRCam null
viewer_data:
  export_pill: 2 Halo Cool M-Subdwarfs · JADES-GS-35950 (3-Lock) & CAPERS-82667 (2-Lock)
  plot:
    mode: scatter
    title: JWST NIRSpec CLEAR/PRISM 0.85-4.95 um Binned SEDs (H2O 1.4/1.9/2.7 um + CO 4.6 um)
    x_label: Observed Wavelength (um)
    y_label: Flux Density F_nu (uJy)
    invert_y: false
    series:
    - label: JADES-GS-35950 (M6-M7 / sdM6-sdM8, F150W=25.04 AB, Three-Lock)
      color: '#2563eb'
      style: line+points
      points:
      - - 0.8666
        - 0.11884
      - - 0.9121
        - 0.19753
      - - 0.955
        - 0.24778
      - - 0.9953
        - 0.26041
      - - 1.045
        - 0.31106
      - - 1.0983
        - 0.37392
      - - 1.1475
        - 0.37716
      - - 1.1986
        - 0.38494
      - - 1.2615
        - 0.44355
      - - 1.3259
        - 0.43113
      - - 1.3827
        - 0.31267
      - - 1.4496
        - 0.2956
      - - 1.5189
        - 0.3454
      - - 1.587
        - 0.41567
      - - 1.6653
        - 0.47348
      - - 1.7447
        - 0.40383
      - - 1.8297
        - 0.29955
      - - 1.9128
        - 0.2893
      - - 2.004
        - 0.2893
      - - 2.1016
        - 0.32869
      - - 2.1967
        - 0.37691
      - - 2.3051
        - 0.36124
      - - 2.4182
        - 0.28244
      - - 2.5398
        - 0.19276
      - - 2.6517
        - 0.20896
      - - 2.7719
        - 0.17922
      - - 2.9013
        - 0.16629
      - - 3.0367
        - 0.15939
      - - 3.182
        - 0.1796
      - - 3.3387
        - 0.18293
      - - 3.4966
        - 0.19234
      - - 3.6578
        - 0.1932
      - - 3.8386
        - 0.19704
      - - 4.0201
        - 0.17781
      - - 4.2061
        - 0.15524
      - - 4.4022
        - 0.11785
      - - 4.6149
        - 0.1022
      - - 4.833
        - 0.11068
    - label: CAPERS-COSMOS-82667 (M5-M7 / sdM5-sdM7, F150W=26.67 AB, Two-Lock)
      color: '#10b981'
      style: line+points
      points:
      - - 0.8703
        - 0.03223
      - - 0.9103
        - 0.04311
      - - 0.9544
        - 0.05578
      - - 1.0028
        - 0.06067
      - - 1.0474
        - 0.07258
      - - 1.0946
        - 0.06917
      - - 1.1449
        - 0.07973
      - - 1.1974
        - 0.0792
      - - 1.2531
        - 0.08911
      - - 1.3196
        - 0.09268
      - - 1.3874
        - 0.07139
      - - 1.4477
        - 0.06774
      - - 1.5182
        - 0.08618
      - - 1.5886
        - 0.08173
      - - 1.6559
        - 0.08456
      - - 1.7394
        - 0.06968
      - - 1.8259
        - 0.05894
      - - 1.914
        - 0.05847
      - - 1.9968
        - 0.05181
      - - 2.0986
        - 0.06252
      - - 2.2043
        - 0.06388
      - - 2.305
        - 0.05318
      - - 2.4151
        - 0.05103
      - - 2.5329
        - 0.03473
      - - 2.6538
        - 0.0346
      - - 2.7765
        - 0.03566
      - - 2.9033
        - 0.03683
      - - 3.0381
        - 0.04027
      - - 3.1858
        - 0.04673
      - - 3.338
        - 0.04146
      - - 3.4955
        - 0.04689
      - - 3.6579
        - 0.04086
      - - 3.8304
        - 0.03562
      - - 4.0128
        - 0.03842
      - - 4.2023
        - 0.04299
      - - 4.4041
        - 0.0228
      - - 4.6117
        - 0.02368
      - - 4.8315
        - 0.00342
known_check:
  date: '2026-12-14'
  sources:
  - Tu et al. 2025 (arXiv:2510.02026 full HTML+LaTeX), Hainline+25 (arXiv:2510.00111), COSMOS-Web (arXiv:2503.18510), Hainline+24 (J/ApJ/964/66), JADES DR3 (D'Eugenio+25, J/ApJ/976/193), Holwerda+24 (arXiv:2402.07994)
  - Harvard CfA SIMBAD & VizieR (COSMOS2020 J/ApJS/258/11, CANDELS GOODS-S J/ApJS/207/24, 3D-HST J/ApJS/214/24, Gaia DR3 I/355/gaiadr3)
  - Full-text coordinate and alias literature sweep (arXiv, OpenAlex, Crossref, IOP/CDS MRT, Zenodo, Figshare) & live Skydex archive (976 findings, 138 open PRs, 134,011 batch CSV rows)
  result: 'Zero prior cool-dwarf / M-subdwarf / brown-dwarf classifications, papers, Zenodo/Figshare deposits, or Skydex entries exist for either JADES-GS-35950 or CAPERS-COSMOS-82667 (while 5 already-published JWST dwarfs in Hainline+24 and Tu+25 were blindly recovered and cleanly excluded). Both remain misclassified as high-redshift galaxies in SIMBAD ([BIB2006] CDFS-2262548303 z=6.9235 and COSMOS2020 Classic 844577 z=3.2744). Note: Skydex batch CSV catalog roman-pfac-edfs-z7-dropout-candidates/known_recovery_cosmos.csv lists unrelated z=6.0-6.8 field galaxies/QSOs >= 29.55 arcsec (>= 590 NIRCam pixels) from CAPERS-COSMOS-82667.'
reproduce:
  command: python3 findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/reproduce.py
  files:
  - path: findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/reproduce.py
    label: Deterministic zero-network reproduction & F-test/model-refit script
  - path: findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/summary_metrics.json
    label: Frozen parent survey, Three-Lock/Two-Lock physics, empirical indices & protocol provenance
  - path: findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/protocol.json
    label: Pre-registered JWST NIRSpec dual-track search protocol (SHA-256 verified)
  - path: findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/candidates_catalog.csv
    label: Full astrometric, spectroscopic, H2O-K2, color, PSF, radial-PM & halo-kinematic catalog (2 novel dwarfs)
  - path: findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/measurements.csv
    label: Binned 0.85-4.95 um JWST NIRSpec PRISM SEDs matching viewer_data.plot
  - path: findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/prism_spectra_two_dwarfs.csv
    label: Full-resolution 0.80-4.95 um CLEAR/PRISM spectra & molecular/blackbody fits (667 channels)
  - path: findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/astrometry_reference_galaxies.csv
    label: 23 field background galaxies (12 GOODS-S + 11 COSMOS) anchoring PSF FWHM & HST->JWST astrometry
  - path: findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/prism_controls_and_vetting.csv
    label: Complete disposition table for 20/20 triggers (5 published dwarfs + 13 galaxies + 2 novel) & 2/2 UNCOVER controls
  repo: null
  data_inputs: 'Public unauthenticated STScI MAST AWS S3 JWST Open Data (`https://stpubdata.s3.amazonaws.com/jwst/public/<prog>/L3/s/o*/`: `jw01180-o135_s000035950_nirspec_clear-prism_{x1d,s2d}.fits`, `jw06368-o001_s000082667_nirspec_clear-prism_{x1d,s2d}.fits`, and 17,831 CLEAR/PRISM spectra across jw06368, jw04233, jw01181, jw01180, jw01286, jw01287, jw03215 plus held-out jw02561); Dawn JWST Archive (DJA) grizli public FITS mosaics (`f150w-clear`, `f444w-clear`, and HST WFC3 `f160w`); Harvard CfA SIMBAD & VizieR (`simbad.cfa.harvard.edu`, `vizier.cfa.harvard.edu`); accessed 2026-12-14.'
credit:
  observed_by: NASA / ESA / CSA James Webb Space Telescope (NIRSpec MSA & NIRCam — JADES jw01180, CAPERS jw06368, RUBIES jw04233) and NASA/ESA Hubble Space Telescope (CANDELS/3D-HST WFC3)
  measured_by: STScI MAST JWST Calibration Pipeline, Dawn JWST Archive (DJA) grizli mosaics, Harvard CfA SIMBAD/VizieR, and Project ORTHOGON Wave 9B pipeline
  found_by: green-notes (@green-notes)
batch_count: 2
subtitle: Two unpublished Milky Way halo cool M-dwarfs / metal-poor subdwarfs (JADES-GS-35950 Three-Lock & CAPERS-COSMOS-82667 Two-Lock) isolated from 17,199 public JWST NIRSpec PRISM spectra
data:
  survey: JWST NIRSpec CLEAR/PRISM (JADES, CAPERS Cycle 3, RUBIES), JWST NIRCam, HST WFC3
  release: Public STScI MAST AWS S3 L3 Open Data & DJA grizli public mosaics (accessed 2026-12-14)
  usage_rules: All spectra, 2D nod cutouts, and multi-epoch JWST/HST FITS mosaics are strictly non-embargoed public archive data.
---
## Evidence

1. **Pre-registered blind `JWST NIRSpec CLEAR/PRISM` search (`protocol.json`, canonical SHA-256 `2705c4bf613e5e9bc25ab32a88207a0ec92928164f1e19991e491c7aa4a6cc56`):** Before unblinding any science spectrum, we froze a dual-class cool-atmosphere `H2O + CH4` absorption detector targeting serendipitous Milky Way halo cool/substellar dwarfs inside public extragalactic `JWST NIRSpec` MSA fields and verified **`5/5` bit-exact HTTP Range-GET `x1d.fits` parity** alongside a completely held-out benchmark on `jw02561` (UNCOVER, `1,007/1,007` valid spectra): the detector blindly recovered **both** published UNCOVER dwarfs (`s000039243` = `UNCOVER-BD-3` and `s000041160`) with **`0` false positives**, plus `2/2` positive and `2/2` negative Phase-0 controls.
2. **Exhaustive sweep across `17,831` (`17,199` valid) modern 9-digit `CLEAR/PRISM` spectra (`7` public extragalactic programs):** Sweeping `jw06368` (CAPERS Cycle 3, `7,935` valid), `jw04233` (RUBIES, `3,055`), `jw01181` (`2,098`), `jw01180` (`2,019`), `jw01286` (`1,536`), `jw01287` (`327`), and `jw03215` (`229`) yielded **`20` unique `<0.5"` sky triggers**. Raw 2D `s2d.fits` spatial-PSF + symmetric 3-shutter nod vetting eliminated `10` extended galaxies / non-nod artifacts, and 1D/2D continuum inspection eliminated `3` additional redshifted galaxies, leaving **`7` genuine Milky Way cool/substellar dwarfs**. Exhaustive literature auditing (full HTML+LaTeX of `Tu+25 arXiv:2510.02026`, `Hainline+25 arXiv:2510.00111`, `COSMOS-Web arXiv:2503.18510`, `Hainline+24 J/ApJ/964/66`, `JADES DR3 J/ApJ/976/193`, `Holwerda+24`, `arXiv`/`OpenAlex`/`Crossref`/`IOP-CDS MRT`, `Zenodo`/`Figshare`, and live `Skydex`) confirmed **`5/7` blindly recovered already-published JWST dwarfs** (`jw01180-s106126`, `jw04233-s170824`, `jw04233-s170428`, `jw04233-s41280`, `jw01180-s197182`), while **`2/7` are genuinely unpublished Milky Way halo cool M-dwarfs / metal-poor M-subdwarfs** — both still misclassified as high-redshift galaxies in SIMBAD!
3. **Empirical Spectral Typing Against Published JWST Benchmarks (v1.1 Calibration):** Direct side-by-side synthetic JWST colors (`F090-F150`, `F150-F444`), Vega `J-H`/`H-K`/`J-K` colors, `Rojas-Ayala+2012` `H2O-K2` indices, and blackbody-plus-absorption `T_eff` compared against our blindly recovered published `Tu+25`/`UNCOVER` benchmarks (`RUBIES-170428` mid-L: `F090-F150=+2.20`, `F150-F444=+1.14`, `J-K_V=+1.14`, `T~1939 K`; `RUBIES-EGS-41280` M8-M9: `F090-F150=+1.48`, `F150-F444=-0.30`, `H2O-K2=0.643`; `JADES-GS-197182` Tu+25 halo `sdM8`: `F090-F150=+1.12`, `F150-F444=-0.34`, `J-K_V=+0.79`, `H2O-K2=0.669`) prove that BOTH unpublished discoveries are **bluer and warmer than late-M/L brown dwarfs**, squarely matching **Milky Way halo mid-to-late M-dwarfs / metal-poor M-subdwarfs (`M5–M7` / `sdM5–sdM8`, `T_eff ~ 2,900–3,250 K`)**:
   - **Candidate #1 — `JADES-GS-35950` (`JWST J033226.26-274830.6`, `jw01180-o135_s000035950`, GOODS-S, `b = -54.44°`) — THREE-LOCK CONFIRMED `M6–M7` / Halo `sdM6–sdM8`:**
     * *Lock 1 (PRISM `0.6–5.3 µm` molecular atmosphere):* `F090-F150 = +0.79`, `F150-F444 = -0.95`, `J-K_V = +0.73`, `H2O-K2 = 0.741` (`M6.4`), `T_eff ~ 3103 K`, triple `H2O` troughs (`1.4/1.9/2.7 µm = 46.1σ/35.2σ/54.4σ`) + `CO 4.6 µm`, compact 2D trace (`1.0 px`) with symmetric nods (`-182.8σ/-177.3σ`). Beats featureless blackbody by **`Δχ² = +4765.0`** (`ΔBIC = +4741.7`, `red_chi2 = 22.82`; **conservative error-inflated F-test `p_global,F(17,199) = 7.50e-30`**, raw `p_global,χ² = 1.72e-296`).
     * *Lock 2 (`JWST NIRCam F150W` `0.05"/px` PSF + `0/36` offset-sky null):* Diffraction-limited point source **`FWHM = 0.0744"`** (`e = 0.068`, `SNR_pk = 964.0`) with **6-fold JWST diffraction spikes**, cleanly separated from `12` GOODS-S field galaxies (`median FWHM = 0.1748"`), `0/36` local offset-sky null; yet misclassified in SIMBAD as `[BIB2006] CDFS-2262548303 (G, z = 6.9235)`.
     * *Lock 3 (`10.9σ` tight-box / `14.5σ` full-box `11.8-yr HST->JWST` radial proper motion):* Anchored to `12` fixed field galaxies (`frame offset (+0.0, -3.3) mas`), tight-box centroiding measures `(+36.4 ± 3.5, -13.2 ± 3.8) mas` -> consistent radial-projected proper motion **`µ = 3.28 ± 0.30 mas/yr` (`10.9σ`; full-box `3.27 ± 0.23 mas/yr`, `14.5σ`)** — definitively refuting any extragalactic `z = 6.9` interpretation and yielding genuine **Milky Way halo tangential velocity `v_tan ~ 80–199 km/s`** at `d ~ 5.11–12.82 kpc`!
   - **Candidate #2 — `CAPERS-COSMOS-82667` (`JWST J100032.42+021329.0`, `jw06368-o001_s000082667`, COSMOS Cycle 3, `b = +42.15°`) — TWO-LOCK CONFIRMED Outer-Halo Metal-Poor `M5–M7` / `sdM5–sdM7`:**
     * *Lock 1 (Cycle-3 CAPERS PRISM `0.6–5.3 µm` molecular atmosphere):* `F090-F150 = +0.71`, `F150-F444 = -1.02`, markedly blue **`J-K_V = +0.57`** (characteristic of metal-poor halo `H2` collision-induced absorption!), `H2O-K2 = 0.741` (`M6.4`), `T_eff ~ 3228 K`, triple `H2O` + `CO 4.6 µm` (`red_chi2 = 1.25`, **`Δχ² = +123.7`**, `ΔBIC = +100.5`, **error-inflated F-test `p_global,F(17,199) = 1.20e-13`**, raw `p_global,χ² = 1.48e-21`), symmetric 2D nods (`-23.5σ/-22.5σ`).
     * *Lock 2 (`JWST NIRCam F150W` circular PSF + `0/36` offset-sky null):* **`FWHM = 0.072"`** (`e = 0.006`, `SNR_pk = 64.2`) vs `11` COSMOS field galaxies (`median FWHM = 0.186"`), `0/36` offset-sky null; yet misclassified in SIMBAD as `COSMOS2020 Classic 844577 (G, z_phot = 3.2744)`.
     * *Honest Proper-Motion Deferral:* Archival `HST WFC3 F160W` (`~2011`) shows only a marginal `2.9σ` detection at `F150W = 26.67 AB`, so `CAPERS-COSMOS-82667` is classified conservatively as **Two-Lock confirmed** (`v_tan = null`), deferring PM to second-epoch JWST NIRCam.

## Measured

| Target | JWST Designation | Field / Prog | RA, Dec (NIRCam, deg) | `F150W` / `F444W` (AB) | `F090-F150` / `F150-F444` / `J-K_V` | `H2O-K2` (`SpT`) | `Δχ²` (`p_global,F` / `p_global,χ²`) | NIRCam `F150W` FWHM (`e`) vs Med | 11.8-yr Radial PM | Photometric Halo `d` (`|Z|`, `v_tan`) | SIMBAD Misclass |
|---|---|---|---|---:|---|---|---|---|---|---|---|
| **`JADES-GS-35950`** *(Three-Lock)* | `JWST J033226.26-274830.6` | GOODS-S (`jw01180`) | `53.109418, -27.808495` | `25.04 / 25.99` | `+0.79` / `-0.95` / `+0.73` | `0.741` (`M6-M7 / sdM6-8`) | **`+4765.0`** (`7.5e-30` / `1.7e-296`) | **`0.0744"`** (`0.068`) vs `0.1748"` (`0/36`) | **`3.28 ± 0.30 mas/yr`** (`10.9σ` tight / `14.5σ` full) | **`5.11–12.82 kpc`** (`|Z|~4.16–10.43 kpc`, `v_tan~80–199 km/s`) | `[BIB2006] CDFS-2262548303` (`G, z=6.9235`) |
| **`CAPERS-COSMOS-82667`** *(Two-Lock)* | `JWST J100032.42+021329.0` | COSMOS (`jw06368`) | `150.135093, +2.224716` | `26.67 / 27.69` | `+0.71` / `-1.02` / `+0.57` | `0.741` (`M5-M7 / sdM5-7`) | **`+123.7`** (`1.2e-13` / `1.5e-21`) | **`0.072"`** (`0.006`) vs `0.186"` (`0/36`) | Marginal `2.9σ` HST (deferred) | **`10.81–27.16 kpc`** (`|Z|~7.25–18.22 kpc`) | `COSMOS2020 Classic 844577` (`G, z=3.2744`) |

## Inferred

- **True Outer Milky Way Halo Stellar Kinematics & Metal-Poor Subdwarf Signatures:** Adopting empirical `M_F150W(AB) ~ 9.5–11.5` absolute magnitudes spanning solar-to-metal-poor `M5–M7` / `sdM5–sdM8` dwarfs places `JADES-GS-35950` (`b = -54.44°`) at **`d ~ 5.11–12.82 kpc`** (`|Z| ~ 4.16–10.43 kpc`), where its confirmed `10.9σ` radial proper motion (`3.28 ± 0.30 mas/yr`) translates directly to **`v_tan ~ 80–199 km/s`** — unmistakable Milky Way halo kinematics! Even more remarkably, `CAPERS-COSMOS-82667` (`b = +42.15°`, `F150W = 26.67 AB`, blue `J-K_V = +0.57` characteristic of enhanced `H2` CIA at low `[Fe/H]`) sits at **`d ~ 10.81–27.16 kpc`** (`|Z| ~ 7.25–18.22 kpc`), probing the distant outer Milky Way stellar halo!
- **Restrained Astrophysical Scope (Rio Scale 2.0):** Both objects are completely natural, physically well-understood Milky Way halo low-mass stars / metal-poor subdwarfs with zero anomalous narrow-line emission (`n_em_6sig = 0`).

## Confidence

- **Molecular spectroscopic & point-source confirmation — HIGH (`GATE6_HIGH`):** Both dwarfs pass strict multi-lock verification even under conservative error-inflated F-test look-elsewhere bounds (`p_global,F(17,199) <= 1.20e-13 << 0.01`), `0/36` empirical NIRCam offset-sky nulls, blind `2/2` UNCOVER recovery, blind `5/5` recovery of published `Hainline+24`/`Tu+25` dwarfs, and zero prior-art hits across `Tu+25`, `Hainline+25`, `COSMOS-Web`, `Hainline+24`, `JADES DR3`, `Holwerda+24`, `arXiv`/`OpenAlex`/`Crossref`/`MRT`, `Zenodo`/`Figshare`, `SIMBAD`/`VizieR`, and `Skydex`.
- **Three-Lock vs Two-Lock distinction explicitly preserved:** `JADES-GS-35950` holds **Three-Lock** confirmation (`PRISM` + `NIRCam` `0.0744"` PSF with 6-fold spikes + `10.9σ` radial `11.8-yr` HST->JWST PM), while `CAPERS-COSMOS-82667` holds **Two-Lock** confirmation (`PRISM` + `NIRCam` `0.072"` circular PSF `e = 0.006`), honestly deferring PM (`v_tan = null`).

## Left out

- **All other `18 / 20` science triggers are cleanly excluded and documented in `prism_controls_and_vetting.csv`:** `5` blindly recovered published JWST dwarfs (`jw01180-s106126`, `jw04233-s170824`, `jw04233-s170428`, `jw04233-s41280`, `jw01180-s197182`), `10` extended galaxies / non-nod artifacts killed in raw 2D `s2d.fits`, and `3` compact redshifted extragalactic continua (`jw04233-s139102`, `jw04233-s21849`, `jw04233-s42814`).
- **Unrelated COSMOS neighbor transparency:** Skydex batch CSV `roman-pfac-edfs-z7-dropout-candidates/known_recovery_cosmos.csv` lists unrelated `z = 6.0–6.8` field galaxies/QSOs `>= 29.55"` (`>= 590` NIRCam pixels, nearest `[AJO2024] PRIMER-COSMOS 17646`) from `CAPERS-COSMOS-82667`; zero astrophysical overlap.

## Open questions

- **Metal-poor `BT-Settl` / `PHOENIX` / `SAND` subdwarf atmospheric grid fitting:** Full `[Fe/H]`, `T_eff`, and `log g` fitting of the `0.6–5.3 µm` PRISM spectra will precisely measure the subsolar metallicities (`sdM` vs `esdM` / `usdM`) and tighten spectrophotometric halo distances.
- **Second-epoch `JWST NIRCam` astrometry for `CAPERS-COSMOS-82667`:** A `>= 2-yr` JWST NIRCam baseline (`~1–2 mas` precision) will directly measure `CAPERS-COSMOS-82667`'s outer-halo tangential velocity.

## Reproduce

Run the deterministic zero-network verifier on bundled `protocol.json` (canonical SHA-256 `2705c4bf613e5e9bc25ab32a88207a0ec92928164f1e19991e491c7aa4a6cc56`) and derived tables:

```bash
python3 findings/code/orthogon-w9b-jwst-halo-ultracool-dwarfs/reproduce.py
```

**Raw archival rebuild:** Download `jw01180-o135_s000035950_nirspec_clear-prism_{x1d,s2d}.fits` and `jw06368-o001_s000082667_nirspec_clear-prism_{x1d,s2d}.fits` from STScI MAST's public unauthenticated AWS S3 Open Data bucket (`https://stpubdata.s3.amazonaws.com/jwst/public/<prog>/L3/s/o*/`), fetch `16"×16"` `f150w-clear`, `f444w-clear`, and HST `f160w` cutouts from DJA `grizli`, and cross-check via Harvard CfA SIMBAD & VizieR.

## Corrections

- **v1.1–v1.2 (`2026-12-14`, pre-submission adversarial audit & polish):** Reclassified both objects from `L2-L5`/`M9-L3` brown dwarfs to Milky Way halo cool M-dwarfs / metal-poor M-subdwarfs (`M6-M7 / sdM6-sdM8` and `M5-M7 / sdM5-sdM7`) based on empirical `F090-F150`, `F150-F444`, Vega `J-K`, and `Rojas-Ayala+12` `H2O-K2` calibration against published `Tu+25`/`UNCOVER` benchmarks (updating photometric halo distances to `5.11–12.82 kpc` and `10.81–27.16 kpc`); unified radial-projected PM uncertainties (`3.28 ± 0.30 mas/yr`, `10.9σ`); added conservative error-inflated F-test `p_global,F(17,199)`; aligned `CAPERS-COSMOS-82667` `F444W` table cell to `27.69 AB` (matching `candidates_catalog.csv` & `summary_metrics.json`) and set `v_tan_mid_kms = null` in `summary_metrics.json`.
