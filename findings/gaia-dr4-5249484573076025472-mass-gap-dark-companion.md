---
id: gaia-dr4-5249484573076025472-mass-gap-dark-companion
name: "Gaia DR4 5249484573076025472"
short_description: "Thick-disk Sun-like star orbiting an unseen 2.1-2.7 solar-mass dark companion every 3.1 years in Gaia DR4"
claim: "An epoch-level Gaia DR4 astrometric, scan-angle, split-half, and Shahaf Astrometric Mass-Ratio Function (AMRF) audit outside gaiadr4.bh_two_body_orbit (validated by blind recovery of Gaia BH1/BH2/BH3, independent confirmation of the Dec 2026 Zenodo halo candidate DR4 4189125046835748352, and rejection of period-aliased mimic DR4 5548704572242388224) identifies a novel, triple-proof lower mass-gap dark-companion candidate around thick-disk G7V dwarf Gaia DR4 5249484573076025472 (TIC 362254617; G = 17.33, M_G0 = 5.18, v_tan = 127.1 km/s, d = 2.32 kpc, M1 = 0.79 Msun): across 79/91 clean transits (6/6 scan-angle sectors), a blind global periodogram peaks uniquely at 1131 d (eccentric refit P = 1142.0 d, e = 0.55, a0 = 1.080 mas, i = 34.9 deg, dBIC = +363.9 over scan-angle harmonics, DR3-vs-post-DR3 split-half cos = +0.999, LOTO shift 1.9%), yielding AMRF = 1.250 (P(>MS+MS) = 100%) and M2_dark = 2.65 [2.02, 3.65] Msun (nss_masses 2.05 [1.67, 2.60] Msun; 2.30 Msun under a +0.03 mas parallax zero-point shift)."
claim_type: new discovery
kind: astrometric-mass-gap-companion
uat:
  - "Astrometric binary stars"
  - "Compact objects"
  - "Stellar mass black holes"
  - "Neutron stars"
moving: false

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-5249484573076025472-mass-gap-dark-companion/figure.webp"
  figure_caption: "A: Sky-projected Gaia DR4 Keplerian photocenter orbit and chronological Half 1 (DR3-era, green circles) vs Half 2 (post-DR3, orange triangles) along-scan transit positions for novel thick-disk G7V candidate DR4 5249484573076025472 (cos = +0.999, P = 1142 d, e = 0.55). B: Independent blind confirmation of recently reported halo subgiant DR4 4189125046835748352 (Zenodo 24962736 / 25108290, Dec 2026; cos = +0.999, P = 886 d). C: Blind global astrometric periodograms (P = 30-2800 d) showing unique peaks at 1131 d and 882 d contrasted against rejected period-alias mimic DR4 5548704572242388224 (2061 d beats Gaia's 101.4 d alias by dChi2 = +24). D: Shahaf AMRF vs primary M_G0 diagram placing DR4 5249484573076025472, blind confirmation DR4 4189125046835748352, and Gaia BH1 cleanly in Class III (P(>MS+MS) = 100%)."

coords:
  ra_deg: 145.65349
  dec_deg: -63.84694
  epoch_mjd: 57936.875

identifiers:
  - "Gaia DR4 5249484573076025472"
  - "TIC 362254617"

summary_rows:
  - label: novel thick-disk G7V
    value: "M2 = 2.65 Msun"
    dim: "MC [2.02, 3.65]; nss_masses 2.05 [1.67, 2.60] Msun"
  - label: eccentric orbit
    value: "P = 1142 d (e = 0.55)"
    dim: "79 transits, a0 = 1.08 mas, i = 34.9 deg, 6/6 sectors"
  - label: epoch coherence
    value: "cos = +0.999"
    dim: "DR3-era vs post-DR3 split-half; dBIC = +363.9; LOTO 1.9%"
  - label: triple veto
    value: "P(>MS+MS) = 100%"
    dim: "AMRF = 1.250 vs max MS+MS 0.687 (Shahaf Class III)"
  - label: controls & alias kill
    value: "BH1 + 4189... / 5548..."
    dim: "Blindly recovers BH1 & Zenodo 4189...; kills 101 d alias"

