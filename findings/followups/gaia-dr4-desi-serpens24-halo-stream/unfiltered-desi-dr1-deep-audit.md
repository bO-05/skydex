---
parent: gaia-dr4-desi-serpens24-halo-stream
id: unfiltered-desi-dr1-deep-audit
title: "Unfiltered all-metallicity DESI DR1 MWS, LAMOST DR9 & Gaia DR4 SGB/MSTO audit upgrades Serpens-24 to Tier S"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-15
summary: "Direct LBL DESI DR1 MWS audit (811,315 rows, zero [Fe/H] cut) confirms Serpens-24 at +6.46σ to +7.86σ (+9.96σ 1D ΔRV, zero excess > -1.60), adds 4 new members (33 total, 37.7° arc), and detects the Gaia DR4 SGB/MSTO at +4.01σ/+4.13σ — upgrading the stream to Tier S."
evidence:
  - label: Unfiltered DESI DR1 (zero [Fe/H] cut)
    value: "811,315 raw rows / 520,875 unique LVDB-masked stars (2,913/2,913 LBL HEALPix files, 0 errs, 87.6% at [Fe/H]>-1.60); 24/24 orig recovered; +CMD/logg<3.8 ON=24 vs OFF(2.4–6°)=2 (Z=+6.46σ) & OFF(4–8°)=0 (Z=+6.85σ); with Gaia DR4 PMs ON=24, OFF=0 (Z=+7.70σ) & no-CMD ON=25, OFF=0 (Z=+7.86σ); 1D ΔRV spike Z=+9.96σ (no-CMD) / +8.38σ (no-CMD, no-logg)"
  - label: Unbiased [Fe/H] & [α/Fe] MLE
    value: "Zero stream excess above [Fe/H]=-1.60 (DR4-PM ON=0/OFF=1, Z=0.00σ; all 24 DR4-PM members in [-2.306, -1.671]); independent RVSpecFit vs FERRE m_rdesi1 correlate at r=+0.843: RVSpecFit μ=-1.858±0.035, σ_int=0.116 [0.089,0.151] (0.105 w/ 0.05 floor); FERRE m_rdesi1 μ=-1.811±0.032, σ_int=0.109 [0.081,0.143] (0.097 w/ floor; high-SNR err<0.08 σ_int=0.069/0.047); FERRE [α/Fe]=+0.383±0.020 ([Mg/Fe]≈+0.53, [Ca/Fe]≈+0.45)"
  - label: 4 New 6D Members (33 Total, 37.7° Arc)
    value: "DESI eastern ext 4431930504535697408 (RA=246.72°, dPM_DR4=0.233, ΔRV=-3.76 km/s, [Fe/H]=-1.92/-1.85); DESI dust-reddened gap filler 4424936476710602880 (RA=239.93°, E(B-V)=0.223, dPM_DR4=0.282, ΔRV=-6.43 km/s, [Fe/H]=-2.15/-1.79); 2 LAMOST DR9 Tip-RGBs 4421782153945211264 (G=14.86, dPM=0.052, ΔRV=+2.65) & 4408336638569422080 (G=14.92, dPM=0.128, ΔRV=-1.02); SDSS DR18 sppParams (18,097 stars) ON=2/OFF=0"
  - label: Gaia DR4 SGB/MSTO & PS1 Deep Phot
    value: "Live ESA Gaia DR4 PM-cleaned SGB+upper-MSTO (G=19.55–20.8, 14 ON vs 28 OFF 1° cones, 0 overlap w/ orig 34): ON=55, OFF=50 (exp=25.0, Z_geom=+4.01σ, Z_emp=+4.13σ; pure MSTO M_G 3.2–3.9 ON=37/OFF=37, Z=+2.95/+3.05σ); un-PM-filtered MAST PS1 DR2 (30 cones, 88,403 stars) blue MSTO Z=+1.30σ/+1.89σ; smooth along-stream density (2° bin Poisson p_LE=0.887, no progenitor core)"
  - label: Updated Calibration Verdict
    value: "Stream discovery UPGRADED to Tier S (definitive archival confirmation); UFD vs heated-GC progenitor interpretation retained at Tier A pending R>20,000 high-resolution spectroscopy"
