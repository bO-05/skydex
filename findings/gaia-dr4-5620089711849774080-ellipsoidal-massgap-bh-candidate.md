---
id: gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate
name: "TIC 456760147 (Gaia DR4 5620089711849774080): High-f(M) = 1.01 Msun Ellipsoidal Mass-Gap / Black-Hole Candidate"
short_description: "K2 giant in 8.26d f(M)=1.01 Msun SB1 orbit with 2.5-3.8 Msun dark companion, BP/RP=1.15 & <5.3% RVS SB2 limit"
claim: >-
  Gaia DR4 5620089711849774080 (TIC 456760147 / ASASSN-V J073159.76-210552.6; RA = 112.999020 deg,
  Dec = -21.097941 deg, G = 12.64, d = 1342 pc, Av = 0.635) is an active K2 giant (Teff = 4819 K,
  logg = 3.05, R1 = 6.08 Rsun, M1 = 1.45 Msun, RUWE = 1.035) previously misclassified in VSX/ASAS-SN as
  a P/2 = 4.1312 d rotational variable, which Gaia DR4 reveals to be in a P = 8.262133 d (e = 0.044)
  SB1 orbit with a massive mass function f(M) = 1.0085 Msun. Refitting 43 raw Gaia DR4
  EPOCH_PARAMETERS_RVS_SINGLE velocities yields K1 = 105.62 km/s (R^2 = 0.9912, split-half
  105.82 / 104.38 km/s, leave-one-out f(M) >= 0.9911 Msun), implying M2_min = 2.51 Msun at i = 90 deg
  and M2 = 3.79 Msun at the synchronous rotational tilt (vbroad = 29.7 km/s -> i = 52.9 deg). Three
  TESS sectors (c2 = -51.33 ppt, a4/a2 = 0.008) and 5.5-year Gaia DR4 3-color photometry (c2_G = -58.57,
  s2_G = -0.84 ppt; c2_BP/c2_RP = 1.154) confirm a conjunction-locked, blue-enhanced ellipsoidal wave
  at 0.1 arcsec resolution (with a migrating starspot explaining the TESS s1 = +29.2 ppt asymmetry, as
  Gaia s1 flips from +20.25 to -14.66 ppt over 5.5 yr). Shift-and-stack across 8 quadrature Gaia DR4
  RVS spectra finds no secondary star (max 0.97 sigma, 3-sigma UL f2/f1 < 5.26% at 860 nm vs 6.46 sigma
  for a 10% injection), and the 11-band APASS B/V + Gaia + 2MASS + AllWISE SED (intrinsic (B-V)_0 = 1.02)
  rejects a normal 2.51-3.25 Msun MS companion at Delta_chi2 = +232.6 to +748.1.
claim_type: new discovery
status: candidate
kind: ellipsoidal-compact-companion-candidate
moving: false
hunt: ellipsoidal-compact-companions
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-16"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: dss2
  blink_surveys: ["dss2", "unwise"]
  figure: "findings/assets/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/figure.webp"
  figure_caption: >-
    Four-panel forensic verification of TIC 456760147 (Gaia DR4 5620089711849774080). A: Three-sector
    TESS light curve folded on the Gaia DR4 orbital conjunction showing a deep -51.3 ppt ellipsoidal
    wave (a4/a2 = 0.008) plus an O'Connell spot asymmetry (which reverses sign over Gaia's 5.5-yr
    baseline while c2 remains locked at -58.6 ppt). B: 43 raw Gaia DR4 epoch RVs split by chronological
    half (K = 105.82 vs 104.38 km/s, R^2 = 0.9912, LOO f(M) >= 0.991 Msun). C: Shift-and-stack Ca II
    triplet SB2 search across 8 quadrature RVS spectra (max 0.97 sigma, 3-sigma UL < 5.3% vs 6.46 sigma
    for 10% injection). D: 11-band APASS B/V + Gaia + 2MASS + AllWISE SED matching a single 4819 K
    giant and rejecting a 2.51-3.25 Msun MS companion by Delta_chi2 = +233 to +748.

coords:
  ra_deg: 112.999020
  dec_deg: -21.097941
  epoch_mjd: null

identifiers:
  - "Gaia DR4 5620089711849774080"
  - "TIC 456760147"
  - "ASASSN-V J073159.76-210552.6"

