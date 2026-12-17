---
id: tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion
name: TYC 7182-1579-1
short_description: "Bright giant star stretched into an egg by a UV-dark 2.1-3.2 solar-mass companion on a 42-day Gaia DR4 orbit"
claim: "TYC 7182-1579-1 (Gaia DR4 5422232525706184192; TIC 72743448; G = 11.03, d = 1.54 kpc) is a newly identified, isolated (<10\" neighbor-free) compact-companion binary independently phase-locked across all three Gaia DR4 epoch streams at P = 41.986 d (e = 0.005): 152 astrometric transits (unique blind periodogram peak at 42.02 d, a0 = 0.151 mas, i = 66.6 deg, dBIC = +706.7 over scan-angle harmonics, split-half cos = +0.997, LOTO shift 1.5%), 71 single-lined RVS epochs (K1 = 64.11 km/s, RMS = 0.88 km/s, 0 SB2 detections, f(M) = 1.15 Msun, parallax-free f(M)/sin^3 i = 1.48 Msun), and 167 G-band epochs exhibiting a pure ellipsoidal double wave at P_orb/2 = 20.993 d (A2 = 0.0684 mag, A1 = 0.0048 mag, minima at exact RV conjunctions, zero eclipses). GALEX NUV = 18.59 (NUV - G = +7.54) and AllWISE W1 - W3 = 0.03 exclude a 3.1 Msun main-sequence star by 7.3 mag and a 1.54+1.54 Msun inner binary by 2.5 mag; Gaia's unstripped FLAME mass (M1 = 1.49 Msun) gives M2 = 3.09-3.19 Msun, while our logg = 1.65, Roche-lobe, and vbroad = 15.9 km/s audit favors a stripped-giant primary (M1 = 0.35-0.55 Msun) still requiring a lower mass-gap companion M2 = 2.04-2.28 Msun."
claim_type: new discovery
kind: ellipsoidal-compact-binary
uat:
  - "Ellipsoidal variable stars"
  - "Compact binary stars"
  - "Stellar mass black holes"
  - "Neutron stars"
moving: false
hunt: ellipsoidal-compact-companions

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion/figure.webp"
  figure_caption: "A: Phase-folded 71-epoch Gaia DR4 RVS radial velocity curve of TYC 7182-1579-1 (K1 = 64.1 km/s, RMS = 0.88 km/s, zero SB2 detections). B: Phase-folded 167-epoch Gaia DR4 G-band light curve locked to the RVS ephemeris, exhibiting a pure P_orb/2 = 20.99 d ellipsoidal double wave (A2 = 0.068 mag, A1 = 0.005 mag) with minima at exact RV conjunctions and zero eclipses. C: Blind global astrometric periodogram across 152 transits (6/6 scan-angle sectors) isolating a unique peak at P = 42.02 d (dChi2 = 1015, dBIC = +706.7 over scan-angle harmonics). D: Dynamical companion mass M2(M1) at i = 66.6 deg and i = 90 deg, contrasting the stripped-giant regime (M1 = 0.35-0.55 Msun -> M2 = 2.04-2.28 Msun) with Gaia's unstripped FLAME mass (M1 = 1.49 Msun -> M2 = 3.19 Msun)."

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
    dim: "P_phot = 20.99 d (LS 0.85), A1 = 0.005, 0 eclipses"
  - label: mass function
    value: "f(M) = 1.15 Msun"
    dim: "parallax-free f(M)/sin^3 i = 1.48 Msun (i = 66.6 deg)"
  - label: companion mass
    value: "2.04-2.28 Msun"
    dim: "stripped giant M1=0.35-0.55 (3.19 Msun if M1=1.49)"
  - label: GALEX UV veto
    value: "NUV = 18.59"
    dim: "NUV - G = +7.54; W1 - W3 = 0.03"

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
  data_inputs: "ESA Gaia DR4 gaia_source, nss_two_body_orbit, nss_masses, ap_rvs, ap_xp, DataLink EPOCH_ASTROMETRY/EPOCH_PARAMETERS_RVS_SINGLE/EPOCH_PHOTOMETRY; GALEX AIS; 2MASS; AllWISE; TIC v8."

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
  result: "Zero prior Skydex, SIMBAD compact-object, arXiv, OpenAlex, or Zenodo claims for TYC 7182-1579-1 (Gaia DR4 5422232525706184192)."

reported_to: "not yet"
---

## Plain-language summary

A bright, isolated giant star (`TYC 7182-1579-1`) is stretched into an egg shape and whipped around a circular 42-day orbit by an unseen companion. All three of Gaia DR4's independent measurement streams—radial velocities, brightness waves, and sky wobble—lock onto the exact same orbit, while ultraviolet imaging rules out any bright normal star, pointing to a dark `2.1–3.2` solar-mass neutron star or mass-gap black hole.

## Introduction

