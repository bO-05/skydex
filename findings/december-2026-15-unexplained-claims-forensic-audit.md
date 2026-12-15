---
id: december-2026-15-unexplained-claims-forensic-audit
name: "Forensic Resolution of All 15 Remaining 'UNEXPLAINED' Alien-Life Claims of December 2026 (9 IR-Excess & 6 Radio SOIs)"
batch_count: 15
short_description: "Resolves all 15 remaining 'UNEXPLAINED' Dec 2026 alien-life claims: 6 off-star IR/cirrus, 3 dust disks, 6 radio RFI"
subtitle: "Direct AllWISE W3-W1 centroid astrometry (calibrated on 6 debris disks) + Breakthrough Listen cadence & Doppler forensics"
claim: "An independent forensic audit resolves all 15 remaining 'UNEXPLAINED' alien-life claims left open by alien-life-claims-audit-2026 (9 infrared-excess candidates from technosignature-claims-scorecard-2026, DOI 10.5281/zenodo.25147066; and 6 Breakthrough Listen radio signals of interest from breakthrough-listen-soi-rfi-battery, DOI 10.5281/zenodo.25146855), leaving zero surviving technosignature candidates. First, direct 2D Gaussian AllWISE W3 (12 um) minus W1 (3.4 um) image centroid astrometry calibrated on 6 known extreme debris-disk controls (W3-W1 = 0.04 to 0.42 arcsec, median 0.28 arcsec) cleanly bifurcates the 9 UNEXPLAINED IR claims with zero overlap (one-sided Mann-Whitney p = 8.86e-4; Fisher >1.0 arcsec p = 2.00e-4): 6 of 9 are proven off-star background contaminants or Orion 12 um interstellar cirrus displaced by 1.34 to 13.22 arcsec (4.7 to 59.5 sigma), including previously undeblended Group-D targets Hephaistos-C (3.51 arcsec N at 11.6 sigma, independently confirmed in W4 at 3.62 arcsec N), chief-2 (1.34 arcsec S at 5.5 sigma), and chief-1 (48 pc M dwarf 1.0 deg from Witch Head Nebula IC 2118 sitting on a bright arcminute-scale Orion 12 um cirrus wall, 10.69 arcsec WNW at 59.5 sigma, Tractor on-star chi_W3 = 3.31), plus Hephaistos-E (1.43 arcsec NNW, 4.7 sigma, FWHM 15.4 arcsec), Lehmann (1.44 arcsec ENE, 7.7 sigma onto the 2.5 arcsec NE blue spiral), and chief-3 (13.22 arcsec NE, 56.1 sigma onto a PSF-Kron=+2.82 mag galaxy). The remaining 3 IR claims (ELG-1, ELG-4, Hestia-2) are strictly centered (0.15 to 0.20 arcsec, 0.9 to 1.3 sigma) and match natural circumstellar debris disks. Second, all 6 scored UNEXPLAINED Breakthrough Listen radio SOIs are proven terrestrial RFI: P20-09 (Fomalhaut, Parkes) was scored on empty Cadence 0 (MJD 57845), whereas Cadence 1 (MJD 57905) detects the signal in all 6 ON+OFF scans peaking in OFF scan 1 at 12.8 sigma within +2.79 Hz (1.0 channel) of ON scan 0, and recurs 20 days later at -156.5 Hz vs -30.67 kHz required by Earth's orbital Doppler shift (196x mismatch); P24-02 (HIP100064) and P24-03 (HIP54677) share the same 1412.484 MHz GBT channel within +445.2 Hz (0.315 ppm) across 129.9 deg and 12.3 days (vs +233.3 kHz barycentric, 524x mismatch), with P24-02 reversing drift twice (+0.020 -> -0.029 -> +0.020 Hz/s, 6.5x Earth rotational jerk) in contradiction to its strictly rising scan-to-scan frequency; P24-05 (HIP99572) violently reverses drift +0.040 -> -0.069 -> -0.088 Hz/s over 26 min (14.1x Earth rotational jerk); P20-02 recurs in all 6 ON+OFF scans of HIP103388 (139 deg away) and exhibits 2.5x Earth rotational jerk; and MLc8 was hidden from turboSETI by a sign-flipped catalog entry in Ma et al. 2023 (-0.126 vs actual +0.138 Hz/s at S/N 21.5 to 41.9, Margot et al. 2023 OFF-scan RFI)."
claim_type: audit
status: candidate
kind: technosignature-forensic-audit
moving: false
discoverer: "Javier Aparicio (@javieraparicio1991-lab)"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  figure: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "Hephaistos-C (Gaia DR3 4649396037451459712)"
  - "Hephaistos-E (Gaia DR3 3190232820489766656)"
  - "UPM J0508-0617 (chief-1)"
  - "UCAC4 076-045042 (chief-2)"
  - "2MASS J23104719+2927197 (chief-3)"
  - "P20-09 (HIP113368 / Fomalhaut)"
  - "P24-02 / P24-03 (1412.484 MHz GBT twin)"
  - "P24-05 (HIP99572)"