---

## Findings

This deep archival follow-up closes the two primary remaining verification caveats noted in the original discovery (`gaia-dr4-desi-serpens24-halo-stream`) and in `hunt-audit`: (1) the local DESI DR1 `[Fe/H] < -1.60` pre-filter, and (2) the absence of a subgiant/main-sequence turnoff (SGB/MSTO) detection. Every check below was executed directly against live public archives with **zero metallicity pre-cut**.

### 1. Decisive All-Metallicity DESI DR1 MWS Audit (Direct LBL Archive, Zero `[Fe/H]` Cut)

Because NOIRLab Data Lab TAP remained unresponsive during this audit, we retrieved the authoritative DESI DR1 MWS Iron v1.0 catalog directly from the official LBL archive (`data.desi.lbl.gov/public/dr1/vac/dr1/mws/iron/v1.0/rv_output/240520/healpix/` and `sp_output/230211/healpix/`) across all **2,913/2,913** existing `NSIDE=64` nested HEALPix files (`main`, `sv3`, `sv1`; `bright`, `dark`, `backup`, `other`) covering `RA = 202°–248°`, `Dec = -8° to +14°` (**0 download errors**, **811,315 raw rows**). After quality cleaning (`RVS_WARN == 0`, `SUCCESS == True`, `RR_SPECTYPE == 'STAR'`, `vrad_err < 20 km/s`), deduplicating across programs by highest S/N, and masking LVDB dwarfs/clusters (including M5 and Pal 5) within `0.75°`, the unfiltered sample contains **520,875 unique stars** spanning **`[Fe/H] ∈ [-3.990, +0.990]`** (median `-0.681`, with **87.6% at `[Fe/H] > -1.60`**). All **24/24** original DESI DR1 members are recovered.

- **Zero-`[Fe/H]`-cut ON vs OFF detection (native DESI/DR3 proper motions, `|atr| < 1.35°` vs symmetric `2.4°–6.0°` / `4.0°–8.0°`):**
  - Exact track cuts minus `[Fe/H]` (`dPM < 0.45 mas/yr`, `|ΔRV| < 18 km/s`, RGB+BHB CMD, `logg < 3.8`): **`ON = 24` vs `OFF(2.4°–6.0°) = 2`** (`α = 0.4759`, expected `0.95`, **`Z_LiMa = +6.46σ`**) and **`OFF(4.0°–8.0°) = 0`** (`α = 0.6032`, **`Z_LiMa = +6.85σ`**).
  - Dropping **both `[Fe/H]` and CMD cuts** (`dPM < 0.45`, `|ΔRV| < 18`, `logg < 3.8`): **`ON = 29` vs `OFF(2.4°–6.0°) = 14`** (`exp = 6.66`, **`Z = +4.72σ`**) and **`OFF(4.0°–8.0°) = 8`** (`exp = 4.83`, **`Z = +5.06σ`**).
  - Un-sliced 1D `ΔRV` velocity-coherence spike on-stream (`|atr| < 1.35°`, `dPM < 0.45`, signal `|ΔRV| < 18 km/s` vs sidebands `40 ≤ |ΔRV| < 220 km/s`, `α = 0.10`):
    - **No `[Fe/H]`, no CMD, no `logg`** (`parallax < 0.5`, `G > 14`): `N_sig = 37` vs `N_sb = 48` (`exp = 4.80`, **`Z_RV = +8.38σ`**).
    - **No `[Fe/H]`, no CMD, `logg < 3.8`**: `N_sig = 29` vs `N_sb = 9` (`exp = 0.90`, **`Z_RV = +9.96σ`**).
    - **No `[Fe/H]`, `+CMD`, `logg < 3.8`**: `N_sig = 24` vs `N_sb = 0` (**`Z_RV = +10.73σ`**).
  - Reversed-PM and 2D PM-shift null controls (zero `[Fe/H]` cut): flipping `pmdec` sign (`+pmdec_orb`) or both signs yields **`0` stars**; across a 24-point 2D PM-shift grid (`|Δμ| ≥ 0.8 mas/yr`), `0/24` reach `≥ 4σ` and `23/24` stay `< 2.0σ` (the single `Z = 3.76σ` shift at `(-0.8, +0.8) mas/yr` lands directly on the known prograde halo/LMS-1 region at `μ ≈ (-0.7, -0.7)`).
