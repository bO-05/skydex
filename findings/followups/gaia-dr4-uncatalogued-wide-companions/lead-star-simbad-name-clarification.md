---
parent: gaia-dr4-uncatalogued-wide-companions
id: lead-star-simbad-name-clarification
title: Lead star of the WBC2-WBC5 batch has a SIMBAD star name (GPM), not a companion designation
kind: correction
author: "Carl Zimmerman (@carlzimmermanbriar)"
date: "2026-12-17"
summary: "Claim wording 'absent from SIMBAD' is too broad: the lead star is in SIMBAD as GPM 182.275286+69.239826 (otype *) and in VSX/ZTF as a rotator, with no companion designation; the other seven clean candidates have no SIMBAD object at their positions."
evidence:
  - label: Lead star SIMBAD entry
    value: "GPM 182.275286+69.239826, otype *, 0.3 arcsec from Gaia DR4 1683531286297878528"
  - label: Lead star variability
    value: "VSX ROT for Gaia DR3 1683531286297878528; ZTF18acidvhv; stellar variability only"
  - label: Other seven
    value: "no SIMBAD object within 30 arcsec of the candidate position (host stars are catalogued separately)"
---

## Findings
- The parent claim states the eight clean candidates are "absent from ... SIMBAD". The lead star Gaia DR4 1683531286297878528 is in SIMBAD as GPM 182.275286+69.239826 (otype `*`), 0.3 arcsec from its DR4 position, and is a known rotator in VSX/ZTF (Gaia DR3 1683531286297878528 ROT; ZTF18acidvhv). Both are star catalogues, not companion identifications.
- The other seven clean candidates have no SIMBAD object within 30 arcsec of their positions. The only SIMBAD objects near them are their host stars (for example, ch09-973 host A is Gaia DR3 6175059714809384448 and the c01-637 host is TYC 3771-1134-1).
- Corrected statement: the eight candidates have no catalogued companion entry in WDS, SUPERWIDE, El-Badry et al. 2018/2021, Tian et al. 2020, NESSI, Moschella et al. 2022, González-Payo et al. 2023, the Gaia DR4 NSS tables, or SIMBAD; one star appears in SIMBAD only under its GPM designation. All other results and the attached catalog are unchanged.
