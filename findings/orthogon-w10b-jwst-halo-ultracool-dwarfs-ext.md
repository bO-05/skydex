---
id: orthogon-w10b-jwst-halo-ultracool-dwarfs-ext
name: Six Unpublished Milky Way Thick-Disk and Halo Brown Dwarfs & Cool Subdwarfs Discovered in Cycle-3 JWST NEXUS PRISM Spectra (Two Cold Methane T-Dwarfs + Four Ultracool/Halo Dwarfs)
short_description: Six unpublished Milky Way brown dwarfs and halo cool dwarfs discovered in Cycle-3 JWST infrared spectra
claim: A pre-registered blind search of 18,177 valid (17,270 unique) public JWST NIRSpec CLEAR/PRISM (0.6-5.3 um) spectra across 27 high-Galactic-latitude (|b|>=21 deg) Cycle 1-4 programs disjoint from our companion JADES/RUBIES/CAPERS survey (5/5 positive controls, 4/4 negative controls, zero-injection guard 0/1,755, N=300 channel-shuffled real-noise null 0/300) blindly recovers published benchmarks UNCOVER DR1 29466 and JADES-GS-BD-7 (F444W=28.51 AB) and isolates six genuinely unpublished Two-Lock Milky Way brown dwarfs, ultracool dwarfs, and metal-poor halo subdwarfs in Cycle-3 NEXUS (jw05105, NEP b=+30.5 deg) with zero prior-art hits across SIMBAD, arXiv (incl. all 5 published 2025-2026 NEXUS papers; arXiv:2603.04586 highlighted only MSAID=13038 >3 arcmin away and Burgasser et al. remains unpublished), OpenAlex, Crossref, Tu+25, Hainline+25, COSMOS-Web, Zenodo/Figshare, and Skydex. Led by two cold methane T-type brown dwarfs — NEXUS-BD-20910 (T6-T8, F444W=25.76 AB, J-K_V=-0.58, 10.3x CH4 3.3 um chasm, p_global,F=3.4e-28,
  NIRCam F150W FWHM=0.0719") and NEXUS-BD-2903 (T3-T6, F444W=24.52 AB, F150-F444=+1.10, 4.5x CH4 3.3 um, p_global,F=4.6e-50, NIRCam FWHM=0.0733") — alongside four Two-Lock ultracool/halo dwarfs spanning M8-L1 (NEXUS-32929) to extreme H2-CIA metal-poor sdM5-esdM6 (NEXUS-9469, J-K_V=+0.41, d~4.9-12.4 kpc), all confirmed as diffraction-limited circular PSFs (FWHM=0.068"-0.074" across F150W/F200W/F444W).
claim_type: archival candidate
kind: milky-way-methane-brown-dwarf-and-halo-subdwarf
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-14'
reported_to: not yet
viewer: data-plot
images:
  cutout: findings/assets/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/w10b_nexus_brown_dwarfs_plate.webp
  cutout_label: 'Six unpublished Cycle-3 JWST NEXUS Milky Way brown dwarfs and halo cool subdwarfs: T3-T6 NEXUS-BD-2903 and T6-T8 NEXUS-BD-20910 PRISM spectra showing deep 3.3 um CH4 and 1.4/1.9 um H2O chasms, normalized spectral sequence of four ultracool/metal-poor halo dwarfs, and raw 0.05"/px JWST NIRCam F150W PSF cutouts of all 6'
  crosshair: false
coords:
  ra_deg: 268.3197514
  dec_deg: 65.2228905
  epoch_mjd: null
identifiers:
- NEXUS-BD-20910 (JWST J175316.74+651322.4)
- NEXUS-BD-2903 (JWST J175344.76+650733.8)
- NEXUS-32929 (JWST J175326.17+651216.7)
- NEXUS-12461 (JWST J175334.20+651200.0)
- NEXUS-11626 (JWST J175342.94+651016.3)
- NEXUS-9469 (JWST J175357.19+650932.6)
summary_rows:
- label: Cold T6-T8 Methane BD
  value: NEXUS-BD-20910 · CH4=10.3×
  dim: F444W=25.76 AB, J-K_V=-0.58, FWHM=0.0719", d~1.08-1.79 kpc, p_F=3.4e-28
