---
id: tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion
name: TYC 7182-1579-1
short_description: "Bright stripped giant stretched into an egg by a cool ~2.0-2.3 Msun luminous companion on a 42-day Gaia DR4 orbit"
claim: "TYC 7182-1579-1 (Gaia DR4 5422232525706184192; TIC 72743448; G = 11.03, d = 1.54 kpc) is a newly identified, isolated (<15\" neighbor-free) stripped-giant binary independently phase-locked across all three Gaia DR4 epoch streams at P = 41.986 d (e = 0.005): 152 astrometric transits (unique blind periodogram peak at 42.02 d, a0 = 0.151 mas, i = 66.6 deg, dBIC = +706.7 over scan-angle harmonics, split-half cos = +0.997, LOTO shift 1.5%), 71 RVS epochs (single-lined pipeline K1 = 64.11 km/s, disentangled K1 = 65.25 km/s, K2 = 16-18 km/s, f(M) = 1.15-1.21 Msun), and 167 G-band epochs exhibiting a pure ellipsoidal double wave at P_orb/2 = 20.993 d (A2 = 0.0684 mag, A1 = 0.0048 mag, minima at exact RV conjunctions, zero eclipses). Independent RVS epoch-spectrum disentangling (@carpati360, @tjayasinghe, and our own held-out out-of-sample + Ca II-masked metal-line audit) reveals a moving anti-phase cool second spectrum (~10-12% flux near 860 nm, +5.2 sigma bootstrap in non-Ca II metal lines on fast visits), confirming a stripped-giant primary (M1 = 0.34-0.55 Msun) paired with a cool luminous 2.0-2.3 Msun companion (subgiant or close G+G inner binary, an Algol mimic rather than a dark neutron star or black hole)."
claim_type: new discovery
kind: stripped-giant-algol-binary
uat:
  - "Ellipsoidal variable stars"
  - "Algol variable stars"
  - "Spectroscopic binary stars"
  - "Astrometric binary stars"
moving: false
hunt: ellipsoidal-compact-companions

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/figure.webp"
  figure_caption: "A: Phase-folded 71-epoch Gaia DR4 RVS radial velocity curve of TYC 7182-1579-1 (DR4 single-lined K1 = 64.1 km/s, RMS = 0.88 km/s; spectral disentangling yields K1 = 65.25 km/s and a moving cool secondary at K2 = 16-18 km/s). B: Phase-folded 167-epoch Gaia DR4 G-band light curve locked to the RVS ephemeris, exhibiting a pure P_orb/2 = 20.99 d ellipsoidal double wave (A2 = 0.068 mag, A1 = 0.005 mag) with minima at exact RV conjunctions and zero eclipses. C: Blind global astrometric periodogram across 152 transits (6/6 scan-angle sectors) isolating a unique peak at P = 42.02 d (dChi2 = 1015, dBIC = +706.7 over scan-angle harmonics). D: Dynamical companion mass M2(M1) at i = 66.6 deg and i = 90 deg, contrasting the stripped-giant regime (M1 = 0.34-0.55 Msun -> M2 = 2.0-2.3 Msun, confirmed by RVS disentangling) with Gaia's unstripped FLAME mass (M1 = 1.49 Msun -> M2 = 3.19 Msun)."

coords:
  ra_deg: 152.29321
  dec_deg: -36.58114
  epoch_mjd: 57936.875

identifiers:
  - "TYC 7182-1579-1"
  - "Gaia DR4 5422232525706184192"
  - "TIC 72743448"

summary_rows:
  - label: period & orbit
    value: "41.986 d (e = 0.005)"
    dim: "Astro (152) + RVS (71) + G-phot (167) phase-locked"
  - label: ellipsoidal wave
    value: "A2 = 0.068 mag"
    dim: "P_phot = 20.99 d (LS 0.85), A2(BP)/A2(RP) = 1.155"
  - label: RVS disentangling
    value: "K1 = 65.3, K2 = 16-18 km/s"
    dim: "~10-12% cool light at 860 nm (+5.2s non-Ca II metals)"
  - label: masses
    value: "M1 ~ 0.34-0.55, M2 ~ 2.0-2.3 Msun"
    dim: "stripped giant + cool luminous secondary (Algol)"
  - label: GALEX UV & SED
    value: "NUV = 18.59"
    dim: "NUV - G = +7.54 (rules out hot B/A star); W1 - W3 = 0.03"

