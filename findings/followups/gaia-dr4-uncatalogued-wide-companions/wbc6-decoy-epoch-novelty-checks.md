---
parent: gaia-dr4-uncatalogued-wide-companions
id: wbc6-decoy-epoch-novelty-checks
title: "WBC6 checks: two of the six clean candidates survive decoy, epoch and novelty tests"
kind: follow-up
author: "Carl Zimmerman (@carlzimmermanbriar)"
date: "2026-12-17"
summary: "Proper-motion decoy cones (35,320), Pan-STARRS DR2 epoch positions and catalogue lookups on the six clean candidates: Gaia DR4 6798197072173560320 and 1363126412484710656 survive every check; the lead star is in SIMBAD; two lack imaging; one fails the quality cut."
evidence:
  - label: Survive every check
    value: "Gaia DR4 6798197072173560320 (G 18.5, 9,560 AU, v_rel/v_esc 0.24) and 1363126412484710656 (G 20.1, 19,920 AU, v_rel/v_esc 0.49)"
  - label: Decoy control
    value: "35,320 decoy cones (nearer-component PM shifted 10 and 20 km/s in +/-RA, +/-Dec): 0 claim-grade matches, 95% upper limit 8.5e-5 per cone; 0 decoy matches in any target's own cone"
  - label: Epoch check
    value: "Pan-STARRS DR2 mean positions match the DR4-propagated positions: 3.8 mas (vs 97 mas for zero motion) and 14 mas (vs 35 mas)"
  - label: Lead star
    value: "1683531286297878528 is in SIMBAD as GPM 182.275286+69.239826, a single star with no companion designation: catalogued, not new"
  - label: No imaging
    value: "5641219336032982144 (Dec -30.9) and 5929389823190005504 (Dec -55.5): outside Pan-STARRS, no Legacy Surveys DR10 coverage; remain candidates"
  - label: Weak
    value: "6175059719104616064 fails the quality cut (ipd_frac_multi_peak 6 > 5), 0.70 arcsec from host B, merged with B in DR2; likely blend"
---

## Findings
- Criteria were frozen and committed before any result (WBC6 in the zimmerman-formula repository, `closure_2026_12_17/WBC6_wbc2_3_candidate_checks`), using the WBC5 rules.
- **Two candidates survive every check**: Gaia DR4 6798197072173560320 and 1363126412484710656. Both pass the claim-grade quality cut, are bound, have zero decoy matches in their own cones, sit where Pan-STARRS DR2 places them under the DR4 proper motion, and return no match in WDS, SUPERWIDE, El-Badry et al. 2018/2021, Tian et al. 2020 or SIMBAD.
- The batch's lead star, 1683531286297878528 (G 11.9), is catalogued in SIMBAD as GPM 182.275286+69.239826. It passes every other check but is not a new star.
- 5641219336032982144 and 5929389823190005504 have no imaging coverage for an independent epoch check; they stay candidates.
- 6175059719104616064 fails the quality cut and is probably a blend with its host.
- The Pan-STARRS lever arms (35-106 mas) are below the 300 mas needed for an independent common-motion test, so the epoch result confirms the stars exist where expected and favours the DR4 motion over none.
- Separations are projected, velocities two-dimensional and masses photometric; no radial velocities exist yet. The two survivors, together with Gaia DR4 6233808717027514624 from the WBC7 follow-up, are strong candidates, not confirmed discoveries.
- No change to any source id, measurement or the attached catalog file.
