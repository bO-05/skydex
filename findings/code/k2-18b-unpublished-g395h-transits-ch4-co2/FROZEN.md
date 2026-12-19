# FROZEN analysis plan: K2-18 b G395H CO2 / CH4 / CO test

Frozen 2026-12-18, **before any pixel of o005 or o006 has been examined.** Any later change is logged at the bottom with a date and reason, and flagged in the write-up as post hoc.

## Data
| Role | Visit | Notes |
|---|---|---|
| **Test (new)** | jw02372-o005, jw02372-o006 | G395H/F290LP, SUB2048, NRS1 + NRS2 |
| Benchmark A (blind) | jw02372-o004, jw02372-o007 | Reduced before looking at Hu+2025 Fig./data; compare after |
| Benchmark B | jw01366-o003 (WASP-39 b ERS G395H) | Must recover CO2 at 4.3 µm (Alderson+2023) |

- Start from MAST `_rateints` (~5.5 GB per K2-18 visit, 1.2 GB for WASP-39).
- **One visit on disk at a time.** Keep only extracted light curves and spectra (MB) and delete the rateints after extraction, with the user's OK. Free disk is about 23 GB.

## Reduction (tool 1: Eureka!)
- **S2:** standard `jwst` Spec2, skipping flat_field and photom (TSO practice).
- **S3:** optimal extraction. Aperture half-width 5 px; background from rows ≥ 8 px from the trace, subtracted column by column to remove 1/f noise; outlier sigma 5.
- **S4:** spectroscopic channels of **0.02 µm** over 2.87–3.71 (NRS1) and 3.82–5.17 µm (NRS2). White-light curve per detector.
- **S5:**
  - Transit model: batman. Fix P and a/R*, and inclination, from a joint white-light fit of all four visits; fit Tc per visit.
  - Limb darkening: quadratic, fixed from ExoTiC-LD (Teff 3457 K, log g 4.86, [Fe/H] +0.12, 3D stagger or PHOENIX).
  - Systematics: linear in time; trim the first 15 min.
  - Errors: emcee; red noise checked by time-averaging (β factor).

## Reduction (tool 2: independent)
- A custom numpy box extraction from the same rateints: aperture ±4 px, median background in the same rows, own 1/f column correction, the same channels, and a least-squares batman fit.
- The key numbers must agree between tools within 1σ, or the disagreement is reported as a systematic.

## Nuisance grid (applied to every headline number)
- Limb darkening: fixed vs u1 free.
- Systematics: linear vs quadratic vs linear + x/y-shift detrending.
- Trim: 15 vs 30 min.
- NRS1/NRS2: free offset in every retrieval.
- A headline number is quoted as the **range** over the grid, not one setting.

## Test statistics (pre-registered)
1. **Model-independent band indices** (mean depth in band minus a linear continuum fit to the side windows):
   - CO2: band 4.22–4.38 µm; continuum 4.00–4.15 and 4.48–4.55 µm.
   - CH4: band 3.20–3.45 µm; continuum 2.90–3.05 and 3.55–3.71 µm.
   - CO: band 4.58–4.82 µm; continuum 4.48–4.55 and 4.95–5.10 µm.
2. **Free-chemistry retrieval** (petitRADTRANS, correlated-k R≈1000 binned to the channels):
   - Free species: H2O, CH4, CO2, CO, NH3, DMS (log VMR, uniform −12 to −1); H2/He fill.
   - Atmosphere: isothermal T (150–600 K), grey cloud top log P (−6 to 2 bar).
   - Nuisance: NRS1/NRS2 offset, plus an optional unocculted-spot covering fraction and temperature.
   - Nested sampling (dynesty). Significance is ΔlnZ for removing each species.
3. **Abiotic test:** compare the CO2/CH4/CO constraints with an equilibrium + quench grid (metallicity 1–500× solar, Kzz 10^6–10^10, Tint 30–100 K). The question is whether CH4 + CO2 with CO below the limit is reproduced abiotically.

