---
id: gaia-dr4-cepheid-mira-crowding-hubble-audit
name: "Gaia DR4 Multiplicity, +4.57σ LMC Crowding & Three-Candle Rung-1 H0 Audit"
short_description: "All-sky Gaia DR4 Cepheid, Mira & RRab audit: +4.57σ LMC BP/RP crowding bias, 0.1% Rung-1 convergence, -51 mmag Mira trap"
claim: "An orthogonal all-sky Gaia DR4 distance-ladder audit across 14,839 Classical Cepheids, 98,008 Miras, 167,836 RRab RR Lyrae, and full 1-3 arcsec GaiaSource crowding integration establishes: (1) MW Cepheid binarity/RUWE/IPD scrubbing shifts M_0 by only +0.4 mmag (+0.01 km/s/Mpc); (2) a new +4.57 sigma (+49.0 +/- 10.7 mmag) faintward W_G crowding systematic in LMC Cepheids with f_2\" >= 10% neighbors (reproduced at +45.8 mmag by 18-point forward simulations of Gaia's 3.5x2.1 arcsec BP/RP prism window, population-averaged Delta H_0 ~ -0.18 km/s/Mpc); (3) 0.1% Rung-1 convergence between Z-corrected Cepheids (mu_LMC = 18.504-18.511) and 2-4 deg LMC-ring RRab (18.509 +/- 0.016), rejecting a +0.155 mag Rung-1 SH0ES-to-Planck shift at >4.5 sigma; and (4) a -51.1 mmag (-1.72 km/s/Mpc) Gaia DR4 multiplicity/RUWE systematic in O-rich Miras (128x larger than Cepheids)."
claim_type: new discovery
kind: distance-ladder-systematic-audit
uat:
  - "Hubble constant"
  - "Cepheid variable stars"
  - "Mira variable stars"
  - "RR Lyrae variable stars"
moving: false
hunt: resolve-hubble-tension

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-cepheid-mira-crowding-hubble-audit/figure.webp"
  figure_caption: "Left: Gaia DR4 NSS binary, RUWE > 1.25, IPD multi-peak, and 2-arcsec crowding fractions across MW, LMC, and SMC fundamental Cepheids. Center: Matched spatial+period LMC Wesenheit W_G crowding bias (+49.0 +/- 10.7 mmag at f_2\" >= 10%, +4.57 sigma; split-half null +4.5 +/- 7.7 mmag) compared to the ~150 mmag Hubble tension scale. Right: Three-candle Rung-1 convergence across Z-corrected Cepheids, clean 2-4 deg LMC-ring RRab, geometric LMC DEB, and optically biased O-rich Miras."

identifiers:
  - "LMC DEB (Pietrzynski+2019)"
  - "Gaia DR4 DCEP (N=14,839)"
  - "Gaia DR4 Mira (N=98,008)"
  - "Gaia DR4 RRab (N=167,836)"

summary_rows:
  - label: LMC BP/RP crowding
    value: "+49.0 ± 10.7 mmag"
    dim: "+4.57σ (f_2\" >= 10%), sim +45.8 mmag"
  - label: MW Cepheid scrub
    value: "+0.4 mmag"
    dim: "ΔH_0 = +0.01 km/s/Mpc (negligible)"
  - label: Rung-1 Pop I vs II
    value: "18.504 vs 18.509"
    dim: "0.1% agreement vs DEB 18.477"
  - label: O-Mira binary trap
    value: "-51.1 mmag"
    dim: "ΔH_0 = -1.72 km/s/Mpc (128× Cepheids)"

reproduce:
  command: "python3 findings/code/gaia-dr4-cepheid-mira-crowding-hubble-audit/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-cepheid-mira-crowding-hubble-audit/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/gaia-dr4-cepheid-mira-crowding-hubble-audit/audit_summary.json
      label: All-sky Cepheid, Mira, RRab, and crowding systematic audit metrics
  repo: null
  data_inputs: "ESA Gaia DR4 GaiaSource (2.0B stars for 1-3 arcsec crowding), Variability (Cepheid, Mira, RR Lyrae), Non-single_stars, and SH0ES Wolk (2026) control sample"

credit:
  observed_by: "ESA Gaia Mission (Data Release 4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "Gaia DR4"
  release: "ESA Gaia DR4 whole-sky variability, non-single-star, and astrometric catalogs"
  usage_rules: "Public archival data; cite ESA Gaia DR4."

known_check:
  date: "2026-12-16"
  sources:
    - "Prior Skydex j1931-1653"
    - "Prior Skydex gaia-dr4-bright-zp-shoes-cepheid-h0"
    - "SH0ES (Riess+2022) & Pietrzynski+2019 LMC DEB"
  result: "Strictly orthogonal to prior Skydex bright-end parallax zero-point and strong-lens entries; SH0ES bright-Cepheid control reproduced bit-for-bit (H_0 = 73.25 -> 73.36 km/s/Mpc)."

reported_to: "not yet"
---

## Evidence

We reproduced the SH0ES Milky Way Cepheid positive control bit-for-bit (`N = 65`: `M_W1 = -5.9074 +/- 0.0130`, `H_0 = 73.25 +/- 0.44 km/s/Mpc`; scrubbed `N = 53`: `H_0 = 73.36 +/- 0.46 km/s/Mpc`) and then conducted a strictly orthogonal all-sky Gaia DR4 multiplicity and crowding audit across `14,839` Classical Cepheids (`DCEP`), `98,008` Miras (`4,072` MW + `2,380` LMC/SMC), `167,836` `RRab` RR Lyrae, and a full whole-sky `GaiaSource` `1"-3"` neighbor flux integration.

