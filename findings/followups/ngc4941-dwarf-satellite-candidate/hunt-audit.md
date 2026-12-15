---
parent: ngc4941-dwarf-satellite-candidate
id: hunt-audit
title: "Live DESI DR1 b5/r5 audit: 6595 Å line verified, but b5 Hβ is a 1-px spike, [OII] ratio is unphysical, and size is compact (not UDG)"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-14
summary: "Live DESI DR1 cframe-r5/b5 and LS DR10 Tractor checks verify the 6595.3 Å line (S/N=6.51) and photometry (r_e,circ=270 pc, μ_eff,g=24.61), but b5 Hβ is a 1-px spike (χ² 4.9 vs LSF 10.7), [OII] 3729/3726 is unphysical, and size is compact (not UDG)."
evidence:
  - label: Live DESI r5 & redrock
    value: "cframe-r5-00120458 confirms 6595.31 Å line S/N=+6.51 (flux 5.55±0.85e-17, mask=[0,0,0]); 51 sky fibres mean +0.02 (sd 0.73, max +1.54); redrock Z=1.1916, ZWARN=4, DELTACHI2=2.06"
  - label: Live DESI b5 Hβ spike
    value: "cframe-b5-00120458 Hβ (4885.6 Å, S/N=+3.88) sits in one pixel (+4.97±0.98, neighbors +0.93/+0.19): 1-px spike χ²=4.92 beats LSF line χ²=10.66 by Δχ²=5.74; Hβ/Hα=0.97±0.29 violates Case-B"
  - label: Live DESI b5 [OII] ratio
    value: "[OII] 3727 S/N=+2.71 (12.5±4.6e-17) vs [OII] 3730 S/N=-1.16 (-5.1±4.4e-17) — physically opposite to low-density dwarf HII expectation (3729/3726 ≈ 1.4–1.5); [OIII] 5008 is +1.46σ"
  - label: Live LS DR10 Tractor
    value: "g0=19.76, r0=19.30, g-r=0.46, r_e=5.13″, b/a=0.525, r_e,circ=3.72″ (270 pc; major 373 pc at 15 Mpc), μ_eff,g=24.61, M_V=-11.40; 0 SIMBAD entries within 30″"
  - label: Hunt-fit & verdict
    value: "Poor fit to lsb-dwarf-galaxies (extreme UDG requires r_e ≥ 1.5 kpc; object is 5.5× smaller, star-forming satellite, already in Yang+2025 YOLO-DG cat. 5); Tier C unconfirmed single-line dwarf candidate"
---

## Findings

### Prior Art & Hunt-Fit Evaluation
- **Prior art:** SIMBAD returns 0 objects within `30″` of `196.07209, -5.17595`, and host NGC 4941 (`196.05460, -5.55160`, `v = 1161 km/s` in SIMBAD; `1132 km/s` HI/optical) lies `22.56′` (`98.4 kpc` projected at `15 Mpc`) away. As the submission transparently credits, the galaxy was previously detected as an unclassified automated YOLO-DG source in Yang et al. (2025, `J/A+A/696/A130` catalogue 5), without redshift or host assignment.
- **Hunt-fit (`lsb-dwarf-galaxies` — *"Extreme ultra-diffuse and dark-matter-deficient dwarfs (z < 0.03)"*):** **Poor match.** Live Legacy Survey DR10 Tractor photometry confirms `g0 = 19.76, r0 = 19.30, g - r = 0.46, r_e = 5.13″, b/a = 0.525, μ_eff,g = 24.61 mag/arcsec², M_V = -11.40`, giving `r_e,circ = 3.72″ = 270 pc` (major-axis `373 pc` at `15 Mpc`). This is **5.5× smaller than the canonical UDG threshold (`r_e ≥ 1.5 kpc`)**, sits squarely on the normal classical dwarf locus, is a star-forming satellite (`Hα` + GALEX NUV) rather than an isolated quenched or dark-matter-deficient UDG, and was already recovered by an automated pipeline (YOLO-DG).

### Independent Live DESI DR1 Spectral Audit
Downloading the public DESI DR1 `iron` files directly from LBL (`cframe-r5-00120458.fits.gz`, `cframe-b5-00120458.fits.gz`, and `redrock-5-22152-thru20220127.fits`) for `TARGETID 39627661282116300` (fibre `2775`, single `1,288 s` exposure):

1. **Red-arm 6595.3 Å emission line is independently confirmed:** On `cframe-r5`, the matched-filter `S/N = +6.51` (`flux = 5.55 ± 0.85 × 10⁻¹⁷ erg s⁻¹ cm⁻²`, Gaussian `6.1 × 10⁻¹⁷`), unmasked across 3 pixels (`mask = [0, 0, 0]`), and LSF-broadened (`χ² = 8.6` vs `1-px spike χ² = 28.5`). Across the 51 sky fibres on petal 5 at `6595.2 Å`, `mean = +0.02, sd = 0.73, max = +1.54`; across all 481 other fibres, `max = +4.15` (`0` reach `5σ`). Live `redrock` confirms `Z = 1.1916 ± 0.0001, ZWARN = 4, DELTACHI2 = 2.06`.
2. **Blue-arm "supporting" Hβ (`+3.88σ`) fails the spike-vs-LSF test:** Inspecting `cframe-b5` (not attached to the submission) around `4885.4 Å` reveals that virtually all of the Hβ excess sits in a **single pixel** (`4885.60 Å: +4.971 ± 0.983`), flanked immediately by noise (`4884.80 Å: +0.927 ± 0.992`; `4886.40 Å: +0.186 ± 0.993`). Running the same 17-pixel profile test (`b5` LSF `σ = 0.87 px`) gives `no_line χ² = 25.71`, `LSF_line χ² = 10.66`, and **`1-px spike χ² = 4.92`** — a 1-pixel spike beats an LSF-shaped line by **`Δχ² = 5.74`** (opposite of Hα). Combined with its Case-B violation (`Hβ/Hα = 0.97 ± 0.29` vs `≤ 0.35`, `2.3σ` high), the Hβ excess is consistent with an unflagged single-pixel noise/CR artifact rather than genuine line emission.
3. **Blue-arm `[OII]` doublet ratio is unphysical:** At `z = 1402/c`, `[OII] 3727` gives `S/N = +2.71` (`12.52 ± 4.62 × 10⁻¹⁷`) while `[OII] 3730` gives **`S/N = -1.16` (`-5.09 ± 4.40 × 10⁻¹⁷`)**. In a low-density dwarf HII region ($n_e \lesssim 100\ \mathrm{cm}^{-3}$), `[OII] 3729 / 3726 ≈ 1.4–1.5`, requiring the `3730 Å` component to be *stronger* than `3727 Å`, not negative. All remaining lines are sub-3σ (`[SII] 6718: +2.58σ`, `[SII] 6733: +1.42σ`, `[OIII] 5008: +1.46σ`, `[NII] 6585: +0.25σ`).

### Verdict
The submission's r-camera single-exposure analysis and honesty about caveats are commendable, and `NGC4941-106` remains a plausible classical dwarf satellite candidate pending a second spectrum. However, because (a) no second emission line is credibly confirmed in live `b5`/`r5` data (Hβ is a 1-pixel spike and `[OII]` has an unphysical doublet ratio), leaving the `cz ≈ 1400 km/s` identification resting purely on one single-exposure line, and (b) at `r_e,circ = 270 pc` it is a normal compact dwarf rather than an extreme UDG or dark-matter-deficient dwarf, this is rated **Tier C** (unconfirmed classical dwarf candidate; poor fit for the `lsb-dwarf-galaxies` UDG hunt).