reproduce:
  command: "python3 findings/code/gaia-dr4-5249484573076025472-mass-gap-dark-companion/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-5249484573076025472-mass-gap-dark-companion/reproduce.py
      label: Pure-stdlib Keplerian refit, scan-angle dBIC, split-half, and Shahaf AMRF verifier
    - path: findings/code/gaia-dr4-5249484573076025472-mass-gap-dark-companion/transits_5249484573076025472.csv
      label: 79 clean Gaia DR4 along-scan astrometric transits for novel target DR4 5249484573076025472
    - path: findings/code/gaia-dr4-5249484573076025472-mass-gap-dark-companion/transits_4189125046835748352.csv
      label: 55 clean transits for independent blind confirmation of Zenodo 2026 halo target DR4 4189125046835748352
    - path: findings/code/gaia-dr4-5249484573076025472-mass-gap-dark-companion/transits_gaia_bh1_control.csv
      label: 64 clean transits for blind positive control Gaia BH1
    - path: findings/code/gaia-dr4-5249484573076025472-mass-gap-dark-companion/transits_5548704572242388224_alias.csv
      label: Clean transits for cautionary period-alias rejection DR4 5548704572242388224
    - path: findings/code/gaia-dr4-5249484573076025472-mass-gap-dark-companion/summary.json
      label: Verified astrometric, Monte Carlo AMRF, and parallax-shift summary metrics
  repo: null
  data_inputs: "ESA Gaia DR4 gaia_source, nss_two_body_orbit, nss_masses, bh_two_body_orbit, ap_xp, and DataLink EPOCH_ASTROMETRY; 2MASS; AllWISE; TIC v8."

credit:
  observed_by: "ESA Gaia Mission (Data Release 4), 2MASS, and AllWISE"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis of public Gaia DR4 epoch astrometry; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and blind-referee audit; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 public release (NSS + raw DataLink EPOCH_ASTROMETRY)"
  usage_rules: "Public ESA Gaia archival data; cite ESA/Gaia/DPAC."

known_check:
  date: "2026-12-17"
  sources:
    - "Gaia DR4 bh_two_body_orbit (126 entries)"
    - "Skydex internal catalog (1,331 findings; DR4 441882251351598336 excluded as already claimed)"
    - "SIMBAD, arXiv, OpenAlex, and Zenodo API (2026-12-17)"
  result: "Zero prior Skydex, SIMBAD, arXiv, OpenAlex, or Zenodo records for Gaia DR4 5249484573076025472 (TIC 362254617). Halo subgiant DR4 4189125046835748352 (TIC 387594744) was independently recovered by our blind pipeline and is credited here strictly as an independent epoch-level confirmation of the 2026-12-10/11 Zenodo/RNAAS reports (doi:10.5281/zenodo.24962736 and 10.5281/zenodo.25108290)."

reported_to: "not yet"
---

## Plain-language summary

Most dormant neutron stars and black holes orbiting ordinary stars emit no light and reveal themselves only by tugging their companion star across the sky. By auditing Gaia DR4's raw star-tracking transits outside the official black-hole table, we identify a thick-disk Sun-like star (`Gaia DR4 5249484573076025472`) executing a 3.1-year eccentric wobble around a dark `2.1–2.7` solar-mass companion too massive to be any single normal star or inner stellar pair.

## Introduction

Gaia DR4's five-year astrometric baseline and public epoch transits allow direct orbital verification of dormant compact-object candidates outside `gaiadr4.bh_two_body_orbit`. Around low-luminosity main-sequence dwarfs ($M_{G,0} \ge 4.5$), the Shahaf et al. (2019, 2023) Astrometric Mass-Ratio Function (AMRF) cleanly excludes hierarchical main-sequence inner triples, isolating genuine compact remnants in the `2–3 M_sun` lower mass gap.

## Methods

We screened `gaiadr4.nss_two_body_orbit` and `gaiadr4.nss_masses` for dwarfs and subgiants ($M_{G,0} \ge 2.0$, $M_1 \le 1.5\,M_\odot$) outside all `126` `bh_two_body_orbit` entries and `1,331` live Skydex findings. For surviving candidates and positive controls (`Gaia BH1`, `BH2`, `BH3`), we fetched raw DataLink `EPOCH_ASTROMETRY` and ran: (i) blind global circular periodograms (`P = 10–3500 d`) to kill short-period aliases; (ii) full Keplerian along-scan refitting marginalized against $k=2,3$ scan-angle harmonics ($\Delta\mathrm{BIC}_{\rm SA23}$); (iii) chronological DR3-era vs post-DR3 split-half Thiele–Innes coherence $\cos(H_1, H_2)$, leave-one-transit-out (LOTO), and drop-top-3-leverage stability tests; and (iv) 10,000-trial Monte Carlo Shahaf AMRF and $+0.03\ \mathrm{mas}$ parallax zero-point stress tests.