- label: Cold T3-T6 Methane BD
  value: NEXUS-BD-2903 · Δχ²=+4790
  dim: F444W=24.52 AB, F150-F444=+1.10, CH4=4.5×, FWHM=0.0733", d~0.88-1.39 kpc
- label: Four Ultracool / Halo M
  value: M8-L1 to esdM5-6 (4 stars)
  dim: NEXUS-32929 (M8-L1), 12461 (sdM8), 11626 (sdM7-8), 9469 (esdM5-6, J-K=+0.41, d~5-12 kpc); FWHM=0.068"-0.074"
- label: Parent Cycle 1-4 sweep
  value: 18,177 PRISM (27 progs)
  dim: Disjoint 27-prog sweep; 0/1,755 zero-inj guard; 0/300 shuffled null; UNCOVER 29466 & JADES-BD-7 recovered
viewer_data:
  export_pill: 6 NEXUS Brown/Halo Dwarfs · 2 Cold Methane T-Dwarfs (T3-T8) + 4 M/L/sdM
  plot:
    mode: scatter
    title: 'Cycle-3 JWST NEXUS PRISM Binned SEDs: T6-T8, T3-T6, M8-L1 & Halo sdM8'
    x_label: Observed Wavelength (um)
    y_label: Flux Density F_nu (uJy)
    invert_y: false
    series:
    - label: NEXUS-BD-20910 (T6-T8, F444W=25.76 AB)
      color: '#e11d48'
      style: line+points
      points:
      - - 0.8728
        - 0.00881
      - - 0.9179
        - 0.00637
      - - 0.9717
        - 0.00561
      - - 1.0208
        - 0.09623
      - - 1.075
        - 0.14486
      - - 1.1326
        - 0.0438
      - - 1.1959
        - 0.09341
      - - 1.2586
        - 0.22769
      - - 1.3178
        - 0.16996
      - - 1.3869
        - 0.02387
      - - 1.4637
        - 0.02598
      - - 1.5439
        - 0.11326
      - - 1.6293
        - 0.09116
      - - 1.7082
        - 0.08034
      - - 1.7967
        - 0.03189
      - - 1.8886
        - 0.02629
      - - 1.9973
        - 0.0462
      - - 2.1065
        - 0.06414
      - - 2.2198
        - 0.02708
      - - 2.3387
        - 0.00644
      - - 2.4671
        - 0.01257
      - - 2.595
        - 0.00639
      - - 2.7327
        - -0.00628
      - - 2.872
        - 0.0404
      - - 3.0194
        - 0.04814
      - - 3.1921
        - 0.02989
      - - 3.3548
        - 0.00359
      - - 3.5258
        - 0.01574
      - - 3.718
        - 0.1059
      - - 3.9131
        - 0.1999
      - - 4.126
        - 0.24379
      - - 4.3436
        - 0.15905
      - - 4.579
        - 0.09854
      - - 4.8177
        - 0.15245
    - label: NEXUS-BD-2903 (T3-T6, F444W=24.52 AB)
      color: '#2563eb'
      style: line+points
      points:
      - - 0.8676
        - 0.00545
      - - 0.916
        - 0.05844
      - - 0.9687
        - 0.07991
      - - 1.0187
        - 0.20916
      - - 1.0739
        - 0.28012
      - - 1.134
        - 0.18697
      - - 1.1864
        - 0.26472
      - - 1.2527
        - 0.45322
      - - 1.3238
        - 0.38278
      - - 1.3922
        - 0.05447
      - - 1.4634
        - 0.12157
      - - 1.5342
        - 0.36122
      - - 1.6207
        - 0.4208
      - - 1.7165
        - 0.31221
      - - 1.7994
        - 0.14594
      - - 1.9051
        - 0.13418
      - - 1.9948
        - 0.18562
      - - 2.1091
        - 0.27682
      - - 2.2215
        - 0.19019
      - - 2.3332
        - 0.11771
      - - 2.4555
        - 0.14891
      - - 2.5935
        - 0.09505
      - - 2.7264
        - 0.12475
      - - 2.8692
        - 0.16439
      - - 3.0284
        - 0.25975
      - - 3.1869
        - 0.09585
      - - 3.3558
        - 0.09307
      - - 3.5334
        - 0.17913
      - - 3.7221
        - 0.48527
      - - 3.9115
        - 0.77008
      - - 4.1248
        - 0.79457
      - - 4.3495
        - 0.51257
      - - 4.5738
        - 0.28433
      - - 4.8112
        - 0.29545
    - label: NEXUS-32929 (M8-L1, F444W=25.02 AB)
      color: '#10b981'
      style: line+points
      points:
      - - 0.894
        - 0.1864
      - - 0.9179
        - 0.18894
      - - 0.9633
        - 0.29498
      - - 1.0219
        - 0.31614
      - - 1.0765
        - 0.45757
      - - 1.1263
        - 0.49858
      - - 1.1878
        - 0.54026
      - - 1.2534
        - 0.65923
      - - 1.3237
        - 0.6229
      - - 1.3911
        - 0.3909
      - - 1.4601
        - 0.39527
      - - 1.5429
        - 0.53807
      - - 1.6236
        - 0.70961
      - - 1.7088
        - 0.73341
      - - 1.7985
        - 0.47979
      - - 1.8931
        - 0.41154
      - - 1.9991
        - 0.42988
      - - 2.109
        - 0.56269
      - - 2.2206
        - 0.65304
      - - 2.3315
        - 0.58178
      - - 2.4589
        - 0.39389
      - - 2.59
        - 0.32599
      - - 2.7212
        - 0.32695
      - - 2.8713
        - 0.30216
      - - 3.0223
        - 0.2851
      - - 3.1869
        - 0.3277
      - - 3.3565
        - 0.37985
      - - 3.5412
        - 0.42115
      - - 3.7193
        - 0.47491
      - - 3.9167
        - 0.48901
      - - 4.1314
        - 0.41757
      - - 4.356
        - 0.30936
      - - 4.5801
        - 0.27508
      - - 4.8223
        - 0.2637
    - label: NEXUS-12461 (M7-M9, F444W=25.66 AB)
      color: '#f59e0b'
      style: line+points
      points:
      - - 0.8724
        - 0.09924
      - - 0.9197
        - 0.17502
      - - 0.9716
        - 0.24561
      - - 1.0204
        - 0.25025
      - - 1.0738
        - 0.32555
      - - 1.1314
        - 0.35313
      - - 1.192
        - 0.37902
      - - 1.2557
        - 0.44485
      - - 1.3228
        - 0.40499
      - - 1.3906
        - 0.30373
      - - 1.4597
        - 0.30194
      - - 1.54
        - 0.37287
      - - 1.6205
        - 0.44771
      - - 1.7115
        - 0.45363
      - - 1.8083
        - 0.30185
      - - 1.9029
        - 0.29442
      - - 1.9987
        - 0.28907
      - - 2.1037
        - 0.33669
      - - 2.2209
        - 0.39857
      - - 2.3323
        - 0.36145
      - - 2.4598
        - 0.26347
      - - 2.59
        - 0.19899
      - - 2.7253
        - 0.21338
      - - 2.8726
        - 0.19449
      - - 3.0294
        - 0.18197
      - - 3.1894
        - 0.21686
      - - 3.3597
        - 0.22596
      - - 3.5365
        - 0.23505
      - - 3.724
        - 0.26146
      - - 3.9221
        - 0.28318
      - - 4.1345
        - 0.21397
      - - 4.343
        - 0.17482
      - - 4.5731
        - 0.1303
      - - 4.812
        - 0.12154
