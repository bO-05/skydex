---
parent: roman-gaia-dr4-grav-lens-candidates
id: hunt-audit
title: "Hunt Audit: All Four Claimed Candidates Refuted as Foreground Milky Way Stars by Gaia DR4 Proper Motions (13.7-107.2 Sigma)"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: "Live ESA Gaia DR4 TAP queries refute all four claimed strong-lens / dual-AGN / QSO-pair candidates: every single system contains a confirmed Milky Way foreground star with 13.7-107.2 sigma proper motion and P_STAR >= 0.953, violating the authors' own Cut 3 (pm_sig < 4)."
evidence:
  - label: "DR4Gaia1618+5522"
    value: "REFUTED: primary DR4 1429444899421944192 (G=18.32) has pm = 5.122 mas/yr (pm_sig = 107.23 sigma), plx = 0.217 +/- 0.075 mas (2.88 sigma), P_STAR = 0.9535, P_QSO = 7.1e-10"
  - label: "DR4Gaia0323-3705"
    value: "REFUTED: primary DR4 4854553435330302592 (G=20.66) has pm = 11.453 mas/yr (pm_sig = 48.71 sigma), P_STAR = 0.9982; companion 4854553435331916800 also P_STAR = 1.000, P_QSO = 1.7e-11"
  - label: "DR4Gaia1750+6415"
    value: "REFUTED: companion DR4 1440729913106773120 (G=19.84) next to z=0.6367 AGN has pmdec = -2.008 +/- 0.147 mas/yr (pm_sig = 13.66 sigma), P_STAR = 1.000, wasserstein = 0.834"
  - label: "DR4Gaia1837+3913"
    value: "REFUTED: companion DR4 2098049059758658176 (G=20.27, BP-RP=1.78) next to QSO (BP-RP=0.39) has pm = 3.337 mas/yr (pm_sig = 18.58 sigma), P_STAR = 1.000"
---

## Findings

**Live ESA Gaia DR4 astrometric audit (`gaiadr4.gaia_source` & `gaiadr4.grav_lens_component`):**
Direct queries to the live ESA Gaia DR4 TAP service refute **all four (4/4)** claimed strong-lens, dual-AGN, and QSO-pair candidates as **chance alignments involving foreground Milky Way stars** (`RUWE = 0.98–1.03`, `classprob_dsc_combmod_star = 0.953–1.000`, `pm_sig = 13.66σ–107.23σ`):

1. **`DR4Gaia161817.586+552225.13` (flagship 8-band Tier-1 candidate):**
   - Primary component (`matched_source_id = 1429444899421944192`, $G = 18.322$, `BP-RP = 0.867`): **`pmra = -4.3293 ± 0.0485 mas/yr` (`89.3σ`), `pmdec = -2.7371 ± 0.0461 mas/yr` (`59.4σ`), total `pm = 5.122 mas/yr` (`pm_sig = 107.23σ`)**, `parallax = 0.217 ± 0.075 mas` (`2.88σ`), `RUWE = 1.032`, **`P_STAR = 0.9535`**, `P_QSO = 7.14 × 10⁻¹⁰`.
   - Conclusion: A foreground Milky Way star projected $0.70''$ onto a background galaxy (which explains the extended red Sérsic residual in Roman `F158/F213`), not a lensed quasar or dual AGN.

2. **`DR4Gaia032326.933-370534.72` (4-band Tier-1 lens candidate):**
   - Primary component (`matched_source_id = 4854553435330302592`, $G = 20.659$, `BP-RP = 1.875`): **`pmra = +11.2864 ± 0.2338 mas/yr` (`48.3σ`), `pmdec = -1.9447 ± 0.3017 mas/yr` (`6.4σ`), total `pm = 11.453 mas/yr` (`pm_sig = 48.71σ`)**, `RUWE = 1.006`, **`P_STAR = 0.9982`**, `P_QSO = 2.36 × 10⁻⁹`.
   - Secondary component (`matched_source_id = 4854553435331916800`, $G = 21.309$, `BP-RP = 1.590`): also **`P_STAR = 1.000`**, `P_QSO = 1.67 × 10⁻¹¹`. (The field is also covered by Euclid DR1 Wide Survey and has 0 matches in ECLIPSE.)
   - Conclusion: Foreground Milky Way red star(s) projected near a galaxy — neither Gaia component is a quasar.

3. **`DR4Gaia175015.227+641521.72` (3-band NEP Tier-1 candidate):**
   - Component A (`matched_source_id = 1440729913107696640`, $G = 17.867$, `BP-RP = 0.319`): stationary (`pm_sig = 1.35σ`), `P_QSO = 1.000` — the previously known SIMBAD `z = 0.6367` AGN.
   - Component B (`matched_source_id = 1440729913106773120`, $G = 19.836$, `BP-RP = 1.120`): **`pmra = +0.0118 ± 0.1310 mas/yr`, `pmdec = -2.0081 ± 0.1470 mas/yr` (`pm_sig = 13.66σ`)**, `RUWE = 1.005`, **`P_STAR = 1.000`**, `P_QSO = 9.82 × 10⁻¹¹`. Furthermore, the authors' own `headline_candidates.csv` records `wasserstein_dist = 0.8335` (far outside their calibrated `0.009–0.140` lens range). (Field also covered by Euclid Q1/DR1 Deep Survey.)
   - Conclusion: Known $z = 0.6367$ AGN + projected foreground Milky Way star.

4. **`DR4Gaia183749.610+391309.89` (Class IV "achromatic QSO pair"):**
   - Component A (`matched_source_id = 2098049059754858240`, $G = 20.168$, `BP-RP = 0.388`): stationary (`pm_sig = 2.10σ`), `P_QSO = 1.000`.
   - Component B (`matched_source_id = 2098049059758658176`, $G = 20.268$, `BP-RP = 1.781` — **1.39 mag redder in Gaia BP-RP**): **`pmra = -2.9952 ± 0.1789 mas/yr` (`16.7σ`), `pmdec = +1.4720 ± 0.1824 mas/yr` (`8.1σ`), total `pm = 3.337 mas/yr` (`pm_sig = 18.58σ`)**, `RUWE = 0.982`, **`P_STAR = 1.000`**, `P_QSO = 1.20 × 10⁻¹⁰`.
   - Conclusion: Single QSO + projected foreground Milky Way red star (not an achromatic QSO pair).

**Root cause of pipeline failure:**
All four systems violate the authors' own pre-registered `RULES.md` Cut 3 (`pm_sig < 4.0` on BOTH components) and exceed their `pm_sig >= 6.0` threshold for confirmed Galactic stars (`Empirical Null Control 2`). In `gaiadr4.grav_lens_component`, each row carries a synthetic component `source_id` distinct from `matched_source_id` (the actual `gaiadr4.gaia_source.source_id`). Because Cut 3 accepted `NULL` astrometry (`or NULL`), a join bug on `source_id` vs `matched_source_id` (or an incomplete join on secondary components) allowed 4/4 high-proper-motion Milky Way stars to bypass astrometric rejection.

**Hunt fit & verdict:** Zero of four claimed novel candidates survive Gaia DR4 astrometry. **Verdict: Refuted — all four candidates are foreground Milky Way star superpositions (Tier F).**
