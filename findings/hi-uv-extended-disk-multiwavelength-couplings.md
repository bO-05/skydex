---
id: hi-uv-extended-disk-multiwavelength-couplings
name: "Extended UV-Disk Geometry & 21-cm HI Multi-Wavelength Couplings"
batch_count: null
short_description: "ALFALFA HI, GALEX UV, WISE, Radio & X-ray audit isolates a UV-extent↔HI link against flux-limit mock impostors"
claim: "Across 95,868 SDSS DR17 galaxies inside the blind 21-cm ALFALFA α.100 footprint (17,810 velocity-confirmed HI detections, 38,001 GALEX FUV/NUV galaxies, AllWISE W1–W4, NVSS/FIRST 1.4 GHz, and 1,342 4XMM-DR13s/Chandra CSC 2.1/eRASS1 X-ray detections), a 5-rung conditioning ladder (Z2 → Z5_optgrad + AllWISE) coupled with three forward-simulated zero-coupling selection, PSF, and errors-in-variables impostor mocks demonstrates that global 5-band optical photometry absorbs 82% of integrated UV-flux→HI predictability (R²_resid = +0.0955 → +0.0169), whereas PSF-deconvolved Far-UV spatial extent (R_50,FUV/R_50,r) carries an inclination-invariant, optically and Mid-IR invisible 21-cm HI coupling across 1.4×10⁶× in wavelength (R²_resid = +0.0755 post-Z4+MIR, z_ML = +19.9σ; surviving full optical radial size/color-gradient conditioning Z5_optgrad+MIR at +0.0321/+0.0366, z_ML = +11.5σ, strengthening to +0.0484/+0.0497 in resolved th50_r ≥ 10\"–12\" disks, partial r = +0.161, p = 2.6×10⁻⁴⁷, full-footprint censoring ΔLL = +0.0131 bits across N = 38,001, and generalizing from Spring to Fall sky at ρ = +0.192–0.251), while all three zero-coupling mocks yield −0.0182 to −0.0153 (0/3 false positives) and HI decouples completely from Mid-IR (−0.0129), 1.4 GHz radio (−0.0018), and X-rays."
claim_type: new discovery
status: candidate
kind: multiwavelength-galaxy-information-audit
uat:
  - H I line emission
  - Ultraviolet astronomy
  - Galaxy disks
  - Spectral energy distribution
moving: false
known_host: false
hunt: multiwavelength-galaxy-connections

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"

viewer: figure

images:
  cutout: null
  figure: "findings/assets/hi-uv-extended-disk-multiwavelength-couplings/figure.webp"
  figure_caption: "Multi-wavelength UV-extent↔21-cm HI architecture and zero-coupling impostor benchmark across ALFALFA α.100 × GALEX NSA × SDSS DR17 × AllWISE × NVSS/FIRST × 4XMM/Chandra. (A) Five-rung conditioning ladder (Z2 → Z5_optgrad + resolved th50_r ≥ 10\") vs. three forward-simulated zero-coupling mocks (Mock A: Haynes+11/18 ALFALFA S21(W50) + GALEX flux limits; Mock B: 4.2\" GALEX PSF convolution; Mock C: errors-in-variables + flux limits) and stratified permutation null. (B) Two-regime orthogonality separating the outer-disk atomic channel (UV↔HI) from the inner-core energetic channel (Mid-IR↔1.4 GHz / X-ray), with held-out Spring→Fall sky tests (black diamonds). (C) Inclination invariance (face-on to edge-on) and BPT ionization split (pure star-forming vs. AGN/LINER). (D) Post-Z5_optgrad partial residual relation between PSF-deconvolved R_50,FUV/R_50,r and log M_HI (r = +0.161, ρ = +0.159, p = 2.6×10⁻⁴⁷) tracking identically across disjoint Spring and Fall hemispheres."

coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null

