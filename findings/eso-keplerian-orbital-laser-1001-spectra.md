---
id: eso-keplerian-orbital-laser-1001-spectra
name: "Keplerian Orbital-Frame & Pulsed Optical Laser Search Across 1,001 Public ESO Spectra (25 Confirmed Exoplanets)"
batch_count: 25
short_description: "1,001 ESO spectra (219 h) set 63 W–43 kW Keplerian optical laser nulls on 25 exoplanets + D95 < 0.31% limit"
subtitle: "965 clean ESO spectra (421 VLT/ESPRESSO + 544 HARPS) · 12 exoplanet systems · 25 planets (5 transiting exact-Kp) · 305 airglow calibrations"
claim: "A two-frame telluric-corrected optical laser search across 1,001 public ESO Phase-3 spectra (965 clean after excluding 36 HARPS ThAr fiber-B bleed epochs; 421 VLT/ESPRESSO + 544 HARPS; 219.2 cumulative on-sky hours spanning up to 21.3 years) finds zero repeating barycentric laser pulses (ensemble pulsed duty-cycle D95 < 0.31%, per-system D95 < 2.3–6.9%) and zero Keplerian Doppler-drifting planetary CW laser beacons across 25 confirmed exoplanets. Coherent shift-and-stack in each planet's orbital velocity frame deepens continuous-wave 90%-recovery sensitivity (calibrated end-to-end before template subtraction; >=90% recovery on 24/25 planets and 88% on HD 85512 b) by a median 14.9x (up to 29.9x) over single exposures, reaching 63.1 W on transiting LHS 1140 c, 75.0 W on habitable-zone ocean-world candidate LHS 1140 b, 279–469 W on GJ 273 c/b, 714 W on Wolf 1061 c, 933 W on GJ 667 C c, and 4.17–4.47 kW on nearby Sun-like hosts (Tellis–Marcy 10 m diffraction-limited launcher). All 305 empirical Paranal/La Silla O I 5577/6300 A night-sky airglow detections calibrate the instrumental LSF gate (+0.10±0.21 km/s ESPRESSO, +0.17±0.36 km/s HARPS) and reject 2,517 cosmic rays."
claim_type: null-result
status: candidate
kind: laser-technosignature-null-result
moving: false
discoverer: "Javier Aparicio (@javieraparicio1991-lab)"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  figure: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "HD 136352 b"
  - "HD 136352 c"
  - "HD 136352 d"
  - "GJ 273 b"
  - "Wolf 1061 c"
  - "GJ 667 C c"
  - "HD 40307 g"
  - "HD 69830 d"
  - "HD 102365 b"
  - "GJ 832 b"
summary_rows:
  - label: sample
    value: "965 / 1,001 clean ESO spectra (219.2 h)"
    dim: "421 VLT/ESPRESSO (R=140k) + 544 HARPS (R=115k) · 12 systems · 25 confirmed planets · up to 21.3 yr"
  - label: Keplerian CW null
    value: "0 detections (25 planets)"
    dim: "5 transiting exact-Kp + 20 RV planets · all 18 split-half peaks = chromospheric / H2O residuals"
  - label: deepest HZ limits
    value: "75.0 W (LHS 1140 b) · 469 W (GJ 273 b)"
    dim: "63.1 W LHS 1140 c · 714 W Wolf 1061 c · 933 W GJ 667 C c (90% end-to-end rec)"
  - label: Sun-like HZ limits
    value: "4.17–8.90 kW (14.9x deeper)"
    dim: "tau Cet g 4.17 kW · HD 192310 b 4.47 kW · HD 85512 b 22.62 kW · HD 69830 d 8.90 kW"
  - label: pulsed duty cycle
    value: "D95 < 0.31% ensemble (0 repeating)"
    dim: "2.30–6.88% per system · 14 HARPS repeat pairs forensically vetted as Ne I 5852.492 A & detector 4222.342 A"
  - label: empirical controls
    value: "305 O I airglow · 2,517 CR rejected"
    dim: "Paranal +0.10±0.21 km/s · La Silla +0.17±0.36 km/s · anti-orbit (-Kp) & time-scrambled nulls"
