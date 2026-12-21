---
id: eclipse-1488-cairo-delta-t
name: 9 July 1488 CE (SE#08285) Cairo Solar Eclipse
short_description: First Arabic witness of the 1488 solar eclipse bounds Earth's rotation (ΔT > +102 s) from Cairo
claim: Contemporary Mamluk chronicler al-Malaṭī (Nayl al-amal, L93658) provides the first Arabic eyewitness of
  the 9 July 1488 CE solar eclipse (SE#08285), establishing a hard grazing non-totality bound ΔT > +102 s (IAU
  umbral k = 0.272281; +102 to +125 s across historic Cairo sites and radius conventions) with bright planets
  visible.
claim_type: recovery
kind: Historical solar eclipse ΔT constraint
uat:
- History of astronomy
- Solar eclipses
- Partial eclipses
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
- NASA SE#08285
- Saros 120
- 0920IbnKhalilZaynDinMalati.NaylAmal
summary_rows:
- label: Date (Julian / Hijri)
  value: 9 Jul 1488 CE
  dim: Wed 29 Rajab 893 AH
- label: Hard lower bound
  value: ΔT > +102 s
  dim: +102 to +125 s (site/k), ±25 s limb
- label: Table S15 nominal
  value: m = 0.9916
  dim: 99.48% obsc. at ΔT = +314.4 s
- label: Overhead planets
  value: Venus, Jupiter
  dim: V = −3.89 (+44°), −2.66 (+37°)
viewer_data:
  plot:
    mode: scatter
    x_label: Earth-rotation clock error ΔT (seconds)
    y_label: Maximum local eclipse magnitude m (Cairo)
    y_ref: 1.0
    highlight_x: 314.4
    series:
    - label: Cairo Tahrir (k=0.272281)
      points:
      - - 0
        - 1.004
      - - 50
        - 1.0021
      - - 80
        - 1.0009
      - - 100
        - 1.0001
      - - 102
        - 1.0
      - - 110
        - 0.9997
      - - 119
        - 0.9993
      - - 150
        - 0.9981
      - - 200
        - 0.9961
      - - 250
        - 0.9941
      - - 314.4
        - 0.9916
      - - 400
        - 0.9881
      - - 500
        - 0.9841
      - - 600
        - 0.98
      - - 750
        - 0.9739
      - - 900
        - 0.9677
      - - 1050
        - 0.9615
      - - 1200
        - 0.9553
      - - 1320
        - 0.9502
      - - 1400
        - 0.9469
    - label: Cairo Citadel (k=0.272281)
      points:
      - - 0
        - 1.0047
      - - 50
        - 1.0028
      - - 80
        - 1.0016
      - - 100
        - 1.0008
      - - 102
        - 1.0007
      - - 110
        - 1.0004
      - - 119
        - 1.0
      - - 150
        - 0.9988
      - - 200
        - 0.9968
      - - 250
        - 0.9948
      - - 314.4
        - 0.9922
      - - 400
        - 0.9888
      - - 500
        - 0.9847
      - - 600
        - 0.9807
      - - 750
        - 0.9746
      - - 900
        - 0.9684
      - - 1050
        - 0.9622
      - - 1200
        - 0.9559
      - - 1320
        - 0.9509
      - - 1400
        - 0.9475
reproduce:
  command: python3 findings/code/eclipse-1488-cairo-delta-t/verify_1488_cairo.py --ephem de441_part-1.bsp
  files:
  - path: findings/code/eclipse-1488-cairo-delta-t/verify_1488_cairo.py
    label: Standalone DE441 grazing-edge error budget and planetary visibility script
  - path: findings/code/eclipse-1488-cairo-delta-t/de441_cairo_1488_sweep.csv
    label: DE441 magnitude, obscuration, and totality sweep across ΔT = 0–1400 s
  repo: null
  data_inputs: OpenITI Primary 2025.1.9 (0920IbnKhalilZaynDinMalati.NaylAmal.Sham19Y0017097-ara1, L93658), NASA
    JPL DE441 (de441_part-1.bsp), NASA SEcat5 (SE#08285).
credit:
  observed_by: Zayn al-Dīn ʿAbd al-Bāsiṭ al-Malaṭī (Cairo eyewitness, 893 AH / 1488 CE)
  measured_by: Hassam Gani (NASA JPL DE441 topocentric eclipse & sky computation)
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
  - Kapoor (2021) Ahom Buranji
  - Ming Shi & Ming Xiaozong Shilu
  - Joseon Seongjong Sillok
  result: Global eclipse known in Assam (Kapoor 2021), Ming China (sexagenary day guisi), and Joseon Korea; completely
    absent from SSR1989 and Stephenson (1997). First Arabic/MENA witness and first grazing non-totality ΔT bound.
reported_to: not yet
---

## Plain-language summary
A contemporary Cairo chronicle never consulted by earlier eclipse catalogs preserves an eyewitness account of the 9 July 1488 CE solar eclipse, describing the Sun nearly covered with a thin sliver remaining while stars appeared. In the Table S15 reconstruction, the northern edge of totality passed just south of Cairo. The surviving sliver sets a geometric lower limit on Earth’s rotational clock error (ΔT > +102 s). Venus and Jupiter were high above the city at maximum eclipse.

## Introduction
The total solar eclipse of 9 July 1488 CE (NASA SE#08285, Saros 120) was previously documented only in Assam (*Ahom Buranji*; Kapoor 2021), Ming China, and Joseon Korea, with no Near Eastern witness in Said, Stephenson & Rada (1989) or Stephenson (1997). Recovering a grazing-edge witness from Cairo adds a rare late-15th-century geometric test of Earth's rotation from the Arabic tradition.

## Methods
Scanning OpenITI Primary 2025.1.9 recovered Zayn al-Dīn al-Malaṭī's contemporary *Nayl al-amal* (printed 2002; `0920IbnKhalilZaynDinMalati.NaylAmal.Sham19Y0017097-ara1`, L93658), omitted by Ibn Iyās: *"the sun was eclipsed except for the measure of two digits; the atmosphere darkened from it, and some of the stars were seen."* We evaluated topocentric eclipse circumstances with NASA JPL DE441 at 1 s resolution across three historic Cairo locations (Tahrir, al-Azhar, Mamluk Citadel) and both lunar-radius conventions (IAU umbral k = 0.272281 and mean k = 0.27240) against the Morrison et al. (2021) Table S15 spline (ΔT = +314.4 s), and checked topocentric planetary/stellar altitudes at peak (06:43 LMT).

## Results
At Tahrir’s longitude (31.2357°E), the Table S15 model gives totality at 29.76°N and a partial eclipse at 29.77°N. This brackets the northern limit of totality south of Tahrir (30.0444°N).

Cairo lies inside the umbral shadow for all ΔT ≤ +102 s at Tahrir under IAU umbral k = 0.272281 (shifting up to +125 s at the Citadel under mean k = 0.27240, plus ±25 s lunar-limb topography). Al-Malaṭī's explicit non-totality therefore yields a conservative hard lower bound ΔT > +102 s, consistent with Table S15 (+314.4 s, where m = 0.9916 and 99.48% of the solar disk is obscured). At 06:43 LMT (Sun alt +18.3°), DE441 places Venus (V = −3.89, alt +44.3°) and Jupiter (V = −2.66, alt +36.7°, 122.5° from the Sun) well above Cairo, naturally accounting for daytime "stars" (*al-nujūm*) and suggesting a soft photometric ceiling ΔT ≲ +1,320 s (m ≥ 0.95).

| Cairo Site | k = 0.272281 Cutoff | k = 0.27240 Cutoff | Magnitude at Table S15 (+314.4 s) | Obscuration |
| --- | --- | --- | --- | --- |
| Tahrir (30.044°N, 31.236°E) | > +102 s | > +108 s | 0.9916 | 99.48% |
| al-Azhar (30.046°N, 31.263°E) | > +107 s | > +113 s | 0.9918 | 99.50% |
| Mamluk Citadel (30.030°N, 31.260°E) | > +119 s | > +125 s | 0.9922 | 99.54% |

## Discussion
Although two Arabic digits (*iṣbaʿ*) formally equal 1/6 of the solar diameter (m ≈ 0.83), glare irradiation routinely leads naked-eye observers to overestimate surviving crescents above 99% obscuration (Stephenson 1997), and Mercury (V = −1.08) and Sirius (V = −1.46, alt +17.1°) likely remained near or below threshold without full totality. Because ΔT > +102 s lies ~212 s below Table S15, this record provides an independent consistency check rather than tightening the spline; quantitative eclipse sky-brightness modeling (Schaefer 1993) and a lunar-limb Watts/LOLA profile are the decisive refinements. Interactive 3D eclipse-path visualization and companion corpus records are hosted at [https://openiti-astronomy-web.vercel.app](https://openiti-astronomy-web.vercel.app) (author site: [https://hassamgani.com](https://hassamgani.com)).