- **Zero-`[Fe/H]`-cut DESI DR1 × Gaia DR4 66-month proper motions (`4,187` corridor stars):**
  - **No `[Fe/H]`, `+CMD`, `logg < 3.8`, `dPM_DR4 < 0.28`, `|ΔRV| < 18`**: **`ON = 24, OFF = 0`** (`α = 0.4099`, **`Z = +7.70σ`**); at `dPM_DR4 < 0.45`: `ON = 24, OFF = 1` (`Z = +7.18σ`).
  - **No `[Fe/H]`, NO CMD, `logg < 3.8`, `dPM_DR4 < 0.35`, `|ΔRV| < 18`**: **`ON = 25, OFF = 0`** (**`Z = +7.86σ`**) — recovering all 24 original members plus a dust-reddened 25th member (`4424936476710602880`, below).
- **Zero stream population above `[Fe/H] = -1.60`:** Restricting exclusively to **`[Fe/H] > -1.60`** yields **`ON = 0, OFF = 1` (`Z = 0.00σ`)** with Gaia DR4 PMs (`+CMD`, `dPM < 0.45`) and **`ON = 0, OFF = 0`** without CMD (`dPM < 0.35`); even with noisier DR3 PMs, `[Fe/H] > -1.60` gives `ON = 1, OFF = 2` (`Z = +0.04σ`, and `ON = 5, OFF = 11`, `Z = 0.00σ` without CMD). Every single one of the 24 DR4-PM unfiltered DESI members has `[Fe/H] ∈ [-2.306, -1.671]` — proving unambiguously that Serpens-24's low metallicity was **not** induced by the `-1.60` pre-cut.

### 2. Unbiased `[Fe/H]` & `[α/Fe]` Dispersion (RVSpecFit + Independent FERRE SP Pipeline)

We extracted the independent DESI DR1 MWS **FERRE (`SPTAB`)** stellar-parameter and elemental-abundance fits (`Fe, Ca, C, Mg, Si, Na, Cr, Ni, Al, Ti`) for all ON-stream members and ran Walker et al. (2006) maximum-likelihood dispersion estimation on the metal-poor RGBs (excluding the 3 hot BHB/RRL stars with `Teff > 7000 K` that hit the cool-grid edge):

