---
id: gwosc-o4c-gwtc6-bbh-completeness-null
name: "Independent O4c (GWTC-6.0) H1+L1 BBH Completeness Audit & Null Search"
short_description: "Independent 24-hour LIGO O4c search blindly recovers all 3 GWTC-6.0 black-hole mergers with zero missed events"
claim: "An independent two-detector coherent aligned-spin IMRPhenomB matched-filter search (617 templates, Allen p=16 chi^2_r veto, 2,000 non-physical time slides = 5.394 yr background) across 23.64 h (85,113 s) of brand-new public GWOSC O4c H1+L1 strain (GPS 1440960640-1441099648) blindly recovers 3/3 confident (FAR < 0.25 yr^-1) GWTC-6.0 BBH mergers as Ranks #1-#3 (GW250904_102208 rho_hat_net=12.64, GW250904_134952 11.45, GW250904_033307 9.53; all FAR <= 0.19 yr^-1 and anti-aligned H1-L1 phase |dphi-pi| <= 0.73 rad), finds 0 uncataloged BBH candidates at FAR <= 1 yr^-1 (rho_hat_net >= 9.00; loudest uncataloged trigger 7.77, FAR = 255.1 yr^-1, p_null = 0.50; 123 uncataloged coincidences vs 114.9 +/- 10.7 expected, +0.76 sigma), and calibrates O4c H1+L1 completeness via 600 real-strain cosmological BBH injections (R_sens = 701-1,854 Mpc, V_sens = 1.44-26.71 Gpc^3, R_90,missed <= 55.1 and 32.0 Gpc^-3 yr^-1 at M_tot,src = 60 and 120 M_sun)."
claim_type: null-result
kind: gravitational-wave-bbh-completeness-audit
uat:
  - "Gravitational waves"
  - "Gravitational wave astronomy"
  - "Gravitational wave sources"
  - "Stellar mass black holes"
moving: false
hunt: public-igwn-missed-bbh-mergers

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gwosc-o4c-gwtc6-bbh-completeness-null/figure.webp"
  figure_caption: "A: Real O4c L1 Q-transform spectrogram of blind Rank #1 control GW250904_102208 with best-fit IMRPhenomB chirp track (Mc_det = 41.1 M_sun, rho_hat_net = 12.64, chi2_r = 0.70/0.84). B: Zero-lag coincidences in H1-L1 phase-coherence (|dphi - pi|) vs rho_hat_net, cleanly separating 3/3 confident GWTC-6.0 controls above FAR = 1 yr^-1 (rho_hat_net = 9.00) and inside the physical anti-aligned phase band from in-phase noise (loudest uncataloged #4 at 7.77, FAR = 255/yr). C: Observed zero-lag cumulative counts vs 2,000 exclusive time slides (5.394 yr background, +/-1 sigma and +2 sigma bands). D: Recovery efficiency across 600 real-strain cosmological BBH injections for M_tot,src = 20-120 M_sun."

identifiers:
  - "GW250904_102208"
  - "GW250904_134952"
  - "GW250904_033307"
  - "GW250903_191818"

summary_rows:
  - label: O4c H1+L1 livetime
    value: "23.64 h (85,113 s)"
    dim: "23 HDF5 pairs · CBC_CAT3 & NO_CBC_HW_INJ"
  - label: blind GWTC-6.0 controls
    value: "3 / 3 (Ranks #1–#3)"
    dim: "ρ̂_net = 12.64, 11.45, 9.53 · FAR ≤ 0.19 yr⁻¹"
  - label: missed BBHs (FAR ≤ 1/yr)
    value: "0 uncataloged"
    dim: "Max uncat ρ̂ = 7.77 (FAR 255/yr, p = 0.50)"
  - label: 600 real-strain injs
    value: "R_sens 0.70–1.85 Gpc"
    dim: "R₉₀,missed ≤ 55.1 (60 M☉), 32.0 (120 M☉) Gpc⁻³ yr⁻¹"

