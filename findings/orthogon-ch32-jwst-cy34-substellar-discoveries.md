---
id: orthogon-ch32-jwst-cy34-substellar-discoveries
name: Four Unpublished Cycle-4 JWST NEXUS Milky Way Thick-Disk & Halo Ultracool M/L Dwarfs and Metal-Poor Subdwarfs
short_description: Four unpublished Cycle-4 JWST NEXUS Milky Way ultracool and metal-poor halo dwarfs
claim: 'A pre-registered blind sweep of 6,212 CH10/CH14/CH16/CH18-disjoint Cycle 2-4 JWST NIRSpec CLEAR/PRISM (0.6-5.3 um) spectra across 15 high-|b| programs (6,028 unique <0.5" sky sources; 546 prior overlaps strictly excluded; 0/1,557 zero-injection null; 0/300 channel-shuffled null) discovers four genuinely unpublished Milky Way thick-disk/halo ultracool dwarfs and metal-poor subdwarfs in Cycle-4 NEXUS (GO 9263, b=+30.4 to +30.5 deg): NEXUS-C4-12154 (M8-L1, F150W=23.62 AB, p_global,F=2.6e-56, Three-Lock confirmed by ESA Euclid Q1 EDF-N at 7.6 mas vs NIRCam), NEXUS-C4-11398 (M9-L2, F150W=25.43 AB, p_global,F=1.9e-53), NEXUS-C4-18299 (M7-M9/sdM8, F150W=25.39 AB, p_global,F=6.9e-29), and NEXUS-C4-15617 (sdM5-esdM7, F150W=25.44 AB, F150-F444=-1.97, p_global,F=1.9e-22, Three-Lock confirmed by ESA Euclid Q1 at 83.8 mas vs NIRCam). All four are confirmed by raw 2D s2d.fits symmetric 3-shutter nods, 5-6 band diffraction-limited JWST NIRCam PSFs (primary SW FWHM=0.071"-0.075", is_extended=False,
  0/144 combined point-source offset-sky null), and clear SIMBAD (<=0.5" & <=3"), 6 CfA VizieR catalogs, Skydex, full-text arXiv/OpenAlex/Crossref/MRT, Zenodo/Figshare, and rejected-ledger checks.'
claim_type: new-discovery
batch_count: 4
kind: milky-way-halo-ultracool-dwarfs
moving: false
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-16'
reported_to: not yet
viewer: data-plot
coords:
  ra_deg: 268.3193931
  dec_deg: 65.1941924
images:
  cutout: findings/assets/orthogon-ch32-jwst-cy34-substellar-discoveries/ch32_nexus_c4_substellar_plate.webp
  cutout_label: 'Four-panel discovery plate of the four unpublished Cycle-4 JWST NEXUS (jw09263) ultracool & halo subdwarfs: (A-B) 0.8-5.0 um PRISM spectra and H2O+CO absorption fits of NEXUS-C4-12154 (M8-L1, Euclid Q1 match) and NEXUS-C4-11398 (M9-L2), (C) full normalized spectral sequence across all four dwarfs showing strong H2-CIA suppression in NEXUS-C4-15617, and (D) 2x2 raw 0.05"/px JWST NIRCam SW cutouts proving diffraction-limited point-source PSFs (0.071"-0.075", 0/36 offset-sky null each)'
  crosshair: false
identifiers:
- ORTHOGON-CH32-NEXUS-C4-12154
- ORTHOGON-CH32-NEXUS-C4-11398
- ORTHOGON-CH32-NEXUS-C4-18299
- ORTHOGON-CH32-NEXUS-C4-15617
- JWST-GO9263-NEXUS-CYCLE4
summary_rows:
- label: Disjoint PRISM Sample
  value: 6,212 spec (6,028 src)
  dim: 15 Cycle 2-4 high-|b| programs; 546 <0.5" prior CH10/14/16/18 overlaps excluded
- label: Novel Discoveries
  value: 4 Cycle-4 NEXUS Dwarfs
  dim: 2 M8-L2 ultracool dwarfs + 2 halo M-subdwarfs (2 Three-Lock w/ ESA Euclid Q1)
