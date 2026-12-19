---
id: eclipse-732-mecca-delta-t
name: 1 March 732 CE (SE#06517) Mecca Solar Eclipse
short_description: 8th-century Mecca legal records yield a conditional Earth-rotation check inside the 693–818
  CE eclipse gap
claim: Three 8th-century legal transmission lines across 14 OpenITI texts preserve an afternoon solar eclipse
  in Mecca on 1 March 732 CE (SE#06517), yielding a soft conditional bracket (+2,780/+3,250 to +4,640 s) while
  Table S15 (ΔT = +3,488 s) gives a non-total graze (m = 0.9975, 0 s totality) that explains witness silence on
  darkness.
claim_type: new discovery
kind: Historical solar eclipse ΔT constraint
uat:
- History of astronomy
- Solar eclipses
- Ephemerides
- Earth-moon system
moving: false
discoverer: Hassam Gani (@HassamGani), with Gemini (Google)
discovered_date: '2026-12-18'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- NASA SE#06517
- Saros 90
- 0281AbuZurcaDimashqi.Tarikh
summary_rows:
- label: Date (Julian / Hijri)
  value: 1 Mar 732 CE
  dim: Sat 28/29 Dhū al-Ḥijja 113 AH
- label: Table S15 nominal
  value: m = 0.9975 (0 s)
  dim: 99.90% obsc. at ΔT = +3,488 s
- label: Conditional ΔT bracket
  value: +2,780 to +4,640 s
  dim: +3,250 s at +1° horizon margin
- label: Corpus attestations
  value: 14 OpenITI texts
  dim: 3 early 8th-c. legal chains
viewer_data:
  plot:
    mode: scatter
    x_label: Earth-rotation clock error ΔT (seconds)
    y_label: Mecca Local Mean Time (hours LMT)
    y_ref: 18.1
    highlight_x: 3488.0
    series:
    - label: First contact C1 (LMT)
      points:
      - - 2600
        - 16.297
      - - 2780
        - 16.236
      - - 2990
        - 16.163
      - - 3250
        - 16.075
      - - 3488
        - 15.995
      - - 3580
        - 15.961
      - - 3800
        - 15.886
      - - 4000
        - 15.813
      - - 4200
        - 15.744
      - - 4400
        - 15.672
      - - 4640
        - 15.586
      - - 4800
        - 15.527
      - - 5000
        - 15.455
    - label: Maximum eclipse (LMT)
      points:
      - - 2600
        - 17.341
      - - 2780
        - 17.288
      - - 2990
        - 17.225
      - - 3250
        - 17.144
      - - 3488
        - 17.072
      - - 3580
        - 17.044
      - - 3800
        - 16.975
      - - 4000
        - 16.911
      - - 4200
        - 16.85
      - - 4400
        - 16.786
      - - 4640
        - 16.708
      - - 4800
        - 16.658
      - - 5000
        - 16.594
    - label: Fourth contact C4 (LMT)
      points:
      - - 2600
        - 18.163
      - - 2780
        - 18.113
      - - 2990
        - 18.055
      - - 3250
        - 17.983
      - - 3488
        - 17.917
      - - 3580
        - 17.891
      - - 3800
        - 17.83
      - - 4000
        - 17.775
      - - 4200
        - 17.719
      - - 4400
        - 17.663
      - - 4640
        - 17.597
      - - 4800
        - 17.552
      - - 5000
        - 17.497
reproduce:
  command: python3 findings/code/eclipse-732-mecca-delta-t/verify_732_mecca.py --ephem de441_part-1.bsp
  files:
  - path: findings/code/eclipse-732-mecca-delta-t/verify_732_mecca.py
    label: Standalone DE441 contact-time, prayer-altitude, and totality sweep script
  - path: findings/code/eclipse-732-mecca-delta-t/de441_mecca_732_sweep.csv
    label: DE441 C1, peak, C4, solar altitude, and magnitude grid (ΔT = 2600–5000 s)
  repo: null
  data_inputs: OpenITI Primary 2025.1.9 (14 texts led by 0281AbuZurcaDimashqi.Tarikh.Shamela0030741-ara1 L5447
    and 0340IbnAcrabiBasri.Mucjam L14854), NASA JPL DE441, NASA SEcat5 (SE#06517).
credit:
  observed_by: al-Layth b. Saʿd, Qatāda, al-Zuhrī, and Meccan jurists (113 AH / 732 CE)
  measured_by: Hassam Gani (NASA JPL DE441 topocentric prayer-time & contact geometry)
  found_by: Hassam Gani (@HassamGani)
data:
  survey: OpenITI Primary 2025.1.9 + NASA JPL DE441
  release: OpenITI 2025.1.9 (Zenodo 18613982); JPL DE441 (Park et al. 2021)
  usage_rules: Public open-access corpus and ephemerides; derived data and code under CC BY 4.0 / MIT.
known_check:
  date: '2026-12-18'
  sources:
  - Said, Stephenson & Rada (1989)
  - Stephenson (1997)
  - SMH2016 / Morrison et al. (2021)
  - Hoyland (1997) Seeing Islam as Others Saw It
  result: Absent from all historical-astrophysics and ΔT catalogs (SSR1989, Stephenson 1997, SMH2016, Morrison
    2021). One-sentence historical mention in Hoyland (1997) with approximate date/time explicitly disclosed;
    first astrophysical and ΔT analysis.
reported_to: not yet
---

## Plain-language summary
Fourteen pre-modern Arabic legal and historical texts preserve an eyewitness account of an afternoon solar eclipse in Mecca during the 113 AH pilgrimage (1 March 732 CE), an epoch with very few dated Near Eastern eclipses. Evaluating NASA's DE441 ephemeris on the modern Earth-rotation curve shows the eclipse reached 99.9% obscuration without totality in Mecca, neatly explaining why the jurists noted the eclipse after afternoon prayer without reporting total darkness or stars.

## Introduction
Between 693 CE and 818 CE, timed and Near Eastern solar-eclipse anchors in Earth-rotation reconstructions (Stephenson 1997; Morrison et al. 2021) are sparse. Although Hoyland (1997) noted in one sentence that a 113 AH Meccan legal anecdote matched 1 March 732 CE, the event has remained absent from historical-astrophysics catalogs and unanalyzed dynamically.

## Methods
Corpus-wide collation across OpenITI Primary 2025.1.9 assembled 14 witnesses across three early transmission lines (al-Layth b. Saʿd, Qatāda + al-Zuhrī via Abū Zurʿa L5447, and al-Shāfiʿī's juristic synthesis), anchored prosopographically to Sulaymān b. Hishām's 113 AH Hajj and ʿAṭāʾ b. Abī Rabāḥ (d. 114/115 AH). Using NASA JPL DE441 (IAU umbral k = 0.272281, 1 s peak grid) at Mecca (21.4225°N, 39.8262°E; noon alt 62.47° at 12:13 LMT; sunset 18:06 LMT), we mapped contact times C1 and C4 against both one-shadow-length (15:35 LMT, alt 33.32°) and two-shadow-length (16:28 LMT, alt 21.63°) *ʿaṣr* conventions across ΔT = 2,600–5,000 s.

## Results
Under the one-shadow-length convention, first contact falls after *ʿaṣr* for ΔT ≤ +4,640 s, while fourth contact clears the geometric horizon (alt ≥ −0.83°) for ΔT ≥ +2,780 s and exceeds +1.0° elevation for ΔT ≥ +3,250 s. Strikingly, at the exact Morrison et al. (2021) Table S15 spline value (ΔT = +3,488 s), Mecca reaches m = 0.9975 (99.90% obscuration, 0 s totality, peak 17:04 LMT), with totality beginning only at ΔT ≥ +3,580 s—resolving the witnesses' silence on totality.

| ΔT (s) | C1 (LMT) | Peak (LMT) | Mag / Totality (1 s) | C4 (LMT / Alt) | Interpretation |
| --- | --- | --- | --- | --- | --- |
| +2,780 | 16:14 | 17:17 | 0.9793 / 0 s | 18:06 (−0.83°) | Geometric sunset cutoff |
| +3,250 | 16:05 | 17:08 | 0.9912 / 0 s | 17:59 (+1.00°) | +1° horizon-clearance margin |
| +3,488 | 16:00 | 17:04 | 0.9975 / 0 s | 17:55 (+1.92°) | Table S15 nominal (graze non-total) |
| +3,580 | 15:58 | 17:02 | 1.0000 / 8 s | 17:53 (+2.28°) | Onset of Mecca totality |
| +4,640 | 15:35 | 16:42 | 1.0163 / 169 s | 17:36 (+6.36°) | C1 = 1×-shadow *ʿaṣr* |

## Discussion
Both bounds are soft and conditional: the legal anecdote dates when the eclipse was noticed relative to a performed communal prayer (not astrometric C1), requiring C1 after the two-shadow-length *ʿaṣr* (16:28 LMT) yields an empty bracket (ΔT ≤ +2,080 s), and *"until the sun clears"* states a normative legal rule rather than a timed C4 measurement. Computing a high-resolution digital-elevation horizon profile around the Mecca Ḥaram valley is the decisive next step to tighten the western sunset-clearance margin. Interactive 3D eclipse-path visualization and companion corpus records are hosted at [https://openiti-astronomy-web.vercel.app](https://openiti-astronomy-web.vercel.app) (author site: [https://hassamgani.com](https://hassamgani.com)).
