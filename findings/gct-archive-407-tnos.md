---
id: gct-archive-407-tnos
name: "GCT survey (lead: GCT0136)"
batch_count: 470
short_description: "470 distant Solar System objects found by one amateur in public telescope archives"
claim: "470 trans-Neptunian objects, Centaurs and other distant objects found in public archival images (mainly DECam, plus CFHT MegaCam and Subaru HSC) and not identified with any known object at registration: 463 with an orbit from at least two oppositions and 7 seen at one opposition only (GCT0514, GCT0516 and GCT0517 on unusual orbits, with their own pages; GCT0518, GCT0538 and the Jupiter Trojans GCT0521 and GCT0522); 381 have been submitted to the MPC and 2 are now designated (2026 WM7, 2026 XB1)."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidates
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-10-30"
viewer: solar-orbit
identifiers:
  - "GCT/GCP internal survey numbers (full list in catalog.csv)"
  - "arXiv:2611.14330"
summary_rows:
  - label: objects
    value: "470: 463 with orbits from ≥ 2 oppositions, 7 single-opposition"
    dim: "median arc 4.1 yr · 3–76 nights each"
  - label: classes
    value: "148 hot classical · 75 scattered disk · 58 plutinos · 54 cold classical"
    dim: "34 scattering · 28 detached · 25 other resonant · 14 Centaurs · 7 extreme TNOs · 6 Neptune Trojans · 3 retrograde · 2 Jupiter Trojans"
  - label: lead object
    value: "GCT0136: retrograde, i 110°, a ≈ 208 AU (barycentric), q 22.8 AU"
    dim: "Find_Orb, 38 positions 2015–2023, rms 0.10″"
  - label: MPC
    value: "381 of 470 submitted (Oct–Dec 2026)"
    dim: "2 designated: 2026 WM7, 2026 XB1 · others pending"
  - label: overlap
    value: "13 also posted here by others"
    dim: "listed in catalog.csv, column also_reported_by"
viewer_data:
  export_pill: "470 TNOs and Centaurs · archival DECam, CFHT, HSC · lead GCT0136 retrograde"
  orbits_file: findings/code/gct-archive-407-tnos/catalog.csv
  el:
    a: 214.669879
    e: 0.8938037
    i: 110.38132
    node: 198.54692
    peri: 51.71898
    M0: 358.98376039
    n: 0.00031336
    epoch: 2460103.5
  obs_jd:
  - 2457131.667968
  - 2457133.680816
  - 2457134.666703
  - 2457134.669938
  - 2458578.628477
  - 2458584.762044
  - 2458584.779547
  - 2459291.772905
  - 2459299.729025
  - 2459299.73161
  - 2460019.819043
  - 2460019.820078
  - 2460022.80846
  - 2460022.809677
  - 2460025.822703
  - 2460031.800831
  - 2460034.828973
  - 2460037.754095
  - 2460037.75531
  - 2460043.776748
  - 2460046.767053
  - 2460061.734925
  - 2460061.735977
  - 2460062.67046
  - 2460062.671674
  - 2460064.752985
  - 2460064.754398
  - 2460076.703697
  - 2460079.687351
  - 2460082.666626
  - 2460082.667661
  - 2460085.674254
  - 2460085.675469
  - 2460089.676494
  - 2460089.677515
  - 2460100.648067
  - 2460100.649468
  - 2460103.616512
images:
  cutouts:
  - src: findings/assets/gct-archive-407-tnos/2019-04-05_VR.webp
    label: "GCT0136 · DECam VR · 2019-04-05 · 380 s · S/N 26.7"
    crosshair: [0.5, 0.5]
  - src: findings/assets/gct-archive-407-tnos/2023-03-22_r.webp
    label: "GCT0136 · DECam r · 2023-03-22 · 70 s · S/N 10.2"
    crosshair: [0.5, 0.5]
  - src: findings/assets/gct-archive-407-tnos/2023-04-27_r.webp
    label: "GCT0136 · DECam r · 2023-04-27 · 70 s · S/N 14.1"
    crosshair: [0.5, 0.5]
  - src: findings/assets/gct-archive-407-tnos/2023-05-25_r.webp
    label: "GCT0136 · DECam r · 2023-05-25 · 70 s · S/N 10.3"
    crosshair: [0.5, 0.5]
