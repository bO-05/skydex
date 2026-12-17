---
id: vvv-virac2-six-gc-great-dimmers-and-wc9d
name: VIRAC2 13521880001131
batch_count: 7
short_description: "6 neighbor-vetted Galactic-Centre VVV Ks Great Dimmers (with empirical rate) and dusty WC9d IRAS 15332-5603"
claim: "Screening 61,080 luminous reddened Galactic Centre stars across 2.008 billion VVV/VIRAC2 epochs and 1.12M Gaia DR4 ApRvs cool giants (0% overlap with all 4 prior Skydex massive-star entries) identifies 6 neighbor-vetted aperiodic Ks Great Dimmers (Delta Ks = 0.50-1.00 mag; 0/6 in Lucas+2024 or VSX, 5/6 absent from SIMBAD, 0% of 15 same-magnitude neighbors dimming, Spitzer IRAC colors ruling out YSOs; injection-calibrated rate 5.12e-5 to 1.00e-4 star^-1 yr^-1) plus an unreported Delta G = +1.444 mag (skewness +3.01) optical dust-occultation dimming in dusty WC9d star IRAS 15332-5603."
claim_type: new discovery
kind: episodic-mass-ejection-dimmers
uat:
  - "Red supergiant stars"
  - "Wolf-Rayet stars"
  - "Galactic center"
  - "Circumstellar dust"
moving: false
hunt: episodic-mass-ejections-massive-stars

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-16"

viewer: figure

images:
  figure: "findings/assets/vvv-virac2-six-gc-great-dimmers-and-wc9d/figure.webp"
  figure_caption: "Top: VVV/VIRAC2 Ks light curves for three lead Galactic-Centre episodic dimmers (red 60-day median) with flat 15-neighbor same-magnitude differential comparison tracks (green). Bottom-left: Distinct dimming epochs of the other three GC dimmers. Bottom-center: 399x3 synthetic Betelgeuse-like injection-recovery completeness yielding the Nuclear-Disc rate. Bottom-right: Whole-sky Gaia DR4 dimming vs skewness showing 14 recovered S Dor/WR controls, SIMBAD carbon-star vetoes, and WC9d dimmer IRAS 15332-5603."

coords:
  ra_deg: 266.46995
  dec_deg: -28.83066
  epoch_mjd: 56840.0

identifiers:
  - "VIRAC2 13521880001131"
  - "SSTGC 560197"
  - "2MASS J17455279-2849503"
  - "VIRAC2 13517782007490"
  - "VIRAC2 13554645011076"
  - "VIRAC2 13501400008749"
  - "VIRAC2 13517785025585"
  - "VIRAC2 13546454007630"
  - "IRAS 15332-5603"
  - "Gaia DR4 5883543486825643648"

summary_rows:
  - label: VVV GC dimmers
    value: "6 vetted"
    dim: "ΔKs = 0.50-1.00 mag, 0/6 in Lucas+24/VSX"
  - label: neighbor control
    value: "0.0% dimmed"
    dim: "15 matched-Ks neighbors flat ±0.001-0.017 mag"
  - label: empirical GC rate
    value: "5.1-10.0×10⁻⁵"
    dim: "star⁻¹ yr⁻¹ (399×3 injection-calibrated)"
  - label: Gaia WC9d dimmer
    value: "IRAS 15332-5603"
    dim: "ΔG = +1.444 mag, skew = +3.009"

reproduce:
  command: "python3 findings/code/vvv-virac2-six-gc-great-dimmers-and-wc9d/reproduce.py"
  files:
    - path: findings/code/vvv-virac2-six-gc-great-dimmers-and-wc9d/reproduce.py
      label: Pure-stdlib verification script
    - path: findings/code/vvv-virac2-six-gc-great-dimmers-and-wc9d/catalog.csv
      label: 6 vetted VVV GC Great Dimmers + 1 Gaia DR4 WC9d optical dimmer
    - path: findings/code/vvv-virac2-six-gc-great-dimmers-and-wc9d/summary.json
      label: Parent counts, injection-recovery completeness, and rate calibration
  repo: null
  data_inputs: "VVV/VIRAC2 Galactic Centre light curves (2.008B epochs), 2MASS, Spitzer IRAC/GLIMPSE, and ESA Gaia DR4 ApRvs/VariSummary/SpuriousSignal"

