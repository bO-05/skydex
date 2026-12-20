# FROZEN.md: PH3 census pre-registration

Frozen 2026-12-18. No object has been fitted yet. The only quantity looked at so far is the median per-pixel S/N in 4.1–4.4 µm, used to pick the best file per object and grating (`data/inventory.csv`).
Any later change to this file is logged in the "Amendments" section at the bottom, with its reason and with whether the data had been seen.

## 1. Targets
`targets.csv` has 93 objects:
- **census** (57): T5 and later, plus Y.
- **earlyT** (8): T0–T4.5. Fitted with the same pipeline and reported, but kept out of the primary trend test because their Teff is ≳1100 K.
- **Lneg** (28): L dwarfs and subdwarfs, used as negative controls.

Spectra:
- Public JWST NIRSpec stage-3 `x1d` products: fixed slit, IFU (two objects) and MSA (three extragalactic-field objects).
- Gratings PRISM, G395H, G395M; programs 1189, 1230, 2124, 2288, 2302, 3486, 3558, 3670, 3762, 4084, 4539, 4668, 5118, 5814, 5224, 5997, 6084, 7793, 8060, 8441.
- One file per object per grating, the one with the highest median S/N in 4.1–4.4 µm. Files with median S/N < 5 are dropped.
- Time-series program 2327 (WISE 0855) is excluded (`x1dints` only).

When an object has both PRISM and G395H/M, **each grating is analysed separately**. The per-object verdict uses the **G395H/M result where it exists** (resolved lines, less CO2 confusion), with PRISM as a consistency check.

Parameters:
- **Teff** from Kothari+2026 for the 22 GO 2302 objects, from single-object papers where published, otherwise from a uniform SpT→Teff relation (±100 K).
- **[M/H]** published where available (Kothari+2026 [M/H]bulk; Burgasser/Mace; Faherty; Meisner; Hainline). Otherwise a nominal value from the metallicity class: d 0.0, d/sd −0.3, sd −0.7, esd/usd −1.3.
- **log g** only where published (Kothari+2026; Filippazzo+2015).

## 2. Window and model
- **Fit window: 4.10–4.40 µm** (observed wavelength), for every grating.
- **Line data:** HITRAN (HAPI) for PH3, CO2, CO, CH4, H2O, NH3, 2000–2700 cm⁻¹. Intensities are rescaled to T with HAPI partition functions.
  Known limitation: HITRAN lacks hot bands for PH3, CH4 and NH3. This affects the VMR scale, not the line positions of the fundamental bands.
- **Template physics (frozen):** slab optical depth τ_X(λ) = VMR_X · N_col · σ_X(λ; T_line, P_eff).
  - T_line = clip(1.2·Teff, 300, 1500) K.
  - P_eff = 3 bar.
  - N_col = P_eff / (μ m_H g), with μ = 2.3 and g = 10^logg (logg = 5.0 if unpublished).
  - Line profile: Lorentz with HWHM = γ_air(296/T)^n_air · P_eff, on a 0.02 cm⁻¹ grid.
  - Each template is convolved with a Gaussian of FWHM = 2.2 × the local pixel spacing of the actual spectrum, then resampled to the spectrum's pixels.
  - Reference VMRs: PH3 1e-7, CO2 1e-8, CO 1e-6, CH4 1e-3, H2O 1e-3, NH3 1e-5.
- **Fit (linear least squares in ln F, weights 1/σ_lnF², σ_lnF = σ_F/F):**
  ln F(λ) = Σ_{k=0..K} c_k P_k(x) − a_PH3 τ̂_PH3 − a_CO2 τ̂_CO2 − a_CO τ̂_CO − a_CH4 τ̂_CH4 − a_H2O τ̂_H2O − a_NH3 τ̂_NH3
  - P_k are Legendre polynomials over the window. **K = 2 for PRISM** and **K = 4 for G395H/M**.
  - Amplitudes are unconstrained in sign (a < 0 is allowed).
  - **a_PH3 = 1 ⇔ VMR(PH3) = 1e-7** in the slab model (linear regime).
  - Pixels with non-finite flux or error, or flux ≤ 0, are masked. A 5σ iterative clip of residuals (2 passes) is applied.
- **Formal error:** σ_formal from the weighted covariance, multiplied by sqrt(max(1, χ²_ν)).

## 3. Test statistic
- Primary statistic: **a_PH3** (the PH3 template amplitude, jointly fitted with the CO2, CO, CH4, H2O and NH3 nuisances).
- **Shifted-template null (z_shift).** Refit with the PH3 template replaced by copies shifted in wavelength by Δλ ∈ ±{0.06, 0.08, …, 0.30} µm: 26 shifts, |Δλ| ≥ 0.06 µm, which is more than 2 PRISM resolution elements. The template is computed over 3.7–4.9 µm, so shifted copies stay defined across the window.
  z_shift = (a_PH3 − median(a_shift)) / (1.4826 · MAD(a_shift)).
