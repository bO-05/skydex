---
id: tic-92016178-eclipses
name: TIC 92016178
short_description: A carbon star’s position shows repeating dips near a known binary’s 390-day period
claim: Recurring dips at the position of a cataloged carbon star may trace eclipses of a known Gaia binary, although its nominal
  inclination misses both events for the modeled radii.
claim_type: link
kind: eclipsing-binary-candidate
moving: false
discoverer: Ethan Herron (@ethanherron)
discovered_date: '2026-12-14'
viewer: data-plot
images:
  cutout: findings/assets/tic-92016178-eclipses/eclipse.webp
  cutout_label: ZTF g · 2019 Jan 10 · deep event
  cutouts:
  - src: findings/assets/tic-92016178-eclipses/baseline.webp
    label: ZTF g · 2019 Jan 04 · baseline
  - src: findings/assets/tic-92016178-eclipses/eclipse.webp
    label: ZTF g · 2019 Jan 10 · deep event
  crosshair: true
  fov_arcsec: 52
  scale_label: 52″ field
coords:
  ra_deg: 89.0818245627
  dec_deg: 16.2238626291
identifiers:
- Gaia DR4 3349597307133551744
- TIC 92016178
- Gaia DR3 3349597307133551744
- 2MASS J05561963+1613259
- LAMOST J055619.63+161325.8
- AllWISE J055619.64+161325.9
summary_rows:
- label: Recurrence
  value: ~390 days
- label: TESS central loss
  value: 15.2%
- label: Deep event
  value: 0.32 mag
  dim: ZTF g
- label: Eclipse spacing
  value: ~64 days
  dim: if paired