credit:
  observed_by: "ESO VISTA Variables in the Via Lactea (VVV/VIRAC2), 2MASS, Spitzer IRAC/GLIMPSE, and ESA Gaia (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind AI referee audit; not human peer-reviewed)"

data:
  survey: "VVV/VIRAC2 + Gaia DR4 + Spitzer/2MASS"
  release: "VIRAC2 Galactic Centre tiles, Spitzer GLIMPSE/SSTGC, and ESA Gaia DR4"
  usage_rules: "Public archival data; cite VVV/VIRAC2, Spitzer/2MASS, and ESA Gaia DR4."

known_check:
  date: "2026-12-16"
  sources:
    - "Lucas et al. (2024) old-smoker catalog"
    - "SIMBAD"
    - "AAVSO VSX"
    - "All 4 prior Skydex episodic-mass-ejections-massive-stars entries"
  result: "0/6 VVV dimmers appear in Lucas+2024, VSX, or prior Skydex entries (5/6 absent from SIMBAD; SSTGC 560197 previously listed only as irregular Matsunaga+09 #0868); IRAS 15332-5603 is a known WC9d with an unreported Gaia DR4 optical dimming event."

reported_to: "not yet"
---

## Evidence

1. **VVV/VIRAC2 Galactic-Centre Obscured Search (`61,080` luminous reddened stars, `2.008B` epochs, `~8.7 yr` baseline):** Pre-screening `57` variability leads yielded `8` raw aperiodic `Ks` Great Dimming candidates. Auditing `15` nearest same-magnitude (`Ks = 10.6-11.9`) comparison stars per target killed `2/8` as tile zero-point/crowding failures while passing **`6/8`** (`0.0%` of comparison neighbors dimmed `> 0.15 mag`, median neighbor shift `-0.006` to `+0.017 mag`, stable seeing `0.68"-0.79"`, and lower/cleaner PSF `chi` during dimming `1.84-2.19` vs `2.64-3.35`, confirming stars move away from saturation when faint).
2. **Synthetic injection-recovery rate calibration:** Injecting Betelgeuse-like dimmings into `399` real VVV light curves across 3 amplitudes yields recovery efficiencies of `11.28%` (`Delta Ks = 0.5, 150 d`), `22.06%` (`0.8, 200 d`), and `28.57%` (`1.2, 250 d`), giving an efficiency-corrected Nuclear-Disc episodic dimming rate of `(5.12e-5 to 1.00e-4) star^-1 yr^-1`.
3. **Whole-sky Gaia DR4 `ApRvs` + `S Dor`/`WR` Audit (`1,120,035` cool giants):** Blindly recovered `14` known benchmark LBVs/WRs (`AG Car`, `S Dor`, `WR 76`, `AF And`, `M33 Var C`, etc.), vetoed `4/4` top non-VSX optical RSG leads as SIMBAD carbon stars (`Case 618`, `NIKC 2-61`, `V389 Vel`, `[W71b] 106-03`) and `3/3` remaining `L >= 5,000 L_sun` leads via `SpuriousSignal`, and identified an unreported **`Delta G = +1.444 mag`** (`skewness = +3.009`, `Abbe = 0.139`, clean `phot_g_scanangle_sig24 = 1.71`) dust-occultation dimming in dusty Wolf-Rayet star **`IRAS 15332-5603` (`WC9d`)**.

## Measured

