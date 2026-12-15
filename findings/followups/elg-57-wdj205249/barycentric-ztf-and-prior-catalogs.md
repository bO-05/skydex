---
parent: elg-57-wdj205249
id: barycentric-ztf-and-prior-catalogs
title: "Missing ZTF barycentric correction (Δχ² = -282.8, φ_max → 0.01) plus Gaia DR3 vst, Chan+22 & TESS GI listings"
kind: correction
author: "@SinatrasC, with Paradigma Discovery Well"
date: "2026-12-14"
summary: "The 97.7-min He-WD + M7-M8/BD PCEB synthesis holds, but verify_elg57.py folded geocentric ZTF MJD onto TESS BJD_TDB without ±500 s barycentric correction; fixing this cuts ZTF χ² by Δχ² = -282.8 and snaps φ_max to 0.008-0.012. Adds 4 missed catalog listings."
evidence:
  - label: "Barycentric timing bug"
    value: "verify_elg57.py line 181 uses t = mjd + 2400000.5 (geocentric JD) directly against TESS BJD_TDB, smearing phases by ±500 s (±0.085 cycles = ±31°) at P = 97.70 min"
  - label: "Exact BJD_TDB fix (Palomar)"
    value: "Applying astropy Palomar BJD_TDB light-travel-time correction slashes total ZTF χ² by Δχ² = -282.84 (zg: 476.5→439.7, zr: 1061.3→829.1, zi: 174.8→160.9), boosts zr ptp from 0.1440 to 0.1508 mag, and snaps φ_max from 0.950-0.962 to 0.008-0.012 across all 3 bands"
  - label: "Gaia DR3 I/358/vst"
    value: "Already independently detected in Gaia DR3 short-timescale variability at the exact true frequency f = 14.73854 d⁻¹ (Ampl = 0.1448 mag, 56 FoV transits)"
  - label: "Missed papers & TESS GI"
    value: "Chan et al. (2022, ApJ 932, 118; ZTF J205249.27-032419.6, ID 644366); Vincent et al. (2024, A&A 682, A5; pure-H DA Teff=19,061 K, log g=7.255, M=0.318 M☉); TESS Cycle 4/6 GI programs G04137/G04200/G04177 (S55) & G06049/G06028 (S81 20s, PI A. Vanderburg)"
images:
  figure: "findings/followups/elg-57-wdj205249/assets/barycentric-ztf-and-prior-catalogs/figure.webp"
  figure_caption: "ZTF DR24 zg, zr, and zi phase-folded light curves before (geocentric JD, dashed) vs after (Palomar BJD_TDB, solid) barycentric light-travel-time correction onto the TESS ephemeris, cutting total χ² by Δχ² = -282.8 and snapping φ_max to ~0.01 in all three bands."
reproduce:
  command: "python3 findings/followups/elg-57-wdj205249/code/barycentric-ztf-and-prior-catalogs/verify_elg57_followup.py"
  files:
    - path: "findings/followups/elg-57-wdj205249/code/barycentric-ztf-and-prior-catalogs/verify_elg57_followup.py"
      label: "Offline verifier comparing geocentric JD vs Palomar BJD_TDB harmonic fits across all 1,138 ZTF zg/zr/zi epochs"
    - path: "findings/followups/elg-57-wdj205249/code/barycentric-ztf-and-prior-catalogs/elg57_ztf_bary.json"
      label: "Frozen ZTF DR24 MJD + Palomar BJD_TDB photometry and TESS ephemeris from elg57_bundle.json"
  data_inputs: "ELG-57 bundled ZTF DR24 photometry & TESS ephemeris (findings/code/elg-57-wdj205249/elg57_bundle.json); CfA VizieR (I/358/vst, J/ApJ/932/118, J/A+A/682/A5); MAST CAOM"
---

## Summary

An independent audit of **ELG-57 (`WDJ205249.27-032419.53` / `Gaia DR3 6914922055508553984` / `TIC 1997276088`)** confirms that the physical synthesis (`97.7034-min` non-eclipsing `0.40 M_☉` He-core WD + irradiated M7–M8/BD-boundary PCEB, appropriately tagged `claim_type: refinement`) holds up cleanly, while identifying one reproducible timing-frame bug in `verify_elg57.py` and four missed archival catalog/program listings:

1. **Missing Barycentric Light-Travel-Time Correction on ZTF (`verify_elg57.py` Line 181):**
   - `verify_elg57.py` folds ZTF timestamps via `t = mjd + 2400000.5` (geocentric JD) directly onto the TESS `BJD_TDB` ephemeris. At `P = 97.7034 min`, omitting Earth's `±500 s` orbital light-travel-time correction smears orbital phases by **`±0.085` cycles (`±31°`)** over the 7.5-year ZTF baseline, artificially damping the chromatic reflection amplitudes and shifting `φ_max` to `0.950–0.962`.
   - Converting ZTF MJD timestamps to Palomar **`BJD_TDB`** via `astropy.time` on the exact `elg57_bundle.json` data improves total ZTF `χ²` by **`Δχ² = -282.84`**, recovers sharper reflection amplitudes, and aligns `φ_max` to **`0.008–0.012`** (exact phase lock with TESS within ~1% of a cycle, consistent with ZTF exposure mid-time offset):

| Band | Epochs (`N`) | Geocentric `χ²` (`χ²_red`) | `BJD_TDB` `χ²` (`χ²_red`) | `Δχ²` | `ptp` (mag) | `φ_max` (Geo → `BJD_TDB`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `zg` | 445 | `476.5` (`1.08`) | `439.7` (`0.99`) | **`-36.8`** | `0.0601 → 0.0625` | `0.9501 → 0.0109` |
| `zr` | 560 | `1061.3` (`1.91`) | `829.1` (`1.49`) | **`-232.2`** | `0.1440 → 0.1508` | `0.9624 → 0.0076` |
| `zi` | 133 | `174.8` (`1.34`) | `160.9` (`1.24`) | **`-13.8`** | `0.2552 → 0.2580` | `0.9522 → 0.0116` |
| **Total** | **1,138** | **1,712.6** | **1,429.7** | **`-282.8`** | — | **Locked to `~0.01`** |

2. **Additional Prior Catalog & Program Listings (from CfA VizieR and MAST CAOM):**
   - **Gaia DR3 Short-Timescale Variability (`I/358/vst`):** Already independently recovered at the exact true frequency **`f = 14.73854 d⁻¹`** (`Ampl = 0.1448 mag`, `56` FoV transits), corroborating the TESS period directly from Gaia DR3 space photometry.
   - **Chan et al. (2022, ApJ 932, 118; `J/ApJ/932/118`):** Previously flagged `ZTF J205249.27-032419.6` (ID `644366`) as a `DSCT` light-curve anomaly in ZTF.
   - **Vincent et al. (2024, A&A 682, A5; `J/A+A/682/A5`):** Gaia XP pure-H DA fit (`T_eff = 19,061 K`, `log g = 7.255`, `M = 0.318 M_☉`), independently corroborating a low-mass He-core white dwarf.
   - **TESS Guest Investigator Programs (`MAST CAOM`):** Observed in Sector 55 under `G04137 / G04200 / G04177` and in Sector 81 (including 20 s fast cadence) under Cycle 6 `G06049 / G06028` (white-dwarf compact binary program, PI A. Vanderburg).
