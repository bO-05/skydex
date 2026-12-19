---
id: gaia-dr4-uncatalogued-wide-companions
name: Uncatalogued co-moving companions to Gaia DR4 wide binaries (WBC2–WBC5)
batch_count: 13
short_description: "Thirteen uncatalogued candidate companions to Gaia DR4 wide binaries; two survive decoy, epoch and novelty checks"
claim: "Thirteen bound, co-moving companion candidates to Gaia DR4 wide binaries; after decoy, epoch and novelty checks (WBC6 follow-up) two, Gaia DR4 6798197072173560320 and 1363126412484710656, survive as strong candidates absent from WDS, SUPERWIDE, El-Badry et al. 2018/2021, Tian et al. 2020 and SIMBAD. The rest are candidates or flagged."
claim_type: new discovery
kind: wide binary companion
moving: false
discoverer: "Carl Zimmerman (@carlzimmerman)"
discovered_date: "2026-12-17"
viewer: sky-cutout
images:
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: "12.4 arcsec = 2,291 AU at 184 pc"
coords:
  ra_deg: 182.274182
  dec_deg: 69.239706
identifiers:
  - "Gaia DR4 1683531286297878528 (lead candidate C)"
  - "Gaia DR4 1683531389377093376 (lead host A)"
  - "Gaia DR4 1683531389376572160 (lead host B)"
  - "GPM 182.275286+69.239826 (lead star catalogue name, no companion designation)"
  - "Gaia DR4 6798197072173560320, 1363126412484710656, 987835129391636992, 5996666259636826880 (wave7A candidates)"
  - "Gaia DR4 5641219336032982144, 5929389823190005504, 6175059719104616064 (Chae candidates)"
  - "Gaia DR4 10352730904258432, 152390735360582784, 2018146793889366272, 5853787055746710528, 1903325477461834624 (flagged candidates)"
summary_rows:
  - label: batch
    value: "2 strong candidates after WBC6 checks (of 8 first called clean) + 5 flagged"
  - label: lead separation
    value: "12.45 arcsec (2,291 AU projected) at 184 pc"
  - label: lead G / parallax
    value: "11.91 / 5.427 +/- 0.005 mas"
  - label: lead v_rel / v_esc
    value: "0.36 / 1.55 km/s = 0.23"
  - label: lead quality
    value: "RUWE 0.98, AEN 0, ipd 0, 99 transits, no DR4 NSS entry"
  - label: catalogues
    value: "no entry in WDS, SUPERWIDE, ER18, ER21, Tian+2020, NESSI, Moschella+2022, Gonzalez-Payo+2023"
reproduce:
  command: "python3 findings/code/gaia-dr4-uncatalogued-wide-companions/summarize.py"
  files:
    - path: findings/code/gaia-dr4-uncatalogued-wide-companions/companion_candidates.csv
      label: "13 uncatalogued wide-binary companion candidates (8 clean + 5 flagged), with source ids, astrometry and velocities"
    - path: findings/code/gaia-dr4-uncatalogued-wide-companions/summarize.py
      label: "Catalog summary counts"
  data_inputs: "Gaia DR4 all-source astrometry (ESA Gaia TAP) 30 kAU/d cones around Chae and wave7A wide-binary pairs and the 8,769 DR4 candidate pairs; audit notes WBC2-WBC5 in the zimmerman-formula repository (information only)."
credit:
  observed_by: "ESA Gaia"
  measured_by: "Gaia DR4 astrometry"
  found_by: "Carl Zimmerman"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public ESA Gaia archive data"
known_check:
  date: "2026-12-17"
  sources: ["WDS (B/wds/wds)", "SUPERWIDE (Hartman & Lepine 2020)", "El-Badry & Rix 2018", "El-Badry, Rix & Heintz 2021", "Tian et al. 2020", "NESSI (J/AJ/170/91)", "Moschella et al. 2022", "Gonzalez-Payo et al. 2023", "SIMBAD", "Gaia DR4 NSS tables", "Skydex llms.txt"]
  result: "No entry in any checked catalogue for the eight clean candidates; the lead star carries only a GPM designation (no companion designation) and appears in VSX/ZTF as a rotational variable (Gaia DR3 1683531286297878528 ROT; ZTF18acidvhv), not as a companion. The flagged five are also uncatalogued; one has a TYC star name only."
reported_to: "not yet"
---

## Plain-language summary
Faint stars that travel through space alongside a widely separated pair of stars are easy to miss, and they matter because unseen companions can mimic or hide gravity signals at large separations. Gaia DR4's all-source astrometry lets us find them: we first reported eight candidates and flagged five more. Follow-up checks (decoy cones, Pan-STARRS epoch positions, catalogue lookups) leave two strong candidates; the lead star below turned out to be in SIMBAD as a single star, and the others lack imaging or fail a quality cut. See the WBC6 follow-up.

## Introduction
Wide binaries are laboratories for gravity at low acceleration, and a hidden third star changes a pair's apparent velocity. A complete census of such companions is therefore needed before the widest pairs can be used as clean test particles.

## Methods
We ran a cut-13 literal + orbit-aware third-star search in 30 kAU/d Gaia DR4 all-source astrometry cones around three parent samples: 13,413 wave7A DR4 wide binaries, 10,000 Chae binaries, and 3,804 Chae pairs with Newtonian internal acceleration below a0. Candidates required clean DR4 astrometry, a bound two-dimensional relative velocity (v_rel < v_esc) and no DR4 NSS entry, and were cross-matched against WDS, SUPERWIDE, El-Badry et al. 2018/2021, Tian et al. 2020, NESSI, Moschella et al. 2022, González-Payo et al. 2023, SIMBAD and the Skydex index. The same pipeline recovers catalogued companions at a high rate in the wave7A control sample (22 of 30 bound thirds).

## Results
Eight candidates are new: four from the wave7A sample (separations 0.71–19.9 kAU, G 18.5–20.4, v_rel/v_esc 0.24–0.71) and four from the Chae sample (0.12–2.29 kAU, G 11.9–20.5, v_rel/v_esc 0.23–0.53). All have RUWE 0.98–1.06, astrometric excess noise 0–1.53, no DR4 NSS entry and no catalogued counterpart; the brightest, a G = 11.91 star 2,291 AU from its host, appears in SIMBAD only as GPM 182.275286+69.239826. Follow-up checks (WBC6) leave two of the eight, Gaia DR4 6798197072173560320 and 1363126412484710656, as strong candidates; see the follow-up notes for the outcome of each. Five further uncatalogued co-movers (four from the a_N < a0 sweep and one from a widened G < 22 cone search) have RUWE 1.0–5.2, excess noise up to 14, or a 2.5σ parallax; they are listed as flagged, not claim-grade.

## Discussion
Velocities are two-dimensional and separations are projected; masses use a photometric mass–luminosity relation, and no radial velocities are available yet. Radial velocities (or Gaia DR5 parallaxes) would confirm or reject each candidate individually. The full 13-row catalog and summary script are attached.