reproduce:
  command: null
  files:
    - path: findings/code/gct-archive-407-tnos/catalog.csv
      label: "Catalog of the 470 objects: class, a, e, i, q, Q, node, argument of perihelion, H, arc, nights, MPC status, overlaps"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part2_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:12:25.155_0000COa5: 5 objects (GCT0049, GCT0052, GCT0053, GCT0118, GCT0208)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part1_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:17:26.683_0000COa6: 10 objects (GCT0098, GCT0113, GCT0174, GCT0177, GCT0185, GCT0199, GCT0238, GCT0314, GCT0373, GCT0416)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part3_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:30:27.399_0000COa8: 4 objects (GCT0059, GCT0156, GCT0200, GCT0219) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part4_part2_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:43:43.068_0000COaF: 18 objects (GCT0138, GCT0148, GCT0159, GCT0160, GCT0161, GCT0162, GCT0163, GCT0164, GCT0172, GCT0191, GCT0203, GCT0205, GCT0210, GCT0213, GCT0225, GCT0232, GCT0389, GCT0419) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part5_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:57:36.738_0000COaI: 5 objects (2026 XB1, GCT0110, GCT0220, GCT0338, GCT0367) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part6_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T21:03:47.566_0000COaO: 6 objects (GCT0154, GCT0217, GCT0231, GCT0369, GCT0396, GCT0418) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part4_resend_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T23:06:10.616_0000CObS: 19 objects (GCT0048, GCT0050, GCT0051, GCT0054, GCT0056, GCT0057, GCT0101, GCT0107, GCT0109, GCT0111, GCT0112, GCT0114, GCT0116, GCT0119, GCT0126, GCT0128, GCT0129, GCT0130, GCT0137) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part4_resend_part2_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T23:06:12.432_0000CObT: 13 objects (GCT0048, GCT0101, GCT0107, GCT0109, GCT0111, GCT0112, GCT0114, GCT0116, GCT0126, GCT0128, GCT0129, GCT0130, GCT0137) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part7_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T22:14:16.006_0000CObD: 7 objects (GCT0117, GCT0134, GCT0176, GCT0196, GCT0280, GCT0309, GCT0382) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part8_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T01:39:30.935_0000CObh: 8 objects (GCT0066, GCT0070, GCT0078, GCT0248, GCT0304, GCT0337, GCT0381, GCT0461) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_x1_W84_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T01:44:55.475_0000CObj: 10 objects (GCT0003, GCT0004, GCT0009, GCT0010, GCT0025, GCT0104, GCT0110, GCT0136, GCT0138, GCT0160) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_c568_1_568_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T01:44:56.906_0000CObk: 1 objects (GCT0389)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_t09_1_T09_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T01:56:42.645_0000CObo: 2 objects (GCT0389, GCT0396)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_c568_2_568_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T02:30:01.951_0000COc2: 1 objects (GCT0078)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_x2_W84_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T02:44:17.634_0000COcA: 10 objects (GCT0009, GCT0011, GCT0017, GCT0025, GCT0049, GCT0280, GCT0286, GCT0367, GCT0373, GCT0419)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part11_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:47:36.448_0000COdX: 13 objects (GCT0063, GCT0068, GCT0072, GCT0079, GCT0094, GCT0239, GCT0282, GCT0339, GCT0346, GCT0362, GCT0441, GCT0489, GCT0490) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part9_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:28.168_0000COdb: 10 objects (GCT0047, GCT0273, GCT0274, GCT0310, GCT0321, GCT0354, GCT0388, GCT0393, GCT0414, GCT0437)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part10_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:30.885_0000COdc: 10 objects (GCT0449, GCT0453, GCT0455, GCT0457, GCT0458, GCT0478, GCT0479, GCT0483, GCT0485, GCT0486)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part12_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:34.038_0000COdd: 9 objects (GCT0448, GCT0450, GCT0452, GCT0454, GCT0471, GCT0476, GCT0477, GCT0484, GCT0487)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part13_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:37.087_0000COde: 2 objects (GCT0472, GCT0473)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part14_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:39.982_0000COdg: 2 objects (GCT0474, GCT0475)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part15_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T07:17:10.243_0000COdr: 1 objects (GCT0480) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_x3_W84_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T07:17:15.858_0000COdt: 4 objects (GCT0051, GCT0059, GCT0087, GCT0110)"
    - path: findings/code/gct-archive-407-tnos/GCT0296_W84.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T12:40:57.339_0000COgI: 1 objects (GCT0296)"
    - path: findings/code/gct-archive-407-tnos/GCT0495.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:54.500_0000COlc: 1 objects (GCT0495)"
    - path: findings/code/gct-archive-407-tnos/GCT0496.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:55.935_0000COld: 1 objects (GCT0496)"
    - path: findings/code/gct-archive-407-tnos/GCT0497.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:57.156_0000COle: 1 objects (GCT0497)"
    - path: findings/code/gct-archive-407-tnos/GCT0498.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:58.406_0000COlf: 1 objects (GCT0498)"
    - path: findings/code/gct-archive-407-tnos/GCT0499.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:59.656_0000COlg: 1 objects (GCT0499)"
    - path: findings/code/gct-archive-407-tnos/GCT0500.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:00.907_0000COlh: 1 objects (GCT0500)"
    - path: findings/code/gct-archive-407-tnos/GCT0501.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:02.109_0000COli: 1 objects (GCT0501)"
    - path: findings/code/gct-archive-407-tnos/GCT0502.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:03.352_0000COlj: 1 objects (GCT0502)"
    - path: findings/code/gct-archive-407-tnos/GCT0503.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:04.603_0000COlk: 1 objects (GCT0503)"
    - path: findings/code/gct-archive-407-tnos/GCT0504.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:05.825_0000COll: 1 objects (GCT0504)"
    - path: findings/code/gct-archive-407-tnos/GCT0505.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:07.050_0000COlm: 1 objects (GCT0505)"
    - path: findings/code/gct-archive-407-tnos/GCT0506.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:08.296_0000COln: 1 objects (GCT0506)"
    - path: findings/code/gct-archive-407-tnos/GCT0507.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:09.574_0000COlo: 1 objects (GCT0507)"
    - path: findings/code/gct-archive-407-tnos/GCT0508.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:10.795_0000COlp: 1 objects (GCT0508)"
    - path: findings/code/gct-archive-407-tnos/GCT0509.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:12.011_0000COlq: 1 objects (GCT0509)"
    - path: findings/code/gct-archive-407-tnos/GCT0510.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:13.271_0000COlr: 1 objects (GCT0510)"
    - path: findings/code/gct-archive-407-tnos/GCT0511.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:14.500_0000COls: 1 objects (GCT0511)"
    - path: findings/code/gct-archive-407-tnos/mpc_gct0512_20261212_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T10:20:33.836_0000COpg: 1 objects (GCT0512) (rows sent inside a merged file with other objects; this is its block, byte-identical)"
    - path: findings/code/gct-archive-407-tnos/mpc_cfhtv_031_20261212_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T13:49:37.196_0000COrH: 1 objects (GCT0513)"
    - path: findings/code/gct-archive-407-tnos/GCT0514_W84.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T22:07:53.917_0000COvq: 1 objects (GCT0514)"
    - path: findings/code/gct-archive-407-tnos/GCT0516_W84.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T22:15:37.946_0000COvs: 1 objects (GCT0516)"
  repo: "https://github.com/gioelecerati/OrbitSift/tree/v0.1.0"
  data_inputs: "NOIRLab Astro Data Archive (DECam images, NSC DR2), CADC (CFHT MegaCam), SMOKA and HSC-SSP PDR (Subaru HSC); Rubin public alerts for a few arc extensions"
