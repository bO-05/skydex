---
id: six-band-galaxy-residual-information-matrix
name: "Six-Band Multi-Wavelength Galaxy Residual Information Matrix"
short_description: "Six-band audit of 81k galaxies reveals hidden Mid-IR↔144 MHz radio and nonlinear Mid-IR→hard X-ray couplings"
claim: "Across 78,984 SDSS DR17/NSA/AllWISE/2MASS/LoTSS DR2 (144 MHz) and 2,075 eROSITA eRASS1/4XMM-DR14 local galaxies (z = 0.01–0.15), strictly out-of-sample cross-band predictability and Kraskov–Stögbauer–Grassberger mutual information (1,000 redshift-and-mass-stratified permutation nulls) reveal that after conditioning on redshift, stellar mass, star-formation rate, BPT class, size, inclination, Sérsic index, and Galactic extinction (Z2), Mid-IR (3.4–12 μm) and 144 MHz radio share R²_resid = 0.247–0.356 (0.285 bits, z = +43σ; surviving full optical-spectroscopy + Balmer-dust + fiber-aperture conditioning Z3 at R²_resid = 0.280 in pure star-forming disks yet vanishing in quiescent ellipticals at 0.022), while Mid-IR colors nonlinearly predict hard 2–12 keV X-rays at R²_resid = 0.236 (0.308 serendipitous; 2.4× stronger than soft 0.2–2 keV 4XMM at 0.100 and blind point-only eRASS1 at 0.095)."
claim_type: new discovery
kind: multiwavelength-galaxy-information-matrix
uat:
  - Spectral energy distribution
  - Galaxy properties
  - Extragalactic radio sources
  - X-ray active galactic nuclei
moving: false
hunt: multiwavelength-galaxy-connections

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  cutout: null
  figure: "findings/assets/six-band-galaxy-residual-information-matrix/figure.webp"
  figure_caption: "Six-band directed residual information architecture of local galaxies (z = 0.01–0.15). (A) Directed fractional residual variance explained R²_resid (A → B | Z2) across 7 wavelength blocks, highlighting the optical-spectra–Mid-IR positive control (gold), Mid-IR↔144 MHz radio backbone (red), and Mid-IR→4XMM X-ray link (purple). (B) Optical BPT population split showing ISM-dust/radio coupling peaking in composite and star-forming disks (persisting under full optical-spectroscopy Z3 conditioning, white diamond) and decoupling in quiescent ellipticals. (C) Resolution of the hard (2–12 keV) vs. soft (0.2–2 keV) X-ray chasm across 4XMM-DR14 and blind all-sky eROSITA eRASS1. (D) Held-out Level-3 (Z3) residual correlations for 12 μm vs. 144 MHz in pure star-forming galaxies and W1−W2 vs. 2–12 keV X-rays in 4XMM."

coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null

identifiers:
  - "SDSS DR17 / NASA-Sloan Atlas (N=78,984 Northern Cap)"
  - "LoTSS DR2 144 MHz (N=28,289 matched)"
  - "FIRST 1.4 GHz (N=2,708 matched)"
  - "AllWISE / 2MASS XSC / GALEX"
  - "eROSITA eRASS1 Main v1.2 (N=920 blind all-sky)"
  - "4XMM-DR14 (N=1,228; 445 serendipitous)"

summary_rows:
  - label: sample
    value: "78,984 opt-radio · 2,075 X-ray"
    dim: "13,983 complete 5-band · 514 complete 6-band (z=0.01–0.15)"
  - label: mid-ir ↔ radio
    value: "R²_resid = 0.25–0.36 (0.285 b)"
    dim: "144 MHz LoTSS | Z2 (z=+43σ); SF | Z3 = 0.280; Quiescent = 0.022"
  - label: mid-ir → hard x-ray
    value: "R²_resid = 0.236 (0.308 serend.)"
    dim: "4XMM 2–12 keV | Z2 (+71% over Ridge); Soft 0.2–2 = 0.100 ≈ eRASS1 Pt 0.095"
  - label: pos. control
    value: "Opt-Spec → Mid-IR = 0.421"
    dim: "0.395 b (6.3× Opt-Phot 0.067), reproducing arXiv:2503.03816"
  - label: null controls
    value: "ML ΔR² = −0.003 to +0.000"
    dim: "1,000 (z, M*)-stratified perms · 1.08–4.65% shifted-sky rates"