viewer_data:
  plot:
    mode: timeseries
    x_label: Time (BTJD)
    y_label: Relative TESS flux
    y_ref: 1
    series:
    - label: TESS S33 · 0.1-day medians
      points:
      - - 2203.051040981869
        - 0.9999979816767114
      - - 2203.1517359358913
        - 0.9991664918442524
      - - 2203.248958621712
        - 0.9982084412691075
      - - 2203.349653516049
        - 0.9982888180259539
      - - 2203.4503483804765
        - 0.9983986385578344
      - - 2203.551043215703
        - 1.000235194025573
      - - 2203.655210255021
        - 1.00002303263047
      - - 2203.745488331154
        - 1.000669489707323
      - - 2203.849655313213
        - 0.999093891568312
      - - 2203.95382226486
        - 0.9990875991486475
      - - 2204.051044726089
        - 0.9996117695791903
      - - 2204.151739389955
        - 0.9998882205072807
      - - 2204.2489617983947
        - 1.00074090273427
      - - 2204.349656408271
        - 1.000601697789805
      - - 2204.4503509909046
        - 1.0005610345117844
      - - 2204.554517772255
        - 1.000447533508025
      - - 2204.655212299771
        - 0.999674218876238
      - - 2204.748962353525
        - 0.9997656370487222
      - - 2204.849656829639
        - 1.000504580822153
      - - 2204.9503512793644
        - 1.0011578052182681
      - - 2205.051045703172
        - 1.000879395329339
      - - 2205.151740100124
        - 0.9996732690770433
      - - 2205.252434471814
        - 0.9997890258538903
      - - 2205.349656598554
        - 0.999870946034428
      - - 2205.4503509189544
        - 1.0001092862698335
      - - 2205.551045214031
        - 0.9996952331834194
      - - 2205.655211698578
        - 1.00098909713632
      - - 2205.7489615118902
        - 0.9996850822045267
      - - 2205.849655730915
        - 0.9999504917169794
      - - 2205.946877711461
        - 0.9988011159665637
      - - 2206.051044093543
        - 0.9993991332844899
      - - 2206.151738236581
        - 0.9992182559003604
      - - 2206.252432355264
        - 0.9966060113028479
      - - 2206.349654238581
        - 0.993087717636097
      - - 2206.4503483076696
        - 0.9880281670074664
      - - 2206.551042352204
        - 0.9825850755915497
      - - 2206.6517363712164
        - 0.9758479421353836
      - - 2206.748958159722
        - 0.9695484880205983
      - - 2206.849652130247
        - 0.9629494019411283
      - - 2206.9503460761
        - 0.956273649257916
      - - 2207.051039997619
        - 0.9460733104882882
      - - 2207.1517338938347
        - 0.9372161361860076
      - - 2207.248955563955
        - 0.9288613759764678
      - - 2207.349649412045
        - 0.9194578593686946
      - - 2207.4503432356155
        - 0.9127507336308341
      - - 2207.551037034998
        - 0.9029781903547179
      - - 2207.6517308092034
        - 0.8957115141663143
      - - 2207.74548016362
        - 0.8881132986965312
      - - 2207.849646087902
        - 0.880580144471581
      - - 2207.9503397897442
        - 0.8713799442539107
      - - 2208.051033467459
        - 0.8648514698083175
      - - 2208.1517271200505
        - 0.8612343970253239
      - - 2208.245476361269
        - 0.8574408990419257
      - - 2208.349642159796
        - 0.8552944122244855
      - - 2208.446863548013
        - 0.8541205791448079
      - - 2208.551029296223
        - 0.8514516434078653
      - - 2208.651722827217
        - 0.8500618200550812
      - - 2208.7489441448056
        - 0.8484950966022953
      - - 2208.849637627831
        - 0.8479933058152762
      - - 2208.950331086351
        - 0.8475087004574351
      - - 2209.051024520651
        - 0.8472309732366771
      - - 2209.1517179296916
        - 0.8468600766511696
      - - 2209.248939129427
        - 0.8476381996413795
      - - 2209.349632490253
        - 0.8486391692676324
      - - 2209.450325826425
        - 0.8488934483207728
      - - 2209.55101913821
        - 0.8506552367831584
      - - 2209.6517124245493
        - 0.8500550824170442
      - - 2209.7489335056225
        - 0.8520370462052376
      - - 2209.849626743331
        - 0.8533852564808064
      - - 2209.9503199561454
        - 0.8552108002141322
      - - 2210.051013144319
        - 0.856431737397619
      - - 2210.1517063067586
        - 0.8622593194000165
      - - 2210.248927267927
        - 0.868146679389227
      - - 2210.34962038113
        - 0.874072001664998
      - - 2210.4503134690954
        - 0.8813293579488042
      - - 2210.551006532059
        - 0.8886399623499599
      - - 2210.6516995688853
        - 0.8967591426780039
      - - 2210.7489204083913
        - 0.9055901975024317
      - - 2210.849613395141
        - 0.9147204390731717
      - - 2210.950306356188
        - 0.9232388912376632
      - - 2211.050999291742
        - 0.9339852161380856
      - - 2211.1516922006213
        - 0.9413310224718927
      - - 2211.2489129160713
        - 0.9485286898125607
      - - 2211.349605773752
        - 0.9561756121722941
      - - 2211.450298605102
        - 0.9628910783343324
      - - 2211.550991410314
        - 0.9710679292822261
      - - 2211.651684188134
        - 0.9788923750476829
      - - 2211.74890477637
        - 0.9861460805408346
      - - 2211.849597501524
        - 0.990450036228903
      - - 2211.9502901995425
        - 0.9949540433723427
      - - 2212.050982870583
        - 0.9976479410193696
      - - 2212.1516755133234
        - 1.0006219403851415
      - - 2212.2488959702787
        - 1.003424797808528
      - - 2212.3495885585
        - 1.001844035136396
      - - 2212.450281118594
        - 1.002925203432147
      - - 2212.550973650701
        - 1.0034387479842
      - - 2212.6516661534397
        - 1.0019973683438814
      - - 2212.745414320288
        - 1.001383619976794
      - - 2212.853051073156
        - 1.0023972338048255
      - - 2212.953743489395
        - 1.001279498240081
      - - 2213.050963725706
        - 1.002725686238823
      - - 2213.1516560837426
        - 1.0021223263004266
reproduce:
  command: python3 findings/code/tic-92016178-eclipses/analyze.py
  files:
  - path: findings/code/tic-92016178-eclipses/orbit.py
    label: Gaia timing and velocities
  - path: findings/code/tic-92016178-eclipses/spectra.py
    label: Verify LAMOST shifts
  - path: findings/code/tic-92016178-eclipses/geometry.csv
    label: Illustrative eclipse fits
  - path: findings/code/tic-92016178-eclipses/windows.csv
    label: Spectral shifts
  - path: findings/code/tic-92016178-eclipses/gaia.csv
    label: Gaia DR4 orbital elements
  - path: findings/code/tic-92016178-eclipses/analyze.py
    label: Run offline checks
  - path: findings/code/tic-92016178-eclipses/rebuild.py
    label: Rebuild from archive files
  - path: findings/code/tic-92016178-eclipses/methods.md
    label: Methods, credits and caveats
  - path: findings/code/tic-92016178-eclipses/inputs.csv
    label: Public inputs and SHA-256
  - path: findings/code/tic-92016178-eclipses/exposures.txt
    label: ZTF exposure selection
  - path: findings/code/tic-92016178-eclipses/ztf_nights.csv
    label: Nightly ZTF g offsets
  - path: findings/code/tic-92016178-eclipses/tess.csv
    label: Quality-zero relative TESS SAP
  - path: findings/code/tic-92016178-eclipses/resolved.csv
    label: Flux ratios from three-source fits
  data_inputs: ZTF g light curve and field 562 cutouts via IRSA, TESS QLP v01 Sectors 6 and 33 via MAST. Gaia DR4 orbit and
    LAMOST DR8 spectra. See inputs.csv and methods.md.