- **Pipeline cross-validation (`m_rdesi1` RGBs, `N = 18`):** Independent `RVSpecFit` and `FERRE` `[Fe/H]` values correlate strongly at **`r = +0.843`** (`p < 10^{-5}`), with no temperature trend (`r(RVSpecFit [Fe/H], Teff) = -0.21`, `r(FERRE [Fe/H], Teff) = -0.05`).
- **Intrinsic `[Fe/H]` mean & dispersion:**
  - `RVSpecFit` (`N = 20` RGBs): `μ_[Fe/H] = -1.861 ± 0.033 dex`, `σ_[Fe/H],int = 0.115 [0.089, 0.148] dex` (`LRT = 39.19`; with `0.05 dex` systematic floor: `0.104 [0.074, 0.139] dex`, `LRT = 8.97`). On the `N = 18` `m_rdesi1` subset: `μ = -1.858 ± 0.035`, `σ_int = 0.116 [0.089, 0.151]` (`0.105` with floor).
  - `FERRE m_rdesi1` (`N = 18` RGBs): `μ_[Fe/H] = -1.811 ± 0.032 dex`, `σ_[Fe/H],int = 0.109 [0.081, 0.143] dex` (`LRT = 28.57`; with `0.05 dex` floor: `0.097 [0.064, 0.134] dex`, `LRT = 5.53`).
  - **High-S/N bright giants (`err < 0.08 dex`, `N = 8–9`):** Both pipelines tighten to **`σ_int = 0.069 [0.048, 0.098]` (FERRE)** and **`0.071 [0.051, 0.101]` (RVSpecFit)**, dropping to **`0.047 [0.000, 0.084]` (`LRT = 0.73`)** and **`0.051 [0.009, 0.087]` (`LRT = 1.08`)** with a `0.05 dex` systematic floor.
- **Alpha-enhancement (`[α/Fe]`, `[Mg/Fe]`, `[Ca/Fe]`):** `FERRE m_rdesi1` gives **`μ_[α/Fe] = +0.383 ± 0.020 dex`** (`σ_int = 0.062`, `0.036 [0.000, 0.065]` with `0.05 dex` floor, `LRT = 0.53`), with individual element medians **`[Mg/Fe] ≈ +0.53`** and **`[Ca/Fe] ≈ +0.45`** (and `RVSpecFit` `μ_[α/Fe] = +0.590 ± 0.021`, reflecting its known ~+0.20 dex offset relative to FERRE).
- **Progenitor implication:** Serpens-24 is definitively an ancient, alpha-enhanced, metal-poor halo population (`[Fe/H] ≈ -1.83`, `[α/Fe] ≈ +0.38`). Its modest metallicity spread (`σ_[Fe/H],int ≈ 0.05–0.11 dex`, 95% upper limit `< 0.19 dex`) is noticeably tighter than canonical ultra-faint dwarfs (`0.3–0.6 dex`) while still mildly broader than monometallic globular clusters in the full sample, whereas its physical width (`319–372 pc`) and `σ_v,int = 6.94 km/s` favor a dwarf-galaxy or dynamically heated progenitor. High-resolution (`R > 20,000`) spectroscopy remains required to settle the progenitor class definitively.

### 3. Multi-Survey Zero-Cut Cross-Check (SDSS DR18, LAMOST DR9, APOGEE) & 4 New 6D Members

Querying all-metallicity public spectroscopic archives along `RA = 204°–246°`, `Dec = -4° to +10°` (LVDB-masked) yielded:

- **SDSS DR18 `sppParams` (`18,097` stars, zero `[Fe/H]` cut) × Gaia DR4 (`322` PM-box matches):** CMD + giant/BHB selection recovers **`ON = 2, OFF = 0`** (`3656394719527009920` RRL at `ΔRV = -1.63 km/s, [Fe/H] = -1.63` and `4424684963426734848` BHB at `ΔRV = +2.62 km/s, [Fe/H] = -2.10`), with **zero** metal-rich interlopers. SDSS DR18 `apogeeStar` (`34` LVDB-masked PM-box stars) contains **0** stream members (`min |ΔRV| = 36.4 km/s`).
- **LAMOST DR9 LRS × Gaia DR4 (`476` unique PM-box stars on ESA Gaia TAP, zero `[Fe/H]` cut):** CMD + parallax (`< 3.5σ` from `24.6 kpc`) + `dPM < 0.35`, `|ΔRV| < 25 km/s` recovers **`ON(|φ2| < 2.0°) = 8` vs `OFF(2.5°–6.0°) = 3`**, confirming 6 known members and uncovering **2 brand-new bright upper-RGB tip giants** (`G < 15.0`, previously missed solely because the original selection cut at `M_G ≥ -1.5`, and brighter than DESI MWS main bright):
  1. **`Gaia DR4 4421782153945211264`** (`RA = 228.018°, Dec = +2.408°, φ2 = -0.68°`): Gaia DR4 `dPM = 0.052 mas/yr`, `π = -0.0068 ± 0.0174 mas` (`>90σ` ruled out as foreground dwarf), `RUWE = 0.992`, `G = 14.858`, `BP-RP = 1.389` (`M_G = -2.09`, `0.04 mag` off RGB tip), `v_LAMOST = -30.60 ± 4.62 km/s` vs `-33.25` (**`ΔRV = +2.65 km/s`**).
  2. **`Gaia DR4 4408336638569422080`** (`RA = 243.460°, Dec = +0.374°, φ2 = -1.82°`): Gaia DR4 `dPM = 0.128 mas/yr`, `π = -0.0324 ± 0.0171 mas`, `RUWE = 0.960`, `G = 14.918`, `BP-RP = 1.489` (`M_G = -1.98`, `0.08 mag` off RGB tip), `v_LAMOST = -91.12 ± 3.65 km/s` vs `-90.10` (**`ΔRV = -1.02 km/s`**).