reproduce:
  command: "python3 findings/code/six-band-galaxy-residual-information-matrix/reproduce.py"
  files:
    - path: "findings/code/six-band-galaxy-residual-information-matrix/reproduce.py"
      label: "Zero-network pure-stdlib verification script checking all 144 matrix entries, controls, BPT splits, and X-ray hard/soft tests"
    - path: "findings/code/six-band-galaxy-residual-information-matrix/crossband_matrix.csv"
      label: "Full 144-row directed cross-band predictability (R²_resid, ΔR², 95% CI, Gaussian MI) and KSG mutual information table"
    - path: "findings/code/six-band-galaxy-residual-information-matrix/physical_audit.json"
      label: "BPT stratification, hard-vs-soft X-ray dissection, Level-3 Z3 stress tests, permutation feature attribution, Ridge/MLP/HGB check, and radio spectral-index results"
  data_inputs: "SDSS DR17 SkyServer (nsatlas, SpecObjAll, galSpecExtra, galSpecLine, galSpecIndx, WISE_allsky, TwoMassXSC, FIRST), LOFAR LoTSS DR2 (LoTSS_DR2_v110_masked.srl.fits), ESA XSA 4XMM-DR14 (xsa.v_epic_source_cat), and MPE eROSITA eRASS1 Main v1.2 (eRASS1_Main.v1.2.fits)"

credit:
  observed_by: "SDSS DR17, GALEX/NASA-Sloan Atlas, 2MASS, AllWISE, LOFAR (LoTSS DR2), VLA (FIRST), XMM-Newton (4XMM-DR14), and SRG/eROSITA (eRASS1)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted archival analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis with internal blind-referee stress tests; not human peer-reviewed)"

data:
  survey: "SDSS DR17, NASA-Sloan Atlas, AllWISE, 2MASS XSC, LoTSS DR2, FIRST, 4XMM-DR14 & eROSITA eRASS1"
  release: "Public DR17 / DR2 / DR14 / eRASS1 Main v1.2 archives"
  usage_rules: "Open public astronomical archives (SDSS, LOFAR Surveys, ESA XSA, MPE eROSITA)"

known_check:
  date: "2026-12-17"
  sources:
    - "Skydex multiwavelength-galaxy-connections hunt index (0 prior submissions)"
    - "Jespersen et al. 2025 (arXiv:2503.03816, ApJ — optical-spectra to WISE Mid-IR baseline)"
    - "Condon 1992 / Bell 2003 / Smith+2021 LoTSS far-IR/radio correlation & Stern+2012 / Gandhi+2009 Mid-IR–X-ray AGN torus literature"
  result: "0 prior Skydex submissions in multiwavelength-galaxy-connections. Reproduces arXiv:2503.03816 optical-to-IR benchmark as an internal positive control and delivers the first unified six-band, leak-free conditional mutual information and predictability matrix beyond (z, M*, SFR, BPT, morphology) and full optical spectroscopy (Z3)."

reported_to: "not yet"
---

## Plain-language summary
Standard galaxy models treat radio, infrared, optical, and X-ray emission as largely separate once mass, star-formation rate, and shape are known. Cross-matching 81,059 local galaxies across six bands reveals strong, optically invisible links—especially between mid-infrared dust and 144 MHz radio emission, and nonlinearly between hot-dust colors and hard X-rays.

## Introduction
Jespersen et al. (2025, arXiv:2503.03816) showed that optical spectra tightly predict mid-infrared photometry, exposing couplings missed by separable SED models. Whether comparable residual information connects far-separated radio and X-ray regimes beyond standard scaling laws remained unquantified in a unified sample.