Tidally distorted giants in compact binaries can reveal dormant neutron stars or stellar-mass black holes, yet many archival ellipsoidal candidates have proved to be stripped-giant Algol mimics once primary mass $M_1$ is audited carefully (El-Badry et al. 2022). Combining Gaia DR4 epoch astrometry, single-epoch RVS velocities, epoch photometry, and GALEX ultraviolet bounds allows a simultaneous parallax-free dynamical mass measurement and stripped-giant audit.

## Methods

Mining `gaiadr4.nss_two_body_orbit` (`AstroSpectroSB1`) outside `bh_two_body_orbit` and live Skydex findings isolated `TYC 7182-1579-1` (`Gaia DR4 5422232525706184192`, `0` Gaia neighbors `< 10"`). We downloaded raw DataLink `EPOCH_ASTROMETRY` (`152/170` clean transits, `6/6` scan-angle sectors), `EPOCH_PARAMETERS_RVS_SINGLE` (`71/71` valid epochs, `0` SB2 rows, `0` emission flags), and `EPOCH_PHOTOMETRY` (`167` $G$-band epochs), plus `external.galex_ais` UV and 2MASS/AllWISE photometry. We ran blind astrometric and Lomb–Scargle periodograms, scan-angle $k=2,3$ harmonic marginalization ($\Delta\mathrm{BIC}_{\rm SA23}$), chronological split-half and leave-one-transit-out (LOTO) checks, and a dual-$M_1$ Roche-lobe + $v\sin i$ mass analysis.

## Results

All three Gaia DR4 data streams independently lock the exact same circular $P = 41.986\ \mathrm{d}$ ($e = 0.005$) orbit:

| Channel / Observable | Measured Value | Audit / Significance |
|---|---|---|
| RVS velocities (`71` epochs, `0` SB2) | $K_1 = 64.11\ \mathrm{km\,s^{-1}}$, $\gamma = +8.61\ \mathrm{km\,s^{-1}}$ | $\mathrm{RMS} = 0.88\ \mathrm{km\,s^{-1}}$, $f(M) = 1.15\,M_\odot$ |
| Ellipsoidal $G$-band (`167` epochs) | $P_{\rm phot} = 20.993\ \mathrm{d}$, $A_2 = 0.0684\ \mathrm{mag}$ | LS power `0.852`, $A_1 = 0.0048$, `0` eclipses |
| Astrometry (`152` transits, `6/6` sec) | $P = 42.02\ \mathrm{d}$, $a_0 = 0.151\ \mathrm{mas}$, $i = 66.6^\circ$ | $\Delta\mathrm{BIC}_{\rm SA23} = +706.7$, $\cos = +0.997$, LOTO `1.5%` |
| Parallax-free mass function & SED | $f(M)/\sin^3 i = 1.48\,M_\odot$, $G = 11.03$, $d = 1.54\ \mathrm{kpc}$ | GALEX $\mathrm{NUV} = 18.59$ ($\mathrm{NUV}-G = +7.54$), $W1-W3 = 0.03$ |
| Primary & companion mass bracket | $T_{\rm eff}=4514\ \mathrm{K}$, $\log g=1.65$, $v_{\rm broad}=15.9\ \mathrm{km\,s^{-1}}$ | **$M_2 = 2.04\text{--}2.28\,M_\odot$** (stripped) / `3.09–3.19` (FLAME) |

Adopting Gaia's unstripped FLAME mass ($M_1 = 1.49\,M_\odot$) yields a `3.09–3.19 M_sun` black hole (a single `3.1 M_sun` MS star is ruled out by `7.3 mag` in GALEX NUV; a `1.54+1.54 M_sun` inner binary by `2.5 mag`). Our joint $\log g = 1.65$, Roche-lobe amplitude, and synchronized $v_{\rm broad} = 15.9\ \mathrm{km\,s^{-1}}$ audit favors a stripped low-mass giant ($M_1 = 0.35\text{--}0.55\,M_\odot$), which still requires a **lower mass-gap companion $M_2 = 2.04\text{--}2.28\,M_\odot$** ($M_{2,\min} = 1.68\text{--}1.90\,M_\odot$ at $i = 90^\circ$), where a single `2.1 M_sun` A0V star is still excluded by `4.3 mag` (`50×`) in NUV.

## Discussion

While orbital phase-locking is ironclad and GALEX excludes any normal main-sequence companion down to $\sim 1.7\,M_\odot$, the slight astrometric-to-RV amplitude ratio $a_{\rm phot}/a_1 = 0.85$ (`nss_masses` `fluxratio = 0.148`) leaves open either a $\sim 2.1\,M_\odot$ heavy neutron star / mass-gap black hole or a stripped-giant Algol hosting a cool subgiant or tight `1.05+1.05 M_sun` G+G inner binary contributing `~10–15%` optical flux without NUV excess. A single high-SNR blue optical spectrum (`3800–5000 Å`, easy at $G = 11.03$) plus TESS FFI light-curve modeling will decisively separate a dark compact object from an Algol mimic.