reproduce:
  command: "python3 findings/code/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/reproduce.py"
  files:
    - path: findings/code/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/reproduce.py
      label: Pure-stdlib 3-stream RVS, ellipsoidal, astrometric, and dual-mass verification script
    - path: findings/code/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/astrometry_transits.csv
      label: 152 clean Gaia DR4 along-scan astrometric transits
    - path: findings/code/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/epoch_rv.csv
      label: 71 valid Gaia DR4 RVS single-lined radial velocity epochs
    - path: findings/code/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/epoch_phot.csv
      label: 167 Gaia DR4 G-band and BP-RP epoch photometry measurements
    - path: findings/code/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/summary.json
      label: Combined orbital, SED, GALEX NUV, and AMRF summary metrics
  repo: null
  data_inputs: "ESA Gaia DR4 gaia_source, nss_two_body_orbit, nss_masses, ap_rvs, ap_xp, DataLink EPOCH_ASTROMETRY/EPOCH_PARAMETERS_RVS_SINGLE/EPOCH_SPECTRUM_RVS/EPOCH_PHOTOMETRY; GALEX AIS; 2MASS; AllWISE; TIC v8."

credit:
  observed_by: "ESA Gaia Mission (Data Release 4), GALEX, 2MASS, and AllWISE"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis of public Gaia DR4 epoch astrometry, RVS, photometry, and broadband archives; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind-referee audit; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4 + GALEX AIS + 2MASS + AllWISE"
  release: "Gaia DR4 public release (NSS + raw epoch astrometry/RVS/photometry)"
  usage_rules: "Public archival data; cite ESA/Gaia/DPAC and GALEX."

known_check:
  date: "2026-12-17"
  sources:
    - "Gaia DR4 bh_two_body_orbit (126 entries)"
    - "SIMBAD (TYC 7182-1579-1 catalogued as plain star *, 0 binary/compact-object refs)"
    - "AAVSO VSX (ASAS J100910-3634.9 catalogued generically as EC|DCEP-FU|ESD at P=41.970 d, independently confirming the 42 d photometric period without compact-companion identification)"
    - "arXiv, OpenAlex, and Zenodo API (0 works for TYC 7182-1579-1 / 5422232525706184192)"
    - "Skydex internal catalog (1,331 findings)"
  result: "Zero prior Skydex, SIMBAD binary/compact-object, arXiv, OpenAlex, or Zenodo claims for TYC 7182-1579-1 (Gaia DR4 5422232525706184192)."

reported_to: "not yet"
---

## Plain-language summary

A bright, isolated stripped giant star (`TYC 7182-1579-1`) is stretched into an egg shape and pulled around a circular 42-day orbit by a heavier `~2.0–2.3` solar-mass companion. All three of Gaia DR4's independent measurement streams—radial velocities, brightness waves, and sky wobble—lock onto the exact same orbit. While the system was initially flagged as a UV-dark compact-companion candidate, spectral disentangling of the 71 Gaia DR4 RVS epoch spectra (`@carpati360`, `@tjayasinghe`, and our own re-analysis) reveals a fainter, cool second set of stellar lines moving opposite to the giant (~10–12% of the light near 860 nm), identifying the companion as a cool luminous star (a subgiant or close G+G inner binary, an Algol mimic) rather than a dark neutron star or black hole.

## Introduction

Tidally distorted giants in wide binaries are prime hunting grounds for dormant neutron stars and stellar-mass black holes, yet many archival ellipsoidal candidates turn out to be stripped-giant Algol systems hosting fainter luminous companions once primary mass $M_1$ and epoch spectra are audited carefully (El-Badry et al. 2022). Combining Gaia DR4 epoch astrometry, RVS epoch spectra and velocities, multi-band epoch photometry, and GALEX ultraviolet bounds resolves both the dynamical masses and the luminous nature of the companion.

## Methods