viewer_data:
  export_pill: "1,001 ESO spectra · 25 planets · 0 Keplerian lasers · 63 W–43 kW limits"
  plot:
    mode: scatter
    x_label: "Distance to Host Star (pc, log scale)"
    y_label: "log10(90% Recovery Laser Power [W], 10 m Tx)"
    x_log: true
    x_min: 2.8
    x_max: 18.0
    y_min: 1.5
    y_max: 6.1
    legend_pos: upper-left
    series:
      - label: "Transiting Exact-Kp Keplerian (5 planets)"
        color: "#f59e0b"
        points:
          - [14.99, 1.875]
          - [14.99, 1.800]
          - [14.68, 4.556]
          - [14.68, 4.622]
          - [14.68, 4.639]
      - label: "VLT/ESPRESSO RV Keplerian (9 planets)"
        color: "#2563eb"
        points:
          - [3.65, 3.723]
          - [3.65, 3.620]
          - [3.65, 3.769]
          - [8.82, 3.651]
          - [8.82, 3.851]
          - [9.29, 4.387]
          - [12.56, 4.277]
          - [12.56, 4.077]
          - [12.56, 3.949]
      - label: "HARPS RV Keplerian (11 planets)"
        color: "#0d9488"
        points:
          - [3.79, 2.671]
          - [3.79, 2.445]
          - [4.31, 2.581]
          - [4.31, 2.854]
          - [7.24, 2.972]
          - [7.24, 2.970]
          - [4.97, 3.203]
          - [12.94, 4.484]
          - [12.94, 4.065]
          - [12.94, 4.204]
          - [11.28, 4.355]
      - label: "Single-Exposure Pulsed 90% Limit (12 stars)"
        color: "#94a3b8"
        points:
          - [14.99, 2.994]
          - [3.65, 5.034]
          - [8.82, 4.927]
          - [9.29, 5.277]
          - [12.56, 5.138]
          - [3.79, 3.681]
          - [4.31, 4.027]
          - [7.24, 4.446]
          - [4.97, 4.478]
          - [14.68, 5.765]
          - [12.94, 5.215]
          - [11.28, 4.880]
reproduce:
  command: "python findings/code/eso-keplerian-orbital-laser-1001-spectra/reproduce_limits.py"
  files:
    - path: "findings/code/eso-keplerian-orbital-laser-1001-spectra/reproduce_limits.py"
      label: "Re-verifies all 25 Keplerian & 12 pulsed Tellis-Marcy 10 m laser limits, D95 bounds, and >=90% recovery gates"
    - path: "findings/code/eso-keplerian-orbital-laser-1001-spectra/catalog_25planet_keplerian_limits.csv"
      label: "Full 25-planet Keplerian orbital-frame catalog (ephemerides, Z_max, null controls, P_orb90, gain factors)"
    - path: "findings/code/eso-keplerian-orbital-laser-1001-spectra/catalog_12star_pulsed_duty_cycle.csv"
      label: "Full 12-system multi-year pulsed duty-cycle catalog (epochs, hours, span, CR counts, P_pulse90, D95)"
    - path: "findings/code/eso-keplerian-orbital-laser-1001-spectra/eso_1001_dp_ids.csv"
      label: "Exact provenance manifest of all 1,001 public ESO Phase-3 dp_ids (421 ESPRESSO + 580 HARPS)"
    - path: "findings/code/eso-keplerian-orbital-laser-1001-spectra/survey_and_airglow_summary.json"
      label: "Aggregate survey metrics and 305-line empirical O I airglow LSF calibration statistics"
---

## Why an Orbital-Frame Search Matters

Standard archival optical SETI surveys require a continuous-wave (CW) laser line to remain fixed in the host star's barycentric rest frame across epochs. However, a laser transmitter mounted on an **orbiting exoplanet** without active Doppler pre-compensation drifts sinusoidally across epochs by $v_p(t) = K_p \sin(2\pi \phi(t))$ with semi-amplitudes $K_p \sim 10\text{--}100\text{ km/s}$ — corresponding to **5 to 45 resolution elements** on VLT/ESPRESSO ($R = 140{,}000$) and HARPS ($R = 115{,}000$). Static barycentric-locked searches discard such beacons, whereas subtracting the static stellar median template across $N = 42\text{--}129$ epochs removes 99.9% of stellar photospheric lines **while preserving any Doppler-drifting planetary laser**, which can then be coherently shifted and stacked along the planet's Keplerian orbit for a $\sim \sqrt{N}$ sensitivity gain.