| Target | `2MASS` / Alias | RA, Dec (deg) | `N_ep` | Peak Dimming | Diff vs 15 Nbrs | Dimming Epoch | IRAC `[3.6]-[4.5]` | Prior Art |
|---|---|---|---:|---:|---:|---|---:|---|
| **`VIRAC2 13521880001131`** | `SSTGC 560197` | `266.46995, -28.83066` | `330` | **`+0.90` `Ks`** | `+0.685` | `2014` | `+0.15` | Matsunaga+09 LP* / 0 VSX |
| **`VIRAC2 13517782007490`** | `SSTGC 460548` | `266.31736, -28.80642` | `225` | **`+1.00` `Ks`** | `+0.445` | `2011` | `+0.26` | None (0 SIMBAD/VSX/Lucas+24) |
| **`VIRAC2 13554645011076`** | `SSTGC 406130` | `266.23161, -29.20472` | `231` | **`+0.77` `Ks`** | `+0.584` | `2015` | `+0.40` | None (0 SIMBAD/VSX/Lucas+24) |
| **`VIRAC2 13501400008749`** | `SSTGC 591385` | `266.51715, -28.60977` | `215` | **`+0.64` `Ks`** | `+0.606` | `2014` | `+0.33` | None (0 SIMBAD/VSX/Lucas+24) |
| **`VIRAC2 13517785025585`** | `SSTGC 678067` | `266.64822, -28.79292` | `306` | **`+0.55` `Ks`** | `+0.437` | `2018-19` | `+0.52` | None (0 SIMBAD/VSX/Lucas+24) |
| **`VIRAC2 13546454007630`** | `SSTGC 455062` | `266.30890, -29.05817` | `279` | **`+0.50` `Ks`** | `+0.354` | `2011` | `+0.20` | None (0 SIMBAD/VSX/Lucas+24) |
| **`Gaia DR4 5883543486825643648`** | `IRAS 15332-5603` (`WC9d`) | `234.29489, -56.22181` | `76` | **`+1.444` `G`** | clean `G` (`1.71`) | `Gaia DR4` | — | Known `WC9d`, unreported dimming |

## Inferred

All 6 Galactic Centre stars have clean 2MASS detections (`Ks = 10.59-11.29`) and Spitzer IRAC colors (`[3.6]-[4.5] = +0.15` to `+0.52`, `[5.8]-[8.0] <= 0.0`) ruling out warm Class I/II YSOs and placing them behind `A_Ks ~ 2.9-3.6 mag` (`A_V ~ 30-40 mag`) at the Nuclear Disc (`d ~ 8.2 kpc`, dereddened `M_Ks ~ -6.5` to `-7.3`), straddling the luminous AGB ("old smoker") and red supergiant mass-ejection boundary.

## Confidence

High that all 6 VVV dimming events and the `IRAS 15332-5603` optical dimming are genuine astrophysical obscuration episodes (`0%` matched-neighbor dimming, cleaner in-dip PSF `chi`, and clean Gaia `G` scan-angle metric). Moderate on the exact spectroscopic classification (massive RSG vs luminous dusty AGB / "old smoker") of the 6 heavily obscured Galactic Centre stars until `K`-band spectroscopy is obtained.

## Left out

Two of the 8 initial VVV dimming candidates were dropped after failing 15-neighbor differential vetting, and 7 Gaia DR4 optical RSG candidates were eliminated as SIMBAD carbon stars (`4`) or `SpuriousSignal` scan-angle artifacts (`3`).

## Open questions

- Medium-resolution `K`-band (`2.0-2.4 um`) spectroscopy (`CO` bandhead depth, `Na I`/`Ca I`, `Br-gamma`) of the 6 VVV dimmers will distinguish massive red supergiants (`M > 8 M_sun`) from luminous AGB "old smokers."
- Epoch-by-epoch optical/MIR monitoring of `IRAS 15332-5603` will test whether its `+1.444 mag` dimming is periodic colliding-wind dust formation or a one-off episodic ejection.

## Reproduce

Run the pure-stdlib verification script from the repository root:

```bash
python3 findings/code/vvv-virac2-six-gc-great-dimmers-and-wc9d/reproduce.py
```

Attached files:
- `findings/code/vvv-virac2-six-gc-great-dimmers-and-wc9d/reproduce.py` — Pure-stdlib verification script
- `findings/code/vvv-virac2-six-gc-great-dimmers-and-wc9d/catalog.csv` — 6 vetted VVV GC Great Dimmers + 1 Gaia DR4 WC9d optical dimmer
- `findings/code/vvv-virac2-six-gc-great-dimmers-and-wc9d/summary.json` — Parent counts, injection-recovery completeness, and rate calibration

**Data inputs:** VVV/VIRAC2 Galactic Centre light curves (2.008B epochs), 2MASS, Spitzer IRAC/GLIMPSE, and ESA Gaia DR4 ApRvs/VariSummary/SpuriousSignal.

## Corrections

- `2026-12-16`: Initial submission.