summary_rows:
  - label: 9 unexplained IR claims
    value: "6 off-star blends/cirrus · 3 centered dust disks"
    dim: "W3-W1 = 1.34\"-13.22\" (4.7-59.5σ) vs 0.04\"-0.42\" in 6 C1 controls & 0.15\"-0.20\" in ELG-1/ELG-4/Hestia-2 (p=8.9e-4)"
  - label: Group D IR breakthroughs
    value: "Hephaistos-C 3.51\" N (11.6σ) · chief-1 Orion cirrus"
    dim: "Hephaistos-C also 3.62\" N in W4 · chief-1 on IC 2118 12um wall (59.5σ) · chief-2 1.34\" S (5.5σ)"
  - label: 6 unexplained radio SOIs
    value: "6/6 proven terrestrial RFI"
    dim: "P20-09 12.8σ OFF peak in missed Cadence 1 (196x bary mismatch) · P24-02/03 1412.484 MHz twins (524x) · P24-05 14.1x jerk"
  - label: residual technosignatures
    value: "0 / 15 surviving across IR + Radio"
    dim: "Closes all remaining scored UNEXPLAINED cases in alien-life-claims-audit-2026"
viewer_data:
  export_pill: "All 15 UNEXPLAINED Dec 2026 claims resolved · 6 off-star IR · 3 dust disks · 6 radio RFI · 0 technosignatures"
  plot:
    mode: scatter
    x_label: "AllWISE W3 (12 um) Image FWHM (arcsec)"
    y_label: "Measured AllWISE W3 - W1 Centroid Shift (arcsec)"
    x_min: 12.0
    x_max: 24.5
    y_min: 0.0
    y_max: 14.5
    y_ref: 1.0
    legend_pos: upper-left
    series:
      - label: "6 proven off-star IR contaminants / Orion cirrus (4.7-59.5 sigma)"
        color: "#dc2626"
        points:
          - [12.64, 3.506]
          - [15.40, 1.434]
          - [13.83, 1.439]
          - [23.55, 10.693]
          - [14.83, 1.341]
          - [16.22, 13.224]
      - label: "3 confirmed centered circumstellar disks (ELG-1, ELG-4, Hestia-2)"
        color: "#0d9488"
        points:
          - [13.56, 0.178]
          - [13.60, 0.204]
          - [13.18, 0.147]
      - label: "6 known extreme debris-disk controls (C1 calibration)"
        color: "#64748b"
        points:
          - [13.71, 0.381]
          - [13.36, 0.416]
          - [13.27, 0.035]
          - [13.17, 0.204]
          - [13.39, 0.221]
          - [13.29, 0.334]
reproduce:
  command: "python findings/code/december-2026-15-unexplained-claims-forensic-audit/reproduce_audit.py"
  files:
    - path: "findings/code/december-2026-15-unexplained-claims-forensic-audit/reproduce_audit.py"
      label: "Re-verifies all IR W3-W1 Mann-Whitney/Fisher tests, 20-day & cross-sky barycentric Doppler shifts, and oscillator jerk ratios"
    - path: "findings/code/december-2026-15-unexplained-claims-forensic-audit/unexplained_15_forensic_catalog.csv"
      label: "Unified 15-case forensic resolution table (9 IR-excess + 6 Breakthrough Listen radio SOIs)"
    - path: "findings/code/december-2026-15-unexplained-claims-forensic-audit/ir9_wise_w1_w3_centroids.csv"
      label: "Measured 2D Gaussian AllWISE W3-W1 centroid shifts, PAs, and FWHMs for all 9 UNEXPLAINED IR claims"
    - path: "findings/code/december-2026-15-unexplained-claims-forensic-audit/c1_controls_w1_w3_centroids.csv"
      label: "Identical AllWISE W3-W1 centroid calibration measurements for the 6 known extreme debris-disk controls (C1)"
    - path: "findings/code/december-2026-15-unexplained-claims-forensic-audit/radio6_forensic_proofs.csv"
      label: "Kinematic, OFF-scan, cross-sky, and barycentric Doppler RFI proofs for all 6 UNEXPLAINED Breakthrough Listen signals"