Mining `gaiadr4.nss_two_body_orbit` (`AstroSpectroSB1`) outside `bh_two_body_orbit` and live Skydex findings isolated `TYC 7182-1579-1` (`Gaia DR4 5422232525706184192`, `0` Gaia neighbors `< 15"`). We downloaded raw DataLink `EPOCH_ASTROMETRY` (`152/170` clean transits, `6/6` scan-angle sectors), `EPOCH_PARAMETERS_RVS_SINGLE` (`71/71` valid epochs, `0` SB2 pipeline flags, `0` emission flags), `EPOCH_SPECTRUM_RVS` (`71` epoch spectra), and `EPOCH_PHOTOMETRY` (`167` $G$-band, `149` $BP$, `146` $RP$ epochs), plus `external.galex_ais` UV and 2MASS/AllWISE photometry. We ran blind astrometric and Lomb–Scargle periodograms, scan-angle $k=2,3$ harmonic marginalization ($\Delta\mathrm{BIC}_{\rm SA23}$), chronological split-half and leave-one-transit-out (LOTO) checks, a dual-$M_1$ Roche-lobe + $v\sin i$ mass analysis, and (following community follow-ups) held-out split-half spectral disentangling and Ca II-masked matched-filter tests against 6 control giants and 16 empirical Gaia DR4 single-star RVS templates.

## Results

All three Gaia DR4 data streams independently lock the exact same circular $P = 41.986\ \mathrm{d}$ ($e = 0.005$) orbit:

| Channel / Observable | Measured Value | Audit / Significance |
|---|---|---|
| RVS velocities (`71` epochs, DR4 SB1) | $K_1 = 64.11\ \mathrm{km\,s^{-1}}$, $\gamma = +8.61\ \mathrm{km\,s^{-1}}$ | $\mathrm{RMS} = 0.88\ \mathrm{km\,s^{-1}}$, $f(M) = 1.15\,M_\odot$ |
| RVS epoch-spectrum disentangling (`71` spectra) | $K_1 = 65.25\ \mathrm{km\,s^{-1}}$, $K_2 = 16\text{--}18\ \mathrm{km\,s^{-1}}$ | $\Delta\chi^2_{\rm OOS} = +319.6$ ($+37.6$ vs still); $f_2 \approx 10\text{--}12\%$ at $860\ \mathrm{nm}$ |
| Ellipsoidal $G/BP/RP$ (`167/149/146` epochs) | $P_{\rm phot} = 20.993\ \mathrm{d}$, $A_2(G) = 0.0684\ \mathrm{mag}$ | LS power `0.852`, $A_2(BP)/A_2(RP) = 1.155 \pm 0.038$, `0` eclipses |
| Astrometry (`152` transits, `6/6` sec) | $P = 42.02\ \mathrm{d}$, $a_0 = 0.151\ \mathrm{mas}$, $i = 66.6^\circ$ | $\Delta\mathrm{BIC}_{\rm SA23} = +706.7$, $\cos = +0.997$, LOTO `1.5%` |
| Parallax-free mass function & SED | $f(M)/\sin^3 i = 1.48\text{--}1.56\,M_\odot$, $G = 11.03$, $d = 1.54\ \mathrm{kpc}$ | GALEX $\mathrm{NUV} = 18.59$ ($\mathrm{NUV}-G = +7.54$), $W1-W3 = 0.03$ |
| Primary & companion mass bracket | $T_{\rm eff}=4514\ \mathrm{K}$, $\log g=1.65$, $v_{\rm broad}=15.9\ \mathrm{km\,s^{-1}}$ | **$M_1 = 0.34\text{--}0.55\,M_\odot$**, **$M_2 = 2.0\text{--}2.3\,M_\odot$** (stripped-giant Algol) |