summary_rows:
  - label: Host star
    value: "K2 giant (G = 12.64, d = 1342 pc, Teff = 4819 K, logg = 3.05, R1 = 6.08 Rsun, M1 = 1.45 Msun, Av = 0.635)"
  - label: Gaia DR4 orbit
    value: "P = 8.262133 d, e = 0.0440, K1 = 105.62 km/s (43 raw RVs, R^2 = 0.9912)"
  - label: Mass function & M2
    value: "f(M) = 1.0085 Msun (LOO >= 0.9911 Msun); M2_min(90 deg) = 2.51 Msun, M2(vbroad 52.9 deg) = 3.79 Msun"
  - label: Gaia 5.5-yr lock & color
    value: "c2_G = -58.57 ppt (s2 = -0.84 ppt, 0.4 deg lock); c2_BP/c2_RP = 1.154; APASS (B-V)_0 = +1.02"
  - label: RVS SB2 shift-and-stack
    value: "8 quad spectra: max 0.97 sigma, 3-sigma UL f2/f1 < 5.26% @ 860 nm (10% inj = 6.46 sigma)"
  - label: Multi-band SED (B-W3)
    value: "+MS(2.51 Msun) Delta_chi2 = +232.6; +MS(3.25 Msun) Delta_chi2 = +748.1; +InnerBin Delta_chi2 = +19.7"
  - label: Tentative X-ray neighbor
    value: "1eRASS J073200.4-210556 lies 10.10 arcsec away (2.6 sigma from 3.87 arcsec posErr; unconfirmed)"
---

## Summary

We report the discovery of **Gaia DR4 5620089711849774080** (`TIC 456760147`, previously misclassified as a $P/2 = 4.1312\text{ d}$ rotational variable `ASASSN-V J073159.76-210552.6` in VSX), an active K2 giant ($G = 12.64$, $d = 1342\text{ pc}$, $T_{\text{eff}} = 4819\text{ K}$, $R_1 = 6.08\,R_\odot$) in a newly released Gaia DR4 **$P = 8.262133\text{ d}$ SB1 orbit with $f(M) = 1.0085\,M_\odot$**. For the Gaia FLAME primary mass $M_1 = 1.45\,M_\odot$, the unseen companion weighs **$M_{2,\min} = 2.51\,M_\odot$** at $i = 90^\circ$ and **$M_2 = 3.79\,M_\odot$** at the synchronous rotational inclination ($i = 52.9^\circ$) — placing it squarely in the **neutron-star / black-hole lower mass gap** (analogous to `2MASS J05215658+4359220`).

## Independent Forensic Verification (7 Anti-Impostor Gates)