identifiers:
  - "ALFALFA α.100 21-cm HI Survey (N=31,502; 17,810 SDSS velocity-confirmed)"
  - "SDSS DR17 / NASA-Sloan Atlas GALEX FUV+NUV (N=95,868 footprint; 38,001 UV)"
  - "AllWISE W1–W4 (N=34,887 matched) & Durbala+2020"
  - "NVSS (N=4,228) & FIRST (N=3,828) 1.4 GHz Radio"
  - "4XMM-DR13s (N=781), Chandra CSC 2.1 (N=516), eRASS1 (N=273)"

summary_rows:
  - label: sample
    value: "95,868 footprint · 17,810 HI"
    dim: "8,147 Code-1 HI+UV · 38,001 censored UV frame (Spring + Fall)"
  - label: uv-extent ↔ hi
    value: "R² = +0.076 (Z4+MIR) · +0.032 (Z5)"
    dim: "z_ML = +19.9σ / +11.5σ · resolved ≥10″: +0.048 · r = +0.161 (p = 2.6e−47)"
  - label: mock impostors
    value: "0 / 3 false positives (−0.018..−0.015)"
    dim: "Mock A ALFALFA S21(W50) · Mock B 4.2″ PSF · Mock C EIV+flux (dLL ≤ 0)"
  - label: censoring & hemi
    value: "dLL = +0.013–0.022 b · Spr→Fall ρ = +0.25"
    dim: "N = 38,001 HI det+nondet · Fall blind test p = 1.4e−5 (MIR NULL p = 0.55)"
  - label: two-regime split
    value: "MIR/1.4GHz/X-ray ↔ HI all NULL"
    dim: "MIR→HI −0.010 · HI→1.4GHz −0.002 · POS MIR→1.4GHz +0.055 (z = +11.9σ)"

reproduce:
  command: "python3 findings/code/hi-uv-extended-disk-multiwavelength-couplings/reproduce.py"
  files:
    - path: "findings/code/hi-uv-extended-disk-multiwavelength-couplings/reproduce.py"
      label: "Zero-network pure-stdlib verification script asserting all 24 summary rows, ladder metrics, impostor nulls, censoring gains, and cross-hemisphere tests"
    - path: "findings/code/hi-uv-extended-disk-multiwavelength-couplings/audit_summary.csv"
      label: "Compact 24-row machine-readable catalog of conditioning-ladder, impostor-mock, censoring, cross-hemisphere, and orthogonality metrics"
    - path: "findings/code/hi-uv-extended-disk-multiwavelength-couplings/audited_results.json"
      label: "Complete single-source-of-truth audit JSON covering Z2–Z5, 3 forward-simulated impostors, Spring↔Fall splits, inclination/BPT stratification, and shifted-sky FMRs"
  repo: null
  data_inputs: "ALFALFA α.100 (Haynes et al. 2018), Durbala et al. (2020, J/AJ/160/271), SDSS DR17 SpecPhoto/MPA-JHU/nsatlas (GALEX FUV+NUV matched-aperture & band-resolved radii), IRSA AllWISE (allwise_p3as_psd), NVSS (VIII/65/nvss), FIRST (VIII/92/first14), 4XMM-DR13s (IX/69), Chandra CSC 2.1 (IX/70), and eROSITA eRASS1 Main (J/A+A/682/A34/erass1-m)."

credit:
  observed_by: "Arecibo (ALFALFA), GALEX, SDSS, WISE, VLA (NVSS & FIRST), XMM-Newton, Chandra, and SRG/eROSITA"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted archival analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted archival analysis with forward-simulated impostor benchmarks; not human peer-reviewed)"

data:
  survey: "ALFALFA α.100, GALEX/NSA, SDSS DR17, AllWISE, NVSS, FIRST, 4XMM-DR13s, Chandra CSC 2.1, eRASS1"
  release: "Public archival releases (α.100 / DR17 / AllWISE / DR13s / CSC 2.1 / eRASS1 Main)"
  usage_rules: "Open public astronomical archives; derived audited summary tables and pure-stdlib verifier bundled under findings/code/."

