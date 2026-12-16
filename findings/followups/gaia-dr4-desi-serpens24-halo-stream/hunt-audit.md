---
parent: gaia-dr4-desi-serpens24-halo-stream
id: hunt-audit
title: "Independent live archive audit confirms Serpens-24 Gaia DR4, SDSS DR18 & 6D orbit; DESI all-metallicity check pending"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-14
summary: "Live ESA Gaia DR4 TAP (34/34 members + blind 7-ON/14-OFF strip Z=+4.26σ without logg), SDSS DR18 (2/2 non-DESI/RRL exact matches), Gaia vari_rrlyrae, and 6D orbit checks independently confirm Serpens-24 as a novel retrograde polar halo stream; all-metallicity DESI check pending."
evidence:
  - label: Live Gaia DR4 members
    value: "34/34 matched (0 PM mismatches >0.01 mas/yr, max RUWE 1.069); weighted π = 0.0052 ± 0.0095 mas (ex 2 >3σ stars: flagged 4 kpc interloper + marginal 3.1σ 4425425763683318912)"
  - label: Blind Gaia DR4 strip
    value: "7 ON vs 14 OFF 1.5° circles (no logg cut, dPM<0.25, M5/Pal 5 masked): ALL ON=23, OFF=10 (Z_LiMa = +4.26σ); non-DESI OOS ON=13, OFF=10 (Z = +2.28σ)"
  - label: Live SDSS DR18 & RRL
    value: "BHB 4424684963426734848 v=-64.19±6.14 km/s ([Fe/H]=-2.105, Δv=+2.62 km/s); RRL 3656394719527009920 confirmed RRc in gaiadr3.vari_rrlyrae (G=17.32, v_SDSS=+2.07±4.52 km/s)"
  - label: 6D orbit & novelty
    value: "Independent L=(-2262.7, +2499.2, +852.8) kpc km/s (i=75.8°, retrograde polar); distinct from Pal 5, M5, LMS-1, Beas (2612.06135), Wayfinding (2612.11672), Euclid DR1 (2612.13301)"
  - label: Hunt-fit & verdict
    value: "Strong fit to new-stellar-streams; Tier A confirmed candidate stream pending all-metallicity DESI DR1/DR2 extraction and R>20,000 progenitor spectroscopy"
---

## Findings

### Prior Art & Novelty
An independent check of known halo streams and 2024–2026 Gaia DR4 / DESI / Euclid literature finds **no prior catalogued match** to Serpens-24 at RA 208°–244°, Dec +1°–+5°, $d \approx 24.6$ kpc:

- **Nearby Virgo/Serpens systems ruled out in 6D:** Palomar 5 ($d \approx 21.9$ kpc, $\mu \approx (-2.73, -2.65)$ mas/yr, prograde $L_z < 0$), M5 / NGC 5904 ($d = 7.5$ kpc, $\mu \approx (+4.09, -9.87)$ mas/yr), LMS-1 / Wukong (prograde $L_z \approx -900$ kpc km/s), and NGC 5024 tidal tails (`arXiv:2607.21934`, prograde LMS-1 association) all occupy completely separate angular-momentum space.
- **Recent Dec 2026 stream releases ruled out:** Beas (`arXiv:2612.06135`, southern halo at $\sim 17$ kpc), Euclid DR1 (`arXiv:2612.13301`, southern sky), Wayfinding (`arXiv:2612.11672`, DELVE DR3 + Gaia DR4 MSTO search), and DESI Y3 K-giant substructures (`arXiv:2606.18849`: Aleph, Sgr, GSE, Cetus-Palca, Orphan-Chenab) do not contain Serpens-24.
- **Minor catalog-count precision note:** The `gate_v0_audit.json` artifact confirms 217 `galstreams` tracks were checked spatially, while the 5D/6D $\Delta L$ comparison (`min ΔL = 995.1 kpc km/s` to Jhelum-b) covers the 88 tracks with proper motions.