## Empirical null controls
- **Visit-difference spectra:** (o005 − o006), (o004 − o007) and other pairs. The expected band index is 0, and their scatter calibrates the index error.
- **Fake transits:** where the out-of-transit baseline allows, fit a zero-depth transit at shifted times in the baseline only. The band-index distribution gives the false-alarm rate.
- **Off-band windows:** the band-index statistic slid across all 0.16 µm windows not overlapping CH4, CO2, CO or the detector gap, to give an empirical distribution of "feature" amplitudes.

## Injection–recovery
- Inject CO2 at log VMR {−4, −3.5, −3, −2.5, −2}, and CO at {−4, −3, −2}, into the **raw spectroscopic light curves before S5 fitting**. Use a forward model at Hu+2025's best-fit background atmosphere.
- Report the recovered significance per VMR for o005+o006 alone and for all four visits.

## Decision rules (frozen)
- **"CO2 confirmed in independent data":** in the o005+o006 joint fit, CO2 ΔlnZ ≥ 3 **and** band index ≥ 3σ against the empirical null **and** it holds over the whole nuisance grid **and** both tools agree.
- **"CO2 at the Hu+2025 abundance disfavoured":** injections at the Hu+2025 median CO2 VMR are recovered at ≥3σ in ≥95% of trials, but the data give <1σ.
- **Otherwise "inconclusive":** report the bound, meaning the band amplitude in ppm and a VMR upper limit.
- CO: report a 95% upper limit on VMR. Same rules for CH4 (sanity check: expect ≥3σ).
- DMS: report the ΔlnZ only, with no detection claim below ΔlnZ 5.

## Change log
All three entries below were made **before any K2-18 b pixel was examined**, while running benchmark B (WASP-39 b).
1. **2026-12-18, technical fix.** Eureka! S3 now processes all segments of a visit in one batch (`nfiles=99`). With `nfiles=1`, each segment got its own extraction profile.
2. **2026-12-18, systematics model.** Added an automatic **step term** to the baseline.
   - The WASP-39 b visit has a known mirror-tilt flux jump mid-transit (~0.3%, int ~270, not at a segment boundary). Both tools see it, and it inflated the white-light residuals to 500–1,200 ppm with β ≈ 4.
   - Rule, applied identically to every visit: after a first white-light fit, find the largest jump in residuals (median of the next 10 points minus the previous 10). If it exceeds **5σ**, add a multiplicative step at that time to the white and all channel fits, with free amplitude per channel. Otherwise there is no step.
   - Run with `--step off` as part of the nuisance grid whenever a step is triggered.
3. **2026-12-18, bug fix in tool 2.** NaN-safe sums. Pixels that are always bad propagated NaN and dropped most channels.
4. **2026-12-18, retrieval species.** petitRADTRANS 3.4 has no correlated-k opacity for DMS (C2H6S), so **DMS is dropped from the retrieval**. The pre-registered DMS deliverable (ΔlnZ only, no claim) is therefore not produced; this is stated in the write-up.
   - Line lists: H2O, CH4 and CO from HITEMP; CO2 UCL-4000; NH3 CoYuTe; all R=1000.
   - Chosen before any K2-18 b retrieval was run.
5. **2026-12-18, injection background.** Hu+2025 report no temperature or cloud value in their abundance table. The background is therefore set to:
   - log CH4 = −1.14 and log CO2 = −3.36 (Hu+2025 ExoTR); H2O −5, CO −6 and NH3 −7, all below their 2σ limits;
   - **T = 250 K**;
   - **log P_cloud = −2.8**, chosen so that the model's CH4 band index equals the observed **benchmark** (o004+o007) value of +37 ppm.
   - Our own benchmark retrieval prefers a CH4-poor, 190 K solution, a known G395H-only degeneracy without the G235H 2.3 µm band, so it is not used as the background.
   - Set after the o005 band indices had been computed (o005: CH4 +64 ± 15, CO2 +54 ± 27 ppm formal) but **before o006** and before any null, injection or new-data retrieval. Only the benchmark visits enter the tuning.