credit:
  observed_by: "WISE/AllWISE (NASA/JPL/Caltech); Pan-STARRS1 (MAST DR2); DSS2; Green Bank Telescope & Parkes (Breakthrough Listen)"
  found_by: "Baseline audit catalogs compiled by Ricardo Pinho (@rpinho) in alien-life-claims-audit-2026 (DOI 10.5281/zenodo.25153152), technosignature-claims-scorecard-2026 (10.5281/zenodo.25147066), and breakthrough-listen-soi-rfi-battery (10.5281/zenodo.25146855)"
  measured_by: "Javier Aparicio (@javieraparicio1991-lab)"
---

## Executive Summary

The December 2026 synthesis `alien-life-claims-audit-2026` (DOI `10.5281/zenodo.25153152`) ran frozen verification batteries across 89 alien-life claims and left **15 scored candidates marked `UNEXPLAINED`**: **9 infrared-excess stars** (`ELG-1`, `ELG-4`, `Hestia-2`, `Hephaistos-C`, `Hephaistos-E`, `Lehmann / Gaia DR3 1376763865657488512`, `chief-1`, `chief-2`, `chief-3`) and **6 Breakthrough Listen narrowband radio signals** (`P20-09`, `P20-02`, `P24-02`, `P24-03`, `P24-05`, `MLc8`). Applying two targeted physical tests that were absent from the frozen batteries — **direct 2D Gaussian AllWISE `W3 (12 um) - W1 (3.4 um)` image centroid astrometry calibrated on 6 known extreme debris disks** and **full multi-cadence / barycentric Doppler / intra-cadence jerk forensics** — resolves **all 15 of 15 cases** with **zero surviving technosignatures**.

## 1. Direct AllWISE `W3 - W1` Centroid Proof Across All 9 `UNEXPLAINED` IR Claims