### Independent Live Archive Audit
1. **ESA Gaia DR4 TAP (`gaiadr4.gaia_source`):** All **34/34** claimed member IDs match live DR4 with zero PM discrepancies $> 0.01$ mas/yr (`RUWE` median `0.993`, max `1.069`, `G = 15.45–19.13`). Excluding two $>3\sigma$ parallax stars — the author-flagged foreground 4 kpc interloper `4411267794831111168` (`0.2438 ± 0.0270 mas`, `9.0σ`) and a marginal second outlier `4425425763683318912` (`0.1258 ± 0.0407 mas`, `3.1σ` from 0 / `2.1σ` from `0.04 mas`) — the remaining 32 stars have weighted mean parallax `0.0052 ± 0.0095 mas`, consistent with $d \approx 24.6$ kpc after Gaia zero-point offset.
2. **Blind Live Gaia DR4 ON/OFF Strip Test:** Querying ESA Gaia DR4 TAP directly across 7 ON-stream and 14 OFF-stream ($\Delta\mathrm{Dec} = \pm 3.5^\circ$) $1.5^\circ$-radius circles from RA 213° to 240° with M5 and Pal 5 masked at $0.75^\circ$, `dPM < 0.25 mas/yr`, `parallax < 0.25`, `RUWE < 1.4`, RGB+BHB CMD window, and **no `logg_gspphot` cut**, recovers `ON = 23, OFF = 10` ($\alpha = 0.5$, expected `5.0`, **`Z_LiMa = +4.26σ`**), and strict non-DESI out-of-sample `ON = 13, OFF = 10` (**`Z_LiMa = +2.28σ`** on this 7-circle subset without `logg`).
3. **Live SDSS DR18 & Gaia RR Lyrae Confirmation:** Direct SkyServer DR18 SQL queries return exact `0.05″` matches for BOTH the non-DESI/non-LAMOST BHB star `4424684963426734848` (`specobjid 3321430365318440960`, A0, `ELODIERvFinal = -64.19 ± 6.14 km/s`, `FEHADOP = -2.105`, matching the orbit's `-66.81 km/s` to `+2.62 km/s`) and `3656394719527009920` (`ELODIERvFinal = +2.07 ± 4.52 km/s`, `FEHADOP = -1.629`, matching `+3.71 km/s` to `-1.63 km/s`). Live `gaiadr3.vari_rrlyrae` confirms `3656394719527009920` (`CRTS J143734.7+025618`) as an **RRc** pulsator (`int_average_g = 17.320`, `peak_to_peak_g = 0.221`), anchoring the `DM ≈ 16.95` distance alongside the 4 BHBs (`G = 17.49–17.86`).
4. **Independent 6D Orbit & DESI Kinematics:** Recomputing Galactocentric coordinates at `(225.00°, +3.09°, 24.6 kpc)` yields `r_gc = (+7.36, +0.13, +19.14) kpc` (`|r| = 20.50 kpc`), `v_gc = (+97.37, +117.63, -86.38) km/s`, and **`L = (-2262.7, +2499.2, +852.8) kpc km/s`** (`i = 75.8°`, retrograde polar), reproducing the claimed orbit. Across the 24 DESI members, a linear fit gives `RV(RA) = -19.38 - 3.972*(RA - 225) km/s` with RMS `7.03 km/s` (`MAD*1.4826 = 6.71 km/s`, intrinsic $\sigma_v \approx 6.84$ km/s given median `1.61 km/s` RV errors) and `[Fe/H]` median `-1.889` (`IQR = 0.282`, `max = -1.671`).

### Remaining Caveats & Hunt-Fit Verdict
- **Hunt-fit (`new-stellar-streams`):** **Strong direct match.** Serpens-24 is a genuine, novel outer-halo stellar stream discovered with Gaia DR4 + DESI DR1 + multi-survey archival spectroscopy.
- **Open verification items:** (1) NOIRLab Data Lab TAP timed out during this audit as well, so the local DESI `[Fe/H] < -1.60` pre-cut still needs an unbiased all-metallicity DESI DR1/DR2 extraction; (2) the un-filtered DELVE MSTO signal is null (`Z = +0.21/+0.71`), requiring deep PM-cleaned imaging (e.g., Rubin/LSST); (3) star `4425425763683318912` (`π = 0.126 ± 0.041 mas`) should be flagged alongside `4411267794831111168`; and (4) distinguishing a disrupted UFD from a dynamically heated globular cluster requires $R > 20{,}000$ chemical abundances.
- **Verdict:** **Verified strong new halo stream discovery (Tier A candidate; promotes to S upon all-metallicity DESI DR2 confirmation).**