- **CO2/CO-only null (p_CO2).** Fit the no-PH3 model, then simulate 300 spectra = (no-PH3 best fit with the CO2 amplitude scaled by a random factor in [0.5, 2]) + Gaussian noise from σ_F × sqrt(χ²_ν).
  Run the full fit on each simulation; p_CO2 = the fraction of simulations with a_PH3 ≥ the observed value. z_CO2 is the matching one-sided Gaussian quantile, capped at 3.4 when p = 0.
- **Formal:** z_formal = a_PH3 / σ_formal.

## 4. Thresholds (per object, per grating)
- **Detection:** z_formal ≥ 3 **and** z_shift ≥ 3 **and** p_CO2 ≤ 0.0033 (no simulation reaches the observed value at N = 300), **and** a_PH3 > 0.
- **Tentative:** all three ≥ 2 (p_CO2 ≤ 0.023).
- **Otherwise:** non-detection, with a **95% upper limit** a_95 = max(a_PH3, 0) + 1.645 · max(σ_formal, σ_shift), where σ_shift = 1.4826 · MAD(a_shift). VMR_95 = a_95 × 1e-7.
- **Population false-alarm rate:** the fraction of Lneg objects passing "Detection" or "Tentative", and the same fraction for census objects re-run with each spectrum's wavelength axis reversed within the window (a scrambled control). Both are quoted with binomial 95% intervals.

## 5. Benchmark (blind, no target-specific tuning)
The pipeline above runs unchanged. Recovery criteria:
- **Wolf 1130C** (published VMR 1.0e-7): must be "Detection" in G395H and/or PRISM, with VMR within a factor 3 of 1e-7. The factor 3 allows for the slab-model scale.
- **JADES-GS-BD-11** (2.6σ, Hainline+2026): expected Tentative or non-detection, given per-pixel S/N ≈ 4.
- **WISE 0855** (1 ppb, Rowland+2024, G395M): expected non-detection or a limit consistent with 1 ppb.

If the Wolf 1130C criterion fails, the census is reported as **not validated**, and the reason is diagnosed and logged as an amendment. Thresholds and the model are not silently changed.

## 6. Injection-recovery
- Multiply each real spectrum (census + earlyT) by exp(−v/1e-7 · τ̂_PH3) for v ∈ {3e-9, 1e-8, 3e-8, 1e-7, 3e-7, 1e-6}, and re-run the full detection test (z_formal, z_shift and p_CO2 with N = 100 to save time).
- Report recovery fraction vs v, per grating and over the population, and the recovered-vs-injected amplitude (bias).
- The 50% completeness VMR per object is a second limit, quoted alongside VMR_95.

## 7. Depletion and trend test
- Expected undepleted PH3: VMR_eq = 4.4e-7 × 10^[M/H] (solar P/H = 2.57e-7, Asplund+2009, all P as PH3, with n_mol = 0.585 n_H).
- Depletion: log D = log10(VMR / VMR_eq), using an upper limit where there is no detection.
- **Test:** a censored (Tobit) linear regression of log D on (Teff/1000 K), [M/H] and log g (each alone, then Teff + [M/H]), on census objects with Teff ≤ 1100 K, using each object's best grating.
  - Significance comes from a likelihood ratio against the constant model, and from a permutation test (1000 shuffles of the predictor).
- **Discriminating predictions:**
  - ADP (NH4H2PO4) condensation: depletion grows toward low Teff (and depends on gravity through the condensation pressure); no excess metallicity dependence after normalisation.
  - Metal-phosphide sink: depletion grows with [M/H] at fixed Teff (more metals, more P sequestered); weak Teff dependence.
  - Neither: no trend, or one indistinguishable within the limits. This is the likely bounded-null outcome given the S/N.

## 8. petitRADTRANS
This is optional and runs only if a Detection or Tentative object needs a second tool. pRT opacity downloads are GB-scale, so **ask the user first**. Not part of the frozen pipeline.

## Amendments
None of these change the frozen statistic, thresholds or verdicts.

1. **Code changes, made before any census result was seen:**
   - RNG seeds changed from Python's salted `hash()` to `zlib.crc32` so runs are reproducible.
   - The census was parallelised.
   - Shifted templates are cached (numerically identical).
   - The serial run was stopped after 2 objects and rerun in full.
2. **Post-result, exploratory (labelled as such in RESULTS.md):**
   - A "Wolf-1130C-calibrated" VMR scale: slab VMR ÷ 2.56, the ratio of our Wolf 1130C slab amplitude to the published 0.100 ppm.
   - An audit of Kothari+2026 Table 5 VMRs (`src/audit_kothari.py`).
   - A sign test of G395H amplitudes, metal-poor vs solar.
   - Figures.

   These were not pre-registered.
3. **Reversed-wavelength control** ran with N = 100 CO2 simulations, not 300, so a "Detection" there could only be reached with p_CO2 = 0. No reversed spectrum came close, so this does not matter.