![Keplerian orbital-frame laser power limits and multi-year duty-cycle bounds](findings/assets/eso-keplerian-orbital-laser-1001-spectra/fig_keplerian_limits_and_duty_cycle.webp)

## Data & Two-Frame Telluric Separation

We fetched **1,001 public ESO Phase-3 1D spectra** (421 VLT/ESPRESSO via HTTP 206 byte-range verification of the exact log-wavelength grid to $1.5 \\times 10^{-11}$ A; 580 HARPS across up to 21.3 years) covering **12 nearby exoplanet-host systems** with **25 confirmed exoplanets**, including **5 transiting super-Earths** with exact known inclination and orbital velocity (`LHS 1140 b/c` and `HD 136352 b/c/d`).

- **HARPS ThAr Fiber-B Hygiene:** Our automated simultaneous-calibration bleed guard (`>25` narrow $>10\\sigma$ spikes per spectrum) identified and excluded **36 contaminated HARPS epochs** (33 on `HD 40307`, 1 each on `GJ 667C`, `GJ 832`, and `HD 85512`), leaving **965 clean spectra** totaling **219.2 cumulative on-sky hours** across 941 distinct nights.
- **Iterative Two-Frame Decomposition:** For each star, we first build a barycentric stellar template $T_\\star$, shift residuals by each epoch's BERV into the Earth rest frame to derive an empirical atmospheric transmission spectrum $T_{\\rm earth}$, fit a per-epoch Beer–Lambert optical depth exponent $\\alpha_j$ ($T_{\\rm earth}^{\\alpha_j}$) to remove humid/dry Paranal and La Silla H$_2$O swings, and mask saturated telluric O$_2$/H$_2$O bands plus variable Earth-frame pixels (`MAD > 2.3x` local median). This leaves **73.6–96.5%** of the optical bandpass open for blind search while collapsing negative-residual false alarms by up to 850x.
- **Empirical LSF Calibration via 305 Night-Sky Airglow Lines:** Before applying the Earth-frame sky mask, we measured **305 real Paranal and La Silla O I 5577/6300 A night-sky emission lines** (125 VLT/ESPRESSO after Morton 2000 vacuum-to-air conversion; 180 HARPS). Real narrowband optical lines passing through the spectrograph fiber lock to $+0.10 \\pm 0.21\\text{ km/s}$ (ESPRESSO) and $+0.17 \\pm 0.36\\text{ km/s}$ (HARPS), tightly occupying $\rho_{\rm FWHM} = 1.13\text{--}1.19$ and native peak concentration $C_1 = 0.24\text{--}0.28$ ($\max C_1 = 0.379$), cleanly separating real optical emission from **2,517 sharp CCD cosmic rays and `4x2`-binned sub-LSF plateaus** rejected by our gate ($0.82 \le \rho_{\rm FWHM} \le 1.85$, $C_1 \le 0.60$, $r_2/r_1 \ge 0.30$).

![Empirical airglow LSF calibration and Keplerian anti-orbit null controls](findings/assets/eso-keplerian-orbital-laser-1001-spectra/fig_airglow_lsf_and_null_controls.webp)

## Forensic Vetting of Repeating Bursts & Keplerian Peaks

