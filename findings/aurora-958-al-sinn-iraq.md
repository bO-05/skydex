---
id: aurora-958-al-sinn-iraq
name: September 958 CE (347 AH) al-Sinn Low-Latitude Aurora
short_description: Unrecorded September 958 CE red-column aurora over Iraq under a 0.2% New Moon sky
claim: Baghdad historian Thābit b. Sinān (via Sibṭ Ibn al-Jawzī, L67067) records an uncataloged low-latitude aurora
  near al-Sinn on the Tigris on 15/16 (or 16/17) September 958 CE under a DE441 moonless sky (0.20%–1.03% Moon)
  at 40.8°–44.2°N paleomagnetic dipole latitude.
claim_type: new discovery
kind: Historical low-latitude aurora candidate
uat:
- History of astronomy
- Aurorae
- Geomagnetic fields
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
- 0654SibtIbnJawzi.MiratZaman L67067
- 347 AH al-Sinn Aurora
summary_rows:
- label: Date (Julian / Hijri)
  value: 15/16 Sep 958 CE
  dim: ±1 d (28 Jumādā II 347 AH)
- label: Site
  value: al-Sinn, Tigris
  dim: 35.55°N, 43.40°E (Iraq)
- label: DE441 Moon phase
  value: 0.20% (1.03%)
  dim: Moon alt −46.6° at 20:00 UT
- label: Epoch dipole lat Φm
  value: 40.8°–44.2°N
  dim: +9.7° to +13.1° vs IGRF-14 (31.1°N)
viewer_data:
  plot:
    mode: timeseries
    x_label: Year (CE)
    y_label: al-Sinn geomagnetic dipole latitude Φm (°N)
    y_ref: 40.0
    highlight_x: 958.7
    series:
    - label: CALS10k.2
      points:
      - - 600
        - 41.33
      - - 650
        - 41.26
      - - 700
        - 41.67
      - - 750
        - 42.23
      - - 800
        - 42.73
      - - 850
        - 42.91
      - - 900
        - 42.41
      - - 950
        - 41.11
      - - 958
        - 40.85
      - - 1000
        - 39.37
      - - 1050
        - 37.69
      - - 1100
        - 36.25
      - - 1150
        - 35.57
      - - 1200
        - 35.54
      - - 1250
        - 35.45
      - - 1300
        - 35.07
      - - 1350
        - 35.05
      - - 1370
        - 35.24
      - - 1400
        - 35.64
      - - 1450
        - 36.38
      - - 1500
        - 36.84
      - - 1550
        - 36.63
      - - 1600
        - 36.12
      - - 1650
        - 35.81
      - - 1700
        - 35.27
      - - 1750
        - 33.55
      - - 1800
        - 32.38
      - - 1850
        - 31.35
      - - 1900
        - 30.74
      - - 1950
        - 30.58
      - - 1990
        - 30.56
    - label: pfm9k.1a
      points:
      - - 600
        - 40.77
      - - 650
        - 41.44
      - - 700
        - 43.08
      - - 750
        - 44.98
      - - 800
        - 46.24
      - - 850
        - 46.72
      - - 900
        - 46.22
      - - 950
        - 44.59
      - - 958
        - 44.25
      - - 1000
        - 42.35
      - - 1050
        - 40.17
      - - 1100
        - 38.21
      - - 1150
        - 36.88
      - - 1200
        - 36.24
      - - 1250
        - 35.96
      - - 1300
        - 35.48
      - - 1350
        - 35.38
      - - 1370
        - 35.53
      - - 1400
        - 35.84
      - - 1450
        - 36.22
      - - 1500
        - 36.6
      - - 1550
        - 37.03
      - - 1600
        - 37.08
      - - 1650
        - 36.34
      - - 1700
        - 35.04
      - - 1750
        - 33.81
      - - 1800
        - 32.91
      - - 1850
        - 32.31
      - - 1900
        - 31.7
      - - 1950
        - 31.19
      - - 1990
        - 30.79
    - label: ARCH10k.1
      points:
      - - 600
        - 42.5
      - - 650
        - 43.22
      - - 700
        - 44.6
      - - 750
        - 46.04
      - - 800
        - 46.87
      - - 850
        - 46.88
      - - 900
        - 45.98
      - - 950
        - 44.11
      - - 958
        - 43.72
      - - 1000
        - 41.55
      - - 1050
        - 39.07
      - - 1100
        - 37.11
      - - 1150
        - 35.99
      - - 1200
        - 35.59
      - - 1250
        - 35.22
      - - 1300
        - 34.64
      - - 1350
        - 34.64
      - - 1370
        - 34.89
      - - 1400
        - 35.39
      - - 1450
        - 36.24
      - - 1500
        - 36.86
      - - 1550
        - 36.98
      - - 1600
        - 36.58
      - - 1650
        - 35.93
      - - 1700
        - 35.25
      - - 1750
        - 33.53
      - - 1800
        - 32.37
      - - 1850
        - 31.35
      - - 1900
        - 30.74
      - - 1950
        - 30.58
      - - 1990
        - 30.56
    - label: IGRF-14 (2025)
      points:
      - - 2025
        - 31.13
reproduce:
  command: python3 findings/code/aurora-958-al-sinn-iraq/verify_958_al_sinn.py --ephem de441_part-1.bsp
  files:
  - path: findings/code/aurora-958-al-sinn-iraq/verify_958_al_sinn.py
    label: Standalone DE441 UT-to-TT lunar phase and pymagglobal dipole latitude script
  - path: findings/code/aurora-958-al-sinn-iraq/pymagglobal_al_sinn_dipole.csv
    label: CALS10k.2, pfm9k.1a, ARCH10k.1 (600–1990 CE) and IGRF-14 (2025) dipole series
  repo: null
  data_inputs: OpenITI Primary 2025.1.9 (0654SibtIbnJawzi.MiratZaman.Sham19Y0023644-ara1, L67067), NASA JPL DE441,
    pymagglobal (CALS10k.2, pfm9k.1a, ARCH10k.1), IGRF-14.