credit:
  observed_by: Zwicky Transient Facility, NASA TESS, ESA Gaia and LAMOST
  measured_by: Ethan Herron with OpenAI Codex using IRSA ZTF, MIT QLP, Gaia DR3 positions, Gaia DR4 orbit and LAMOST DR8 spectra
  found_by: Ethan Herron with OpenAI Codex. Prior carbon classification by Li et al. (2018).
data:
  survey: ZTF, TESS, Gaia and LAMOST
  release: IRSA public ZTF archive as retrieved 2026-12-14 plus MIT QLP v01, Gaia DR4 and LAMOST DR8
  usage_rules: Public archival data. Survey credits, input URLs and source publications accompany the analysis.
known_check:
  date: '2026-12-15'
  sources:
  - SkyDex
  - SIMBAD
  - Gaia DR3 and DR4 NSS
  - Gaia DR4 eclipsing binaries
  - ALeRCE
  - VSX via VizieR
  - Villanova TESS EB
  - ASAS-SN
  - ExoFOP
  - arXiv
  - OpenAlex
  - Zenodo
  result: Carbon classification and Gaia orbit already published. No matching eclipse association located. SkyDex batch tables
    checked December 15. Earlier catalog checks December 14. Priority open.
reported_to: not yet
---

## Evidence

**Which source fades?** In 59 ZTF g images I fitted TIC 92016178, a neighbor 6.7 arcseconds away and a comparison star 24.4 arcseconds away. In the two best sampled deep events, the target faded by 22.3% and 21.5% relative to the comparison star. The neighbor’s median change stayed within 1.8% across all five event windows. This favors the target over the resolved neighbor.