1. **Channel A — Pulsed Laser Duty-Cycle & Repeating Bursts (0 detections):** Across all 965 clean spectra (219.2 h), 14 raw cross-night pairs initially matched within $\\pm 3\\text{ km/s}$ in the barycentric frame on HARPS (`HD 136352`: 10 pairs, `HD 40307`: 1 pair, `GJ 832`: 3 pairs). Forensic Earth-frame projection resolved **100% of them**:
   - All 11 pairs across `HD 136352` (`BERV = +25.4 km/s`) and `HD 40307` (`BERV = -3.0 km/s`) lock to the exact same Earth-frame wavelength **`5852.492 ± 0.004 A`** — the brightest **Ne I `5852.488 A`** calibration line bleeding from HARPS Fiber B ($0.2\\text{ km/s}$ match across a $28.4\\text{ km/s}$ BERV shift).
   - All 3 pairs on `GJ 832` lock to **`4222.342 ± 0.006 A`** in Earth/detector frame across a $26.7\\text{ km/s}$ BERV swing (`-5.6` to `+21.1 km/s`), confirming a fixed HARPS detector/ThAr line.
   - Zero genuine barycentric repeating bursts remain, setting per-system 95% pulsed duty-cycle upper limits of **$D_{95} < 2.30\text{--}6.88\%$** and an ensemble bound of **$D_{95} < 0.31\%$** across 965 clean exposures.
2. **Channel B — Keplerian Orbital-Frame Coherent Search (0 detections across 25 planets):** Every inverse-variance-weighted Keplerian stack required $\\ge 50\\%$ epoch coverage (`N_contrib >= 0.5 N`), split-half even/odd consistency ($\\min(Z_{\\rm even}, Z_{\\rm odd}) \\ge 3.0\\sigma$), single-epoch dominance `<30%`, and comparison against a matched **anti-orbit ($-K_p$)** or **timestamp-scrambled** null control:
   - All **5 transiting planets at their exact published $K_p$** (`LHS 1140 b/c` and `HD 136352 b/c/d`) show pure symmetric Gaussian null statistics (`max Z = 6.16–6.82` vs anti-orbit null `6.12–7.39`, **0 candidates at exact $K_p$**).
   - Across all 25 planets, 18 low-$K_p$ peaks passed split-half with $Z \\ge Z_{\\rm null}$ (never exceeding $1.32\\times Z_{\\rm null}$). Inspection identified **100% (18/18)** as either variable stellar chromospheric line cores (`Ca II H 3968.2/3969.2 A` on `HD 192310 c` & `HD 69830 c`, vacuum `Halpha 6564.05 A` on `LHS 1140 c` at non-transiting $K_p = 35\\text{ km/s}$, `Ca I 4221 A` on `Wolf 1061 b`, blue `<3960 A` on `GJ 273 b`) or unmasked weak telluric H$_2$O residuals (`5924.4`, `6476.6`, `6521.3`, `6990.4–6991.0`, `7039.2`, `7080.3 A`, with `6521.3 A` and `6990.9 A` repeating across unrelated stars).
3. **End-to-End Injection-Recovery Calibration (`88–100%` verified across all 25 planets):** Synthetic Doppler-drifting LSF-shaped planetary lasers were injected into raw spectra **before** median photosphere subtraction and passed through the complete template-subtraction, Keplerian shift-and-stack, and split-half pipeline. 24 of 25 planets reached verified `90–100%` recovery (`HD 85512 b` reached `88.0%`) and 11 of 12 stars reached `90–100%` in single-exposure mode (`Wolf 1061` reached `87.5%`), yielding calibrated 10 m Tellis–Marcy CW limits **14.9x deeper** (median; up to **29.9x** on `GJ 667 C c`) than single exposures.

## 25-Planet Keplerian Orbital-Frame Upper Limits