reproduce:
  command: "python3 findings/code/gwosc-o4c-gwtc6-bbh-completeness-null/reproduce.py"
  files:
    - path: findings/code/gwosc-o4c-gwtc6-bbh-completeness-null/reproduce.py
      label: Pure-stdlib zero-network verification script
    - path: findings/code/gwosc-o4c-gwtc6-bbh-completeness-null/zero_lag_and_controls.csv
      label: Blind GWTC-6.0 positive controls and top 25 uncataloged zero-lag triggers
    - path: findings/code/gwosc-o4c-gwtc6-bbh-completeness-null/injections_600.csv
      label: 600 real-strain cosmological IMRPhenomB BBH injections and recovery outcomes
    - path: findings/code/gwosc-o4c-gwtc6-bbh-completeness-null/summary.json
      label: O4c livetime, 2,000-slide FAR curve, positive controls, and VT calibration
  repo: null
  data_inputs: "Public GWOSC O4c_4KHZ_R1 H1 and L1 strain HDF5 files (GPS 1440960512-1441099776) via OSDF /gwdata/O4c/O4c_4KHZ_R1; GWOSC API v2 GWTC-6.0 catalog (arXiv:2612.23189)."

credit:
  observed_by: "LIGO-Virgo-KAGRA Collaboration (O4c public strain via GWOSC / OSDF)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "LIGO O4c (GWOSC O4c_4KHZ_R1)"
  release: "GWOSC O4c 4 kHz R1 & GWTC-6.0 (2026-12-14)"
  usage_rules: "Public IGWN/GWOSC archival strain data; cite Abbott/LVK GWOSC O4c and GWTC-6.0 (arXiv:2612.23189)."

known_check:
  date: "2026-12-17"
  sources:
    - "GWOSC API v2 cumulative GWTC (492 events, including GWTC-4.0/4.1/5.0/6.0)"
    - "GWTC-6.0 Population Paper (arXiv:2612.23189, 2026-12-14)"
    - "GWOSC archive/all O4c catalog (102 entries) and IAS-O3a / 4-OGC references"
    - "Skydex internal catalog (0 prior submissions on public-igwn-missed-bbh-mergers)"
  result: "All 3 confident GWTC-6.0 BBHs in the window (GW250904_102208, GW250904_134952, GW250904_033307) are recovered strictly as blind positive controls; 0 uncataloged BBH candidates exceed FAR <= 1 yr^-1 (or <= 100 yr^-1)."

reported_to: "not yet"
---

## Plain-language summary

Independent re-analyses of public LIGO strain data test whether official gravitational-wave catalogs miss binary black hole (BBH) mergers and directly verify detector sensitivity. We ran an independent, GPU-accelerated matched-filter search across 23.64 hours of brand-new public LIGO O4c strain released alongside GWTC-6.0. Our pipeline blindly recovered all three confident GWTC-6.0 mergers inside the stretch as its top three events, found zero uncataloged BBH mergers across 2,000 time-slide background trials (5.39 years of synthetic noise), and calibrated exact O4c detection ranges (0.70–1.85 Gpc) via 600 simulated mergers injected into the real strain.

## Introduction

External pipelines (e.g., IAS, 4-OGC) have previously uncovered sub-threshold BBH mergers in public GWOSC data while auditing LIGO-Virgo-KAGRA catalog completeness. Following the December 2026 release of O4c public 4 kHz strain (`O4c_4KHZ_R1`) and GWTC-6.0 (`arXiv:2612.23189`), we perform the first independent two-detector (`H1+L1`) completeness audit and injection-recovery calibration over a clean O4c stretch (`2025-09-03` to `2025-09-05` UTC).

## Methods

