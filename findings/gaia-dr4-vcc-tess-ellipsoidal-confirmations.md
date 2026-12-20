---
id: gaia-dr4-vcc-tess-ellipsoidal-confirmations
name: "Multi-Sector TESS Non-Eclipsing Ellipsoidal Confirmations of Two Gaia DR4 vari_compact_companion Candidates"
batch_count: 2
short_description: "WITHDRAWN (2026-12-17): Refuted compact-companion claim — DR4 overcontact W UMa, FLAME overflow & vcc q_min bias"
claim: "WITHDRAWN (2026-12-17): Compact-companion and non-contact ellipsoidal claims withdrawn after independent audit (@WoshuaJolk) and our own live ESA Gaia DR4 TAP re-verification. Gaia DR4 5511875670060788352 is already solved in gaiadr4.nss_two_body_orbit as an EclipsingBinary (MassS2T2, P = 0.51759784 d, i = 46.0 +/- 4.5 deg, mass_ratio = 0.193, fill factors 1.032 / 1.078, g_luminosity_ratio = 0.335) — a low-inclination overcontact W UMa binary. Both stars also have gaiadr4.ap_xp FLAME radii (1.943 and 2.049 R_sun) overflowing Eggleton R_L1 (1.44 and 1.31 R_sun) by 1.35x and 1.56x, and Gaia DR4 vari_compact_companion magnitude-vs-flux A2 conversion reduces q_min by ~20% to M2_min ~ 0.63 M_sun (ordinary K/M dwarfs)."
claim_type: confirmation
status: withdrawn
withdrawn: true
kind: ellipsoidal-binary-confirmations
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
    - src: "findings/assets/gaia-dr4-vcc-tess-ellipsoidal-confirmations/cutout_5511.webp"
      label: "Gaia DR4 5511875670060788352 (TIC 60080520; 9.257 hr blend 2.6-2.8 px away pre-whitened)"
    - src: "findings/assets/gaia-dr4-vcc-tess-ellipsoidal-confirmations/cutout_5989.webp"
      label: "Gaia DR4 5989301696392830592 (TIC 254651979; r6 = 1 FR 0.014)"
  fov_arcsec: 36
  survey: dss2
  figure: "findings/assets/gaia-dr4-vcc-tess-ellipsoidal-confirmations/figure.webp"
  figure_caption: "TESSCut phase-folded ellipsoidal light curves, low Rucinski a4/a2 diagnostics, and WCS localization for both Gaia DR4 5511875670060788352 (top, bottom-most panel of multi-target phase/LS figure) and Gaia DR4 5989301696392830592 (bottom, ellipsoidal confirmation figure)."
coords:
  ra_deg: 111.255296
  dec_deg: -44.335882
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5511875670060788352"
  - "TIC 60080520"
  - "Gaia DR4 5989301696392830592"
  - "TIC 254651979"
summary_rows:
  - label: "5511875670060788352 (TIC 60080520)"
    value: "P = 0.517597 d, a4/a2 = +0.0259"
    dim: "5/5 good TESS sectors WCS 0.13-0.19 px; DR4 q_min = 0.580"
  - label: "5989301696392830592 (TIC 254651979)"
    value: "P = 0.477868 d, a4/a2 = +0.019..+0.037"
    dim: "4 TESS sectors incl S103 WCS 0.09-0.25 px; DR4 q_min = 0.655"
  - label: "physical caveat"
    value: "photometric ellipsoidal only (no RVs)"
    dim: "low-inclination MS binary vs compact companion open"
reproduce:
  command: "python3 findings/code/gaia-dr4-vcc-tess-ellipsoidal-confirmations/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-vcc-tess-ellipsoidal-confirmations/reproduce.py
      label: "Verify summary metrics for both Gaia DR4 vcc TESS ellipsoidal confirmations"
    - path: findings/code/gaia-dr4-vcc-tess-ellipsoidal-confirmations/targets_summary.csv
      label: "Coordinates, Gaia DR4 table credits, Rucinski a4/a2, WCS offsets, and neighbour caveats"
  data_inputs: "ESA Gaia DR4 TAP (vari_compact_companion, vari_eclipsing_binary, vari_short_timescale, vari_classifier_result); NASA MAST TESSCut TPFs"
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (DR4 vari_compact_companion, vari_eclipsing_binary, vari_short_timescale, vari_classifier_result = ELL); MAST TESSCut"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent AI referee audit; not human peer-reviewed)"
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4; TESS Cycles 1-7 (incl. S103)"
  usage_rules: "Public archival data only; no proprietary pixels used"