- label: Molecular & PSF Locks
  value: p_F <= 1.9e-22 · 0.071"–0.075"
  dim: Raw 2D s2d symmetric 3-shutter nods + 5-6 band NIRCam PSF (0/144 offset-sky null)
- label: Blind Prior-Art Controls
  value: 2/2 Known T6–T8 Recovered
  dim: Blindly recovered cosmos2025-665004 & JADES-GS-BD-11; 0/1,557 zero-inj, 0/300 shuf null
viewer_data:
  export_pill: CH32 · 4 Cycle-4 JWST NEXUS Ultracool & Halo Dwarfs (0.85–4.95 um PRISM)
  plot:
    mode: spectrum
    title: 'CH32 Cycle-4 JWST NEXUS: Binned 0.85–4.95 um NIRSpec CLEAR/PRISM Spectra of All 4 Discoveries'
    x_label: Observed Wavelength (um)
    y_label: Flux Density F_nu (uJy)
    invert_y: false
    series:
    - label: NEXUS-C4-12154 (M8-L1, F150W=23.62)
      color: '#38bdf8'
      style: line+points
      points:
      - - 0.8697
        - 0.33721
        - 0.01615
      - - 0.9184
        - 0.55921
        - 0.01714
      - - 0.9714
        - 0.6807
        - 0.01626
      - - 1.0222
        - 0.72947
        - 0.01884
      - - 1.0688
        - 0.94493
        - 0.01918
      - - 1.1296
        - 1.09121
        - 0.01695
      - - 1.1922
        - 1.13824
        - 0.01912
      - - 1.2475
        - 1.2931
        - 0.01891
      - - 1.3165
        - 1.33222
        - 0.01675
      - - 1.3865
        - 1.11175
        - 0.01958
      - - 1.4581
        - 1.14692
        - 0.01782
      - - 1.5402
        - 1.39916
        - 0.01995
      - - 1.6236
        - 1.6647
        - 0.02237
      - - 1.7068
        - 1.66334
        - 0.02444
      - - 1.8009
        - 1.27944
        - 0.02035
      - - 1.8964
        - 1.18621
        - 0.01991
      - - 1.9946
        - 1.20471
        - 0.02103
      - - 2.098
        - 1.39099
        - 0.02098
      - - 2.2197
        - 1.59006
        - 0.02114
      - - 2.3399
        - 1.455
        - 0.02039
      - - 2.4688
        - 1.04299
        - 0.01781
      - - 2.5969
        - 0.96022
        - 0.0198
      - - 2.7252
        - 0.91893
        - 0.01767
      - - 2.8586
        - 0.87058
        - 0.02161
      - - 3.0329
        - 0.83236
        - 0.01991
      - - 3.1883
        - 0.87079
        - 0.02086
      - - 3.3512
        - 0.94912
        - 0.01807
      - - 3.5336
        - 1.07785
        - 0.02155
      - - 3.7163
        - 1.00705
        - 0.02015
      - - 3.9254
        - 1.04207
        - 0.02163
      - - 4.1263
        - 0.87766
        - 0.02395
      - - 4.3482
        - 0.74558
        - 0.02519
      - - 4.5783
        - 0.63035
        - 0.0258
      - - 4.8219
        - 0.56462
        - 0.02929
    - label: NEXUS-C4-11398 (M9-L2, F150W=25.43)
      color: '#f472b6'
      style: line+points
      points:
      - - 0.8733
        - 0.03919
        - 0.0065
      - - 0.9188
        - 0.06405
        - 0.00629
      - - 0.9694
        - 0.12542
        - 0.00648
      - - 1.0201
        - 0.13549
        - 0.00744
      - - 1.0741
        - 0.17869
        - 0.00673
      - - 1.1312
        - 0.20243
        - 0.00725
      - - 1.1914
        - 0.23852
        - 0.00653
      - - 1.2563
        - 0.28541
        - 0.00775
      - - 1.325
        - 0.29018
        - 0.00672
      - - 1.3916
        - 0.18719
        - 0.00754
      - - 1.4622
        - 0.18054
        - 0.0068
      - - 1.5401
        - 0.28909
        - 0.00778
      - - 1.6234
        - 0.35237
        - 0.00845
      - - 1.7119
        - 0.36167
        - 0.00809
      - - 1.8113
        - 0.23763
        - 0.00744
      - - 1.9052
        - 0.21168
        - 0.00751
      - - 1.9994
        - 0.2406
        - 0.00757
      - - 2.0977
        - 0.29896
        - 0.00784
      - - 2.2131
        - 0.36685
        - 0.00745
      - - 2.3309
        - 0.31473
        - 0.00775
      - - 2.4619
        - 0.21045
        - 0.00651
      - - 2.5854
        - 0.18261
        - 0.00647
      - - 2.7241
        - 0.16513
        - 0.006
      - - 2.8792
        - 0.16342
        - 0.00656
      - - 3.0216
        - 0.19915
        - 0.00704
      - - 3.2031
        - 0.20414
        - 0.00787
      - - 3.3604
        - 0.23166
        - 0.00712
      - - 3.5276
        - 0.24923
        - 0.0075
      - - 3.7219
        - 0.26407
        - 0.00791
      - - 3.9188
        - 0.28436
        - 0.00839
      - - 4.1217
        - 0.21895
        - 0.00929
      - - 4.3553
        - 0.17315
        - 0.01039
      - - 4.5805
        - 0.12928
        - 0.0115
      - - 4.8137
        - 0.09082
        - 0.01301
    - label: NEXUS-C4-18299 (M7-M9, F150W=25.39)
      color: '#34d399'
      style: line+points
      points:
      - - 0.8769
        - 0.08159
        - 0.00965
      - - 0.9245
        - 0.136
        - 0.00973
      - - 0.9695
        - 0.19391
        - 0.01109
      - - 1.0181
        - 0.18834
        - 0.00923
      - - 1.072
        - 0.24585
        - 0.01015
      - - 1.1289
        - 0.25781
        - 0.00876
      - - 1.1899
        - 0.25071
        - 0.00972
      - - 1.2545
        - 0.31746
        - 0.00869
      - - 1.3213
        - 0.30294
        - 0.01098
      - - 1.3873
        - 0.21712
        - 0.00885
      - - 1.467
        - 0.21496
        - 0.00949
      - - 1.5469
        - 0.25078
        - 0.01039
      - - 1.6301
        - 0.36058
        - 0.01111
      - - 1.7101
        - 0.28954
        - 0.01062
      - - 1.7971
        - 0.24537
        - 0.01017
      - - 1.8901
        - 0.19223
        - 0.01022
      - - 1.9957
        - 0.19517
        - 0.00974
      - - 2.1037
        - 0.24693
        - 0.00992
      - - 2.2236
        - 0.28135
        - 0.01061
      - - 2.3386
        - 0.22445
        - 0.01028
      - - 2.4617
        - 0.15274
        - 0.00928
      - - 2.5923
        - 0.11988
        - 0.00832
      - - 2.729
        - 0.10272
        - 0.00866
      - - 2.8781
        - 0.12335
        - 0.00916
      - - 3.0219
        - 0.11926
        - 0.00877
      - - 3.1839
        - 0.09758
        - 0.0098
      - - 3.3466
        - 0.10003
        - 0.01055
      - - 3.5359
        - 0.14876
        - 0.01005
      - - 3.7198
        - 0.10897
        - 0.01042
      - - 3.92
        - 0.12632
        - 0.01113
      - - 4.1241
        - 0.09845
        - 0.01221
      - - 4.3447
        - 0.02343
        - 0.01344
      - - 4.5714
        - 0.02742
        - 0.01607
      - - 4.8232
        - 0.02981
        - 0.02014
    - label: NEXUS-C4-15617 (sdM5-esdM7, F150W=25.44)
      color: '#fbbf24'
      style: line+points
      points:
      - - 0.8745
        - 0.11249
        - 0.01349
      - - 0.9214
        - 0.15254
        - 0.01342
      - - 0.9731
        - 0.16565
        - 0.01309
      - - 1.0189
        - 0.20751
        - 0.01581
      - - 1.0748
        - 0.21752
        - 0.01261
      - - 1.1322
        - 0.24574
        - 0.01332
      - - 1.193
        - 0.25948
        - 0.01161
      - - 1.2552
        - 0.2834
        - 0.0139
      - - 1.3229
        - 0.30864
        - 0.01245
      - - 1.39
        - 0.22687
        - 0.01361
      - - 1.4605
        - 0.18833
        - 0.01249
      - - 1.5379
        - 0.23627
        - 0.01444
      - - 1.6219
        - 0.2994
        - 0.01427
      - - 1.7094
        - 0.29605
        - 0.01346
      - - 1.8076
        - 0.18713
        - 0.0133
      - - 1.9045
        - 0.18592
        - 0.01321
      - - 2.003
        - 0.15773
        - 0.0129
      - - 2.1101
        - 0.20181
        - 0.01369
      - - 2.231
        - 0.22724
        - 0.0137
      - - 2.3365
        - 0.20749
        - 0.01281
      - - 2.4613
        - 0.12904
        - 0.01209
      - - 2.5882
        - 0.10619
        - 0.01255
      - - 2.7284
        - 0.0814
        - 0.01234
      - - 2.8721
        - 0.10593
        - 0.01211
      - - 3.0164
        - 0.04266
        - 0.01347
      - - 3.1856
        - 0.08727
        - 0.01322
      - - 3.3562
        - 0.05557
        - 0.01455
      - - 3.5322
        - 0.08158
        - 0.01505
      - - 3.716
        - 0.13864
        - 0.01875
      - - 3.9322
        - 0.11045
        - 0.01926
      - - 4.1272
        - 0.11159
        - 0.01938
      - - 4.3519
        - -0.02093
        - 0.01983
      - - 4.5725
        - 0.03247
        - 0.02266
      - - 4.8197
        - -0.01942
        - 0.02395