We retrieved 23 coincident `H1+L1` `O4c_4KHZ_R1` HDF5 pairs (`GPS 1440960512–1441099776`) via OSDF, retaining `85,113 s` (`23.64 h`) passing `DATA & CBC_CAT1-3 & NO_CBC_HW_INJ` across four science segments (`334` overlapping `512 s` blocks, `256 s` valid interiors). Data were decimated to `1024 Hz`, whitened with local median Welch PSDs (`20–500 Hz`), and gated for `>50σ` instrumental spikes (`76` H1, `63` L1 gates). Using a 617-template aligned-spin `IMRPhenomB` (Ajith et al. 2011) bank (`M_tot,det ∈ [15, 190] M_sun`, `η ∈ [0.16, 0.25]`, `χ ∈ [-0.5, +0.5]`, median out-of-bank fitting factor `0.976`), we computed exact Allen (2005) `p=16` `χ²_r` and re-weighted SNR `ρ̂` for every peak (`ρ ≥ 4.78`), required same-template `|Δt| ≤ 15 ms` coincidence, calibrated `FAR` with `2,000` exclusive circular time slides (`5.394 yr`), and injected `600` cosmological (`Planck 2018`) BBHs (`M_tot,src = 20–120 M_sun`) with exact `H1/L1` antenna patterns into the real O4c strain.

## Results

All `3/3` confident (`cat FAR = 10⁻⁵ yr⁻¹`) GWTC-6.0 BBHs in the stretch were blindly recovered as Ranks `#1–#3`, matching `(1+z)M_c,src`, low `χ²_r`, low sine-Gaussian glitch ratios (`SG/BBH ≤ 0.74`), and physical anti-aligned `H1–L1` phase (`|Δφ−π| ≤ 0.73 rad`):

| Rank | Trigger / Event | `ρ̂_net` | `χ²_r (H1,L1)` | `|Δφ−π|` | `M_c,det` | Excl. `FAR` |
|---:|---|---:|---|---:|---:|---:|
| `#1` | **`GW250904_102208`** | **`12.64`** | `0.70, 0.84` | `0.11` | `41.1 M_☉` | `<0.19/yr` |
| `#2` | **`GW250904_134952`** | **`11.45`** | `0.94, 1.06` | `0.73` | `26.2 M_☉` | `<0.19/yr` |
| `#3` | **`GW250904_033307`** | **`9.53`** | `1.64, 0.87` | `0.06` | `35.4 M_☉` | `0.19/yr` |
| `#4` | `GPS 1440964338.181` (uncat.) | `7.77` | `1.31, 0.86` | `2.46` | `8.5 M_☉` | `255.1/yr` |

Zero uncataloged triggers reach `FAR ≤ 1 yr⁻¹` (`ρ̂_net ≥ 9.00`) or `FAR ≤ 100 yr⁻¹`; the `123` uncataloged zero-lag coincidences match `2,000`-slide noise (`114.9 ± 10.7`, `+0.76σ`; loudest `p_null = 0.50`), and marginal entry `GW250903_191818` (`cat FAR = 2.5 yr⁻¹`) sits at targeted `ρ̂_net = 7.36`. The `600` injections yield `V_sens = 1.44, 6.37, 15.50, 21.84, 26.71 Gpc³` (`R_sens = 0.70–1.85 Gpc`) across `20–120 M_sun`, setting `R_90,missed ≤ 55.1` (`60 M_sun`) and `≤ 32.0 Gpc⁻³ yr⁻¹` (`120 M_sun`).

## Discussion

This calibrated null confirms GWTC-6.0 completeness in this O4c stretch for aligned-spin BBHs down to `ρ̂_net = 9.00`, bounding missed `60–120 M_sun` mergers to `1.3–2.3×` the total `arXiv:2612.23189` rate (`20.7–25.7 Gpc⁻³ yr⁻¹`) from one day of livetime. Scaling this GPU pipeline across the full O4c dataset—and adding eccentric, precessing, and higher-harmonic templates—will push missed-merger bounds below `0.2 Gpc⁻³ yr⁻¹`.