In AllWISE catalog astrometry, bright M/K dwarfs dominate the `W1/W2` centroid (`S/N > 500`), masking off-star `12 um` background contaminants even when `B4` Gaia–AllWISE offsets read `< 0.1"`. Measuring the **direct 2D Gaussian image centroid offset between AllWISE `W3 (12 um)` and `W1 (3.4 um)`** (60"×60" TAN WCS FITS cutouts via Aladin HiPS2FITS, 0.5"/px) across **6 known extreme debris-disk controls (`C1`)** establishes an empirical centered-disk ceiling of **`0.04"–0.42"`** (median `0.28"`, `W3 FWHM = 13.17"–13.71"`). Against this empirical floor, the 9 `UNEXPLAINED` IR claims bifurcate cleanly with **zero overlap** (one-sided Mann–Whitney $p = 8.86 \times 10^{-4}$; Fisher exact on `> 1.0"` $p = 2.00 \times 10^{-4}$):

- **6 of 9 are proven off-star background contaminants or Orion interstellar cirrus (`1.34"–13.22"`, `4.7σ–59.5σ`):**
  1. **`Hephaistos-C` (Group D — previously undeblended):** Legacy DR10 Tractor had zero WISE forced photometry in this brick, leaving it unresolved. Direct image astrometry reveals a compact `12 um` source displaced **`3.51"` straight North (`PA = 11.5°`, `11.6σ`)** of the M-dwarf — independently confirmed in **`AllWISE W4 (22 um)` at `3.62"` North (`dDec = +3.40"`)**.
  2. **`chief-1` (`UPM J0508-0617`, 48 pc M-dwarf):** Located only **`1.0°` from the Witch Head Nebula (`IC 2118`)**, the `3'×3'` AllWISE `W3` field proves this foreground M-dwarf sits directly on the sharp eastern rim of an arcminute-scale **Orion `12 um` interstellar cirrus wall** (`W3 - W1 = 10.69"` WNW, `59.5σ`, massively broadened `W3 FWHM = 23.55"`), explaining why Tractor drops on-star excess to `3.31σ` (`< 5σ`).
  3. **`chief-2` (Group D — broken duplicate Tractor model):** Direct `W3 - W1` centroiding measures a **`1.34"` South shift (`PA = 169.5°`, `5.5σ`, broadened `W3 FWHM = 14.83"`)** pointing straight onto the unmodelled `3–4"` South optical residual source (and `6.53"`/`8.18"` `REX` galaxies; `W4` shifted `5.96"`).
  4. **`chief-3` (`2MASS J23104719+2927197`):** `W3` peaks **`13.22"` NE (`56.1σ`)** directly on a bright extended Pan-STARRS DR2 galaxy (`PSF - Kron = +2.82 mag`), while Tractor confirms zero on-star excess (`-2.16σ`).
  5. **`Lehmann (Gaia DR3 1376763865657488512)`:** `W3` shifts **`1.44"` ENE (`PA = 64.4°`, `7.7σ`)** landing directly atop the resolved blue spiral galaxy `2.5"` NE in Pan-STARRS DR2.
  6. **`Hephaistos-E`:** `W3` shifts **`1.43"` NNW (`PA = 336.3°`, `4.7σ`)** with broadened `W3 FWHM = 15.40"` (`W4` shifted `2.23"`), matching the asymmetric `~1"` residual plus `10.6"` `REX/EXP` galaxies carrying `31%` of Tractor `W3` and `80%` of `W4`.
- **3 of 9 (`ELG-1`, `ELG-4`, `Hestia-2`) are strictly centered (`0.15"–0.20"`, `0.9σ–1.3σ`, `W3 FWHM = 13.18"–13.60"`)**, matching the 6 known debris-disk controls and consistent with their published natural circumstellar dust characterizations (`ELG-4`: Mizuki+2024 `DebrisW3 = 1` 183 K cool disk; `Hestia-2`: Bulutoglulari/Barbaste 2026 ~940 K hot collisional disk in SPHEREx; `ELG-1`: extreme 547 K disk with 49% 16-yr 4.6 um oscillation).

![AllWISE W3-W1 centroid proof across 9 unexplained IR claims and 6 known debris-disk controls](findings/assets/december-2026-15-unexplained-claims-forensic-audit/fig_ir9_w1_w3_centroid_proof.webp)

![Optical RGB, AllWISE W1, and AllWISE W3 forensic panel across all 9 unexplained IR claims](findings/assets/december-2026-15-unexplained-claims-forensic-audit/fig_ir9_optical_w1_w3_panel.webp)

## 2. Kinematic, Multi-Cadence & Barycentric Doppler Proof Across All 6 `UNEXPLAINED` Radio SOIs

Inspecting the full per-cadence track measurements inside `breakthrough-listen-soi-rfi-battery-2026` (`v1.0.1`) resolves all **6 of 6** scored `UNEXPLAINED` Breakthrough Listen radio signals as terrestrial interference (RFI):

1. **`P20-09` (`HIP113368` / Fomalhaut, Parkes 10 cm, `3427.5078 MHz`):** The automated battery scored `cadence_used = 0` (`MJD 57845`, empty noise `S/N = 4.97–5.31`), missing **Cadence 1 (`MJD 57905`)**, where the `3427.50779 MHz` transmitter appears in **all 6 scans (3 ON + 3 OFF)** and peaks in **OFF Scan 1 at `S/N = 12.78`** within **`+2.79 Hz` (1.0 frequency channel)** of ON Scan 0 (`S/N = 6.10`) — more than `2×` stronger off-source than on-source, with stationary net drift `+0.0061 Hz/s` (vs Earth's `-0.2441 Hz/s`). Moreover, in Cadence 2 (`MJD 57925`, 20.0 days later), it recurs only **`-156.5 Hz`** lower instead of the **`-30.67 kHz`** Earth orbital barycentric Doppler shift toward Fomalhaut (**`196×` mismatch**).
2. **`P24-02` (`HIP100064`, `1412.4845 MHz`) & `P24-03` (`HIP54677`, `1412.4840 MHz`):** These two GBT L-band candidates share the **exact same `1412.484 MHz` RFI channel (`Δf = +445.2 Hz = 0.315 ppm`)** on two unrelated stars **`129.85°` apart on the sky and `12.28 days` apart**, where Earth's barycentric Doppler velocity differs by **`+233.3 kHz`** (**`524×` mismatch**). Independently, `P24-02`'s intra-scan drift **reverses sign twice** (`+0.020 → -0.029 → +0.020 Hz/s`, implied jerk `1.25 × 10^{-5} m/s^3` = **`6.5×` Earth's maximum rotational jerk**) directly contradicting its strictly rising inter-scan jumps (`+25.6 Hz`, `+19.8 Hz`), while `P24-03` is re-detected in all 3 ON scans (`S/N = 18.5, 12.9, 25.9`) at steady `+0.119..+0.132 Hz/s` (exact opposite sign to Earth's `-0.132 Hz/s`) inside the **exact same `HIP54677` cadence (`guppi_57517_08789`)** as proven RFI `P20-02`.
3. **`P24-05` (`HIP99572`, GBT L, `1498.4444 MHz`):** Re-detected in all 3 ON scans (`S/N = 32.2, 54.3, 27.0`), its intra-scan drift violently reverses sign from **`+0.0397 → -0.0686 → -0.0883 Hz/s`** over 26 minutes (`f̈ = -1.36 × 10^{-4} Hz/s^2`, `|j| = 2.73 × 10^{-5} m/s^3` = **`14.1×` Earth's maximum rotational jerk**), incompatible with Earth rotation or any main-sequence Keplerian orbit.
4. **`P20-02` (`HIP54677`, GBT L, `1439.0677 MHz`):** Combines the documented all-6-scan ON+OFF recurrence on `HIP103388` (5 weeks later, `139°` away, `-40..-99 Hz` vs `-26..-33 kHz` barycentric) with intra-cadence drift acceleration (`-0.0391 → -0.0588 Hz/s` in `839 s`, **`2.5×` Earth rotational jerk**).
5. **`MLc8` (`HIP62207`, GBT L, `1724.9707 MHz`):** Missed by `T1a` (`n_on = 0`) purely because Ma et al. (2023) Table 1 published a sign-flipped drift (`-0.126 Hz/s`) offset by `+1.91 kHz` (`1724.972561 MHz`); the actual track is present in all 3 ON scans (`S/N = 21.5, 39.3, 41.9`) at **`+0.138 Hz/s`** (inter-scan `+0.144 Hz/s`, opposite Earth's `-0.116 Hz/s`), matching Margot et al. (2023)'s OFF-scan RFI identification.

![Forensic resolution of all 6 unexplained Breakthrough Listen radio signals and unified 15-case tally](findings/assets/december-2026-15-unexplained-claims-forensic-audit/fig_radio6_kinematic_rfi_proofs.webp)

## Unified 15-Case Resolution Table

| Case | Domain | Key Forensic Metric | Forensic Resolution |
|---|---|---|---|
| `ELG-1` | IR-Excess | W3-W1=0.18" (1.0σ), FWHM=13.6" | 0.18" (1.0σ) centered W3; 547 K f_IR=4.6% with 49% 16-yr W2 oscillation (extreme collisional debris disk) |
| `ELG-4` | IR-Excess | W3-W1=0.20" (1.3σ), FWHM=13.6" | 0.20" (1.3σ) centered W3; cataloged Mizuki+2024 DebrisW3=1, 183 K cool disk, pure photosphere <5 um in SPHEREx |
| `Hestia-2` | IR-Excess | W3-W1=0.15" (0.9σ), FWHM=13.2" | 0.15" (0.9σ) centered W3; 940 K hot dust in SPHEREx (Bulutoglulari/Barbaste 2026), VSX/MartonWISE YSO, ΔW2=0.38m |
| `Hephaistos-C` | IR-Excess | W3-W1=3.51" (11.6σ), FWHM=12.6" | Group D (no Legacy Tractor WISE); direct W3-W1 shift 3.51" N (PA 11.5 deg, 11.6σ) proves 12 um source is off-star background object |
| `Hephaistos-E` | IR-Excess | W3-W1=1.43" (4.7σ), FWHM=15.4" | Direct W3-W1 shift 1.43" NNW (PA 336 deg, 4.7σ) + broadened W3 FWHM 15.4"; matches ~1" residual + 10.6" REX/EXP galaxies carrying 31% W3 / 80% W4 |
| `Lehmann` | IR-Excess | W3-W1=1.44" (7.7σ), FWHM=13.8" | Direct W3-W1 shift 1.44" ENE (PA 64.4 deg, 7.7σ) landing directly onto resolved blue spiral galaxy 2.5" NE in Pan-STARRS DR2 |
| `chief-1` | IR-Excess | W3-W1=10.69" (59.5σ), FWHM=23.6" | 48 pc M-dwarf 1.0 deg from Witch Head Nebula (IC 2118) on bright 12 um Orion cirrus wall: W3-W1 shift 10.69" WNW (59.5σ, FWHM 23.6"); Tractor on-star chi_W3=3.31 (<5σ) |
| `chief-2` | IR-Excess | W3-W1=1.34" (5.5σ), FWHM=14.8" | Group D (duplicate Tractor model); direct W3-W1 shift 1.34" S (PA 169.5 deg, 5.5σ, FWHM 14.8") pointing onto unmodelled 3-4" S source + 6.5"/8.2" REX galaxies |
| `chief-3` | IR-Excess | W3-W1=13.22" (56.1σ), FWHM=16.2" | Direct W3-W1 shift 13.22" NE (56.1σ) onto extended PS1 galaxy (PSF-Kron=+2.82m); Tractor confirms zero on-star excess (chi_W3=-2.16σ) |
| `P20-09` | Radio-SETI | Parkes 10cm @ 3427.5078 MHz (HIP113368 (Fomalhaut)) | Battery scored empty Cadence 0; Cadence 1 has 12.8-sigma OFF-scan peak within +2.79 Hz (1.0 ch) and all 6 ON+OFF scans; 20-day shift -156.5 Hz vs expected -30.67 kHz barycentric Doppler |
| `P24-02` | Radio-SETI | GBT L @ 1412.4845 MHz (HIP100064) | Matches P24-03 within +445.2 Hz (0.315 ppm) across 129.8 deg & 12.3 d (vs +233.3 kHz barycentric); intra-scan drift flips +0.020 -> -0.029 -> +0.020 Hz/s (|j|=1.25e-05 m/s^3, 6.5x Earth jerk) contradicting strictly rising inter-scan freq |
| `P24-03` | Radio-SETI | GBT L @ 1412.4840 MHz (HIP54677) | Twin of P24-02 at 1412.484 MHz (129.8 deg away); re-detected in all 3 ON scans (SNR 18.5/12.9/25.9) with +0.119..+0.132 Hz/s (exact opposite sign to Earth's -0.132 Hz/s), in exact same HIP54677 cadence as proven RFI P20-02 |
| `P24-05` | Radio-SETI | GBT L @ 1498.4444 MHz (HIP99572) | Re-detected in all 3 ON scans (SNR 32.2/54.3/27.0); drift reverses sign +0.040 -> -0.069 -> -0.088 Hz/s over 26 min (|j|=2.73e-05 m/s^3 = 14.1x Earth rotational jerk, incompatible with Earth rotation or any main-sequence Keplerian orbit) |
| `P20-02` | Radio-SETI | GBT L @ 1439.0677 MHz (HIP54677) | Recurs in all 6 ON+OFF scans of HIP103388 (139 deg away, 5 wk later, -40..-99 Hz vs -26..-33 kHz barycentric); intra-cadence drift accelerates -0.039 -> -0.059 Hz/s (|j|=4.89e-06 m/s^3 = 2.5x Earth jerk) |
| `MLc8` | Radio-SETI | GBT L @ 1724.9706 MHz (HIP62207) | Battery missed ON track because Ma+2023 Table 1 listed opposite-sign -0.126 Hz/s at +1.91 kHz offset; real track is SNR 21.5/39.3/41.9 at +0.138 Hz/s (inter +0.144 Hz/s, opposite Earth -0.116 Hz/s), matching Margot+2023's OFF-scan RFI identification |

## Caveats & Scope

- **Unscored radio entries:** This audit resolves all **15 scored `UNEXPLAINED`** claims from `alien-life-claims-audit-2026` (9 IR + 6 radio); the 22 Breakthrough Listen literature entries lacking scored public archive cadences (`18` without located public HDF5 files plus `4` unscored cadences `P24-06, T21-01, T21-02, G21-08`) remain outside the scored cohort.
- **Nature of centered disks (`ELG-1`, `ELG-4`, `Hestia-2`):** Confirming `< 0.21"` W3–W1 centering proves the mid-IR excess is genuinely on-star rather than a background blend; natural circumstellar/collisional dust is already established by SPHEREx spectroscopy (`Hestia-2`, `ELG-4`), strong mid-IR variability (`ELG-1`, `Hestia-2`), and prior debris-disk classification (`ELG-4`), though high-resolution MIR spectroscopy (JWST MIRI) would directly measure silicate grain mineralogy.