known_check:
  date: "2026-12-18"
  sources:
    - "Skydex multiwavelength-galaxy-connections hunt index (2 prior submissions checked: six-band-galaxy-residual-information-matrix and cold-ism-ifu-multiwavelength-galaxy-couplings)"
    - "Jespersen et al. 2025 (arXiv:2503.03816, ApJ — optical-to-IR baseline)"
    - "Haynes et al. 2011/2018 ALFALFA α.100, Durbala et al. 2020 (J/AJ/160/271), Thilker et al. 2007 XUV-disk, Wang et al. 2011 (Bluedisks), Cortese et al. 2011, and Catinella et al. 2018 (xGASS) HI-UV literature"
  result: "Complements both prior Skydex hunt submissions and established XUV-disk/Bluedisks/xGASS HI-UV correlations without duplicating them: pivots to blind 21-cm ALFALFA α.100 across disjoint Spring and Fall hemispheres, tests matched-aperture GALEX FUV/NUV spatial extent conditioned on full optical radial gradients (Z5_optgrad + MIR), introduces explicit forward-simulated selection-bias/PSF/errors-in-variables zero-coupling impostor benchmarks (Mock A/B/C), and adds Chandra CSC 2.1 + NVSS/FIRST 1.4 GHz cross-checks."

reported_to: "not yet"
---

## Plain-language summary
Standard galaxy models treat a galaxy's cold atomic hydrogen gas (21 cm) and far-ultraviolet starlight (153 nm) as linked mainly through total stellar mass and global star-formation rate. Testing 95,868 local galaxies across ALFALFA, GALEX, SDSS, WISE, radio, and X-ray archives—and challenging every signal against synthetic flux-limited mock universes—reveals that once global optical colors are known, integrated UV brightness loses most of its predictive power, whereas how far a galaxy's far-UV disk extends beyond its optical disk still predicts its hidden atomic gas reservoir across a factor of 1.4 million in wavelength.

## Introduction
Jespersen et al. (2025, arXiv:2503.03816) established tight optical-to-mid-infrared information links in galaxies. Two prior Skydex entries examined optical–Mid-IR–144 MHz–X-ray residuals (`six-band-galaxy-residual-information-matrix`) and MaNGA IFU + Herschel FIR mediation (`cold-ism-ifu-multiwavelength-galaxy-couplings`), where optically selected HI-MaNGA tests left `UV → M_HI` ambiguous due to 1.5–2.5 $R_e$ IFU truncation and found null `Radio ↔ HI` links. Unexplored remained blind 21-cm HI-selected populations across disjoint sky hemispheres, band-resolved GALEX UV-to-optical spatial extent conditioned on optical radial gradients, and explicit forward-simulated Malmquist, PSF, and errors-in-variables impostor benchmarks.