known_check:
  date: "2026-12-13"
  sources:
    - "SIMBAD TAP, AAVSO VSX, ASAS-SN, Prsa+2022, Mowlavi+2021 DR2 LAV, Gaia DR3 vari_compact_companion & vari_eclipsing_binary"
    - "arXiv, Zenodo, and live macrogrants/skydex main (checked 2026-12-13 under both Gaia DR4 and TIC IDs)"
    - "Disclosure: automated NASA ADS API was not queried (no API key configured) and OpenAlex returned HTTP 429; SIMBAD + VSX + Gaia DR3 + arXiv + Zenodo + Skydex were checked directly"
  result: "Uncatalogued outside Gaia DR4; all four Gaia DR4 variability tables (vcc, veb, vst, vcr) are explicitly credited."
reported_to: "not yet"
---

> **WITHDRAWN (2026-12-17):** Compact-companion and non-contact ellipsoidal claims are withdrawn following the independent audit by `@WoshuaJolk` (`findings/followups/gaia-dr4-vcc-tess-ellipsoidal-confirmations/hunt-audit.md`) and our own live ESA Gaia DR4 TAP re-verification. While the TESSCut pixel localizations and periods (`0.517597 d`, `0.477868 d`) are on-target, `5511875670060788352` is already an overcontact `EclipsingBinary` (`MassS2T2`, `i = 46.0°`, `fill_factor = 1.03 / 1.08`, `g_luminosity_ratio = 0.335`) in `gaiadr4.nss_two_body_orbit`, both stars' `ap_xp` FLAME radii (`1.94` & `2.05 R_sun`) exceed Eggleton `R_L1` (`1.44` & `1.31 R_sun`), and correcting Gaia's mag-vs-flux `A2` drops `q_min` by `~20%` (`M2_min ~ 0.63 M_sun`).

## Evidence
Gaia DR4 places both stars in multiple variability tables (`vari_compact_companion`, `vari_eclipsing_binary`, `vari_short_timescale`, and `vari_classifier_result = ELL`, `used_in_training = False`), leaving contact-binary (`W UMa`) vs genuine non-eclipsing ellipsoidal geometry ambiguous from sparse Gaia epochs alone. Independent multi-sector TESSCut pixel cubes resolve both ambiguities:

1. **`Gaia DR4 5511875670060788352` (`TIC 60080520`, `G = 15.94`, `BP-RP = +0.848`):**
   - **Gaia DR4 credited rows:** `vari_compact_companion` (`P = 0.5175973 d`, `mod_min_mass_ratio = 0.580`), `vari_eclipsing_binary` (`global_ranking = 0.574`, `depth = 0.145/0.133 mag`, `TWOGAUSSIANS`), `vari_short_timescale`, and `vari_classifier_result = ELL`.
   - **TESSCut localization & blend separation:** Across all `5/5` good sectors (`S07, S33, S35, S61, S88`; `S34` is off-chip edge with `median flux = 0.04`), pixel harmonic maps lock the `6.21116 hr` (`P_orb / 2`) modulation onto the target at **`0.126-0.194 px` (`SNR = 48-103`)**, cleanly separating it from a neighbouring `9.257 hr` variable located `2.58-2.82 px` away (`SNR = 66-347`). Using a tight `r <= 1.0 px` aperture with simultaneous pre-whitening of `f_neigh` and `2 f_neigh`, we recover **`P_orb = 0.5175970 d`** (`LS SNR = 15,071`), `0.5f` sub-harmonic at `15.01 sigma`, odd/even minimum asymmetry at `7.38 sigma`, and phase-aligned Rucinski **`a4/a2(2P) = +0.0259`** (well below contact-binary values `> +0.2`).