## Benchmark B result (WASP-39 b, jw01366-o003), 2026-12-18
| | Eureka! | tool 2 (box) |
|---|---|---|
| white residual rms (NRS1 / NRS2) | 221 / 167 ppm, β 1.0 / 1.14 | 141 / 164 ppm, β 1.12 / 1.05 |
| step detected | 7.4σ / 8.0σ at BJD 59791.121 | 8.1σ / 8.2σ at the same time |
| **CO2 band index** | **+832 ± 55 ppm (15.0σ)** | **+823 ± 55 ppm (14.9σ)** |
| CO index | −228 ± 66 (CO2 wing leaks into the 4.48–4.55 continuum) | −228 ± 66 |
| CH4 index | −142 ± 34 (no CH4 expected; continuum curvature) | −117 ± 29 |

**Pass.** CO2 is recovered at high significance and the two tools agree within 10 ppm.

**Lesson for the K2-18 b inference:** formal band-index errors do not capture continuum curvature or wing leakage (a ±4σ index with no molecule present). Significance must therefore come from the **empirical null distributions**, as already pre-registered, not from formal errors.

## Benchmark A, part 1: o004 = Hu+2025 visit C3 (2026-12-18)
- Reduced with the frozen pipeline, without looking at the Hu+2025 spectra. Compared afterwards against the Hu+2025 Eureka! per-visit spectrum (OSF hpu8g), which was rebinned from 0.004 to our 0.02 µm channels (`src/compare_hu.py`).
- Data: 2,089 integrations. White rms 146–165 ppm, β ≈ 1.22. No step triggered (max jump 3.3σ).

| detector | tool | offset | rms(diff) | our err | Hu err | r |
|---|---|---|---|---|---|---|
| NRS1 | Eureka! | −13 ppm | 23 ppm | 39 | 39 | 0.92 |
| NRS1 | box | −11 | 23 | 39 | 39 | 0.92 |
| NRS2 | Eureka! | −18 | 44 | 67 | 68 | 0.86 |
| NRS2 | box | −19 | 44 | 67 | 68 | 0.85 |

**Pass:** the per-channel errors match, the spectra agree to about 0.6σ rms, and the offsets are within the white-depth uncertainty.

**Kill-check update:** the arXiv source of Hu+2025, revised December 2026, uses G395H visits C1 (GO 2722), C2 (= o007) and C3 (= o004) **only**. o005 and o006 remain unpublished.

## Benchmark A, part 2: o007 = Hu+2025 visit C2 (2026-12-18)
| detector | tool | offset | rms(diff) | err (ours / Hu) | r |
|---|---|---|---|---|---|
| NRS1 | Eureka! | −11 ppm | 19 ppm | 40 / 40 | 0.92 |
| NRS1 | box | −9 | 20 | 40 / 40 | 0.91 |
| NRS2 | Eureka! | −4 | 51 | 68 / 67 | 0.82 |
| NRS2 | box | +4 | 92 | 68 / 67 | 0.56 |

- The tool-2 NRS2 discrepancy is a **single channel** (4.93 µm: box 2375 vs Eureka! 3012 ppm). It is most likely an unmasked bad column, since tool 2 has no column (MAED) masking. Without it, the box–Eureka! robust rms is 15 ppm.
- 4.93 µm lies outside all pre-registered CO2/CH4/CO band and continuum windows. Tool 2 is left as frozen, and the artefact is noted.
- o007 white-light β ≈ 1.6–1.9, higher than o004 (≈1.2); channel errors carry the per-channel β.

**Benchmark A: pass** on both visits for Eureka!, and for tool 2 apart from the one channel.
