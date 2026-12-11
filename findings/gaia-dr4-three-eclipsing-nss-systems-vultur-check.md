---
id: gaia-dr4-three-eclipsing-nss-systems-vultur-check
name: "Gaia DR4 classifier already flags all three NSS eclipsers as ECL"
batch_count: 3
short_description: "Follow-up: vari_classifier prob_ecl 0.85-0.99; one system in IJspeert 2024"
claim: "Follow-up to https://skydex.org/gaia-dr4-three-eclipsing-nss-systems by Christopher Nolan: all three systems carry Gaia DR4 vari_classifier_result eclipsing probabilities of 0.85-0.99, and TIC 431663416 is an exact-TIC match in IJspeert et al. 2024. The eclipses stand; 'missed by Gaia' holds only for vari_eclipsing_binary, not for Gaia variability classification as a whole."
claim_type: confirmation
status: candidate
kind: TESS follow-up check
moving: false
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-11"
viewer: sky-cutout
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 63
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 358.40704
  dec_deg: 50.52916
  epoch_mjd: null
identifiers: ["TIC 431663416", "TIC 49621708"]
summary_rows:
  - label: verdict
    value: "EXTENDS / FLAGS novelty wording"
  - label: original finding
    value: "https://skydex.org/gaia-dr4-three-eclipsing-nss-systems"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Gaia DR4 ESA TAP (vari_classifier_result, vari_eclipsing_binary, nss_two_body_orbit); IJspeert et al. 2024 obaf-eb1 bulk; Chakraborty et al. 2020; ASAS-SN II/366; VSX B/vsx/vsx; Kostov et al. 2025 tables 2-3"
credit:
  observed_by: "ESA Gaia + NASA TESS (public archives)"
  measured_by: "Gilang Adam (Project VULTUR)"
  found_by: "Christopher Nolan (original finding); follow-up check by Gilang Adam"
data:
  survey: "Gaia DR4 + NASA TESS"
  release: "Gaia DR4 TAP; QLP light curves via MAST"
  usage_rules: "Public archive data; no proprietary restrictions"
known_check:
  date: "2026-12-11"
  sources: ["Gaia DR4 vari_classifier_result + vari_eclipsing_binary + nss_two_body_orbit (ESA TAP, by source_id)", "IJspeert+2024 obaf-eb1 bulk exact-TIC", "Chakraborty+2020, ASAS-SN II/366, VSX, Kostov+2025 vetted/unvetted cones 30 arcsec"]
  result: "prob_ecl 0.871 / 0.846 / 0.987 for the three systems; vari_eclipsing_binary empty for all three, as claimed. TIC 431663416 in IJspeert (score 1). Chakraborty/ASAS-SN/VSX/Kostov empty at the two TIC positions."
reported_to: "not yet"
---

## Evidence
The original claim is that three detached eclipsing Gaia DR4 NSS binaries were missed by Gaia vari_eclipsing_binary and VSX. That specific statement checks out: vari_eclipsing_binary is empty for all three source_ids, and VSX/ASAS-SN/Chakraborty/Kostov cones at TIC 431663416 and TIC 49621708 are empty.

Two facts the entry does not carry. First, Gaia DR4 vari_classifier_result already classifies these stars as eclipsing with high probability: Gaia DR4 1942136386795126144 prob_ecl 0.871, 1944007480709599872 best class ECL at 0.846, 2438047943740137984 best class ECL at 0.987. So Gaia's variability pipeline had flagged all three as eclipsing; only the dedicated eclipsing-binary table missed them. Second, TIC 431663416 (the 33.137 d system) is an exact-TIC match in the IJspeert et al. 2024 EB-candidate catalog (score 1).

NSS periods reproduce exactly from TAP (135.4009 d, 33.1371 d, and the triple's 2090.59 d outer plus 11.5622 d inner SB1). We did not re-derive the TESS eclipses.

## Measured
prob_ecl values and catalogue matches as above, queried 2026-12-11.

## Inferred
Eclipse and orbit claims unchanged. Novelty wording should narrow from "missed by Gaia" to "absent from vari_eclipsing_binary and VSX; classifier-flagged as ECL; one system previously EB-candidate-listed."