| Planet | Host / Inst | Transit | $P$ (d) | $K_{p,\max}$ (km/s) | $N_{\rm ep}$ | $\max Z$ (Null) | $P_{\rm orb,90}$ (10 m Tx) | Gain vs 1-ep | Inj Rec |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| LHS 1140 c | LHS 1140 (ESPRESSO) | Yes (77.8) | 3.78 | 77.8 | 65 | 7.88 (6.31) | **63.1 W** | 15.6x | 95% |
| LHS 1140 b | LHS 1140 (ESPRESSO) | Yes (41.6) | 24.74 | 41.6 | 65 | 6.82 (6.94) | **75.0 W** | 13.2x | 90% |
| GJ 273 c | GJ 273 (HARPS) | RV | 4.72 | 84.0 | 90 | 9.64 (10.49) | **278.9 W** | 17.2x | 100% |
| Wolf 1061 b | Wolf 1061 (HARPS) | RV | 4.89 | 83.4 | 85 | 10.72 (9.93) | **381.3 W** | 27.9x | 100% |
| GJ 273 b | GJ 273 (HARPS) | RV | 18.65 | 53.1 | 90 | 11.51 (9.33) | **468.6 W** | 10.2x | 100% |
| Wolf 1061 c | Wolf 1061 (HARPS) | RV | 17.87 | 54.1 | 85 | 10.14 (10.17) | **714.5 W** | 14.9x | 96% |
| GJ 667 C c | GJ 667C (HARPS) | RV | 28.14 | 48.4 | 89 | 10.45 (11.15) | **933.3 W** | 29.9x | 100% |
| GJ 667 C b | GJ 667C (HARPS) | RV | 7.20 | 76.2 | 89 | 9.74 (8.24) | **938.2 W** | 29.7x | 96% |
| GJ 832 b | GJ 832 (HARPS) | RV | 3853.00 | 10.4 | 64 | 18.24 (13.02) | **1.59 kW** | 18.8x | 100% |
| tau Cet g | Tau Ceti (ESPRESSO) | RV | 20.00 | 72.3 | 129 | 9.81 (10.04) | **4.17 kW** | 25.9x | 90% |
| HD 192310 b | HD 192310 (ESPRESSO) | RV | 74.72 | 46.9 | 105 | 7.56 (10.01) | **4.47 kW** | 18.9x | 95% |
| tau Cet f | Tau Ceti (ESPRESSO) | RV | 636.13 | 22.8 | 129 | 8.70 (10.22) | **5.28 kW** | 20.5x | 100% |
| tau Cet h | Tau Ceti (ESPRESSO) | RV | 49.41 | 53.5 | 129 | 9.95 (9.44) | **5.87 kW** | 18.4x | 96% |
| HD 192310 c | HD 192310 (ESPRESSO) | RV | 525.80 | 24.5 | 105 | 11.50 (8.68) | **7.09 kW** | 11.9x | 96% |
| HD 69830 d | HD 69830 (ESPRESSO) | RV | 197.00 | 34.8 | 42 | 9.01 (7.16) | **8.90 kW** | 15.4x | 100% |
| HD 40307 f | HD 40307 (HARPS) | RV | 51.76 | 52.4 | 47 | 8.12 (8.33) | **11.62 kW** | 14.1x | 100% |
| HD 69830 c | HD 69830 (ESPRESSO) | RV | 31.56 | 64.1 | 42 | 10.14 (7.52) | **11.95 kW** | 11.5x | 90% |
| HD 40307 g | HD 40307 (HARPS) | RV | 197.80 | 33.5 | 47 | 7.38 (6.85) | **16.00 kW** | 10.2x | 90% |
| HD 69830 b | HD 69830 (ESPRESSO) | RV | 8.67 | 98.6 | 42 | 9.13 (9.62) | **18.91 kW** | 7.3x | 100% |
| HD 85512 b | HD 85512 (HARPS) | RV | 58.43 | 48.5 | 79 | 10.33 (15.05) | **22.62 kW** | 3.4x | 88% |
| HD 102365 b | HD 102365 (ESPRESSO) | RV | 122.10 | 40.6 | 80 | 8.09 (7.70) | **24.36 kW** | 7.8x | 100% |
| HD 40307 d | HD 40307 (HARPS) | RV | 20.43 | 71.4 | 47 | 6.97 (7.87) | **30.47 kW** | 5.4x | 96% |
| HD 136352 b | HD 136352 (HARPS) | Yes (89.8) | 11.58 | 89.8 | 90 | 6.16 (7.39) | **35.99 kW** | 16.2x | 95% |
| HD 136352 c | HD 136352 (HARPS) | Yes (67.2) | 27.59 | 67.3 | 90 | 6.22 (6.12) | **41.86 kW** | 13.9x | 95% |
| HD 136352 d | HD 136352 (HARPS) | Yes (42.8) | 107.25 | 42.8 | 90 | 6.51 (6.17) | **43.54 kW** | 13.4x | 95% |

## 12-System Multi-Year Pulsed Duty-Cycle Limits