- **Spatial + period-matched null controls:** Matching crowded LMC Cepheids to isolated controls within `< 0.35 deg` and `|Delta log P| < 0.10` eliminates LMC disk tilt, line-of-sight depth, and metallicity gradients. Split-half isolated null control yields `+4.5 +/- 7.7 mmag` (`0.58 sigma`), and applying the identical matcher to the SMC cleanly cancels SMC line-of-sight depth (`-10.0 +/- 18.8 mmag`, `-0.53 sigma`).
- **Forward-simulated Gaia prism-window physics:** An 18-point synthetic companion injection grid modeling Gaia's `3.5" x 2.1"` `BP/RP` prism window versus its `0.1"` `G` PSF reproduces both the sign (faintward in Wesenheit `W_G = G - 1.90 (BP - RP)`) and amplitude (`+45.8 mmag` for `f_G = 10%` blue `BP - RP = 0.0` neighbors).

## Measured

| Test / Candle | Sample Size | Measured Bias / Distance Modulus | Significance / `Delta H_0` |
|---|---:|---:|---|
| MW Fundamental Cepheid full multiplicity + crowding scrub | `970 -> 742` | `+0.4 mmag` | `+0.01 km/s/Mpc` (negligible) |
| LMC Cepheid `2"` crowding (`f_2" >= 10%`, spatial+P matched) | `252` pairs | **`+49.0 +/- 10.7 mmag`** (fainter) | **`+4.57 sigma`** (pop-avg `-0.18 km/s/Mpc`) |
| LMC Cepheid `2"` crowding (`f_2" >= 2%`, spatial+P matched) | `682` pairs | **`+16.2 +/- 4.0 mmag`** (fainter) | **`+4.05 sigma`** |
| LMC split-half isolated null control | `775` pairs | `+4.5 +/- 7.7 mmag` | `+0.58 sigma` (clean null) |
| All-sky Z-corrected Cepheids (`gamma_W = -0.20`, ESA / CCD-gate) | `742` MW / `1,319` LMC | `mu_LMC = 18.511 / 18.504 +/- 0.027` | Consistent with DEB (`18.477 +/- 0.026`) |
| Clean `2-4 deg` LMC-ring `RRab` RR Lyrae (PLZ Z-corrected) | `1,814` MW / `1,907` LMC | **`mu_LMC = 18.509 +/- 0.016`** | Agrees with Cepheids to `0.003 mag` (`0.1%`) |
| MW O-rich Mira Gaia DR4 NSS (`7.5%`) + `RUWE > 1.4` (`11.7%`) scrub | `2,412 -> 1,324` | **`-51.1 mmag`** | **`-1.72 km/s/Mpc`** (`128x` Cepheids) |

## Inferred

1. **Gaia `BP/RP` prism crowding cannot explain the Hubble tension:** While a real `+4.57 sigma` faintward `W_G` systematic operates in crowded LMC fields (`32.2%` of LMC Cepheids have `f_2" >= 2%`, `3.1x` MW), its population-averaged effect is only `+5.2 +/- 1.3 mmag` (`Delta H_0 ~ -0.18 km/s/Mpc`, ~`30x` too small) and it does not affect HST/JWST `W_H` photometry.
2. **Rung-1 Pop I and Pop II anchors converge:** Independent Z-corrected Cepheids (`18.504-18.511`) and outer-ring `RRab` RR Lyrae (`18.509 +/- 0.016`) agree to `0.1%` and rule out a `+0.155 mag` Rung-1 `SH0ES -> Planck` shift at `> 4.5 sigma`.
3. **Critical caution for Gaia-calibrated Mira ladders:** Unscrubbed Gaia DR4 binarity/RUWE shifts MW O-rich Miras by `-51.1 mmag` (`-1.72 km/s/Mpc`), and optical `W_RP` suffers a `+0.303 mag` color-extrapolation bias from the `2.51 mag` `(BP - RP)` gap between reddened MW (`5.40`) and LMC (`2.90`) O-Miras.

## Confidence

High across all four quantitative findings: positive controls match literature bit-for-bit, spatial+period matching passes both split-half (`0.58 sigma`) and SMC (`-0.53 sigma`) null controls, and forward simulations independently confirm the Gaia `BP/RP` prism-window mechanism.

## Left out

LMC inner-bar (`< 2 deg`) `RRab` stars were excluded from the primary Rung-1 cross-check to avoid differential reddening and severe crowding; full crowding statistics across all MW, LMC, and SMC period bins are preserved in `audit_summary.json`.

## Open questions

- Applying the same Gaia DR4 NSS/RUWE multiplicity scrub to near-infrared (`JHKs`/JWST) O-rich and C-rich Mira period-luminosity relations will test whether NIR Mira ladders retain any residual astrometric binarity shift once optical color extrapolation is removed.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/gaia-dr4-cepheid-mira-crowding-hubble-audit/reproduce.py
```

Attached files:
- `findings/code/gaia-dr4-cepheid-mira-crowding-hubble-audit/reproduce.py` — Pure-stdlib verification script
- `findings/code/gaia-dr4-cepheid-mira-crowding-hubble-audit/audit_summary.json` — All-sky Cepheid, Mira, RRab, and crowding systematic audit metrics

**Data inputs:** ESA Gaia DR4 GaiaSource (2.0B stars for 1-3 arcsec crowding), Variability (Cepheid, Mira, RR Lyrae), Non-single_stars, and SH0ES Wolk (2026) control sample.

## Corrections

- `2026-12-16`: Initial submission.