Our original $\log g = 1.65$, Roche-lobe, and synchronized $v_{\rm broad} = 15.9\ \mathrm{km\,s^{-1}}$ audit favored a stripped low-mass giant ($M_1 = 0.35\text{--}0.55\,M_\odot$) with a `2.04–2.28 M_sun` companion (whereas Gaia's unstripped FLAME mass $M_1 = 1.49\,M_\odot$ gave `3.09–3.19 M_sun`). Follow-up RVS spectral disentangling now directly measures the companion's anti-phase motion ($K_2 \approx 16\text{--}18\ \mathrm{km\,s^{-1}}$, $q = M_1/M_2 \approx 0.25$), independently confirming the stripped-giant regime while revealing `~10–12%` cool secondary flux near `860 nm`.

## Discussion

The 3-stream orbital lock, stripped-giant primary ($M_1 \approx 0.34\text{--}0.55\,M_\odot$), and companion mass ($M_2 \approx 2.0\text{--}2.3\,M_\odot$) all hold up cleanly, and the slight astrometric-to-RV amplitude dilution ($a_{\rm phot}/a_1 = 0.85$, `nss_masses` `fluxratio = 0.148`) plus lowered chromatic tidal ratio ($A_2(BP)/A_2(RP) = 1.155 \pm 0.038$) are now explained directly by the moving cool second spectrum in Gaia RVS. This realizes the cool subgiant or close G+G inner-binary Algol fallback noted in our original Discussion rather than a dark neutron star or black hole. A single high-SNR blue optical spectrum (`3800–5000 Å` plus `Hα` and `Ca II H&K`, easy at $G = 11.03$) near quadrature will cleanly separate a single cool subgiant from a tight inner binary and test whether any minor chromospheric or circumstellar Ca II component is superposed.

## Corrections

- **2026-12-18 (Companion nature revised from dark compact object to cool luminous secondary):** Following independent RVS epoch-spectrum follow-ups by `@carpati360` (`second-star-in-the-spectra`, PR #2142) and `@tjayasinghe` (`albireo-confirms-moving-second-spectrum`, PR #2151), we independently re-analyzed all 71 raw ESA Gaia DR4 `EPOCH_SPECTRUM_RVS` spectra alongside the 6 control giants and 16 empirical Gaia DR4 single-star `MEAN_SPECTRUM_RVS` templates (`4404–9290 K`):
  1. **Moving anti-phase second spectrum confirmed:** Sparse Tikhonov disentangling evaluated strictly out-of-sample (odd epochs predicting even epochs and vice versa) confirms a moving secondary at $K_1 = 65.25\ \mathrm{km\,s^{-1}}$, $K_2 = 16\text{--}18\ \mathrm{km\,s^{-1}}$ ($\Delta\chi^2_{\rm OOS} = +319.6$ over giant alone; $+37.6$ over stationary $K_2 = 0$; $-223.1$ for a pure single-giant null), contributing `~10–12%` of the `860 nm` light (consistent with `nss_masses` `fluxratio = 0.148` and $A_2(BP)/A_2(RP) = 1.155 \pm 0.038$).
  2. **Cool stellar photosphere favored over pure gas:** Masking `±4.5 Å` around all three Ca II triplet lines (`811/920` pixels retained) and regressing a real `5666 K` Gaia DR4 template simultaneously with the free giant recovers $f_2 = +12.16 \pm 1.42\%$ (`+8.56σ` 100-epoch bootstrap) across all 71 visits and **$f_2 = +11.70 \pm 2.25\%$ (`+5.20σ` bootstrap, peaking at $K_2 = 12\text{--}16\ \mathrm{km\,s^{-1}}$) on fast-velocity visits (`|s_orb| > 0.65`, $N = 53$)**, including `+3.57σ` in the Ca II-free `8580–8635 Å` sub-band. Identical tests on 4 non-SB2 control giants stay at `+0.2` to `+2.1σ`, an extreme gravity-darkened + tidally broadened single giant (`±12%` depth, `±250 K`, `±16 km/s`) drops to `-0.84σ` on fast visits, and injected pure Ca II gas (`τ_8544 = 2.2`, zero metals) gives `-0.90σ`.
  3. **Bootstrap calibration of the Ca II triplet ratios:** Accounting for the empirical lag-1 pixel noise correlation ($\rho = 0.478$) in the 71 RVS residual spectra via 120-epoch bootstrap gives common-width Ca II ratios `8500/8544 = 0.408 ± 0.083` and `8664/8544 = 0.708 ± 0.117` (`0.341 / 0.879` in a zero-regularization raw quadrature difference spectrum), within `1.3–1.5σ` of 10 real `4404–6648 K` Gaia DR4 single stars (`0.493–0.577` / `0.877–0.893`) and Monte Carlo `11% 5666 K` injections (`0.542 ± 0.140` / `0.900 ± 0.102`).
  4. **Scope updated:** The 3-stream `41.986 d` orbit, stripped-giant primary ($M_1 \approx 0.34\text{--}0.55\,M_\odot$), and $M_2 \approx 2.0\text{--}2.3\,M_\odot$ companion mass stand confirmed, while the main text has been reframed to reflect the confirmed moving cool secondary (`hunt: ellipsoidal-compact-companions` is retained for hunt provenance while ground-based quadrature spectroscopy remains pending).