## Methods
We assembled 78,984 spectroscopic galaxies ($z=0.01\text{–}0.15$) in the Northern LoTSS DR2 cap (SDSS DR17, NASA-Sloan Atlas GALEX UV and optical photometry, MPA-JHU spectra, 2MASS XSC, AllWISE, 28,289 LoTSS 144 MHz and 2,708 FIRST 1.4 GHz matches; 13,983 complete 5-band) plus 2,075 X-ray galaxies across SDSS (920 blind eROSITA eRASS1, 1,228 4XMM-DR14 with 445 serendipitous `offax > 2'`, 514 complete 6-band; shifted-sky false-match rates 1.08–4.65%). For each directed band pair we measured leak-free 5-fold out-of-sample residual variance explained $R^2_{\rm resid}$ (HistGradientBoosting, cross-checked with Ridge and MLP) and KSG mutual information (1,000 redshift-and-mass-stratified permutations) conditioned on $Z_2=(z,M_*,\mathrm{SFR},\mathrm{BPT},R_{50},b/a,n,A_r)$ and $Z_3=Z_2+(\mathrm{fiber\ frac.},\mathrm{H}\alpha/\mathrm{H}\beta,L_{\rm H\alpha},L_{\rm[O\,III]},D_n4000,\sigma_*)$.

## Results
All 30 core stratified permutation nulls yield $\Delta R^2\in[-0.0030,+0.0000]$, cross-survey calibrations agree ($r=0.836$ LoTSS–FIRST, $r=0.923$ eRASS1–4XMM soft), and the `Opt-Spec → Mid-IR` positive control gives $R^2_{\rm resid}=0.421$ ($0.395\text{ b}$, $6.3\times$ optical photometry at $0.067$).

| Channel | Control | $N$ | $R^2_{\rm resid}$ | $\mathrm{MI}_G$/KSG (b) | Driver / Regime |
|---|---|---:|---:|---:|---|
| `Mid-IR → Radio144` | $Z_2$/$Z_3$ (SF) | 12,000 | **0.247 / 0.280** | 0.205/**0.285** | $L_{W3}$; Quiescent `0.022` |
| `Radio144 → Mid-IR` | $Z_2$ (Comp-5) | 12,000 | **0.356** (0.401) | **0.318**/**0.285** | Composite `0.505`; Vol `0.379` |
| `Mid-IR → 4XMM Hard` | $Z_2$/$Z_3$ (Ser.) | 1,018 | **0.236 / 0.171** (`0.308`) | 0.195/**0.053** | `W1−W2` (+71% over Ridge) |
| `Mid-IR → Soft X` | $Z_2$ (4XMM/eR1) | 1,026/745 | **0.100 / 0.095** | 0.076/0.072 | $2.4\times$ below Hard; ICM `0.043` |
| `Mid-IR/OptSpec →` $\alpha$ | $Z_2$ (144–1400) | 2,520 | **0.054 / 0.053** | $\Delta R^2=+0.046$ | `W2−W3` vs. `NIR` `0.000` |

In pure star-forming disks, $12\,\mu\mathrm{m}$ dust and $144\text{ MHz}$ radio retain $0.263\text{ b}$ ($\rho=+0.486, z=+39.6\sigma$) even under $Z_3$, exposing optically hidden dust–cosmic-ray calorimetry, yet vanish in quiescent ellipticals (`0.022`) where radio-mode jets decouple from the ISM. Nonlinear `W1−W2` colors predict hard $2\text{–}12\text{ keV}$ X-rays and hardness (`0.147`) across Seyferts (`0.306`), LINERs (`0.223`), and serendipitous fields (`0.308`), whereas soft $0.2\text{–}2\text{ keV}$ X-rays in 4XMM (`0.100`) and blind point-only eRASS1 (`0.095`) lose over half that information to absorption and hot gas.

## Discussion
Caveats include flux-limited detection subsets (mitigated via complete 5-band, volume-limited, serendipitous 4XMM, and blind eRASS1 checks), 3"-fiber vs. global apertures (absorbed in $Z_3$), and omitted non-detections. The `X-ray → 1.4 GHz` link (`0.179` at $Z_2$) weakens to `0.074` under $Z_3$ as $\sigma_*$ and $[\mathrm{O\,III}]$ mediate the black-hole fundamental plane. Survival-censored LoTSS/eRASS:4 stacking and full-spectrum neural models predicting $144\text{ MHz}$ and $2\text{–}12\text{ keV}$ fluxes jointly will decisively test these couplings.