| System | Inst | SpT | $d$ (pc) | Clean Ep. (Nights) | Hours | Span (yr) | Open Band | CR Rejected | $P_{\rm pulse,90}$ | $D_{95}$ |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LHS 1140 | ESPRESSO | M4.5V | 14.99 | 65 (61) | 34.3 | 1.14 | 73.6% | 164 | 985.6 W | <4.50% |
| Tau Ceti | ESPRESSO | G8V | 3.65 | 129 (118) | 19.6 | 4.28 | 91.5% | 356 | 108.13 kW | <2.30% |
| HD 192310 | ESPRESSO | K2V | 8.82 | 105 (101) | 26.9 | 5.93 | 91.7% | 544 | 84.46 kW | <2.81% |
| HD 102365 | ESPRESSO | G2V | 9.29 | 80 (72) | 14.6 | 4.22 | 91.3% | 110 | 189.45 kW | <3.67% |
| HD 69830 | ESPRESSO | G8V | 12.56 | 42 (41) | 10.1 | 4.41 | 90.8% | 76 | 137.35 kW | <6.88% |
| GJ 273 | HARPS | M3.5V | 3.79 | 90 (89) | 22.3 | 12.19 | 95.9% | 274 | 4.80 kW | <3.27% |
| Wolf 1061 | HARPS | M3V | 4.31 | 85 (85) | 21.8 | 11.20 | 94.5% | 233 | 10.65 kW | <3.46% |
| GJ 667C | HARPS | M1.5V | 7.24 | 89 (89) | 23.3 | 15.13 | 94.8% | 262 | 27.90 kW | <3.31% |
| GJ 832 | HARPS | M1.5V | 4.97 | 64 (64) | 12.1 | 19.19 | 96.2% | 143 | 30.05 kW | <4.57% |
| HD 136352 | HARPS | G2V | 14.68 | 90 (90) | 10.5 | 20.11 | 96.4% | 95 | 581.63 kW | <3.27% |
| HD 40307 | HARPS | K2.5V | 12.94 | 47 (47) | 9.5 | 15.28 | 94.9% | 88 | 164.02 kW | <6.17% |
| HD 85512 | HARPS | K6V | 11.28 | 79 (79) | 14.2 | 21.31 | 96.5% | 172 | 75.94 kW | <3.72% |

## Left Out & Caveats

- **Saturated telluric bands & M-dwarf blue continuum:** Saturated Earth O$_2$ ($\\gamma$, B, A) and H$_2$O bands (`6274–6316`, `6866–6935`, `7165–7335`, `7590–7685 A`) plus variable Earth-frame pixels are masked (retaining 73.6–96.5% open bandpass), and wavelengths `<4400 A` on faint `LHS 1140` ($V = 14.15$, SNR `< 5` in blue) are excluded.
- **Uncompensated vs. pre-compensated planetary transmitters:** Our Channel B search targets planetary CW beacons at constant rest-frame wavelength (uncompensated for orbital motion). A beacon pre-compensated to the stellar barycenter ($K_p = 0$) is subtracted by the median stellar template in Channel B and is instead bounded by static-frame single-epoch and multi-epoch surveys (e.g. `eso-espresso-harps-40star-laser-limits`).
- **Circular ephemeris grid for RV planets without $T_0$:** For 10 RV planets lacking an archival transit/periastron epoch in NEA `ps`, we scanned a 2D circular-orbit $(K_p, \phi_0)$ grid with matched timestamp-scrambled nulls; high-eccentricity orbits ($e \gtrsim 0.3$, e.g. `HD 102365 b`, `HD 40307 g`) incur modest phase-smearing loss near periastron.
- **High-SNR sign-flipped negative dips on bright FGK stars:** On ultra-high-SNR (`SNR ~ 800–1,950`) ESPRESSO stars (`Tau Ceti`, `HD 192310`, `HD 102365`, `HD 69830`), residual weak H$_2$O absorption variations still produce thousands of negative-only (`-ri >= 0.03`) dips in the sign-flipped control (`neg_null_lsf`), whereas positive emission spikes remain rare (`0–21`) with zero cross-night repeats.