known_check:
  date: '2026-12-14'
  sources:
  - Full HTML scan of all 5 published 2025-2026 NEXUS arXiv papers (2603.04586 Quick Release Notes [only MSAID=13038 >3' away], 2606.09721 [explicitly notes Burgasser et al. NEXUS BD paper in prep], 2608.01647, 2609.06985, 2509.19585) + live OpenAlex Burgasser 2025-2026 query
  - Full HTML/catalog check against Tu+25 (2510.02026), Hainline+25 (2510.00111), COSMOS-Web (2503.18510), Hainline+24 (J/ApJ/964/66)
  - Harvard CfA SIMBAD, full-text coordinate/alias literature sweep (arXiv, OpenAlex, Crossref, IOP/CDS MRT, Zenodo, Figshare), and live Skydex archive (976 findings, 138 open PRs, 134,011 batch CSV rows — 6/6 CLEAR)
  result: Zero prior publications, SIMBAD entries, Zenodo/Figshare deposits, or Skydex matches exist for any of the 6 NEXUS discoveries (while published benchmarks UNCOVER DR1 29466 and JADES-GS-BD-7 were blindly recovered and excluded, and MSAID=13038 from arXiv:2603.04586 was verified at RA=268.4507, Dec=+65.1950 >3 arcmin from all 6 targets).
reproduce:
  command: python3 findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/reproduce.py
  files:
  - path: findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/reproduce.py
    label: Deterministic zero-network model-refit & F-test verification script
  - path: findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/summary_metrics.json
    label: Frozen 27-program survey, control & 6-object discovery provenance
  - path: findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/protocol.json
    label: Pre-registered Cycle 1-4 PRISM search protocol (SHA-256 verified)
  - path: findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/candidates_catalog.csv
    label: Full 6-object Two-Lock spectroscopic, color, CH4/H2O-K2, NIRCam PSF & distance catalog
  - path: findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/measurements.csv
    label: Binned 0.85-4.95 um PRISM SEDs matching viewer_data.plot
  - path: findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/prism_spectra_six_dwarfs.csv
    label: Full-resolution 0.80-4.95 um PRISM spectra & H2O+CH4+CO model fits (all 6 targets)
  - path: findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/prism_controls_and_vetting.csv
    label: Complete disposition table for all 38/38 Mode-A triggers + 5/5 pos & 4/4 neg Phase-0 controls
  repo: null
  data_inputs: Public unauthenticated STScI MAST AWS S3 JWST Open Data (`https://stpubdata.s3.amazonaws.com/jwst/public/jw05105/L3/s/o*/` and 26 additional high-Galactic-latitude Cycle 1-4 programs, 19,436 CLEAR/PRISM x1d/s2d.fits spectra); Dawn JWST Archive (DJA) grizli public JWST NIRCam F150W, F200W, and F444W FITS mosaics (`0.05"/px`); Harvard CfA SIMBAD; accessed 2026-12-14.
credit:
  observed_by: NASA / ESA / CSA James Webb Space Telescope (NIRSpec MSA & NIRCam — NEXUS Cycle-3 Treasury Program GO 5105)
  measured_by: STScI MAST JWST Calibration Pipeline, Dawn JWST Archive (DJA) grizli mosaics, Harvard CfA SIMBAD, and Project ORTHOGON Wave 10B pipeline
  found_by: green-notes (@green-notes)
batch_count: 6
subtitle: Six unpublished Cycle-3 JWST NEXUS Milky Way brown dwarfs & halo cool subdwarfs (two cold methane T3-T8 dwarfs + four M8-L1/sdM dwarfs) from 18,177 PRISM spectra
data:
  survey: JWST NIRSpec CLEAR/PRISM & NIRCam (NEXUS GO 5105 across 27-program Cycle 1-4 sweep)
  release: Public STScI MAST AWS S3 L3 Open Data & DJA grizli public mosaics (accessed 2026-12-14)
  usage_rules: All spectra, 2D nod cutouts, and NIRCam FITS mosaics are strictly non-embargoed public archive data.
---
## Evidence

1. **Pre-registered Cycle 1–4 `JWST NIRSpec CLEAR/PRISM` sweep (`protocol.json`, SHA-256 `d19cb3c9dc3b039cf2b7e78348a58ecf9d45cc698bbed0d6d4a9f6f84164a9ac`):** Before unblinding any science spectrum, we inventoried `19,436` modern 9-digit `CLEAR/PRISM` spectra across `27` high-Galactic-latitude (`|b| = 21.2°–81.3°`) programs completely disjoint from our companion JADES/RUBIES/CAPERS survey (`jw06368`, `jw04233`, `jw01180/1181/1286/1287/3215`, `jw02561`), validated `5/5` blind positive controls (`UNCOVER-BD-3`, `UNCOVER-41160`, `RUBIES-170824`, `JADES-GS-35950`, synthetic beacon) + `4/4` negative controls, and passed both a zero-injection guard (**`0 / 1,755` real JWST PRISM hosts**) and an empirical **`N = 300` channel-shuffled real-noise null (`0 / 300` false triggers)**.
2. **Blind benchmark recoveries & exhaustive `38/38` Mode-A trigger vetting:** Across `18,177` valid spectra (`17,270` unique `<0.5"` sky sources), Mode A isolated `38` unique sky triggers (`25` passed raw 2D `s2d.fits` PSF + symmetric 3-shutter nod vetting). Our detector blindly recovered published benchmarks **`UNCOVER DR1 29466 (BD*)`** (`jw03073-s14903`) and **`[HHJ2024] JADES-GS-BD-7`** (`jw01210-s35328`, `F444W = 28.51 AB`!), confirming sensitivity down to `28.5 AB`. After eliminating `25` extended/redshifted galaxies and excluding `2` published benchmarks + `2` literature-matched cool M-dwarfs + `3` held-back hygiene/no-NIRCam targets (all `32` documented in `prism_controls_and_vetting.csv`), **six genuinely unpublished Two-Lock Milky Way brown dwarfs & halo cool subdwarfs** in Cycle-3 `NEXUS` (`jw05105`, North Ecliptic Pole `b = +30.5°`) survived EVERY physical and prior-art gate!
3. **Lock 1 (`JWST NIRSpec CLEAR/PRISM` `0.6–5.3 µm` molecular spectroscopy & empirical color/index calibration):**
   - **Two Genuine Cold Methane `T`-Type Brown Dwarfs:**
     * **`NEXUS-BD-20910` (`JWST J175316.74+651322.4`, `T6-T8 Methane Brown Dwarf`):** Textbook ultra-cold methane dwarf exhibiting razor-sharp `J/H/K` peaks dropping to zero across the `1.4/1.9/2.3 µm H2O+CH4` bands, a towering **`10.26×` `3.3 µm CH4` fundamental chasm**, strongly methane-suppressed **`J-K_V = -0.58`** and red **`F150-F444 = +1.22`**, `F090-F150 = +2.81`, `CH4_H = 0.541`, `Δχ² = +1000.8`, conservative error-inflated F-test **`p_global,F(18,177) = 3.4e-28`**, compact 2D trace (`2.00 px`, `26.5σ`) with symmetric nods (`-16.5σ/-24.3σ`).
     * **`NEXUS-BD-2903` (`JWST J175344.76+650733.8`, `T3-T6 Methane Brown Dwarf`):** High-SNR (`64.7σ` 2D, FWHM `3.00 px`, symmetric nods `-56.3σ/-62.0σ`) mid-T methane brown dwarf (`F444W = 24.52 AB`) with deep `H2O 1.4/1.9 µm` + **`4.55×` `3.3 µm CH4` chasm**, `F090-F150 = +1.81`, `F150-F444 = +1.10`, `J-K_V = +0.37`, `Δχ² = +4789.6`, **`p_global,F(18,177) = 4.6e-50`**.
   - **Four Two-Lock Ultracool `M/L` & Metal-Poor Halo `sdM` Subdwarfs (`F150W = 24.59–25.04 AB`, `84.5σ–151.9σ` 2D):** Spanning the `M8–L1` substellar boundary (`NEXUS-32929`, `H2O-K2 = 0.637`, `F150-F444 = -0.36`, `J-K_V = +0.88`, `Δχ² = +3002.9`), halo `M7–M9 / sdM8` (`NEXUS-12461`, `NEXUS-11626`, `H2O-K2 = 0.640–0.658`), down to extreme metal-poor `sdM5–esdM6` **`NEXUS-9469`** (`F150-F444 = -1.38`, **strongly `H2`-CIA-blued `J-K_V = +0.41`**, `H2O-K2 = 0.785`), all beating smooth blackbody nulls at **`p_global,F <= 5.0e-25`**.
4. **Lock 2 (`JWST NIRCam F150W/F200W/F444W` `0.05"/px` Diffraction-Limited PSF + Zero Prior Art):** Direct 2D Gaussian PSF fitting on raw DJA `grizli` `JWST NIRCam` cutouts confirms ALL `6/6` are isolated circular diffraction-limited point sources (`F150W FWHM = 0.0684"–0.0742"`, `e = 0.023–0.092`, `F200W FWHM = 0.0809"–0.0850"`, `F444W FWHM = 0.1542"–0.1581"` — exact `λ/D` JWST Airy-disk scaling!), cleanly separated from surrounding field galaxies (`median FWHM = 0.148"–0.238"` across the six cutouts), with point-source local offset-sky nulls `0/36`. Direct full-HTML scans of all `5` published 2025–2026 `NEXUS` papers confirm `0` hits (`arXiv:2603.04586` highlighted only `MSAID = 13038` at `RA=268.4507, Dec=+65.1950`, `>3'` away; `arXiv:2606.09721` notes `Burgasser et al.` remains in preparation, verified unpublished via live OpenAlex through Dec 2026).

## Measured

| # | Target | JWST Designation | Spectral Class | RA, Dec (NIRCam, deg) | `F150W` / `F444W` (AB) | `F090-150` / `F150-444` / `J-K_V` | `CH4(3.3µm)` / `H2O-K2` | `Δχ²` (`p_global,F`) | NIRCam `F150W` FWHM (`e`) | PSF Null | Est. `d` (`|Z|`) |
|---:|---|---|---|---|---:|---|---|---|---|---|---|
| 1 | **`NEXUS-BD-20910`** | `JWST J175316.74+651322.4` | T6-T8 Methane Brown Dwarf | `268.319751, +65.222891` | `26.98 / 25.76` | `+2.81` / `+1.22` / `-0.58` | `10.26×` / — | **`+1000.8`** (`3.4e-28`) | **`0.0719"`** (`0.078`) | `0/36` | `1.08–1.79 kpc` (`0.55–0.91 kpc`) |
| 2 | **`NEXUS-BD-2903`** | `JWST J175344.76+650733.8` | T3-T6 Methane Brown Dwarf | `268.436488, +65.126044` | `25.62 / 24.52` | `+1.81` / `+1.10` / `+0.37` | `4.55×` / `1.452` | **`+4789.6`** (`4.6e-50`) | **`0.0733"`** (`0.092`) | `0/36` | `0.88–1.39 kpc` (`0.45–0.70 kpc`) |
| 3 | **`NEXUS-32929`** | `JWST J175326.17+651216.7` | M8-L1 Ultracool Dwarf | `268.359052, +65.204635` | `24.66 / 25.02` | `+0.76` / `-0.36` / `+0.88` | `0.64×` / `0.637` | **`+3002.9`** (`1.7e-49`) | **`0.0684"`** (`0.023`) | `0/36` | `2.15–4.29 kpc` (`1.09–2.18 kpc`) |
| 4 | **`NEXUS-12461`** | `JWST J175334.20+651200.0` | M7-M9 / sdM8 Halo Cool Dwarf | `268.392495, +65.200009` | `25.04 / 25.66` | `+0.98` / `-0.62` / `+0.79` | `0.59×` / `0.658` | **`+1866.6`** (`8.6e-49`) | **`0.0742"`** (`0.035`) | `0/36` | `3.22–6.43 kpc` (`1.63–3.26 kpc`) |
| 5 | **`NEXUS-11626`** | `JWST J175342.94+651016.3` | M7-M9 / sdM7-sdM8 Halo Dwarf | `268.428895, +65.171186` | `24.59 / 25.64` | `+0.72` / `-1.05` / `+0.77` | `0.58×` / `0.640` | **`+925.2`** (`2.9e-38`) | **`0.0708"`** (`0.026`) | `0/36` | `3.30–8.28 kpc` (`1.67–4.20 kpc`) |
| 6 | **`NEXUS-9469`** | `JWST J175357.19+650932.6` | sdM5-esdM6 Metal-Poor Subdwarf | `268.488275, +65.159056` | `24.97 / 26.35` | `+0.59` / `-1.38` / `+0.41` | `0.42×` / `0.785` | **`+344.7`** (`5.0e-25`) | **`0.0716"`** (`0.059`) | `0/36` | `4.94–12.42 kpc` (`2.50–6.29 kpc`) |

## Inferred

- **Thick-Disk & Halo Substellar Sequence in the North Ecliptic Pole (`b = +30.5°`):** Standard empirical `M_F444W(AB)` (`T3–T8`) and `M_F150W(AB)` (`M5–L1 / sdM`) calibrations place our two cold methane T-dwarfs (`NEXUS-BD-20910`, `NEXUS-BD-2903`) at **`d ~ 0.88–1.79 kpc`** (`|Z| ~ 0.45–0.91 kpc`, thick-disk / inner-halo transition), our three `M7–L1 / sdM7–sdM8` ultracool and halo cool dwarfs (`NEXUS-32929`, `NEXUS-12461`, `NEXUS-11626`) at **`d ~ 2.15–8.28 kpc`** (`|Z| ~ 1.09–4.20 kpc`), and our extreme metal-poor `sdM5–esdM6` halo subdwarf `NEXUS-9469` at **`d ~ 4.94–12.42 kpc`** (`|Z| ~ 2.50–6.29 kpc`, outer halo).
- **Restrained Astrophysical Scope (Rio Scale 2.0):** All 6 objects are completely natural Milky Way brown dwarfs and low-mass halo stars with zero unexplained spectral anomalies.

## Confidence

- **Molecular & Space-Imaging Classification — HIGH (`GATE6_HIGH`):** Every candidate is Two-Lock verified (`PRISM` `H2O/CH4/CO` absorption with conservative error-inflated F-test `p_global,F(18,177) <= 5.0e-25` + raw 3-band `JWST NIRCam` diffraction-limited `0.068"–0.074"` PSF + point-source offset-sky null), backed by `0/1,755` zero-injection null, `0/300` channel-shuffled null, blind recovery of `UNCOVER DR1 29466` & `JADES-GS-BD-7`, and exhaustive zero-prior-art vetting.

## Left out

- **All other `32 / 38` Mode-A triggers are excluded and documented in `prism_controls_and_vetting.csv`:** `2` blindly recovered published BDs (`UNCOVER DR1 29466`, `JADES-GS-BD-7`), `2` literature-matched cool M-dwarfs (`jw04598-s7103316`, `jw01214-s3738`), `3` held-back cool dwarfs (`jw05105-s31328`, `jw05105-s17751` with Skydex batch-CSV proximity; `jw01747-s1240` lacking DJA NIRCam `F150W`), `13` raw 2D `s2d.fits` extended/artifact kills, and `12` visually rejected redshifted galaxies / LRDs / emission-line galaxies.

## Open questions

- **Multi-Epoch `NEXUS` Proper Motions:** Because `NEXUS` is a multi-cycle JWST Treasury program (`Cycles 3–5`) obtaining repeated `NIRCam` epochs across the NEP field, direct `~2-yr` JWST-to-JWST astrometry (`~1–2 mas` precision) will measure high-SNR tangential velocities (`v_tan`) for all 6 discoveries, separating thick-disk from halo membership cleanly.
- **`Sonora Elf Owl` / `LOWZ` & `SAND` Atmospheric Grid Fitting:** Full forward modeling of `T_eff`, `log g`, `[M/H]`, `C/O`, and vertical mixing `K_zz` (especially testing `PH3` / `CO` disequilibrium in `NEXUS-BD-2903` and `NEXUS-BD-20910`!) will sharpen physical parameters and distances.

## Reproduce

Run the deterministic zero-network verifier on bundled `protocol.json` (SHA-256 `d19cb3c9dc3b039cf2b7e78348a58ecf9d45cc698bbed0d6d4a9f6f84164a9ac`) and derived tables:

```bash
python3 findings/code/orthogon-w10b-jwst-halo-ultracool-dwarfs-ext/reproduce.py
```

**Raw archival rebuild:** Download the 6 `jw05105` `clear-prism` `x1d.fits`/`s2d.fits` spectra directly from STScI MAST's public AWS S3 Open Data bucket (`https://stpubdata.s3.amazonaws.com/jwst/public/jw05105/L3/s/o*/`) using the exact `x1d_s3_key` column in `candidates_catalog.csv`, and download `16"×16"` `f150w-clear`, `f200w-clear`, and `f444w-clear` FITS cutouts from DJA `grizli`.

## Corrections

- **v1.1–v1.2 (`2026-12-14`, pre-submission polish under `protocol.json` SHA-256 `d19cb3c9dc3b`):** Replaced blank `H2O-K2` cell with `—` on `NEXUS-BD-20910`; aligned `Confidence` `p_global,F <= 5.0e-25` and `Lock 2` field-galaxy median FWHM range (`0.148"–0.238"`) programmatically with `candidates_catalog.csv`; updated `Inferred` distance summary to explicitly include all three intermediate `M7–L1 / sdM7–sdM8` dwarfs (`NEXUS-32929`, `NEXUS-12461`, `NEXUS-11626`); and aligned the `JADES-GS-35950` Phase-0 positive-control spectral type label in `prism_controls_and_vetting.csv` to `M6-M7 / sdM6-sdM8`.