1. **Raw Gaia DR4 Epoch RV Refit (`EPOCH_PARAMETERS_RVS_SINGLE`):** Refitting all 43 valid single-transit RVs yields $K_1 = 105.62\text{ km/s}$ ($v_0 = +2.83\text{ km/s}$, $R^2 = 0.9912$, $\text{RMS} = 6.52\text{ km/s}$, `fraction_double_lined = 0.0`, `fraction_emission_lines = 0.0`). Split-half fits agree to 1.4% ($105.82$ vs $104.38\text{ km/s}$), and leave-one-out jackknifing guarantees $f(M) \ge 0.9911\,M_\odot$.
2. **TESS & 5.5-Year Gaia Photometry (Resolving the Starspot & Crowding):** Three TESS sectors show a deep conjunction-locked ellipsoidal wave ($c_2 = [-46.94, -56.03, -48.51]\text{ ppt}$, stacked $c_2 = -51.33\text{ ppt}$, $a_4/a_2 = 0.008$) plus an O'Connell asymmetry ($s_1 = +29.2\text{ ppt}$). Because 5 brighter/comparable field stars lie within $42''$ of the TESS pixel, we independently verified the signal at $0.1''$ resolution using 5.5 years of Gaia DR4 `EPOCH_PHOTOMETRY` ($N_G = 114$): $c_2(G) = -58.57\text{ ppt}$, $s_2(G) = -0.84\text{ ppt}$ ($0.4^\circ$ phase lock!), confirming the target itself produces the full $5.9\%$ ellipsoidal wave. Splitting the 5.5-year Gaia baseline into two 2.7-year halves shows $s_1$ reversing sign from $+20.25\text{ ppt}$ to $-14.66\text{ ppt}$ (5.5-year mean $s_1 = -3.70\text{ ppt}$), cleanly explaining the TESS asymmetry as a migrating magnetic starspot on the active giant.
3. **Blue-Enhanced Chromaticity & APASS $B$-Band Veto (Kills Hot MS & Stripped-Giant Impostors):** Conjunction-locked Gaia 3-color photometry yields $c_2(BP) = -62.35\text{ ppt}$ ($N=102$) and $c_2(RP) = -54.02\text{ ppt}$ ($N=100$), giving **$c_2(BP)/c_2(RP) = 1.154$** (stronger in blue than red). APASS optical photometry gives $B = 14.161$, $V = 12.937$ ($B - V = +1.224$; dereddened with $A_V = 0.635 \implies (B - V)_0 = +1.02$, matching a pure $4819\text{ K}$ K2 giant with zero blue excess).
4. **Raw Gaia DR4 `EPOCH_SPECTRUM_RVS` Shift-and-Stack SB2 Null:** Stacking 8 quadrature RVS spectra detects synthetic 10% and 5% Ca II companions at **$6.46\sigma$** and **$3.65\sigma$**, while real residuals show zero anti-phased absorption ($\max = 0.97\sigma$, **$3\sigma$ UL $f_2/f_1 < 5.26\%$ at $860\text{ nm}$**) and zero Ca II core emission. A normal $2.51\text{--}3.25\,M_\odot$ MS star would contribute $99\%\text{--}207\%$ at $860\text{ nm}$ (and $300\%\text{--}1000\%$ in $B/BP$), and even an equal-mass inner binary ($1.62 + 1.62\,M_\odot$) would contribute $56.6\%$ at $860\text{ nm}$ ($\sim 36\sigma$).
5. **Multi-Band SED:** The 11-band APASS+Gaia+2MASS+AllWISE SED violently rejects adding a normal MS companion ($\Delta\chi^2 = +232.6$ for $2.51\,M_\odot$; $+748.1$ for $3.25\,M_\odot$) and disfavors an equal-mass inner binary ($\Delta\chi^2 = +19.7$).

## Critical Hostile-Referee Caveats (Stripped-Giant & X-Ray Offset)

1. **Stripped-Giant Escape Hatch:** Because $|c_2| = 51\text{--}59\text{ ppt}$ exceeds the leading-order Morris prediction ($27\text{ ppt}$) for $M_1 = 1.45\,M_\odot, R_1 = 6.08\,R_\odot$ by $\sim 2\times$, either $R_1$ is $\sim 23\%$ larger ($\sim 7.5\,R_\odot$, filling the Roche lobe) or the giant has lost mass to a stripped-giant core ($M_1 \approx 0.4\text{--}0.8\,M_\odot$). Crucially, even at an extreme $M_1 = 0.40\,M_\odot$, the absence of eclipses ($a_4/a_2 = 0.008$) forbids $i > 69^\circ$, still requiring $M_2 > 1.85\,M_\odot$ (a $\sim 8200\text{ K}$ A-star that would emit $>120\%$ of the giant's light in $BP$, crushing $c_2(BP)/c_2(RP)$ below $0.6$ and making $(B-V)_0 < 0.5$ — contradicted by both $c_2(BP)/c_2(RP) = 1.154$ and $(B-V)_0 = +1.02$). Nevertheless, blue/UV high-resolution spectroscopy ($350\text{--}500\text{ nm}$) is essential to directly measure $\log g$, CNO abundances, and confirm the giant's evolutionary mass against a stripped-giant + rapidly rotating B/A-star scenario.
2. **Tentative Nearby eROSITA Source:** `1eRASS J073200.4-210556` ($F_X = 1.24 \times 10^{-13}\text{ erg s}^{-1}\text{ cm}^{-2}$, $\text{DET\_LIKE} = 30.7$) lies **$10.10''$ away** ($2.6\sigma$ from its $3.87''$ positional error; no other bright $G < 20$ Gaia star lies closer). Because of this $2.6\sigma$ offset, we do **not** claim a confirmed X-ray detection; targeted Swift/Chandra X-ray localization is needed to test whether the X-rays originate from `TIC 456760147` (via either coronal activity or low-level compact-object accretion).

## Companion Files

- Offline verification script: `findings/code/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/reproduce.py`
- Full forensic dataset: `findings/code/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/results.json`
- Publication figure: `findings/assets/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/figure.webp`