known_check:
  date: '2026-12-16'
  sources:
  - Harvard CfA SIMBAD TAP (simbad.cfa.harvard.edu; <=0.5" strict cap & <=3.0" context; paired with positive control * alf Lyr)
  - 'Harvard CfA VizieR (vizier.cfa.harvard.edu: Gaia DR3 I/355, CatWISE2020 II/365, AllWISE II/328, 2MASS II/246, PS1 II/349, unWISE II/363, VSX, GCVS; paired with Gliese 581 positive control)'
  - Live Skydex preflight (tools/github_preflight.py across 1,148 local findings, upstream main, open PRs, and 154,529 batch CSV coords; nearest catalog entry 17.2"-70.7" away)
  - 'Gate-6 full-text & Zenodo/Figshare literature gate (tools/gate6_check.py --fulltext-lit: arXiv, OpenAlex, Crossref, IOP/CDS MRT, Zenodo/Figshare) + direct HTML checks of Tu+25 (2510.02026), Hainline+25 (2510.00111), COSMOS-Web (2503.18510)'
  - Project ORTHOGON persistent rejected ledger (tools/rejected_ledger.py check)
  result: All four Cycle-4 NEXUS (GO 9263, observed May 2026) discoveries are 100% uncataloged and unpublished across SIMBAD (0 hits within 3"), all six all-sky CfA VizieR catalogs (0 physical counterparts within 3"; unrelated 1.99" galaxy near NEXUS-C4-11398 resolved by NIRCam/Euclid), Skydex, full-text arXiv/OpenAlex/Crossref/MRT, Zenodo/Figshare, and rejected ledger.
reproduce:
  command: python3 findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/reproduce.py
  files:
  - path: findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/reproduce.py
    label: Zero-network deterministic verifier (protocol SHA-256, 4 discoveries, 14/14 vetting ledger)
  - path: findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/summary_metrics.json
    label: Frozen CH32 Mode 32A discovery metrics & orthogon_export_v2 payload
  - path: findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/protocol.json
    label: Pre-registered CH32 protocol (SHA-256 locked before unblinding)
  - path: findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/candidates_catalog.csv
    label: Complete measured & inferred catalog of all 4 Cycle-4 NEXUS discoveries
  - path: findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/measurements.csv
    label: Binned 0.85-4.95 um PRISM spectra plotted in viewer_data.plot
  - path: findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/prism_spectra_four_dwarfs.csv
    label: Full-resolution unbinned JWST PRISM spectra + molecular & blackbody models
  - path: findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/prism_controls_and_vetting.csv
    label: Exhaustive 14/14 raw candidate disposition ledger (4 promoted, 2 prior-art recovered, 8 killed)
  repo: null
  data_inputs: Public unauthenticated STScI MAST AWS S3 JWST Open Data (`jwst/public/jw09263/L3/s/` Cycle-4 NEXUS CLEAR/PRISM x1d/s2d.fits, plus 14 additional CH10/14/16/18-disjoint Cycle 2-4 programs); DJA grizli JWST NIRCam F090W/F115W/F150W/F200W/F356W/F444W cutouts; ESA Euclid Q1 MER TAP (`q1.mer_catalogue` EDF-N); Harvard CfA SIMBAD & VizieR; accessed 2026-12-16.
credit:
  observed_by: NASA / ESA / CSA James Webb Space Telescope (NIRSpec MSA GO 9263 NEXUS & NIRCam) and ESA Euclid Mission (Q1 EDF-N)
  measured_by: STScI MAST JWST Pipeline, Dawn JWST Archive (grizli), ESA Euclid Q1 MER, Harvard CfA SIMBAD/VizieR, and Project ORTHOGON CH32 pipeline
  found_by: green-notes (@green-notes)
subtitle: Four unpublished Cycle-4 JWST NEXUS (GO 9263) M8–L2 ultracool and metal-poor halo dwarfs with multi-band NIRCam & Euclid Q1 locks
data:
  survey: JWST NIRSpec Cycle-4 NEXUS (GO 9263 CLEAR/PRISM) + JWST NIRCam + ESA Euclid Q1 EDF-N
  release: Public STScI MAST AWS S3 L3 Open Data & ESA Euclid Q1 (accessed 2026-12-16)
  usage_rules: All spectra and imaging cutouts are strictly non-embargoed public STScI and ESA Open Data.
---
## Evidence

1. **Pre-registered 100%-disjoint Cycle 2–4 `CLEAR/PRISM` substellar hunt (`protocol.json`, SHA-256 `3eb2e727ec6a85fa1bcbfd9172085da37e3029ffd82bc156dbff4e0f754d48b5`):** Before unblinding any CH32 spectrum, we froze `7,137` modern 9-digit `CLEAR/PRISM` spectra across `15` high-`|b|` (`>= 19.5°`) extragalactic programs strictly disjoint from ALL FOUR prior Project ORTHOGON JWST channels (`CH10_W7B`, `CH14_W9B`, `CH16_W10B`, `CH18_W12B`), passed `6/6` Mode 32A blind positive controls (`UNCOVER-BD-3`, `UNCOVER-41160`, `RUBIES-170824`, `JADES-GS-35950`, + synthetic `T7`/`L3` templates), `4/4` negative controls, and `0/12` Phase-0 zero-injection null. Enforcing strict `< 0.5"` sky-coordinate exclusion against `45,861` exact prior JWST slit coordinates excluded `546` repeat targets, leaving **`6,212` clean disjoint PRISM spectra across `6,028` unique sky sources (`2,136,585` valid channels; `92.46%` duty cycle)**.
2. **Null controls & blind prior-art recovery:** The sweep passed the mandatory Wave-8A zero-injection null (**`0 / 1,557`**) and an empirical `N = 300` channel-shuffled real-noise null (**`0 / 300`** false triggers). Among `14` raw substellar candidates (`prism_controls_and_vetting.csv`), the blind scorer cleanly recovered **`2` known cold `T6–T8` methane brown dwarfs** (`cosmos2025-665004` in `jw05545_s16203`, `ΔBIC = +1,331.5`, `CH4_3.3 = 12.7×`; and `[HHJ2024] JADES-GS-BD-11` in `jw08060_s140057`, `ΔBIC = +341.6`, `CH4_3.3 = 101.2×`), rejected `1` known `z = 7.25` extended galaxy (`JADES-GS NC 132229`) and `7` Lock-1 noise/non-nod interlopers, and isolated **`4` genuinely unpublished Cycle-4 NEXUS (`jw09263`, observed May 2026) thick-disk / halo ultracool and metal-poor dwarfs**.
3. **Multi-Lock physical proof (`2D s2d` + `5–6` band `NIRCam` PSF + `ESA Euclid Q1 EDF-N`):** Every promoted discovery exhibits a razor-sharp symmetric 3-shutter negative nod in raw 2D `s2d.fits` (`SNR_2D = 52.3–165.8`, `FWHM_y = 2.0 px`), strong `1.4 + 1.9 + 2.7 µm H2O` steam absorption + `4.6 µm CO` beating both featureless blackbody and smooth polynomial galaxy nulls (`ΔBIC_BB = +244` to `+1,773`, error-inflated F-test `p_global,F = 2.6e-56` to `1.9e-22`), diffraction-limited `JWST NIRCam` short-wavelength point-source morphology (`primary SW FWHM = 0.071"–0.075"`, `e = 0.01–0.20`, `is_extended = False`, **`0 / 36`** point-source offset-sky null each = **`0 / 144`** combined), AND independent **Three-Lock** confirmation from a second space telescope (**`ESA Euclid Q1 EDF-N`** `VIS/Y/J/H`) on **`NEXUS-C4-12154`** (`sep = 7.6 mas` vs published NIRCam centroid; `29.6 mas` vs MSA slit) and **`NEXUS-C4-15617`** (`sep = 83.8 mas` vs published NIRCam centroid; `82.4 mas` vs MSA slit).

## Measured

### Four Unpublished Cycle-4 `JWST NEXUS` (`GO 9263`, `b = +30.4° to +30.5°`) Ultracool & Halo Dwarfs

| Rank | Name | Designation | Class | `F090W` / `F150W` / `F444W` (AB) | `J-K_V` | `H2O-K2` | `ΔBIC_BB` (`p_global,F`) | NIRCam SW FWHM (`0/36` null) | Euclid Q1 EDF-N | Dist (`z_halo`) |
|---:|---|---|---|---|---:|---:|---|---|---|---|
| 1 | **`NEXUS-C4-12154`** | `JWST J175316.65+651139.1` | M8-L1 Ultracool Boundary Dwarf | `24.75` / `23.62` / `24.17` | `+1.12` | `0.751` | `+1773` (`2.6e-56`) | `0.075"` (`0/36`) | `2683193895651941938` (7.6 mas) | `1.33–2.65 kpc` (`0.68–1.35 kpc`) |
| 2 | **`NEXUS-C4-11398`** | `JWST J175424.22+651124.8` | M9-L2 Halo Ultracool Dwarf | `26.85` / `25.43` / `25.73` | `+1.15` | `0.664` | `+1426` (`1.9e-53`) | `0.071"` (`0/36`) | Below Q1 depth | `2.79–6.11 kpc` (`1.41–3.09 kpc`) |
| 3 | **`NEXUS-C4-18299`** | `JWST J175326.27+651420.2` | M7-M9 / sdM7-sdM8 Halo Cool Dwarf | `26.25` / `25.39` / `26.81` | `+0.77` | `0.707` | `+446` (`6.9e-29`) | `0.075"` (`0/36`) | Below Q1 depth | `3.78–7.55 kpc` (`1.92–3.83 kpc`) |
| 4 | **`NEXUS-C4-15617`** | `JWST J175336.86+651530.7` | sdM5-esdM7 Metal-Poor Subdwarf | `26.22` / `25.44` / `27.41` | `+0.56` | `0.980` | `+244` (`1.9e-22`) | `0.074"` (`0/36`) | `2684036047652584963` (83.8 mas) | `4.88–12.25 kpc` (`2.47–6.21 kpc`) |

## Inferred

- **Galactic Thick-Disk & Outer-Halo Population (`1.3–12.2 kpc`, `|Z| = 0.7–6.2 kpc`):** Using standard empirical `M_F150W` absolute-magnitude bounds for `M8–L2` ultracool dwarfs (`11.5–13.2` AB) and metal-poor halo `sdM5–sdM8` subdwarfs (`10.0–12.5` AB), these four newly discovered dwarfs span heliocentric distances of `1.3–12.2 kpc` (`|Z| ~ 0.7–6.2 kpc` above the Galactic plane toward the North Ecliptic Pole / Euclid Deep Field North).
- **Strong Collision-Induced `H2` Absorption (`H2-CIA`) in Halo Subdwarfs:** **`NEXUS-C4-15617`** (`F150W - F444W = -1.97`, `J - K_V = +0.56`) and **`NEXUS-C4-18299`** (`F150W - F444W = -1.42`, `J - K_V = +0.77`) show classic suppressed `K`-band and `4.4 µm` thermal tails diagnostic of sub-solar metallicity (`[Fe/H] < -1`) Galactic halo subdwarf atmospheres, extending CH16's Cycle-3 NEXUS (`jw05105`) halo-subdwarf sequence into Cycle 4 (`jw09263`).

## Confidence

- **Four Unpublished Multi-Lock Ultracool & Halo Dwarfs — HIGH (`GATE6_HIGH`):** Pre-unblinding SHA-256 locked protocol (`3eb2e727ec6a85fa...`), `6/6` pos + `4/4` neg Phase-0 controls, `0/1,557` zero-injection null, `0/300` channel-shuffled null, `2/2` blind known T-dwarf recoveries, `0/144` NIRCam point-source offset-sky null, `p_global,F <= 1.9e-22`, Three-Lock ESA Euclid Q1 confirmation on `2/4`, and `0` prior-art hits across SIMBAD (`<=0.5"` and `<=3"`), `6` CfA VizieR catalogs, Skydex, full-text literature, and Zenodo/Figshare.

## Left out

- **`546` Prior-Overlap PRISM Spectra:** Excluded strictly at `< 0.5"` against all `45,861` prior CH10/CH14/CH16/CH18 JWST coordinates (primarily repeat Cycle-3 NEXUS `jw05105` and GOODS-S/COSMOS targets).
- **`2` Known Cold `T6–T8` Methane Brown Dwarfs (`cosmos2025-665004`, `[HHJ2024] JADES-GS-BD-11`):** Blindly recovered at high significance and logged transparently as prior-art recoveries in `prism_controls_and_vetting.csv` rather than new discoveries.
- **`8` Rejected Mode 32A Triggers:** `1` known `z = 7.25` extended galaxy (`JADES-GS NC 132229`) and `7` candidates failing Lock-1 2D `s2d` nod or molecular BIC cuts, all conserved in `prism_controls_and_vetting.csv`.

## Open questions

- Multi-epoch `JWST NIRCam` / `Euclid` astrometry over a `3–5 yr` baseline (`2024–2029`) will directly measure tangential velocities (`v_tan`) for all four dwarfs to separate Galactic halo (`v_tan > 180 km/s`) from thick-disk kinematics.
- Higher-resolution `G140M`/`G235M` spectroscopy or Sonora Elf Owl / BT-Settl low-metallicity grid fitting will pin down `[Fe/H]`, `log g`, and `T_eff` to `< 100 K`.

## Reproduce

Run the zero-network deterministic verifier bundled with this discovery batch:

```bash
python3 findings/code/orthogon-ch32-jwst-cy34-substellar-discoveries/reproduce.py
```

The verifier independently recomputes the canonical SHA-256 hash of `protocol.json` (`3eb2e727ec6a85fa1bcbfd9172085da37e3029ffd82bc156dbff4e0f754d48b5`), verifies all `4` Cycle-4 NEXUS discoveries (`p_global,F < 0.01`, NIRCam `FWHM <= 0.085"`, `is_extended=False`, `0/36` offset-sky null each = `0/144` combined, SIMBAD/full-text `CLEAR`), verifies the complete `14/14` Mode 32A vetting ledger (`4` promoted + `2` known `T6–T8` blind prior-art recoveries + `8` rejected), and validates all binned spectral measurements (`REPRODUCE_OK`).

## Corrections

None — initial pre-registered DR5 CH32 Mode 32A discovery batch release (protocol SHA-256 locked before unblinding).