credit:
  observed_by: Thābit b. Sinān (contemporary Baghdad historian, d. 976 CE; via Sibṭ Ibn al-Jawzī)
  measured_by: Hassam Gani (DE441 lunar geometry & pymagglobal dipole-latitude computation)
  found_by: Hassam Gani (@HassamGani)
data:
  survey: OpenITI Primary 2025.1.9 + NASA JPL DE441 + pymagglobal
  release: OpenITI 2025.1.9 (Zenodo 18613982); CALS10k.2 / ARCH10k.1 (Constable et al. 2016); pfm9k.1a (Nilsson
    et al. 2014)
  usage_rules: Public open-access corpus, ephemeris, and geomagnetic models; derived files under CC BY 4.0 / MIT.
known_check:
  date: '2026-12-18'
  sources:
  - Basurah (2004, 2006)
  - Neuhäuser & Neuhäuser (2015)
  - Indexed entries of Bekli & Chadou (2020)
  - All 9,539 OpenITI Primary 2025.1.9 texts (0 parallel copies)
  result: Absent from Basurah (2004, 2006), Neuhäuser & Neuhäuser (2015), and OpenITI parallel chronicles; full
    paywalled Table 1 of Bekli & Chadou (2020), Miskawayh, and East Asian catalogs (Yau et al. 1995; Xu et al.
    2000) flagged for archival cross-check.
reported_to: not yet
---

## Plain-language summary
A first-person account by 10th-century Baghdad historian Thābit b. Sinān describes luminous vertical columns framing intense redness in the northern and eastern sky over Iraq in September 958 CE. NASA ephemeris calculations confirm a virtually moonless New Moon sky, and Holocene geomagnetic models show Earth's magnetic pole was tilted over 10° closer to Iraq than today, placing the site in prime reach of an equinoctial geomagnetic storm.

## Introduction
Low-latitude medieval aurorae provide key constraints on extreme solar-terrestrial storms prior to telescopic sunspot records. While famous Baghdad displays such as October 939 CE are well cataloged (Basurah 2006; Neuhäuser & Neuhäuser 2015), thousands of regional and biographical annals in OpenITI have never been screened systematically.

## Methods
Screening all 88 raw auroral lexical hits in OpenITI Primary 2025.1.9 recovered a unique witness in Sibṭ Ibn al-Jawzī's *Mirʾāt al-zamān* (`0654SibtIbnJawzi.MiratZaman.Sham19Y0023644-ara1`, L67067), quoting Thābit b. Sinān (d. 976 CE) near al-Sinn on the Tigris (35.55°N, 43.40°E) when "two nights remained of Jumādā II 347 AH" (15/16 or 16/17 September 958 CE, Julian). We computed topocentric lunar illumination and altitude with JPL DE441 using proper UT-to-TT conversion (Table S15 ΔT = +1,871.4 s) and evaluated geomagnetic dipole latitude Φm(t) across 600–1990 CE directly from CALS10k.2, pfm9k.1a, and ARCH10k.1 via `pymagglobal` against IGRF-14 (2025.0).

## Results
At 20:00 UT (~22:54 LMT), DE441 confirms a completely moonless sky on both candidate nights (0.20% illumination, 5.15° elongation on 15/16 Sep; 1.03% on 16/17 Sep; Moon alt −46.6°), ruling out lunar halos or moonlit clouds. The three Holocene dipole models place al-Sinn at Φm = 40.8°–44.2°N in 958 CE—an uplift of +9.7° to +13.1° relative to IGRF-14 (31.1°N). Against the five Neuhäuser & Neuhäuser (2015) criteria, the report explicitly satisfies red color and northern/northeastern azimuth, records luminous columns (static rays, partial match to dynamics), and implies night-time visibility from self-luminous columns (no multi-night repetition stated).

| Model / Check | 958.71 CE Value | Modern IGRF-14 (2025) | Uplift / Note |
| --- | --- | --- | --- |
| CALS10k.2 dipole latitude | 40.8°N | 31.1°N | +9.7° northward shift |
| ARCH10k.1 dipole latitude | 43.7°N | 31.1°N | +12.6° northward shift |
| pfm9k.1a dipole latitude | 44.2°N | 31.1°N | +13.1° northward shift |
| DE441 Moon (15/16 & 16/17 Sep) | 0.20% / 1.03% | — | Moon alt −46.6° (moonless) |

## Discussion
Two caveats qualify this candidate: the phrase *li-laylatayn baqiyatā* ("two nights remaining") is a standard Arabic calendar-date idiom carrying ±1 d uncertainty rather than an explicit clock time, and Thābit's original chronicle is lost so verbatim wording cannot be guaranteed. Direct verification against full Table 1 of Bekli & Chadou (2020), Miskawayh's *Tajārib al-umam*, Ibn al-Jawzī's *al-Muntaẓam*, and East Asian aurora catalogs (Yau et al. 1995; Xu et al. 2000) is the decisive check for global uniqueness and possible Eurasian co-observations. Interactive 3D visualization and companion corpus records are hosted at [https://openiti-astronomy-web.vercel.app](https://openiti-astronomy-web.vercel.app) (author site: [https://hassamgani.com](https://hassamgani.com)).