credit:
  observed_by: "Archival public programs: DECam/Blanco (W84, 382 objects), CFHT MegaCam (568 and T14, 109), Subaru HSC (T09, 35)"
  measured_by: "Gioele Cerati"
  found_by: "Gioele Cerati (@gioelecerati)"
data:
  survey: "DECam archival images 2013–2026, NOIRLab Source Catalog DR2, CFHT MegaCam and Subaru HSC archives"
  release: "Public archive data as of Oct–Dec 2026"
  usage_rules: "Public archival data; credit to the original programs, NOIRLab, CADC and NAOJ"
known_check:
  date: "2026-12-10"
  sources: ["MPCORB.DAT and Distant.txt (MPC), MPC comet list, checked per object at registration (Oct–Dec 2026) with orbit fits counted", "Skydex findings (orbit and same-exposure position match, 2026-12-10)"]
  result: "No identification with known numbered or designated objects at registration. 13 objects match candidates later or independently posted on Skydex by others (see catalog.csv)."
reported_to: "MPC: 381 of 470 submitted (2 designated: 2026 WM7, 2026 XB1; the rest pending). The other 89: not yet."
---

## Evidence
All objects come from my own linking of moving sources in public archival data, mostly DECam: the NOIRLab Source Catalog DR2 for 2013–2019 and my own catalogs of DECam images for 2020–2026, with CFHT MegaCam and Subaru HSC archives for other fields and for precoveries. Every link was refitted with Find_Orb (DE440) and kept only with a bound orbit at sub-arcsecond residuals (typically 0.05–0.15″).

