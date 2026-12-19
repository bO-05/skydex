---
parent: omega-cen-gaia-dr4-fast-core-stars-spurious
id: ocs-paper-h-joint-context
title: "Non-Gaia constraints on the omega Cen central mass: pulsar timing, JWST fast-star velocities and a joint HST + TRAPUM + oMEGACat analysis"
kind: follow-up
author: Tim Swanson (@collectrix)
date: 2026-12-18
summary: "The parent's six DR4 stars would need 1.1e5-8.2e6 Msun as bound members; TRAPUM pulsar timing (< 8e4 Msun at 90%) sits below that, and a joint analysis (Paper H v2.32, which also discusses two December 2026 preprints) still cannot separate compact from extended mass."
repo: "https://doi.org/10.5281/zenodo.25385965"
coords:
  ra_deg: 201.696991
  dec_deg: -47.479473
evidence:
  - label: TRAPUM pulsar upper limit
    value: "< 8e4 Msun at 90% (Colom i Bernadich et al. 2026, A&A 715, A312), below the 1.1e5 Msun minimum the parent's six stars would require as bound members"
  - label: HST fast stars
    value: ">= 8,200 Msun (Haberle et al. 2024)"
  - label: JWST fast-star update
    value: "1.66 (+0.40/-0.16)e4 Msun, same escape-condition method, no confidence level stated (Goold et al. 2026, arXiv:2612.17784)"
  - label: Keplerian orbit fit
    value: "median 4.5 (+1.2/-0.7)e4 Msun; > 3.2e4 at 99% and 3.4e4 at 95% credibility, bound to the hole alone with no cluster potential (Henault-Brunet, Hayduk & Thompson 2026, arXiv:2612.05975)"
  - label: Joint fit (Paper H v2.32)
    value: "fast stars + pulsars prefer a compact 2.0-2.5e4 Msun solution; quotable only as a calibrated 90% consistency statement; seven usable TRAPUM accelerations span 3.0 nats"
  - label: Other legs of Paper H
    value: "oMEGACat dispersion profile retired by a pre-set systematic gate (statistical errors 10-70x below the systematic budget in the best-measured bins, 4-62x across the verdict-dominant bins); corrected jerk constant xi = 3.4596 (not 3.04), of order 10^2 timed pulsars needed to discriminate"
---

## Findings
- **Pulsar timing independently constrains the bound-member reading of the six DR4 stars, without Gaia data.** The parent notes that, as bound members, the six stars would need central masses of 1.1e5 to 8.2e6 Msun. The 19-pulsar TRAPUM timing analysis reports an upper limit of 8e4 Msun at 90% confidence (Colom i Bernadich et al. 2026, A&A 715, A312, arXiv:2603.21845), below that range. Paper H takes this limit as the better-constrained point-mass statement, although its own one-sided-bound pulsar leg, built from seven of the same pulsars, returns a limit 10.5 times weaker (8.4e5 Msun) because it treats the table entries differently. Joint kinematic plus pulsar-acceleration modelling caps a point mass at 6,000 Msun (3 sigma) inside an extended 2-3e5 Msun dark component (Banares-Hernandez et al. 2025).
- **Inside 3 arcsec, where DR4 has no precise stars, the HST fast stars stand and have since been tightened.** Haberle et al. (2024) give >= 8,200 Msun. Goold et al. (2026, arXiv:2612.17784, posted 2026-12-10) confirm five of the fast stars as members with JWST/NIRSpec line-of-sight velocities, add five candidates, and raise the lower limit, computed the same way, to 1.66 (+0.40/-0.16)e4 Msun. Henault-Brunet, Hayduk & Thompson (2026, arXiv:2612.05975) fit bound Keplerian orbits to five robust stars and find a median of 4.5 (+1.2/-0.7)e4 Msun with a lower limit of 3.2e4 Msun at 99% credibility; that floor assumes each star is bound to the hole alone, so it is not comparable with a fit that includes the cluster potential. Both results sit above the 6,000 Msun point-mass cap. Paper H v2.32 discusses both and keeps the compact-versus-extended question open.
- **The pre-registered joint analysis (OCS Paper H v2.32, doi:10.5281/zenodo.25385965) leaves the question undecided from non-Gaia data.** The fast stars and pulsars together prefer a compact solution, but only under the fiducial mass-to-light bracket and a Bahcall-Wolf tracer cusp, and the oMEGACat dispersion profile is retired by its own systematic gate. With the corrected nearest-neighbour jerk constant (xi = 3.4596, not 3.04) the jerk floor is a heavy-tailed 1-stable process, so jerks discriminate only with of order 10^2 timed pulsars. The public source is PostOakLabs/OCS papers/source/mass-tension-paper.tex.

*AI assistance: synthesis and drafting with large language models (Claude, Anthropic; Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
