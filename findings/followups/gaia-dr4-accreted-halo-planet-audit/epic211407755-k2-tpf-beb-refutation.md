---
parent: gaia-dr4-accreted-halo-planet-audit
id: epic211407755-k2-tpf-beb-refutation
title: 'K2 C5/C16/C18 TPF audit refutes EPIC 211407755.01 as a BEB on its 4.8" neighbor (AI-assisted, unreviewed)'
kind: follow-up
author: "Joel Kronander (@JoelKronander)"
date: "2026-12-16"
summary: >-
  AI-assisted (unreviewed) K2 C5/C16/C18 cubic-roll TPF audit refutes EPIC 211407755.01 (Sun+26 #1):
  all 5 transits shift 2.8–4.2" (13.5σ combined, cos=+0.998–1.000, 180° roll-flip verified) onto
  unrelated thin-disk neighbor Gaia DR4 598958581274116608 (G=17.91).
repo: https://github.com/JoelKronander/exoagent-toolkit
images:
  figure: findings/followups/gaia-dr4-accreted-halo-planet-audit/assets/epic211407755-k2-tpf-beb-refutation/figure.webp
  figure_caption: >-
    AI-assisted (not yet peer-reviewed) K2 Campaign 5, 16 (180° spacecraft roll flip), and 18 cubic-roll
    pixel-level difference-image audit of EPIC 211407755.01. Top: log10 OOT flux showing OOT centroid
    (blue circle), Gaia DR4 4.8" WSW thin-disk neighbor 598958581274116608 (gold diamond), transit
    difference-image centroid with 1σ errorbars (green X and arrow), and on-target 3x3 synthetic injection
    control (pink triangle). Bottom: difference-image SNR maps (+30.1σ C5, +16.4σ C16, +10.7σ C18 on the
    neighbor pixels vs +4.4σ, -0.8σ, +2.6σ on the target pixel).
reproduce:
  command: python3 findings/followups/gaia-dr4-accreted-halo-planet-audit/code/epic211407755-k2-tpf-beb-refutation/verify_offline.py
  files:
    - path: findings/followups/gaia-dr4-accreted-halo-planet-audit/code/epic211407755-k2-tpf-beb-refutation/verify_offline.py
      label: Zero-network offline verifier for C5/C16/C18 centroids, roll-flip alignment, and undiluted neighbor depth
    - path: findings/followups/gaia-dr4-accreted-halo-planet-audit/code/epic211407755-k2-tpf-beb-refutation/tpf_diff_audit.json
      label: Derived 5x5 K2 C5/C16/C18 cubic-roll OOT/Diff/SNR pixel arrays, Gaia DR4 source properties, and controls
  data_inputs: >-
    Public MAST K2 Target Pixel Files (ktwo211407755-c05_lpd-targ.fits.gz, ktwo211407755-c16_lpd-targ.fits.gz,
    ktwo211407755-c18_lpd-targ.fits.gz) and ESA Gaia DR4 TAP (gaiadr4.gaia_source for 598958585569477120
    and 598958581274116608).
evidence:
  - label: Review status
    value: AI-assisted audit (Antigravity + exoagent-toolkit); not yet independently peer-reviewed
  - label: K2 TPF data checked
    value: All 5 transits across K2 C5 (2015.4, 2 tr), C16 (2018.1, 2 tr, 180° rolled), and C18 (2018.4, 1 tr)
  - label: Combined off-target shift
    value: 13.5σ combined across 3 campaigns (C5 3.69"/10.7σ, C16 2.79"/5.0σ, C18 4.21"/6.6σ); cos = +0.9982 to +0.9999
  - label: 180° roll-flip proof
    value: Shift dy flips sign from +0.136/+0.184 px (C5/C18, PA_N = -178°) to -0.151 px (C16, PA_N = +1.7°), tracking neighbor WCS
  - label: Controls passed
    value: 3/3 on-target 3x3 PSF injections recover target (0.56–1.95", 1.6–2.6σ); 35 OOT shifted-epoch nulls median -0.67 to +0.09σ
  - label: Astrophysical implication
    value: Undiluted depth ~6.5–8.9% (~11% peak) on unrelated thin-disk K/M neighbor Gaia DR4 598958581274116608 (d ~ 953 pc) -> 4/4 Sun+26 refuted
---

> **AI-Assisted Audit & Review Disclosure:** This follow-up was executed using an AI-assisted pixel-level vetting pipeline built on [`exoagent-toolkit`](https://github.com/JoelKronander/exoagent-toolkit) (directed by `@JoelKronander`). **It has not yet undergone independent scientific or human peer review.** All derived `5×5` K2 pixel maps, control results, and a zero-network verifier are attached for direct independent inspection.

## Findings

Building directly on Joshua Wolk's Gaia DR4 audit of `EPIC 211407755.01` (`Gaia DR4 598958585569477120`, Sun et al. 2026 #1) — which cleared `EPIC 211407755` itself of its spurious `1,335 km/s` catalog RVS flag while explicitly flagging its `4.80"` `G = 17.91` neighbor as the top open question — we analyzed the raw public **MAST K2 Target Pixel Files (TPFs)** across **all three K2 campaigns covering all five transits (`C5`, `C16`, `C18`)**.

The pixel-level difference images **definitively localize the `36.085 d` transit signal onto the unrelated `4.8"` WSW background thin-disk star `Gaia DR4 598958581274116608`** across all three campaigns (`13.5σ` combined off-target shift; vector cosine alignment `+0.9982` to `+0.9999`), completing a **4-for-4 refutation of all four Sun et al. (2026) accreted-halo transit candidates** (`TOI-6342.01`, `TIC 239541449`, `TIC 293432942`, and `EPIC 211407755.01`).

### 1. Three-Campaign Cubic-Roll K2 TPF Difference-Image Audit (`C5`, `C16`, `C18`)

For every pixel in each campaign's TPF, we fit an 11-parameter local cubic spacecraft-roll + linear time model (`1, dt, u, v, u², uv, v², u³, u²v, uv², v³` in `POS_CORR1/2`) strictly to `QUALITY == 0` out-of-transit cadences within `±3.5 d` (excluding `|dt| < 0.14 d`, 2-pass `3.5σ` sigma-clipped, restricted to the in-transit roll range) and stacked the per-transit flux drops (`|dt| <= 0.055 d`) by inverse variance. Cubic roll decorrelation removes K2 intra-pixel sensitivity dipoles cleanly while preserving true transit flux drops.

| K2 Campaign (Epoch, N_tr) | Sky North PA | Measured Shift `(Δx, Δy)` [px] | True Gaia Vector to Neighbor [px] | Vector Cosine | Offset from OOT | Dist to Neighbor (OOT-anchored / WCS) | Peak Pixel SNR vs Target Pixel SNR | Diluted Depth -> Implied Neighbor Depth | On-Target `3×3` Injection Control | Shifted-Epoch OOT Nulls (med / max) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C5** (`2015.42`, `2` tr: `2327.243, 2363.328`) | `-178.5°` | `(-0.918, +0.136)` | `(-1.228, +0.259)` | **`+0.9982`** | **`3.69"` (`10.7σ`)** | `1.33"` / `1.32"` | **`+30.1σ`** vs `+4.4σ` | `3,132 ppm` → **`8.4%`** | **`0.56"` (`1.8σ`)** (`tgt +8.1σ`) | `12` nulls: `-0.15σ` / `+2.08σ` |
| **C16** (`2018.08`, `2` tr: `3301.550, 3337.636`, **180° flip**) | **`+1.7°`** | **`(-0.683, -0.151)`** | **`(-1.181, -0.197)`** | **`+0.9987`** | **`2.79"` (`5.0σ`)** | `1.99"` / `0.66"` | **`+16.4σ`** vs **`-0.8σ`** | `2,401 ppm` → **`6.5%`** | **`1.95"` (`2.6σ`)** (`tgt +6.3σ`) | `11` nulls: `-0.67σ` (`10/11 <= 2.5σ`)* |
| **C18** (`2018.43`, `1` tr: `3445.892`) | `-178.3°` | `(-1.042, +0.184)` | `(-1.171, +0.186)` | **`+0.9999`** | **`4.21"` (`6.6σ`)** | `0.51"` / `0.52"` | **`+10.7σ`** vs `+2.6σ` | `3,314 ppm` → **`8.9%`** | **`0.76"` (`1.6σ`)** (`tgt +3.2σ`) | `12` nulls: `+0.09σ` / `+2.24σ` |

*\*In C16, one shifted-epoch null (`+7 d`) hit an unflagged roll reset (`+12.4σ`), while the remaining 10/11 nulls stayed quiet (median `-0.67σ`) and the real transit produced `+16.4σ` on pixel `(3,3)` and `+13.3σ` on `(3,4)` alongside `-0.8σ` on `EPIC 211407755`'s own central pixel `(5,4)`.*

### 2. Three Independent Lines of Proof

1. **180° Spacecraft Roll-Flip Invariance (`C5`/`C18` vs `C16`):** Between `C5`/`C18` (`PA_North = -178.5° / -178.3°`) and `C16` (`PA_North = +1.7°`), the detector row component (`Δy`) of the Gaia vector from `EPIC 211407755` to `Gaia DR4 598958581274116608` flips sign from **`+0.259 / +0.186 px` to `-0.197 px`**. The measured transit difference-image shift reverses sign identically (**`+0.136 / +0.184 px` → `-0.151 px`**), maintaining a cosine alignment of **`+0.9982` to `+0.9999`** (`0.8°–3.4°` azimuthal agreement!) across all three campaigns (`13.5σ` combined off-target shift; `19.8σ–24.7σ` under quadratic roll decorrelation in `exoagent_toolkit.methods.transit.rules.evaluate_tpf_difference_image`).
2. **Empirical On-Target Injection & Shifted-Epoch Null Controls:** Injecting an identical `50–73 e-/s` transit drop onto `EPIC 211407755`'s own `3×3` OOT PSF at out-of-transit epochs cleanly recovers an **on-target** centroid (`0.56" / 1.8σ` in C5, `1.95" / 2.6σ` in C16, `0.76" / 1.6σ` in C18) with the strongest SNR directly on the target pixel (`+8.1σ, +6.3σ, +3.2σ`), ruling out pipeline centroid bias toward the neighbor.
3. **Nature of the Contaminating Neighbor (`Gaia DR4 598958581274116608`):** Gaia DR4 confirms that the `4.77"–4.95"` WSW neighbor is an **unrelated background Milky Way thin-disk K/M dwarf** (`parallax = 1.049 ± 0.087 mas`, `d ~ 953 pc`, `pm = (-10.73, -2.98) mas/yr`, `G = 17.912`, `BP-RP = 2.171`, `T_eff = 3,988 K`, `[M/H] = +0.34`, `RUWE = 0.949`), physically unassociated with `EPIC 211407755` (`d ~ 315 pc`, `pm = (-87.31, -101.90) mas/yr`, `RV = +338.2 km/s`). At `ΔG = 3.504 mag` (flux ratio `F_nb / F_target = 0.0397`), the `2,400–3,314 ppm` mean aperture drop (and `~4,500 ppm` peak cadence drop in `5×5` raw aperture photometry) corresponds to a **`~6.5%–8.9%` mean (`~11%` peak) undiluted eclipse** on `Gaia DR4 598958581274116608` — a classic background eclipsing binary (or deep M-dwarf/substellar eclipser on a thin-disk background star), not an extragalactic halo planet orbiting `EPIC 211407755`.

### 3. Caveat & Remaining Check
- Ground-based seeing-limited (`< 1.5"`) photometry resolving `Gaia DR4 598958581274116608` from `EPIC 211407755` during a single predicted `36.08545 d` eclipse (`T_0 = 2457160.243 BJD`) would directly record the `~10%` dip on the `G = 17.91` neighbor alone (note that ESA Gaia DR4 `EPOCH_PHOTOMETRY` DataLink returned HTTP 500 for `598958581274116608` during this session, so Gaia epoch photometry of the neighbor remains unchecked).