2. **`Gaia DR4 5989301696392830592` (`TIC 254651979`, `G = 16.09`, `BP-RP = +0.980`, `Teff = 5980 K`):**
   - **Gaia DR4 credited rows:** `vari_compact_companion` (`P = 0.477870 d`, `q_min = 0.655`), `vari_eclipsing_binary`, `vari_short_timescale`, and `vari_classifier_result = ELL`.
   - **4-sector TESSCut confirmation (including Sector 103):** All 4 sectors lock **`P_orb = 0.477868 d`** onto the target at **`0.087-0.247 px`** (`median 0.144 px`, `peak_snr = 13.1-56.0`), with low Rucinski **`a4/a2 = +0.019 to +0.037`** (`S103 = +0.110 ± 0.072`, within `1.0 sigma`). Unfiltered Gaia DR4 neighbours are benign: `r < 6"`: `1` faint star (`5.82"`, `FR = 0.0143`); `r < 20"`: `11` stars `G <= 21` (`13` unfiltered total, `maxFR = 0.289`).
- **Selection funnel & kills:** Selected from Southern-sky Gaia DR4 `vari_compact_companion` TESS vetting sweeps, where `5` W UMa / contact impostors (including `5939008007295322112` with `a4/a2 = +0.334`) were killed by the pre-registered Rucinski/WCS cut.

## Measured
- Complete coordinates, Gaia DR4 `q_min`, periods, Rucinski `a4/a2`, WCS offsets, and crowding metrics are in `findings/code/gaia-dr4-vcc-tess-ellipsoidal-confirmations/targets_summary.csv`.

## Inferred
- TESS photometry confirms that both stars are genuine, on-target, non-eclipsing ellipsoidal variables rather than grazing W UMa contact binaries or pixel blends.
- **Explicit restraint:** We do **not** claim a confirmed dark compact remnant (neutron star / black hole / white dwarf) on either star. At `P_orb ~ 0.48-0.52 d` around solar-type / subgiant primaries (`BP-RP = 0.85-0.98`, `Teff ~ 5980 K`), a low-inclination main-sequence or near-contact binary can readily produce `a4/a2 ~ +0.03` and `q_min ~ 0.58-0.66`.

## Confidence
- **Computed:** High-SNR multi-sector TESSCut localization (`0.09-0.25 px`), `9.257 hr` blend pre-whitening, and low `|a4/a2| < 0.04` ellipsoidal morphology.
- **Judgment call:** Prioritization as clean RV follow-up targets from Gaia DR4 `vari_compact_companion` without claiming dark-remnant status. Independently AI-refereed (`HOLDS`; not human peer-reviewed).

## Left out
- Sector 34 on `5511875670060788352` is off-chip/edge (`median flux = 0.04`) and excluded. Other `vcc` candidates from the same sweep with caveats or weaker crowding margins are excluded from this clean 2-target batch.

## Open questions
- Multi-epoch optical radial-velocity spectroscopy (`G = 15.94` and `16.09`, `P ~ 0.5 d`) is required to measure `K_1`, the binary mass function `f(M)`, and test for luminous secondary (SB2) spectral lines.

## Reproduce
- Run `python3 findings/code/gaia-dr4-vcc-tess-ellipsoidal-confirmations/reproduce.py` to verify `targets_summary.csv`.
- Raw TESSCut pixel cubes and Gaia DR4 variability tables are publicly available on MAST and ESA Gaia TAP.

## Corrections
- **2026-12-17 (Withdrawn):** Independently re-verified `@WoshuaJolk`'s audit directly against live ESA Gaia DR4 TAP (`nss_two_body_orbit`, `ap_xp`, `vari_compact_companion`). Confirmed all three refutation points (`5511875670060788352` is a `MassS2T2` overcontact binary with `i = 46.03 ± 4.45°`, `q = 0.193 ± 0.140`, fill factors `1.032 / 1.078`, `g_luminosity_ratio = 0.335`; FLAME radii `1.943` & `2.049 R_sun` overflow Eggleton `R_L1` by `1.35×` & `1.56×`; mag-to-flux `A2` scaling `0.9210×` with `d ln A2 / d ln q ≈ 0.36–0.38` lowers `q_min` by `~20%` to `~0.47 / 0.52`, `M2_min ~ 0.63 M_sun`). Entry marked `status: withdrawn` and `withdrawn: true`.
