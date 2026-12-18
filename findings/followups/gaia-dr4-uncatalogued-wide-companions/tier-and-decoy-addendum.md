---
parent: gaia-dr4-uncatalogued-wide-companions
id: tier-and-decoy-addendum
title: Tier and decoy note for the 13-candidate WBC2-WBC5 batch
kind: follow-up
author: "Carl Zimmerman (@carlzimmermanbriar)"
date: "2026-12-17"
summary: "Conservative tiering of the batch: six clean candidates, two mild-excess-noise candidates (AEN 0.93, 1.32), five flagged; no decoy cones were run for these waves and the WBC5 decoy rate implies about 2.4 chance hits in 27,217 cones."
evidence:
  - label: Conservative clean count
    value: "6: Gaia DR4 6798197072173560320, 1363126412484710656, 1683531286297878528, 5641219336032982144, 5929389823190005504, 6175059719104616064"
  - label: Mild excess noise
    value: "987835129391636992 (AEN 0.93) and 5996666259636826880 (AEN 1.32): new candidates, not clean"
  - label: Weakest clean candidate
    value: "6175059719104616064: 0.70 arcsec from its host, G 20.3; spurious-source separation regime"
  - label: Decoy expectation
    value: "no PM decoy cones run in WBC2-WBC4; WBC5 decoy rate 8.6e-5 per cone implies ~2.4 chance reliable+bound hits in 27,217 cones"
---

## Findings
- The attached catalog's `tier = clean` groups all eight uncatalogued candidates. A conservative tiering matching the repository review notes (WBC2/WBC3 READMEs, 2026-12-17) counts **six clean** candidates: 6798197072173560320, 1363126412484710656, 1683531286297878528, 5641219336032982144, 5929389823190005504, and 6175059719104616064. The other two, 987835129391636992 (AEN 0.93) and 5996666259636826880 (AEN 1.32), are new candidates with mild astrometric excess noise rather than clean.
- 6175059719104616064 (0.70 arcsec from its host, G 20.3) is the weakest of the six; separations near 0.7 arcsec are where spurious Gaia sources are common.
- These waves ran no proper-motion decoy cones. The WBC5 decoy rate (8.6e-5 reliable+bound false positives per cone) predicts about 2.4 chance hits across the 27,217 cones of WBC2-WBC4 (1.2 + 0.9 + 0.3), so the uncatalogued rows are candidates, not discoveries.
- No change to any source id, measurement or the attached catalog file; this is a reading note on the quality labels.