Since mid-November 2026, every new candidate and every unusual orbit was also checked on the images: a sum of the exposures along the predicted track, compared with off-track control sums, and a check that the source is absent from the same position on other nights. In the main DECam 2020–2026 run, control runs on shifted data gave 0 false links in 26,514 trials for the link classes that were kept.

The method and the first part of the sample are described in arXiv:2611.14330. The linking code is public (OrbitSift).

## Measured
For each object, catalog.csv lists the orbital elements (a, e, i, longitude of node, argument of perihelion), H_V, the date range of the observations, the number of nights and positions, and the MPC submission status. The full 3D orbit is shown here only for the lead object, GCT0136 (heliocentric osculating elements from Find_Orb; the catalog gives barycentric elements).

## Inferred
Dynamical classes come from the osculating orbits, plus short integrations for the resonant and detached objects. They are marked "(provisional)" where the integration or the orbit is not yet decisive. Diameters assume an albedo between 0.05 and 0.15.

## Confidence
Most orbits are well determined (≥ 2 oppositions). GCT0514, GCT0516 and GCT0517 were seen at one opposition each: their perihelion distance and inclination are well measured, their semi-major axis less so (see their own pages). The objects added on 13 Dec 2026 with short or two-season arcs, with formal 1σ uncertainties from Find_Orb (heliocentric; the real uncertainty of a one-opposition orbit is larger):
- GCT0518: 68 days (2022), 51 positions on 8 nights; a 53.8 ± 0.3 AU, e 0.355 ± 0.004. Near the 5:2 resonance, not integrated.
- GCT0538: 133 days (2021), 129 positions on 26 nights; heliocentric a 42.018 ± 0.004 AU, e 0.1031 ± 0.0009 (Find_Orb, rms 0.10″).
- GCT0521 and GCT0522: 33 days (March–April 2026), 19 and 14 positions; a 5.163 ± 0.001 and 5.273 ± 0.001 AU. For each, 500 of 500 orbits drawn from the uncertainty librate around L4 over 10 kyr.
- GCT0523: 389 days, 2 oppositions (2020–2021), 14 positions; a 52.5 ± 0.1 AU, q 48.5 ± 0.9 AU (q stays above 45 AU at 3σ, so the detached class holds).
- GCT0526: 386 days, 2 oppositions (2006–2007), 9 positions; q 40.5 ± 1.3 AU, still loose.

The identification check is a judgment based on counted orbit fits against the MPC catalogs. Some objects may have been designated by others after my check.