**Does the known binary explain the dips?** The roughly 390-day recurrence agrees with the [Gaia DR4 orbit](https://gea.esac.esa.int/archive/) of source 3349597307133551744. But the nominal inclination misses both eclipses for the illustrative stellar radii below. An orbit viewed closer to edge-on could produce them. The light curves cannot identify which component carries the carbon absorption.

[Li et al. (2018), Table 11](https://doi.org/10.3847/1538-4365/aaa415) already classified LAMOST J055619.63+161325.8 as a carbon star of unknown subtype. Gaia reports an astrometric and single-lined spectroscopic orbit with a period of 389.65 ± 1.09 days and eccentricity 0.603 ± 0.034. The proposed link is between those existing records and the repeating dimming.

I found the shallower dip in TESS Sector 33. Deeper events appear in three ZTF seasons, with only the wings sampled in one. I fitted a shared Moffat image profile to the three stars with a local sky estimate. The out-of-event scatter in target-to-comparison ratios was 1.0% and 0.8% in the two best sampled deep windows. This check reuses the discovery images. An unresolved blend remains possible.

The ZTF cutouts show the same 52-arcsecond field on January 4 and 10, 2019, with north up, east left and a common stretch. Seeing differs between exposures. Use the fitted flux ratios for comparison. The graph shows the shallower TESS event in 0.1-day bins.

## Measured

TESS Sector 33 simple aperture photometry gives a flux-weighted event center near BTJD 2209.14 and a median loss of 15.2% within half a day of that center. The archive's detrended series attenuates the feature. Sector 6 ends during a possible ingress. The last eight clean measurements are 1.32% below the local baseline. I treat this edge-of-sector evidence cautiously.

| ZTF HJD minus 2457000 | Observed g dimming (mag) | Predicted (mag) | ZTF single-visit error (mag) |
|---|---:|---:|---:|
| 2271.694 | 0.252 | 0.224 | 0.012 |
| 2273.640 | 0.320 | 0.315 | 0.012 |
| 2275.654 | 0.173 | 0.185 | 0.012 |

These are differences from the early median of the corresponding ZTF object ID. Visit errors exclude uncertainty in the baseline and model. The bands and sampling differ, so the two surveys' depths are not interchangeable.

## Inferred

A symmetric dip template fitted to ZTF nights before HJD 2459000 gives a 390.06-day recurrence. The three later measurements above differ from its predictions by at most 0.028 mag. Fitting all nights gives 390.07 days. This was a retrospective check within a 384–396 day search window selected after inspecting the data. The agreement is not a formal uncertainty or a blind prediction.

The next deep minimum follows the shallow TESS event by about 64 days, or 0.165 cycles. If those are opposite conjunctions of one nearly edge-on Keplerian binary, the minimum eccentricity is about 0.56. For an edge-on orbit the shortest possible phase interval is (arccos e − e√(1−e²))/π. The timing calculation ignores the sub-day HJD versus BTJD convention difference. It is unsuitable for precision eclipse timing.

## Does the Gaia orbit predict the dips?

I compared the published orbit with the observed dips without adjusting its period or phase. I already knew the photometry. Assuming an edge-on orbit, Gaia predicts the shallow event **0.47 days late** and the deep event **6.31 days early**.

| Event | Photometric center | Gaia at 90° | Gaia near 90°, central 68% |
|---|---:|---:|---:|
| TESS shallow | 2209.14 | 2209.61 | 2204.36–2214.23 |
| ZTF deep | 2273.47 | 2267.16 | 2259.49–2273.66 |

Dates are JD minus 2457000. ZTF uses a fitted center in HJD and TESS uses a flux-weighted center in BTJD. The Gaia intervals come from 18,705 of 200,000 correlated draws with inclination within 2° of edge-on. This selection assumes a favorable orientation. The observed 64.33-day gap lies near the upper end of the corresponding 50.40–64.36 day interval. The fixed edge-on prediction is 57.55 days.

**The nominal Gaia geometry misses both eclipses.** At Gaia’s inclination of 79.7° ± 10.5°, the projected center separations at closest approach are 0.098 and 0.135 times the relative semimajor axis. Ten illustrative light-curve fits give combined stellar radii of only 0.067–0.075 in those units. At 88° the disks could overlap at both events. The timing agreement therefore depends on geometry, and Gaia’s original astrometric input was flagged OrbitalPoorlyConstrained.

## A check using two spectra

The fixed Gaia orbit predicts 70.07 km/s on 2012 December 30 and 49.52 km/s on 2019 January 5, a change of **−20.55 km/s**. Seven wavelength windows in the same two LAMOST spectra give shifts from −25.11 to −13.13 km/s. They share data and their spread is not a statistical uncertainty. The catalog headers imply +48.42 km/s. The discrepancy remains unexplained. The measured shift supports the orbital interpretation but cannot establish which star produces the carbon absorption.

## Confidence

My assessment is strong evidence for repeating dimming and a plausible eccentric binary interpretation. For every integer subdivision of the fitted period from 2 through 80, at least one additional expected center lies within 0.75 day of a night within 0.055 mag of baseline. This assumes constant eclipse shape and depth. Alternating cycles, superposed variables and unresolved companions remain possible. The observations do not establish the component identities, the origin of the carbon or a third star.

## Left out

The public IRSA query returned 518 g records. I retained 459 with catflags zero and combined overlapping observations into 393 integer HJD bins. The spatial check used only field 562 within 13 days of five preselected epochs. I compared observations within three days with those more than four days away. Six transition exposures did not enter those contrasts. This is a localization test using the discovery data.

The attached TESS subset contains finite quality-zero SAP measurements from Sectors 6 and 33. These were selected for their timing and are not a complete coverage study. I excluded flagged points from the calculations. I did not use two discrepant LAMOST catalog velocities to infer a mass.

## Open questions

- Has anyone linked these dips to the Gaia orbit under another designation?
- Do the carbon-sensitive lines follow the eclipse period? Multi-epoch high-resolution spectra could distinguish a moving carbon-bearing component from a blend.
- Can an independent light curve reproduce both eclipse families and remove remaining period ambiguities?

## Reproduce

Run the attached Python script from the repository root. It uses the included derived series offline. The methods file includes separate checks for the photometry and LAMOST spectra, plus the Gaia archive query. The input manifest lists URLs and SHA-256 digests for the IRSA light curve, two QLP files and 59 science cutouts. This reproduces the candidate checks, not the preceding survey-wide selection.

I searched the SkyDex main snapshot and open PR titles and descriptions, including catalog IDs and nearby positions where available. I found no matching SkyDex entry. The nearest VSX entry in a 90 arcsec search was 28.69 arcsec away. Gaia DR4 vari_eclipsing_binary returned no row for this source ID. ALeRCE lists ZTF18acctqay within 0.4 arcsec. The SIMBAD eclipsing binary 28.8 arcsec away is a separate source. NED was unavailable. Supplementary tables and alternate names can be missed. This is a request for independent review with no claim of priority.

The photometry comes from [NASA TESS and MIT QLP](https://archive.stsci.edu/hlsp/qlp) and [ZTF at Palomar](https://www.ztf.caltech.edu/ztf-public-releases.html) via MAST and NASA/IPAC IRSA. Gaia DR3 positions and the DR4 orbit come from ESA and DPAC. Spectra come from the [LAMOST DR8 archive](https://www.lamost.org/dr8/). Ethan Herron directed this analysis using OpenAI Codex for code, measurements, checks and drafting.

## Corrections

None.