- **2 Brand-New Unfiltered DESI DR1 MWS 6D Members (verified against live Gaia DR4):**
  3. **`Gaia DR4 4431930504535697408`** (`RA = 246.716°, Dec = +1.266°, atr = 0.57°` — **eastern extension**): live ESA Gaia DR4 `dPM = 0.233 mas/yr` (sharpened from DR3 `0.359`), `π = -0.0146 ± 0.1510 mas`, `RUWE = 1.021`, `G = 18.973`, `BP-RP = 0.990`, `v_DESI = -104.12 km/s` vs `-100.36` (**`ΔRV = -3.76 km/s`**), `RVSpecFit [Fe/H] = -1.922 ± 0.167`, `FERRE [Fe/H] = -1.852` (`[Fe] = -2.016 ± 0.072`), `logg = 3.50`.
  4. **`Gaia DR4 4424936476710602880`** (`RA = 239.926°, Dec = +3.173°, atr = 0.67°` — **eastern gap filler**): Gaia DR4 `dPM = 0.282 mas/yr`, `π = +0.043 ± 0.115 mas`, `RUWE = 1.007`, `G = 18.432`, `BP-RP = 1.282` at SFD `E(B-V) = 0.223` (dereddened `G0 = 17.82, (BP-RP)0 = 0.98`, `0.03 mag` from DM=16.95 RGB — previously missed solely due to un-dereddened Gaia color), `v_DESI = -85.23 km/s` vs `-78.80` (**`ΔRV = -6.43 km/s`**), `RVSpecFit [Fe/H] = -2.149 ± 0.240`, `FERRE [Fe/H] = -1.791 ± 0.163`, `logg = 2.40`.

Together, these 4 new members raise the spectroscopically confirmed census from **29 to 33 unique 6D stars** and extend the **spectroscopically confirmed arc to `37.7°` (`RA = 209.03°` to `246.72°`)**.

### 4. Deep Photometry: First PM-Cleaned Gaia DR4 SGB/Upper-MSTO Detection & Progenitor Check