Eight objects of this catalog were found independently by others, who reported them to the MPC first or on the same day; they should be credited to them:
- Paul Barbaste ([decam-archive-tnos-mpc-2026-11-15](https://skydex.org/decam-archive-tnos-mpc-2026-11-15) and later findings): GCT0438 = PBT08 (MPC 2026-11-07), GCT0124 = PBFP08, GCT0261 = PBFE61, GCT0308 = PBFE27 (MPC 2026-11-15), GCT0253 = PBQ3P13, GCT0254 = PBQ3P08 (MPC 2026-11-17).
- Nassim Louissi: GCT0463 = VRG52A (MPC 2026-12-10).
- Marce Coll: GCT0280 = MC-KBO01, linked from isolated tracklets and sent to the MPC on 2026-12-10, the same day as my positions.
Each match was checked position by position (same-night rows within 5″). My later report of GCT0124 added its 2020–2024 DECam positions.

## Left out
- Mean anomalies, epochs and the measured positions are not published here, except for the lead object and for the objects whose positions were sent to the MPC up to 12 Dec 2026 (ADES files attached, exactly as sent). For objects and extensions submitted from 13 Dec 2026 on, only the orbital elements are given; their positions are with the MPC.
- Other objects with a single opposition or an undetermined orbit are not included. The exceptions are GCT0514, GCT0516 and GCT0517, unusual orbits with a well-measured perihelion and inclination, each with its own page (skydex.org/gct0514, skydex.org/gct0516, skydex.org/gct0517), and GCT0518, GCT0538, GCT0521 and GCT0522 (uncertainties under Confidence).
- Objects that turned out to be earlier sightings of objects designated by others (precoveries) are not included: they are not discoveries.

## Open questions
- Follow-up astrometry to confirm the extreme and retrograde orbits.
- Long-term integrations to confirm the resonant classes.

## Reproduce
OrbitSift v0.1.0 (https://github.com/gioelecerati/OrbitSift, Zenodo record 24568670). Input data come from the public NOIRLab archive.

AI disclosure: the search, the fits and the checks were run with AI agents (Claude and Gemini) under my direction. Every object was checked against the images and the MPC catalogs before registration.

## Corrections
- 2026-12-10: first posting.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:12:25.155_0000COa5; 5 objects). MPC count updated to 56 of 407.
- 2026-12-10: added DECam cutouts of the lead object GCT0136 (2019 and 2023, single exposures, object at the centre; each frame checked against an earlier exposure of the same spot without the object).
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:17:26.683_0000COa6; 10 objects). MPC count updated to 66 of 407.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:30:27.399_0000COa8; 4 objects). MPC count updated to 70 of 407.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:43:36.041_0000COaE, 2026-12-10T20:43:43.068_0000COaF; 37 objects). MPC count updated to 107 of 407.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:57:36.738_0000COaI; 5 objects). MPC count updated to 112 of 407.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T21:03:47.566_0000COaO; 6 objects). MPC count updated to 118 of 407.
- 2026-12-11: added the ADES files sent to the MPC on 2026-12-10/11 (submissions 2026-12-10T23:06:10.616_0000CObS, 2026-12-10T23:06:12.432_0000CObT, 2026-12-10T22:14:16.006_0000CObD, 2026-12-11T01:39:30.935_0000CObh, 2026-12-11T01:44:55.475_0000CObj, 2026-12-11T01:44:56.906_0000CObk, 2026-12-11T01:56:42.645_0000CObo, 2026-12-11T02:30:01.951_0000COc2, 2026-12-11T02:44:17.634_0000COcA, 2026-12-11T06:47:36.448_0000COdX, 2026-12-11T06:54:28.168_0000COdb, 2026-12-11T06:54:30.885_0000COdc, 2026-12-11T06:54:34.038_0000COdd, 2026-12-11T06:54:37.087_0000COde, 2026-12-11T06:54:39.982_0000COdg, 2026-12-11T07:17:10.243_0000COdr, 2026-12-11T07:17:15.858_0000COdt; 122 objects). MPC count updated to 180 of 407.
- 2026-12-11: removed the ADES file of submission 2026-12-10T20:43:36.041_0000COaE, which the MPC rejected (more than 99 observation blocks); its rows were resent as 2026-12-10T23:06:10.616_0000CObS and 2026-12-10T23:06:12.432_0000CObT (attached), with 3 rows that matched other observers' unidentified tracklets left out.
- 2026-12-11: credited the eight objects found independently by P. Barbaste, N. Louissi and M. Coll (section Confidence).
- 2026-12-12: +17 objects GCT0495–GCT0511 (archival CFHT MegaCam 2004–2016, ≥ 2 oppositions each), total 424. Added the ADES files of 18 accepted MPC submissions (GCT0296: 2026-12-11T12:40:57.339_0000COgI; GCT0495–GCT0511: 2026-12-12T00:21:54.500_0000COlc to 2026-12-12T00:22:14.500_0000COls). GCT0296 row updated (arc 2013–2023, 21 nights, class resonant 9:4). MPC count updated to 198 of 424.
- 2026-12-12: H_V and diameters recomputed for all objects with one convention: H_V is now the Find_Orb value (orbit from the object's own positions, H-G phase law with G = 0.15, Find_Orb's band-to-V shifts) instead of the median r magnitude + 0.25 at the discovery distance (new values lower by 0.3 mag on median). CFHT MegaCam gri magnitudes are calibrated on Pan-STARRS r and are now treated as r (as w they came out 0.3-0.4 mag too bright). GCT0495-GCT0511 now have H_V and diameters. Same day: our DECam magnitudes measured on the images had been calibrated on Gaia G for every filter and labelled with the exposure's filter (g about 0.8 mag too bright, i and z about 0.5 too faint); they are now recalibrated in the band of each exposure (Gaia G/BP/RP colour terms, the same stars) and H_V and diameters are recomputed from them.
- 2026-12-12: +2 objects GCT0512 and GCT0513 (archival CFHT MegaCam 2010–2013, 2 oppositions each; H_V from the CFHT catalogue magnitudes of the same exposures), total 426. Added the ADES files of their accepted MPC submissions (GCT0512: 2026-12-12T10:20:33.836_0000COpg; GCT0513: 2026-12-12T13:49:37.196_0000COrH). MPC count updated to 200 of 426.
- 2026-12-12: +2 single-opposition objects on unusual orbits, each with its own page: GCT0514 (high-inclination Centaur, i 64°, perihelion 2029, DECam 2025) and GCT0516 (retrograde, comet-like, i 101°, q 5.9 AU, DECam 2026), total 428. Added the ADES files of their accepted MPC submissions (GCT0514: 2026-12-12T22:07:53.917_0000COvq; GCT0516: 2026-12-12T22:15:37.946_0000COvs). MPC count updated to 202 of 428.
- 2026-12-13: +10 objects GCT0517–GCT0526, total 438: GCT0517 (Jupiter-crossing Centaur, one opposition, own page), GCT0518 and GCT0519 (DECam COSMOS 2022, one opposition), GCT0520 (Uranus-crossing Centaur, DECam 2018–2025), GCT0521 and GCT0522 (Jupiter Trojans at L4, DECam 2026, 33-day arcs), GCT0523–GCT0526 (CFHT MegaCam, 2 oppositions each). All accepted by the MPC for processing (GCT0517: 2026-12-13T00:06:14.053_0000COwW; GCT0518: 2026-12-13T01:10:58.981_0000COwm; GCT0519: 2026-12-13T01:11:00.863_0000COwn; GCT0520: 2026-12-13T09:16:25.436_0000COyT; GCT0521: 2026-12-13T09:16:31.854_0000COyU; GCT0522: 2026-12-13T09:16:38.270_0000COyV; GCT0523: 2026-12-13T09:16:44.591_0000COyW; GCT0524: 2026-12-13T09:16:50.954_0000COyX; GCT0525: 2026-12-13T09:16:58.245_0000COyY; GCT0526: 2026-12-13T09:17:04.870_0000COyZ). MPC count updated to 212 of 438. GCT0458, GCT0496, GCT0506 and GCT0510 updated with archival CFHT extensions, also sent to the MPC (GCT0458: 2026-12-13T09:17:11.495_0000COya; GCT0496: 2026-12-13T09:17:18.019_0000COyb; GCT0506: 2026-12-13T09:17:24.457_0000COyc; GCT0510: 2026-12-13T09:17:31.021_0000COyd): new elements, arcs and counts in catalog.csv. From this update on, only orbital elements are posted here, no ADES files.
- 2026-12-13: MPC count updated to 355 of 438: 143 more objects were submitted to the MPC on 13 Dec 2026 as part of the archival backlog (submission IDs 2026-12-13T09:12:59.460_0000COyL to 2026-12-13T09:14:14.234_0000COyR, all accepted for processing). submitted_to_mpc updated in catalog.csv; no other change.
- 2026-12-14: +19 objects with orbits from 2 or more oppositions (archival CFHT MegaCam 2011–2025), total 457: GCT0527, GCT0528, GCT0529, GCT0530, GCT0531, GCT0532, GCT0533, GCT0534, GCT0535, GCT0536, GCT0537, GCT0543, GCT0544, GCT0545, GCT0546, GCT0547, GCT0548, GCT0549, GCT0550. All accepted by the MPC for processing (submission IDs 2026-12-14T11:01:50.233_0000CP9v to 2026-12-14T11:06:10.363_0000CPAJ). GCT0519 updated with its 2021 DECam observations (2026-12-14T11:01:38.035_0000CP9u): arc 2021–2022, 2 oppositions, new elements in catalog.csv. MPC count updated to 374 of 457. Orbital elements only, no positions.
- 2026-12-15: +7 objects, total 464. GCT0551, GCT0552, GCT0553 and GCT0554: orbits from 2 oppositions (archival CFHT MegaCam 2009–2011), submitted to the MPC (submission IDs 2026-12-14T12:16:22.153_0000CPDz to 2026-12-14T12:16:56.461_0000CPE2). GCT0555 and GCT0556: orbits from 2 or more oppositions (archival DECam 2016–2021), not yet submitted. GCT0538: one opposition (DECam 2021, 26 nights, 133 days), submitted to the MPC (2026-12-14T11:03:54.526_0000CPA7). MPC count updated to 379 of 464. Orbital elements only, no positions.
- 2026-12-16: +1 object, total 465. GCT0139: second opposition found in archival DECam images of 2019, so its orbit now rests on 2019 and 2025–2026 (23 positions on 16 nights; hot classical, a 43.70 AU, e 0.098, i 10.8°). Its 2025–2026 positions were accepted by the MPC for processing; the 2019 ones are not yet submitted. GCT0555 and GCT0556: elements refreshed after their positions were re-measured. MPC count 380 of 465. Orbital elements only, no positions.
- 2026-12-17: +2 objects with orbits from 2 oppositions (archival DECam 2021–2023), total 467. GCT0542: hot classical, high-inclination (a 43.33 AU, e 0.074, i 33.0°; 45 positions on 15 nights, 2021-12-28 to 2023-03-25); 29 of its 45 positions were submitted to the MPC on 12 and 14 Dec 2026. GCT0557: inner classical (a 38.51 AU, e 0.025, i 19.9°; 31 positions on 10 nights, 2022-01-03 to 2023-03-25); not submitted to the MPC. Neither matches a known object (Find_Orb fits against the distant-object and MPCORB lists). MPC count 381 of 467. Orbital elements only, no positions.
- 2026-12-18: +3 objects with orbits from 2 oppositions, total 470; +1 orbit extended. GCT0559 (cold classical, a 44.56 AU, e 0.098, i 2.5°; 20 obs on 4 nights, 2016-04 to 2017-01) and GCT0560 (cold classical, a 43.16 AU, e 0.059, i 2.5°; 19 obs on 4 nights, 2016-04 to 2017-02): observations are Subaru HSC (T09) tracklets of other observers in the MPC Isolated Tracklet File (ITF); ours is the linkage and orbit (confirmed on 2 additional HSC nights each); not submitted to the MPC. GCT0562 (hot classical, high-inclination, a 42.10 AU, e 0.137, i 23.1°; 10 DECam W84 obs on 6 nights, 2024-01-29 to 2025-05-28, arc 485 d; LS DR10 AB H_V 6.50 ± 0.32 with ~0.5 mag rotational brightening on 2025-05-19, Find_Orb H 6.3): not submitted to the MPC. GCT0371: elements and arc updated to 3 oppositions (2022-08-25 to 2025-01-04, 13 obs on 13 nights, arc 863 d; barycentric a 40.950 AU, e 0.1286, i 27.677°; Find_Orb 13/13 rms 0.119"). MPC count 381 of 470. Orbital elements only, no positions.