## Methods
We cross-matched 95,868 SDSS DR17 spectroscopic galaxies ($0.002 \le z < 0.065$, $0^\circ \le \delta \le 36^\circ$) inside the disjoint ALFALFA Spring ($N=89,322$) and Fall ($N=6,546$) footprints with ALFALFA $\alpha.100$ (17,810 velocity-confirmed within $5''$ and $|\Delta v|<300\text{ km s}^{-1}$, $+10'$ shifted-sky FMR $0.000\%$; 12,519 Code-1), NSA GALEX FUV/NUV matched-aperture fluxes and band-resolved half-light radii ($90,132$ matches, FMR $0.008\%$; $38,001$ $\ge 3\sigma$ UV footprint galaxies; $8,147$ Code-1 HI+UV), IRSA AllWISE ($34,887$ matches, FMR $4.82\%$), NVSS ($4,228$, FMR $7.76\%$) and FIRST ($3,828$, FMR $1.70\%$) 1.4 GHz radio, and 1,342 X-ray matches (4XMM-DR13s $781$, FMR $3.59\%$; Chandra CSC 2.1 $516$, FMR $1.36\%$; eRASS1 $273$, FMR $8.06\%$; 3C 273 live control recovered at `DetLike0 = 48,438`). We evaluated leak-free 5-fold CV residual $R^2_{\rm resid}$ across HistGradientBoosting, LightGBM, and Ridge, non-parametric KSG mutual information, $(z,M_*)$-stratified full-CV permutations, full-footprint censoring log-loss gain ($\Delta\text{LL}$), and blind Spring$\to$Fall hemisphere transfer along five conditioning rungs: $Z_2=(z,M_*,\mathrm{SFR},R_{50},b/a,n,\mathrm{BPT},A_r)$, $Z_3=Z_2+(D_n4000,f_{\rm fib},\mathrm{H}\alpha/\mathrm{H}\beta,L_{\rm H\alpha},L_{[\mathrm{O\,III}]},\mathrm{O/H},R_{90}/R_{50},\log\Sigma_5)$, $Z_4=Z_3+(M_r,u{-}g,g{-}r,r{-}i,i{-}z,\theta_{50,r},\mathrm{asym}_r,\mathrm{clumpy}_r,M_{\rm Ser},A_{\rm FUV},A_{\rm NUV})$, and $Z_5=Z_4+(R_{50,u/g/i/z}/R_{50,r},\Delta(g{-}r)_{\rm fib-glob},\Delta(u{-}g)_{\rm fib-glob})$. FUV/NUV radii were quadrature-deconvolved ($4.2''$/$5.3''$ FWHM). To test $H_{\rm selection}$, $H_{\rm PSF}$, and $H_{\rm EIV}$, we forward-simulated three zero-coupling universes matching exact Haynes et al. (2011/2018) $S_{21}(W_{50})$ completeness and GALEX depth (Mock A), pure $4.2''$ PSF convolution on $R_{50,\rm FUV}\equiv R_{50,r}$ (Mock B), and MPA-JHU measurement errors ($\sigma_{M_*}=0.10$, $\sigma_{\rm SFR}=0.25$ dex) plus flux limits (Mock C).

## Results
Global 5-band optical photometry ($Z_4$) absorbs 82% of integrated `UV_PHOT → log M_HI` ($+0.0955 \to +0.0169$) and 88% of `HI → M_FUV` ($+0.0871 \to +0.0108$), while optical radial size/color gradients ($Z_5$) account for 55% of post-$Z_4$ UV-extent predictability (`OPT_GRAD → log M_HI | Z4 = +0.0417`). Beyond all five optical bands, radial optical size/color gradients, fiber spectroscopy, $\Sigma_5$, and AllWISE $W1\text{–}W4$, PSF-deconvolved Far-UV disk extent ($R_{50,\rm FUV}/R_{50,r}$) retains a robust, bidirectional 21-cm HI coupling that strengthens in large resolved disks ($\theta_{50,r} \ge 10''\text{–}12''$) and cleanly beats all three zero-coupling impostor mocks:

| Channel | Conditioning | $N$ | $R^2_{\rm resid}$ (HGB / LGB) | KSG (b) | $z_{\rm ML}$ / Transfer |
|---|---|---:|---:|---:|---|
| `UV_ALL_DEC → log M_HI` | $Z_4$ + AllWISE | 6,575 | **+0.0755 / +0.0743** | 0.0576 | **+19.9$\sigma$** (Spr$\to$Fall $+0.046$, $\rho=+0.251$) |
| `UV_PHOT → log M_HI` | $Z_4$ + AllWISE | 6,575 | +0.0150 / +0.0213 | 0.0115 | $-82\%$ vs. $Z_3$; UV extent dominates |
| `UV_ALL_DEC → log M_HI` | $Z_{5,\rm optgrad}$ + AllWISE | 6,575 | **+0.0321 / +0.0366** | 0.0181 | **+11.5$\sigma$** (Spr$\to$Fall $\rho=+0.213, p=2.8\times10^{-5}$) |
| `UV_ALL_DEC → log M_HI` | $Z_5$, $\theta_{50,r}\ge 10''/12''$ | 2,247 / 1,326 | **+0.0484 / +0.0466** | **0.041 / 0.059** | $\rho=+0.221 / +0.229$ (PSF $<3\%$) |
| `HI_ALL → R50_FUV/r_dec` | $Z_4$ / $Z_{5,\rm optgrad}$ | 8,145 | **+0.0470 / +0.0124** | 0.057 / 0.032 | **+18.9$\sigma$ / +8.6$\sigma$** (Spr$\to$Fall $+0.014, p=1.1\times10^{-3}$) |
| `UV_ALL_DEC → HI_detected` | $Z_4$ / $Z_5$ (censored) | 38,001 | AUC $0.913\to 0.918$ | $\Delta\text{LL}=+0.0131$ | Full footprint (11,139 det + 26,862 nondet) |
| **Mock A / B / C Impostors** | $Z_4$ (zero coupling) | 7,984 | **$-0.0153$ / $-0.0172$ / $-0.0182$** | 0.000 | **0/3 false positives** ($\Delta\text{LL} \le 0.0000\text{ b}$) |
| `Mid-IR → log M_HI` (NULL) | $Z_4$ / $Z_5$ | 6,575 | $-0.0097$ / $-0.0129$ | 0.0069 | $+0.8\sigma$ (Spr$\to$Fall $-0.051, p=0.55$) |
| `HI → 1.4 GHz` / `MIR → 1.4 GHz` | $Z_4$ | 1,543 / 4,185 | $-0.0018$ / **+0.0550** | 0.026 / **0.089** | HI NULL vs. POS control **+11.9$\sigma$** |
| `MIR → 4XMM` / `CSC` / `UV → CSC` | $Z_4$ | 720 / 450 / 454 | **+0.0323** / **+0.0139** / $-0.0218$ | — | **+6.4$\sigma$ / +4.7$\sigma$** vs. UV NULL |

The post-$Z_5$ partial correlation between $\Delta\log(R_{50,\rm FUV}/R_{50,r})_{\rm deconv}$ and $\Delta\log M_{\rm HI}$ is $r=+0.1610$, $\rho=+0.1591$ ($p=2.6\times10^{-47}$, $N=8,145$), tracking identically in Spring and Fall hemispheres. Under $Z_4$, `UV → HI` is completely inclination-invariant—face-on ($b/a\ge 0.70$: $+0.0517/+0.0530$), intermediate ($+0.0447/+0.0542$), and edge-on ($b/a<0.45$: $+0.0535/+0.0530$)—and peaks in pure star-forming disks ($+0.0702/+0.0717$) while collapsing in AGN/LINERs ($+0.0151/+0.0169$, KSG $=0.000\text{ b}$). HI velocity width ($W_{50}$) carries negligible residual UV flux information ($+0.0102$), and HI decouples entirely from AllWISE Mid-IR, NVSS/FIRST 1.4 GHz radio, and X-rays, whereas Mid-IR retains significant residual links to 1.4 GHz radio ($+0.0550$, $+11.9\sigma$), 4XMM-DR13s ($+0.0323$, $+6.4\sigma$), and Chandra CSC 2.1 ($+0.0139$, $+4.7\sigma$).

## Discussion
Together, these results separate local galaxies into two nearly orthogonal multi-wavelength ISM regimes: an **outer-disk atomic channel** coupling 21-cm HI gas to extended, dust-poor Far-UV disk star formation (consistent with XUV-disk fueling beyond optical radii, invisible to Mid-IR, 1.4 GHz continuum, and X-rays), and an **inner-core energetic channel** linking Mid-IR dust to 1.4 GHz synchrotron and X-ray emission. Remaining caveats include Arecibo's $3.5'$ beam confusion in dense groups (mitigated via $\Sigma_5$ conditioning and matched velocity cuts), GALEX AIS depth limits (addressed via full-footprint censoring and Mock A), and quadrature-only PSF deconvolution (verified in $\theta_{50,r}\ge 12''$ disks where the PSF contributes $<3\%$). Resolved 21-cm HI interferometry (ASKAP WALLABY / MeerKAT) paired with deep wide-field UV imaging (UVEX / CASTOR) will directly map the radial HI–FUV surface-density coupling beyond $3\,R_e$.