## Results

Our pipeline blindly recovered `Gaia BH1` ($P = 185.38\ \mathrm{d}$, $a_0 = 2.728\ \mathrm{mas}$, $\cos(H_1, H_2) = +1.000$, LOTO `0.4%`), independently confirmed the recently reported halo subgiant `DR4 4189125046835748352` (`Zenodo 24962736 / 25108290`, Dec 2026; $P = 885.6\ \mathrm{d}$, $\cos = +0.999$, $\mathrm{AMRF} = 1.270$), and exposed a severe period-alias false positive in `DR4 5548704572242388224` (NSS `101.4 d`, `3.08 M_sun` beaten by a global minimum at `2061.0 d`, $\Delta\chi^2 = +23.7$, collapsing $f(M)$ by `413×`). One novel, triple-proof candidate survives every gate with zero prior literature or Zenodo records:

| Quantity | **Novel: `DR4 5249484573076025472`** | Blind Control: `DR4 4189125046835748352` (Zenodo 2026) |
|---|---|---|
| Coordinates / $G$ / $M_{G,0}$ / $M_{K,0}$ | `145.65349°, -63.84694°` / `17.33` / `5.18` / `3.60` | `299.93727°, -12.19628°` / `15.35` / `2.91` / `1.86` |
| Primary ($T_{\rm eff}$, $[\mathrm{M/H}]$, $M_1$, $v_{\rm tan}$) | G7V: `5501 K`, `-0.12`, `0.79 M_sun`, `127.1 km/s` | Halo SG: `6348 K`, `-1.72`, `0.79 M_sun`, `281.4 km/s` |
| Orbit ($P$, $e$, $a_0$, $i$, $\varpi_{\rm NSS}$) | `1142.0 d`, `0.55`, `1.080 mas`, `34.9°`, `0.431 mas` | `885.6 d`, `0.19`, `0.878 mas`, `17.9°`, `0.412 mas` |
| Epoch audit (`N`, $\Delta\mathrm{BIC}_{\rm SA23}$, $\cos$, LOTO) | `79` tr (`6/6` sec), `+363.9`, `+0.999`, `1.9%` | `55` tr, `+1640.4`, `+0.999`, `1.7%` |
| $f(M)_{\rm astro}$ / AMRF (max MS+MS) | `1.552 M_sun` / `1.250 [1.09, 1.46]` (`0.687`, `100%`) | `1.608 M_sun` / `1.270 [1.17, 1.38]` (`0.848`, `100%`) |
| $M_{2,\rm dark}$ (MC / `nss_masses` / ZP$+0.03$) | **`2.65 [2.02, 3.65]`** / `2.05 [1.67, 2.60]` / `2.30 M_sun` | `2.69 [2.27, 3.16]` / `2.10 [1.82, 2.45]` / `2.33 M_sun` |

For `DR4 5249484573076025472` (`TIC 362254617`, `0` multipeak/blended transits, max phase gap `0.055`, no neighbors `< 2.6"`), a `1.3+1.3 M_sun` MS+MS inner binary would outshine the G7V primary by `> 3.7×` in $G$ and is excluded at `P(>MS+MS) = 100.0%`.

## Discussion

Because `DR4 5249484573076025472` is faint ($G = 17.33$), all Gaia RVS epochs carry faintness flag `2048`. While single-star and MS+MS inner-binary mimics are mathematically excluded, an optically dark inner pair of massive white dwarfs ($\sim 1.05+1.05\,M_\odot$) or a double neutron star remains an exotic alternative to a single lower mass-gap compact object. Multi-epoch ground-based spectroscopy (predicted $K_1 \approx 15\ \mathrm{km\,s^{-1}}$) will lock the parallax-free mass function and confirm the astrometric ephemeris.
