---
id: openiti-historical-astrophysics-catalog
name: OpenITI Historical Astrophysics Catalog (644–1901 CE)
batch_count: 69
short_description: 69 verified historical sky events and 24 catalog refutations from 9,539 Arabic and Persian
  texts (644–1901 CE)
claim: A corpus-wide survey of 9,539 pre-modern Arabic and Persian texts (OpenITI Primary 2025.1.9) verified dynamically
  against NASA JPL DE441 yields 69 positive unique astronomical events (20 absent from historical-astrophysics
  catalogs, 49 new regional witnesses) alongside 24 audited exclusions and catalog refutations.
claim_type: new discovery
kind: Historical astrophysics catalog
uat:
- History of astronomy
- Solar eclipses
- Aurorae
- Sunspots
moving: false
discoverer: Hassam Gani (@HassamGani), with Gemini (Google)
discovered_date: '2026-12-18'
viewer: figure
images:
  cutout: null
  cutout_label: null
  figure: findings/assets/openiti-historical-astrophysics-catalog/spatial_overview.webp
  figure_caption: All 69 verified positive unique events (644–1901 CE) recovered from OpenITI Primary 2025.1.9
    with NASA JPL DE441 central eclipse paths evaluated on the Morrison et al. (2021) Table S15 spline and July
    1256 CE Harrat Rahat rays.
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- OpenITI Primary 2025.1.9
- Zenodo 18613982
summary_rows:
- label: Corpus scanned
  value: 9,539 texts
  dim: 4.63 GB Arabic & Persian
- label: Positive unique events
  value: '69'
  dim: 20 unrecorded / 49 new witnesses
- label: Audited QC exclusions
  value: '24'
  dim: 8 known, 8 copies, 4 uncertain, 4 refuted
- label: Triage leakage audit
  value: 0 / 66 random
  dim: 95% one-sided upper bound 4.4%
viewer_data: {}
reproduce:
  command: python3 findings/code/openiti-historical-astrophysics-catalog/reproduce_de441_survey.py --ephem de441_part-1.bsp
  files:
  - path: findings/code/openiti-historical-astrophysics-catalog/positive_catalog_69.csv
    label: Complete catalog of 69 verified positive unique events with full OpenITI URIs
  - path: findings/code/openiti-historical-astrophysics-catalog/qc_exclusions_refutations_24.csv
    label: Quality-control register of 24 excluded, copied, uncertain, and refuted events
  - path: findings/code/openiti-historical-astrophysics-catalog/reproduce_de441_survey.py
    label: Standalone NASA JPL DE441 + Morrison et al. (2021) Table S15 verification script
  repo: null
  data_inputs: 'OpenITI Primary 2025.1.9 (Zenodo DOI: 10.5281/zenodo.18613982), NASA JPL DE441 (de441_part-1.bsp),
    NASA Five Millennium Solar Eclipse Catalog (SEcat5).'
credit:
  observed_by: Pre-modern Arabic and Persian chroniclers, jurists, and astronomers (7th–20th centuries CE)
  measured_by: Hassam Gani (AI-assisted contextual screening with deterministic JPL DE441 & pymagglobal verification)
  found_by: Hassam Gani (@HassamGani)
data:
  survey: OpenITI Primary 2025.1.9 + NASA JPL DE441 + NASA SEcat5
  release: OpenITI 2025.1.9 (Zenodo 18613982); JPL DE441 (Park et al. 2021)
  usage_rules: Public open-access corpus and ephemerides; derived catalogs and scripts released under CC BY 4.0
    / MIT.
known_check:
  date: '2026-12-18'
  sources:
  - Said, Stephenson & Rada (1989)
  - Stephenson (1997)
  - SMH2016 / Morrison et al. (2021)
  - Kronk (1999, 2003)
  - Cook (1999)
  - Ho (1962)
  - Basurah (2004, 2006)
  - Neuhäuser & Neuhäuser (2015)
  - Bekli & Chadou (2020)
  - Vaquero & Vázquez (2009)
  - Ming Shi / Ming Shilu
  - Joseon Wangjo Sillok
  - Ahom Buranji (Kapoor 2021)
  - Rius (1998)
  result: 20 unique events absent from historical-astrophysics catalogs (1 prior one-sentence historical note
    in Hoyland 1997 disclosed), 49 new regional witnesses for globally known events, and 24 audited exclusions/refutations
    documented.
reported_to: not yet
---

## Plain-language summary
We searched 9,539 digitized texts in OpenITI and recovered 69 historical sky events. Examples include eclipses that help test models of Earth’s rotation, a possible aurora in Iraq, sunspots and comets. In July 1256, observers in Syria and Yemen described a red Sun and Moon. A lunar eclipse occurred, but it peaked in daylight with the Moon below both horizons.

## Introduction
Pre-telescopic reconstructions of Earth's variable rotation (ΔT = TT − UT1), geomagnetic superstorms, and historical comets rely on dated observations traditionally culled manually from a few dozen metropolitan chronicles. Scanning the entire OpenITI Primary 2025.1.9 corpus (4.63 GB) opens regional histories, biographical dictionaries, medical encyclopedias, and legal commentaries to reproducible astrophysical verification.