- **Live ESA Gaia DR4 PM-Cleaned SGB + Upper-MSTO (`G = 19.55–20.80`, `42/42` cones):** Querying 14 balanced ON vs 28 symmetric OFF (`ΔDec = ±3.5°`) `1.0°`-radius cones spanning `RA = 209.5°–244.0°` (LVDB/M5/Pal 5 masked, `RUWE < 1.4`, **zero `logg` cut**, and **100% disjoint from all 34 previously catalogued RGB/BHB stars**), the faint red-star background (`M_G ∈ [2.6, 3.8]`, `BP-RP > 1.15`) is flat (`ON = 230, OFF = 471`, `α_emp = 0.4883` vs geometric `0.5000`). Selecting the DM=16.95 metal-poor **SGB + upper-MSTO (`M_G ∈ [2.6, 3.8]`, `|Δ(BP-RP)| < 0.18`, `dPM < 0.45`, `π < 3σ`)** yields **`ON = 55, OFF = 50`** (expected `25.0`, net excess **`+30.0` faint SGB/MSTO stars**), **`Z_LiMa = +4.01σ` (geometric `α = 0.5`) / `+4.13σ` (empirical `α_emp = 0.4883`)**, with positive excess in **11 of 14** RA nodes all the way to `RA = 244.0°`. Restricting purely to the **upper-MSTO (`M_G ∈ [3.2, 3.9]`, `G ≈ 20.15–20.80`)** still yields **`ON = 37, OFF = 37`** (`exp = 18.5`, **`Z = +2.95σ / +3.05σ`**), and tightening to `|Δ(BP-RP)| < 0.15, dPM < 0.35` gives `ON = 32, OFF = 30` (`Z = +2.96σ / +3.05σ`).
- **Live MAST Pan-STARRS1 DR2 Un-PM-Filtered Deep Photometry (`30/30` cones, `88,403` clean point sources down to `g = 21.6`):** Across 10 ON (`6.36 deg²`) vs 20 OFF (`12.72 deg²`) `0.45°`-radius cones with SFD98 extinction correction (`mean E(B-V) = 0.0626` ON vs `0.0666` OFF), the metal-poor blue MSTO window (`M_g0 ∈ [3.5, 4.4]`, `(g-r)0 ∈ [0.16, 0.26]`) shows a consistent marginal positive excess (`ON = 461, OFF = 855`, `diff = +33.5 ± 26.0`, `Z = +1.30σ` geometric; `diff = +48.0`, **`Z = +1.89σ`** at red-star background ratio `α_emp = 0.4830`), confirming that un-PM-filtered optical imaging is background-limited at `<μ_V> ~ 36.8 mag/arcsec²` and illustrating why Gaia DR4 PM cleaning unlocks the `>4σ` SGB/MSTO detection.
- **No Compact Progenitor Core:** Along `RA = 208°–244°`, the 33 non-foreground Gaia DR4 RGB/BHB members are smoothly distributed across eighteen `2°` bins (`[0, 1, 1, 2, 1, 2, 4, 2, 2, 4, 1, 3, 1, 4, 2, 2, 1, 0]`, mean `1.83/bin`, max `4`, look-elsewhere Poisson `p = 0.887`; `1°` bins `p = 0.405`), ruling out an intact bound core within the `37°` arc.

### 5. Updated Confidence & Tier Verdict

- **Stream Discovery — UPGRADED TO TIER S (Definitive Confirmation):** With the local `[Fe/H] < -1.60` pre-cut completely removed via the official LBL DESI DR1 MWS archive (`Z = +6.46σ` to `+7.86σ`, 1D `Z_RV = +9.96σ` / `+8.38σ` no-CMD/no-logg, zero excess above `-1.60`), **4 newly confirmed 6D spectroscopic members** (33 total across **37.7°**), independent FERRE + RVSpecFit abundance concordance (`r = +0.843`), and a **brand-new `+4.01σ / +4.13σ` Gaia DR4 PM-cleaned SGB + upper-MSTO detection** disjoint from all previously known giants/BHBs, every archival falsification test has been decisively passed. **`Serpens-24` is definitively confirmed as a new outer-halo Milky Way stellar stream (`Tier S`).**
- **Progenitor Classification — Retained at Tier A:** Both RVSpecFit and FERRE independently point to a tight intrinsic metallicity spread (`σ_[Fe/H],int ≈ 0.05–0.11 dex`, 95% `< 0.19 dex`) and `[α/Fe] ≈ +0.38`, leaving the disrupted low-dispersion UFD vs dynamically heated massive-GC distinction genuinely open pending `R > 20,000` high-resolution spectroscopy.
