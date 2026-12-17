---
id: bd17-3346-c-gaia-dr4-comoving-companion
name: BD+17 3346 C (Gaia DR4 4550945633151517952)
short_description: "Uncatalogued M-dwarf companion 757 AU from a known wide binary"
claim: Gaia DR4 4550945633151517952 is a bound, co-moving third star of the wide binary BD+17 3346, absent from WDS, SUPERWIDE, El-Badry et al. 2021 and SIMBAD.
claim_type: new discovery
kind: wide binary companion
moving: false
discoverer: "Carl Zimmerman (@carlzimmerman)"
discovered_date: "2026-12-16"
viewer: sky-cutout
images:
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: 5.3 arcsec = 757 AU at 143 pc
coords:
  ra_deg: 267.3161587
  dec_deg: 17.6028591
identifiers:
  - "Gaia DR4 4550945633151517952 (C, new)"
  - "BD+17 3346 = Gaia DR4 4550945628856274560 = TYC 1556-2034-1 = TIC 44394706 (A)"
  - "Gaia DR4 4550945560137440000 (B, known wide companion at 48.36 arcsec)"
  - "Proposed system name: Zimmerman 1"
summary_rows:
  - label: separation from A
    value: '5.305" (757 AU projected), PA 169.4 deg'
  - label: G / BP-RP
    value: "16.41 / 2.10"
  - label: parallax (C vs A)
    value: "7.097 +/- 0.066 mas vs 7.007 mas"
  - label: proper motion (C)
    value: "(0.728, 10.888) mas/yr"
  - label: v_rel / v_esc (A-C)
    value: "0.39"
  - label: mass (photometric)
    value: "0.30 Msun"
  - label: DR4 astrometric acceleration (C)
    value: "5.9 sigma: inner companion candidate"
reproduce:
  command: "see Zenodo 10.5281/zenodo.25311993 (WBC1_search.py)"
  files:
    - path: findings/code/bd17-3346-c-gaia-dr4-comoving-companion/WBC1_seven_systems.csv
      label: The seven reliable bound third stars found in the search, with separations, velocities and catalogue status
    - path: findings/code/bd17-3346-c-gaia-dr4-comoving-companion/WBC1_epoch_check.csv
      label: Gaia DR2/DR3/DR4 reference-epoch positions of A, B, C against the DR4 proper motion
    - path: findings/code/bd17-3346-c-gaia-dr4-comoving-companion/WBC1_ps1_check.csv
      label: Pan-STARRS DR2 detections of A, B, C at the predicted positions
  data_inputs: "Gaia DR4 gaiadr4.all_source_astrometry cones around 8,769 wide-binary candidates (ESA Gaia TAP); full note, search script and tables in Zenodo 10.5281/zenodo.25311993"
credit:
  observed_by: "ESA Gaia; Pan-STARRS1"
  measured_by: "Gaia DR4 astrometry"
  found_by: "Carl Zimmerman"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public ESA Gaia archive data; Pan-STARRS DR2 public"
known_check:
  date: "2026-12-16"
  sources: ["WDS", "SUPERWIDE (Hartman & Lepine 2020)", "El-Badry & Rix 2018", "El-Badry, Rix & Heintz 2021 (J/MNRAS/506/2269)", "Tian et al. 2020", "SIMBAD", "Skydex llms.txt"]
  result: "Only the A-B pair is catalogued (El-Badry & Rix 2018, Tian et al. 2020); C appears in no pair and has no SIMBAD entry."
reported_to: "Zenodo 10.5281/zenodo.25311993 (2026-12-16); not yet to WDS"
---

## Plain-language summary
A faint red dwarf star sits just 5 arcseconds from the bright star BD+17 3346 and moves through space with it. It was not listed in any catalogue of double or multiple stars. Gaia DR4 also sees the new star wobbling, which hints that it has an unseen partner of its own. That would make the system a candidate four-star hierarchy.

## Introduction
BD+17 3346 (143 pc) is a known wide binary with a companion 48 arcsec away. Wide binaries are used to test gravity at low accelerations, and hidden third stars bias those tests. That makes it worth knowing how complete the triple census is.

## Methods
We searched the Gaia DR4 all-source astrometry cones around 8,769 wide-binary candidates for co-moving third stars, using an orbit-aware version of the standard triple cut. We required clean astrometry (quality_flag 0, not flagged unreliable) and a velocity relative to the host below the escape speed at the projected separation. Seven bound companions survive. Six are already catalogued, which serves as the control on the method. BD+17 3346 C is the one that is not.

## Results
C has G = 16.41 and BP-RP = 2.10 (photometric mass about 0.30 Msun). Its parallax (7.097 +/- 0.066 mas) and proper motion match A within errors. v_rel/v_esc is 0.39 at 757 AU projected. Gaia DR2, DR3 and DR4 positions follow the DR4 proper motion to within 0.25 mas, and Pan-STARRS DR2 detects it independently (9 detections, i = 15.75). C carries a 5.9 sigma Gaia DR4 astrometric-acceleration solution.

## Discussion
C has no valid radial velocity: the single DR4 RVS value is flagged invalid. A ground-based RV would confirm the bound triple in 3D and test the inner-companion reading of the acceleration. A fainter candidate in another system (G = 20.9, 15.5 kAU) is listed in the note but not claimed.