## Methods
Normalized Arabic and Persian queries across six phenomena returned 2,510 raw excerpts, of which 2,128 (84.8%) underwent direct LLM-assisted contextual screening, including 100% (205/205) of legal-commentary triage skips (yielding 2/205 duplicates of already-captured events and zero missed unique events). Uniform random audits of the remaining unscreened triage strata found 0/66 false negatives (95% one-sided Clopper–Pearson upper bound 4.4%). From 428 promoted passages, 128 high-value candidates underwent full stemma collation and deterministic JPL DE441 checks using the Morrison et al. (2021) Table S15 ΔT spline, IAU umbral lunar radius (k = 0.272281, 1 s sampling), and Holocene paleomagnetic dipole models (CALS10k.2, pfm9k.1a, ARCH10k.1), collapsing strictly to 93 deduplicated unique events.

## Results
Sixty-nine unique events passed verification (20 absent from the historical astrophysics catalogs checked and 49 new regional witnesses). Three have standalone entries for Cairo in 1488, Mecca in 732 and al-Sinn in 958.

**Damascus and Ḥūth, 9–10 July 1256 (Julian)**

A newly traced northern Yemeni account (*Sīrat Abī Ṭayr*, lines 16490–16497) describes smoke and dim red luminaries. Damascus has a parallel report. The sites are about 2,073 km apart. [NASA LE 07864](https://eclipse.gsfc.nasa.gov/LEcat5/LE1201-1300.html) was a partial lunar eclipse. Skyfield with DE441 puts maximum at approximately 06:59 TT on 9 July (06:46 UT1 on Table S15). The Moon was 50.9° below the horizon in Damascus and 56.4° below it in Ḥūth. The Sun was 50.0° and 56.0° above their respective horizons. Haze from the Harrat Rahat eruption near Medina is a plausible explanation. The reports do not establish the extent of a plume.

**Cairo, 8 May 1491 (Julian)**

The eclipse was partial in Cairo. With Table S15 and the umbral lunar radius, DE441 gives a local maximum magnitude of 0.4027 at 30.0444° N, 31.2357° E (28.27% of the solar disk obscured). [Al-Malaṭī’s edited text](https://shamela.ws/book/17097/3115) reads كسوفا جزئيا (“a partial eclipse”). Note 6 gives the manuscript spelling جرئيا. [Ibn Iyās](https://shamela.ws/book/30059/2200) instead describes a total eclipse. The sequence of neighboring reports and the [editor’s account of Ibn Iyās’s borrowing](https://shamela.ws/book/17097/2) support a likely copying error. The calculation tests visibility in Cairo. It cannot identify who changed the wording.

*Rawḍ al-Qirṭās*'s 693 AH Fez eclipse is corrected by one year to 5 July 1293 CE (25 June 1294 fell at midnight in Fez), and a Shiʿi Najaf stream extends the 24/25 November 1370 CE aurora 800 km eastward.

| Category | Unique Events | Highlights & Key Dispositions |
| --- | --- | --- |
| Pre-1650 solar eclipses (ΔT-bearing) | 8 | 732 Mecca, 1176/1187/1433 Aleppo, 1337 Damascus, 1434 Ṣaʿda, 1488 Cairo, 1593 Sanaa |
| Pre-1650 aurorae, sunspots, comets, veils | 24 | 958 al-Sinn & 1370 Najaf aurorae; c. 1281 al-Shīrāzī & 840 Sibṭ sunspots; 1033/1224/1596 comets; 1256 veil |
| Other pre/post-1650 positive witnesses | 37 | 1567 Clavius Fez ring eclipse, 1618/1668 Yemeni comets, 1706 Morocco, 1788 Mashhad, 1868 Hyderabad |
| Quality-control exclusions & refutations | 24 | 8 known, 8 copies (incl. Ibn Duqmāq 655 AH shift), 4 parked uncertain (686 Iran, 1705 Sanaa, 1870 Salé), 4 refuted |

## Discussion
The triage audit bounds deterministic filter leakage rather than lexical regex recall, and an independent human specialist re-screen of a random sample is planned to quantify inter-rater agreement. None of the eight pre-1650 ΔT brackets narrows the Table S15 spline uncertainty; they serve as independent consistency checks, while all 24 exclusions are archived in `qc_exclusions_refutations_24.csv` so disproved or copied records are not re-cited. External manuscript checks (full Table 1 of Bekli & Chadou 2020, East Asian aurora catalogs, and Book II of al-Shīrāzī's *Nihāya*) are the decisive next validations for the unrecorded pre-1650 aurora and sunspot candidates. An interactive 3D visualization of all 69 positive events, DE441 eclipse paths, and primary Arabic excerpts is available at [https://openiti-astronomy-web.vercel.app](https://openiti-astronomy-web.vercel.app) (author site: [https://hassamgani.com](https://hassamgani.com)).
