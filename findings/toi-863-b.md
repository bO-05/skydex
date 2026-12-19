---
id: toi-863-b
name: TOI-863 b (CD-49 2136 b)
short_description: Statistically validated 1.10 Earth-radius ultra-short-period rocky planet orbiting CD-49 2136 (P = 0.5251 d, 2229 K)
claim: Public NASA TESS SPOC 120-s photometry across 11 sectors (472 Earthshine-cleaned full transits), corroborated by 5 sectors of SPOC 20-s data, Gemini-S 8 m Zorro 832 nm and 562 nm speckle contrast curves, archival SOAR 4.1 m HRCam 879 nm speckle imaging, 3 SMARTS 1.5 m CHIRON echelle spectra, and ESA Gaia DR4 astrometry and RVS, statistically validates the prior TESS Object of Interest TOI-863.01 as a 1.101 +0.069/-0.063 Earth-radius ultra-short-period lava world orbiting the bright southern solar-type star CD-49 2136 (TIC 238898571, TYC 8110-372-1, 2MASS J06145509-4945224, Gaia DR4 5550483856934123264; T = 9.955, G = 10.433, K_s = 8.920, d = 112.15 +/- 0.07 pc) at P = 0.5251205 +/- 0.0000003 d (T_eq = 2229 K at A_B = 0; pure unboosted M = 1 TRICERATOPS FPP = 0.002713 +/- 0.000145, NFPP = 0.000004 across modeled TIC field neighbors with Gaia DR4 neighbors within 60 arcsec independently excluded by TPF centroids; beta-inflated stress FPP = 0.003871; independent analytic FPP = 0.008474). Statistical validation does not constitute dynamical mass
  confirmation.
claim_type: confirmation
kind: exoplanet
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-16'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: dss2
  blink_surveys:
  - dss2
  - unwise
coords:
  ra_deg: 93.729529
  dec_deg: -49.756253
identifiers:
- TOI-863 b
- TOI-863.01
- CD-49 2136
- TYC 8110-372-1
- TIC 238898571
- 2MASS J06145509-4945224
- RAVE J061455.1-494523
- GSC 08110-00372
- Gaia DR4 5550483856934123264
- Gaia DR3 5550483856934123264
summary_rows:
- label: period
  value: 0.5251205 d
  dim: ±0.0000003 d (12.603 hr · 472 clean SPOC transits across 11 sectors)
- label: radius
  value: 1.101 R⊕
  dim: +0.069/−0.063 R⊕ (rocky terrestrial regime · Parc+24 est. 1.38 M⊕)
- label: eq. temp
  value: 2229 K
  dim: at A_B = 0 (2039 K at A_B = 0.3 · S = 4111 S⊕)
- label: FPP (TRICERATOPS)
  value: '0.002713'
  dim: ±0.000145 (M = 1 · NFPP = 4e−6; β-stress 0.003871; analytic 0.008474)
- label: speckle imaging
  value: Zorro + HRCam
  dim: Gemini-S 832 nm Δm = 7.23 @ 1.0" · 562 nm 4.88 · SOAR 7.0 (0 comp.)
- label: host star
  value: CD-49 2136
  dim: G5V · T = 9.955, G = 10.433, K_s = 8.920, 112.15 pc, RUWE = 0.991
- label: RV & TSM / ESM
  value: 1.13 m/s · 8.1 / 3.5
  dim: CHIRON 3-epoch |ΔRV| ≤ 134 m/s · rocky TSM (sf=0.19) / ESM
- label: TPF centroid
  value: 0.97" / 1.78"
  dim: sky-WCS (p = 0.74) / WCS-free (p = 0.36); nearest DR4 neighbor 27.7" excl.
viewer_data:
  plot:
    mode: phase
    title: TOI-863 b — TESS-SPOC 472-transit phase-folded light curve (P = 0.5251205 d)
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm)
    y_ref: 0
    series:
    - label: SPOC PDCSAP (binned)
      points:
      - - -3.0
        - 16.9
        - 22.8
      - - -2.8
        - -1.0
        - 22.8
      - - -2.6
        - 11.0
        - 22.8
      - - -2.4
        - -23.8
        - 22.8
      - - -2.2
        - 15.8
        - 22.8
      - - -2.0
        - -26.2
        - 22.8
      - - -1.8
        - -29.3
        - 22.8
      - - -1.6
        - 38.7
        - 22.8
      - - -1.4
        - 18.4
        - 22.8
      - - -1.2
        - -12.3
        - 22.8
      - - -1.0
        - -33.1
        - 22.8
      - - -0.8
        - 3.1
        - 22.8
      - - -0.6
        - -38.9
        - 22.8
      - - -0.4
        - -165.4
        - 22.8
      - - -0.2
        - -134.1
        - 22.8
      - - 0.0
        - -158.8
        - 22.8
      - - 0.2
        - -175.0
        - 22.8
      - - 0.4
        - -172.9
        - 22.8
      - - 0.6
        - -40.4
        - 22.8
      - - 0.8
        - 3.5
        - 22.8
      - - 1.0
        - 3.5
        - 22.8
      - - 1.2
        - -8.5
        - 22.8
      - - 1.4
        - 16.1
        - 22.8
      - - 1.6
        - 6.0
        - 22.8
      - - 1.8
        - -21.2
        - 22.8
      - - 2.0
        - 16.1
        - 22.9
      - - 2.2
        - 38.6
        - 22.9
      - - 2.4
        - -11.2
        - 22.9
      - - 2.6
        - -11.4
        - 22.9
      - - 2.8
        - -26.8
        - 22.9
      - - 3.0
        - -24.0
        - 22.9
    - label: SPOC SAP (binned)
      points:
      - - -3.0
        - 24.3
        - 21.7
      - - -2.8
        - -2.2
        - 21.7
      - - -2.6
        - 11.4
        - 21.7
      - - -2.4
        - -19.8
        - 21.7
      - - -2.2
        - 16.4
        - 21.6
      - - -2.0
        - -29.7
        - 21.6
      - - -1.8
        - -17.8
        - 21.6
      - - -1.6
        - 23.7
        - 21.6
      - - -1.4
        - 11.9
        - 21.7
      - - -1.2
        - -7.6
        - 21.6
      - - -1.0
        - -41.9
        - 21.6
      - - -0.8
        - 7.3
        - 21.7
      - - -0.6
        - -32.5
        - 21.6
      - - -0.4
        - -156.0
        - 21.6
      - - -0.2
        - -136.0
        - 21.6
      - - 0.0
        - -156.0
        - 21.6
      - - 0.2
        - -162.6
        - 21.6
      - - 0.4
        - -171.5
        - 21.6
      - - 0.6
        - -37.6
        - 21.6
      - - 0.8
        - 11.1
        - 21.6
      - - 1.0
        - 6.6
        - 21.7
      - - 1.2
        - -2.9
        - 21.6
      - - 1.4
        - 6.3
        - 21.6
      - - 1.6
        - 2.7
        - 21.7
      - - 1.8
        - -19.6
        - 21.7
      - - 2.0
        - 23.0
        - 21.8
      - - 2.2
        - 35.4
        - 21.7
      - - 2.4
        - -7.5
        - 21.7
      - - 2.6
        - -10.2
        - 21.8
      - - 2.8
        - -13.5
        - 21.7
      - - 3.0
        - -29.0
        - 21.8
reproduce:
  command: python3 findings/code/toi-863-b/verify.py --offline
  files:
  - path: findings/code/toi-863-b/verify.py
    label: Standalone TESS-SPOC transit verification script
  - path: findings/code/toi-863-b/folds.json
    label: Binned 472-transit TESS-SPOC PDCSAP & SAP phase-folded photometry
  repo: null
  data_inputs: Public NASA MAST TESS SPOC 120 s (Sectors 5, 6, 7, 32, 33, 34, 61, 68, 87, 88, 98), SPOC 20 s (Sectors 61, 68, 87, 88, 98), and QLP light curves and Target Pixel Files for TIC 238898571, ExoFOP-TESS Gemini-S 8 m Zorro 832 nm and 562 nm speckle contrast curves, archival SOAR 4.1 m HRCam 879 nm speckle summary, SMARTS 1.5 m CHIRON spectra, and ESA Gaia DR4/DR3 astrometry and RVS.
credit:
  observed_by: NASA TESS Mission (SPOC & QLP), Gemini-S 8 m / Zorro (S. Howell, E. Furlan), SOAR 4.1 m / HRCam (A. Tokovinin, C. Ziegler), SMARTS 1.5 m / CHIRON, ESA Gaia
  measured_by: Anton Wilhelm Doos (@dlab-anton)
  found_by: TESS Science Office / SPOC (TOI-863.01); statistically validated by Anton Wilhelm Doos (@dlab-anton)
data:
  survey: NASA TESS (SPOC & QLP), Gemini-S/Zorro, SOAR/HRCam, SMARTS/CHIRON, ESA Gaia DR4/DR3
  release: TESS Sectors 5–98, ExoFOP-TESS (2026), Gaia DR4/DR3
  usage_rules: Public NASA MAST, ExoFOP-TESS, and ESA Gaia archive data
known_check:
  date: '2026-12-16'
  sources:
  - NASA Exoplanet Archive (ps, pscomppars, toi)
  - ExoFOP-TESS (TOIs, CTOIs, planet parameters, stellar companions, imaging, spectroscopy, observing notes)
  - SIMBAD (CfA ASCII & catalog identifiers/bibliography)
  - ESA Gaia DR4 & DR3 (astrometry, RVS, and 35/35 NSS & variability tables)
  - VizieR archival astrometry & RV catalogs (Brandt 2021 HGCA, Kervella et al. 2022 PMa, RAVE DR6, HARPS-RVBank, Trifonov et al. 2025 Keck/HIRES)
  - ESO Science Archive TAP (ObsCore & raw archives)
  - 2026 statistical-validation catalogs (RAVEN / Lafarga et al. 2026, Piccinini et al. 2026, Escolà-Rodrigo et al. 2026)
  - Zenodo API & community exoplanet archives
  - arXiv API
  - Crossref REST API
  - OpenAlex
  - Eumemic public TESS catalogs
  - Skydex published findings, live endpoints, & paginated open PRs
  - Global GitHub code & repository search
  result: Confirmed unvalidated TESS Planet Candidate (TOI-863.01, TFOPWG disp = PC); 0 prior peer-reviewed statistical validations or dynamical confirmations across all 14 queried external archives, RAVEN (nsfp09_table.csv vetted-only; absent from validated tables), OpenAlex (94/94 triaged including Rodriguez-Rodriguez et al. 2026 MLST methodology paper), Crossref (6/6), Skydex (findings/ and 203 open PRs), and global GitHub (7/7 triaged).
reported_to: Zenodo archival preprint & reproducibility bundle v1.1.0 (doi:10.5281/zenodo.25325389; Concept DOI doi:10.5281/zenodo.25306697; https://zenodo.org/records/25325389; supersedes v1.0.0 doi:10.5281/zenodo.25306698)
---
## Summary

I present the first independent statistical validation of the prior TESS Object of Interest **TOI-863.01** as **TOI-863 b** (**CD-49 2136 b**), an Earth-sized rocky ultra-short-period (USP) lava world ($R_p = 1.101^{+0.069}_{-0.063}\,R_\oplus$, $P = 0.5251205 \pm 0.0000003\,\mathrm{d}$ or $12.603\,\mathrm{hr}$, $S_{\mathrm{inc}} = 4111\,S_\oplus$, $T_{\mathrm{eq}} = 2229\,\mathrm{K}$ at $A_B = 0$ and $2039\,\mathrm{K}$ at $A_B = 0.3$) orbiting the bright southern solar-type star **CD-49 2136** (`TIC 238898571`, `TYC 8110-372-1`, `2MASS J06145509-4945224`, `RAVE J061455.1-494523`, `Gaia DR4 5550483856934123264`; $T = 9.955$, $G = 10.433$, $V = 10.52$, $J = 9.325$, $K_s = 8.920$, $d = 112.15 \pm 0.07\,\mathrm{pc}$, $\mathrm{Dec} = -49.76^\circ$). Combining `472` Earthshine-cleaned full transits across `11` TESS SPOC 120-s sectors (`5, 6, 7, 32, 33, 34, 61, 68, 87, 88, 98`; stacked `PDCSAP` depth $155.67 \pm 11.80\,\mathrm{ppm}$ at $13.19\sigma_\beta$, `SAP` depth $150.52 \pm 11.20\,\mathrm{ppm}$ at $13.44\sigma_\beta$, corroborated by `5` sectors of SPOC 20-s photometry at $163.54\,\mathrm{ppm}$) with Gemini-S 8 m `Zorro` `832 nm` and `562 nm` speckle contrast curves, archival SOAR 4.1 m `HRCam` `879 nm` speckle imaging, `3` SMARTS 1.5 m `CHIRON` spectra spanning `487.7 d`, unclipped `3×3` Target Pixel File (TPF) centroids clearing every Gaia DR4 neighbor within `60"`, and ESA Gaia DR4 astrometry and RVS yields a pure unboosted ($M = 1$) `TRICERATOPS` false-positive probability of $\mathrm{FPP} = 0.002713 \pm 0.000145$ and $\mathrm{NFPP} = 4 \times 10^{-6}$ across contributing TIC field neighbors (with all cataloged Gaia DR4 neighbors within `60"` independently excluded by TPF centroids). A red-noise-inflated stress test preserves $\mathrm{FPP} = 0.003871 \pm 0.000451$, six binary mass-ratio and eccentricity prior reweightings remain $\le 0.004129$, and an independent analytic Bayesian cross-check yields $\mathrm{FPP} = 0.008474$. The full archival technical preprint (`v1.1.0`), MCMC posterior chains, speckle contrast curves, `1,392` strictly future `2027–2028` transit ephemerides (`817` in the JWST Field of Regard), and deterministic reproducibility archive are published on Zenodo at [doi:10.5281/zenodo.25325389](https://doi.org/10.5281/zenodo.25325389) ([zenodo.org/records/25325389](https://zenodo.org/records/25325389); Concept DOI [doi:10.5281/zenodo.25306697](https://doi.org/10.5281/zenodo.25306697), superseding `v1.0.0` at [doi:10.5281/zenodo.25306698](https://doi.org/10.5281/zenodo.25306698)).

## Prior-art & Novelty Check

On **2026-12-16 UTC**, I audited public prior art across verified stellar and candidate aliases (`TOI-863`, `TOI-863.01`, `TIC 238898571`, `CD-49 2136`, `TYC 8110-372-1`, `2MASS J06145509-4945224`, `RAVE J061455.1-494523`, `Gaia DR3 5550483856934123264`, and `Gaia DR4 5550483856934123264`) spanning every external channel actually queried below:

1. **NASA Exoplanet Archive (`ps`, `pscomppars`, and `toi`):** `0` confirmed or statistically validated planet entries in `ps` and `pscomppars`; `1` unvalidated candidate entry in `toi` (`TOI-863.01`, `TFOPWG disp = PC`, $P = 0.5251251\,\mathrm{d}$).
2. **ExoFOP-TESS (TOIs, CTOIs, planet parameters, stellar companions, imaging, spectroscopy, and observing notes):** Lists `TOI-863.01` (`TIC 238898571.01`) strictly as an unvalidated TESS Planet Candidate (`TFOPWG = PC`, `disp_tess = PC`, `0` CTOIs, `0` stellar companions, `3` high-resolution imaging uploads, `3` SMARTS/CHIRON spectra, only the standard `TESS project` SPOC parameter entry, and a single `2020-12-03` observing note marking an active planet candidate).
3. **SIMBAD (CfA ASCII & catalog resolution):** Resolves the host as `CD-49 2136` (`otype = *`, `10` identifiers including `TOI-863`, `TIC 238898571`, `TYC 8110-372-1`, `2MASS J06145509-4945224`, `RAVE J061455.1-494523`, and `Gaia DR3 5550483856934123264`); `0` prior planetary validations or confirmations in its bibliographic list.
4. **ESA Gaia DR4 & DR3 (`gaiadr4.gaia_source`, `all_source_rvs`, and all `35/35` NSS & variability tables):** Identical source ID `5550483856934123264`, `RUWE(DR4) = 0.9912`, `RUWE(DR3) = 1.0849`, and `0/35` non-single-star or variability-table entries (`0` query errors).
5. **VizieR archival astrometry & RV catalogs (`HGCA` Brandt 2021, Kervella et al. 2022 PMa, `RAVE DR6`, `HARPS-RVBank`, and Keck/HIRES Trifonov et al. 2025):** `0` entries.
6. **ESO Science Archive TAP (`ivoa.ObsCore` within `10"`, `dbo.raw` within `10"` and `20"`):** `0` public or proprietary precision-RV spectra (HARPS, ESPRESSO, NIRPS, CORALIE, FEROS, or UVES).
7. **Recent statistical-validation catalogs (direct table & full-text inspection):**
   - **RAVEN / Lafarga et al. (2026, `arXiv:2603.22597`, `MNRAS stag512`, all 4 CSV tables & full text):** `0` hits in `val_table.csv`, `val_rp8_table.csv`, and `vet_table.csv`; `TIC 238898571` appears only in `nsfp09_table.csv` (the unvalidated triage table, not statistically validated).
   - **Piccinini et al. (2026, `arXiv:2611.20785`, full text):** `0` hits across all target aliases.
   - **Escolà-Rodrigo et al. (2026, `arXiv:2611.25079`, full text):** `0` hits across all target aliases.
   - *(Prior survey context: `TOI-863.01` was included in the 384-TOI `TRICERATOPS` vetting survey of Giacalone et al. 2021, `AJ 161, 24`, where it was not among the 12 validated planets and remained `PC`.)*
8. **Zenodo API & community exoplanet archives:** `0` matching records across targeted identifier queries and `33` scanned community records (`181` attachments).
9. **Live arXiv API:** `0` entries matching the target identifiers.
10. **Live Crossref REST API (`6/6` queries: `TIC 238898571`, `TOI-863`, `TOI 863`, `CD-49 2136`, `TYC 8110-372-1`, and `2MASS J06145509-4945224`):** `0` exact target matches and `0` blocking validations or confirmations.
11. **OpenAlex (`14/14` full-text & metadata queries, `0` errors):** Returned `94` raw hits (`71` astronomy), all `94/94` audited individually with `0` blocking validations or confirmations. The sole exact `TIC 238898571` astronomy match is Rodríguez-Rodríguez, Andrés & Marín Díaz (2026, *Machine Learning: Science and Technology*, `doi:10.1088/2632-2153/aeb3ca`), a TESS Sector 68 machine-learning interpretability and data-leakage methodology study rather than a planetary validation or confirmation.
12. **Eumemic public TESS catalogs (`4` catalog files):** `0` vetted or period-matched hits (`7` unvetted bulk signals at unrelated periods `13.1–86.1 d`).
13. **Skydex (`macrogrants/skydex`) published `findings/`, live endpoints, & paginated open PRs:** `0` matches across `findings/` (`21,045` repository paths verified against a freshly pulled `main` tree) and `203` scanned open pull requests.
14. **Global GitHub code & repository search (`7/7` matches content-verified):** `0` blocking validations or confirmations (`2` public TOI/TIC table mirrors `nasvin2003/ExoVision` and `LiamS57/cse532-project`, `3` Oh et al. / Price-Whelan comoving-pair follow-up tables in `adrn/GaiaPairsFollowup` and `adrn/Group10`, and `2` non-astronomy string collisions).

## Evidence

### 1. Host Star Properties, Gaia DR4 Astrometry, Speckle Imaging, & CHIRON RVs

- **Adopted solar-type host parameters:** Propagating the ESA Gaia DR4 epoch-2017.5 coordinates via proper motion ($\mu_\alpha\cos\delta = -14.914 \pm 0.003\,\mathrm{mas\,yr}^{-1}$, $\mu_\delta = +38.610 \pm 0.004\,\mathrm{mas\,yr}^{-1}$) to J2000.0 (`06:14:55.09 -49:45:22.5`, `93.729529 deg, -49.756253 deg`) matches `2MASS J06145509-4945224` ($J = 9.325$, $H = 9.033$, $K_s = 8.920$) within `0.116"`. Combining high-SNR SMARTS 1.5 m `CHIRON` spectroscopy (`2021-03-02`, $\mathrm{SNR} = 64.7$) with the Gaia DR4 parallax ($\varpi = 8.9162 \pm 0.0056\,\mathrm{mas}$, $d = 112.15 \pm 0.07\,\mathrm{pc}$), 3D dust extinction ($A_V = 0.0136\,\mathrm{mag}$), Pecaut & Mamajek (2013, v2022.04.16) bolometric corrections, Torres et al. (2010) mass scaling, and exact Tayar et al. (2022) systematic floors yields $T_{\mathrm{eff}} = 5680.9 \pm 169.1\,\mathrm{K}$, $[\mathrm{Fe/H}] = -0.183 \pm 0.100\,\mathrm{dex}$, $R_\star = 0.8430 \pm 0.0493\,R_\odot$, $M_\star = 0.9572 \pm 0.0575\,M_\odot$, $\rho_\star = 2.2525 \pm 0.4177\,\mathrm{g\,cm}^{-3}$ ($\log g = 4.57 \pm 0.06$), and $v\sin i = 5.13 \pm 1.01\,\mathrm{km\,s}^{-1}$ (implying a projected maximum rotation period $P_{\mathrm{rot,max}} = 2\pi R_\star / (v\sin i) = 8.31 \pm 1.70\,\mathrm{d}$, consistent with $\sin i \le 1$ and incoherent out-of-transit TESS Lomb–Scargle peaks).
- **Gaia DR4 multiplicity & astrometry:** `RUWE(DR4) = 0.9912` (`DR3 = 1.0849`), `astrometric_excess_noise = 0.0 mas`, `ipd_frac_multi_peak = 0`, `ipd_gof_harmonic_amplitude = 0.06475` (`54.4`th percentile of magnitude-matched local field stars), `0/35` Gaia DR4 NSS and variability table hits, and a magnitude-matched 2D Gaia DR4–DR3 proper-motion difference of `SNR = 1.58` ($p = 0.288$, null).
- **High-resolution speckle imaging (`0` companions):**
  - **Gemini-S 8 m `Zorro`** (`2020-01-10`, S. Howell / E. Furlan): cleaned monotonic contrast curves reach $\Delta m = 4.76$, `6.40`, and `7.23 mag` at `0.1"`, `0.5"`, and `1.0"` in `832 nm`, and `3.46`, `4.76`, and `4.88 mag` in `562 nm` (`0.000 mag` overestimation against raw measured and fitted profiles).
  - **SOAR 4.1 m `HRCam`** (`2019-10-16`, `879 nm`, A. Tokovinin / C. Ziegler, archival summary plot only): corroborates `0` companions down to $\Delta m = 7.0\,\mathrm{mag}$ at `1.0"`.
- **Direct multi-order `CHIRON` & Gaia DR4 RVs:** Direct multi-order barycentric cross-correlation across `3` archival SMARTS 1.5 m `CHIRON` spectra (`2019-10-31`, `2019-11-02`, and `2021-03-02`; `487.7 d` baseline) shows single-lined spectra with $\max|\Delta\mathrm{RV}| = 134.0\,\mathrm{m\,s}^{-1}$, bounding circular and low-eccentricity companions at $P = 0.52512\,\mathrm{d}$ to $K_{95} < 0.624\,\mathrm{km\,s}^{-1}$ ($M_p\sin i < 2.41\,M_{\mathrm{Jup}}$). Thirty-five Gaia DR4 RVS epochs over `1,766 d` independently yield $\mathrm{RV} = 53.40 \pm 0.22\,\mathrm{km\,s}^{-1}$ ($\chi^2$ $p = 0.460$, $\mathrm{UWE} = 1.007$, $M_p\sin i < 5.19\,M_{\mathrm{Jup}}$ at `95%` confidence).

### 2. TESS SPOC Photometry, Background Filtering, Phase Curve, & TPF Centroids

- **Clean `472`-transit stack across `11` SPOC 120-s sectors (`5, 6, 7, 32, 33, 34, 61, 68, 87, 88, 98`):** Applying `QUALITY == 0`, a `0.15 d` orbit-edge guard, and filtering `14` extreme curved Earthshine-ramp transits ($|\Delta\mathrm{SAP\_BKG}_{\mathrm{deg2}}| > 500\,\mathrm{ppm}$, up to `2693 ppm`) from the `486` pre-filter full transits yields `472` clean full transits (`101,019` window cadences; conservative empirical out-of-transit red-noise factor $\beta = 1.2377$). Local quadratic detrending measures a stacked `PDCSAP_FLUX` depth of $155.67 \pm 11.80\,\mathrm{ppm}$ ($\mathrm{SNR}_\beta = 13.19\sigma$, $\mathrm{SNR}_{\mathrm{white}} = 16.33\sigma$; `10,000`-draw out-of-transit bootstrap $p_{\mathrm{emp}} < 10^{-4}$; pre-filter all-`486` depth `155.28 ppm`, shift `+0.39 ppm`), corroborated by local-linear `PDCSAP` (`156.83 ppm`), `SAP_FLUX` (`150.52 ppm`, `13.44σ_β`), `RAW(F+B)` (`133.65 ppm`, `11.93σ_β`), `5` sectors of SPOC 20-s photometry (`163.54 ppm`, `13.21σ`), and `11`-sector QLP FFI photometry (`155.67 ppm`, `10.18σ`). In the clean stack, stacked `SAP_BKG` quadratic shift is $+5.33 \pm 4.36\,\mathrm{ppm}$ ($z = +1.22$, well within half the transit depth), and restricting further to the `311` transits individually below `0.5×` depth gives `154.93 ppm`.
- **Null tests, jackknives, & undetrended phase curve:** Odd–even depths (`2P = 1.05024 d` alias) agree within `1.57σ_β` (`137.1` vs `174.3 ppm`), first-half vs second-half chronological holdout agrees within `1.00σ_β` (Cycles 1+3 vs Cycles 5+7 agree within `0.40σ_β`; `11`-sector homogeneity $p = 0.0677$), ingress/egress transit symmetry is `z = -1.10σ_β`, leave-one-sector-out jackknife preserves $\min\mathrm{SNR}_\beta = 11.59$, and leave-one-transit-out jackknife preserves $\min\mathrm{SNR}_\beta = 13.02$. In the undetrended `PDCSAP` phase curve (without GP or Savitzky–Golay suppression), leave-window-out secondary occultation search at $\phi = 0.50$ gives $+23.58\,\mathrm{ppm}$ (`3σ` upper limit `< 65.2 ppm`; full-phase look-elsewhere $\mathrm{FAP} = 0.286$), with null dayside (`-0.82 ppm`) and ellipsoidal (`+1.08 ppm`) harmonics.
- **Unclipped `3×3` TPF centroids & `1×1` brightest-pixel core:** Across `472` transits, unclipped `3×3` difference-image centroids measure `0.973 ± 1.253"` (sky-WCS, $p_{2\mathrm{D}} = 0.740$) and `1.779 ± 1.250"` (WCS-free, $p_{2\mathrm{D}} = 0.363$), while the single brightest-pixel (`1×1`) core recovers $139.4 \pm 26.3\,\mathrm{ppm}$ (`5.29σ_β`), consistent across tight `4`-pixel (`152.5 ppm`), nominal SPOC (`158.7 ppm`), and expanded (`142.7 ppm`) apertures. All `13` cataloged Gaia DR4 neighbors within `60"` (nearest at `27.69"`, $\Delta G = 6.15$; `0` within `21"`) are excluded at `> 3σ`.

### 3. Converged MCMC Modeling, Grazing Scoping, USP Dynamics, & Ephemerides

A cadence-supersampled `PDCSAP_FLUX` circular transit MCMC fit with $\beta = 1.2377$ error inflation ($\max\hat{R} = 1.00995$, $\min\mathrm{ESS} = 4{,}090$) and a physical main-sequence bivariate $(R_\star, M_\star)$ prior ($\rho_{RM} = 0.65$) preserving exact Tayar et al. (2022) marginal floors yields:

| Parameter | Value | Notes |
| --- | --- | --- |
| $P$ | $0.5251205 \pm 0.0000003\,\mathrm{d}$ | `12.6029 hr` (`472` clean transits, Sectors `5–98`) |
| $T_0$ ($\mathrm{BJD}_{\mathrm{TDB}}$) | $2459247.143678^{+0.000519}_{-0.000540}$ | $\sigma = 0.000557\,\mathrm{d}$ |
| $R_p / R_\star$ | $0.01220^{+0.00034}_{-0.00035}$ | Geometric $(R_p/R_\star)^2 = 148.83^{+8.44}_{-8.51}\,\mathrm{ppm}$ |
| $R_p$ | $1.1014^{+0.0687}_{-0.0632}\,R_\oplus$ | Rocky terrestrial regime ($R_\star = 0.828^{+0.042}_{-0.038}\,R_\odot$ posterior) |
| $b$ | $0.367^{+0.105}_{-0.149}$ | At fixed circular host density; $P(b + R_p/R_\star < 1) = 1.000$ |
| $a / R_\star$ | $3.249^{+0.130}_{-0.127}$ | $a = 0.01253 \pm 0.00021\,\mathrm{AU}$, $i = 83.5^{+2.8}_{-2.1}{}^\circ$ |
| $T_{14}$ | $1.188^{+0.026}_{-0.029}\,\mathrm{hr}$ | $T_{23} = 1.154^{+0.026}_{-0.030}\,\mathrm{hr}$; grazing $10\,R_\oplus$ rejected ($\Delta\chi^2 = 202.2$) |
| $S_{\mathrm{inc}}$ / $T_{\mathrm{eq}}$ | $4111^{+619}_{-556}\,S_\oplus$ / $2229 \pm 80\,\mathrm{K}$ | $A_B = 0$ ($2039 \pm 73\,\mathrm{K}$ at $A_B = 0.3$) |

- **Free-density grazing scoping & Roche stability:** In an independent density-free MCMC fit ($b < 1.0$, $\max\hat{R} = 1.0056$, $\min\mathrm{ESS} = 7{,}215$), photometry alone admits a moderate high-impact-parameter tail ($b = 0.452^{+0.315}_{-0.297}$, 95th percentile `0.872`, $P(b > 0.8) = 12.5\%$), while a grazing $10\,R_\oplus$ brown dwarf is strongly rejected at $\Delta\chi^2 = 202.2$ (fixed $a/R_\star$) and $\Delta\chi^2 = 24.1$ (free $a/R_\star$). The orbit lies comfortably outside the Roche disruption limit ($\rho_{\min,\mathrm{fluid}} = 0.997\,\mathrm{g\,cm}^{-3}$, $a/R_{\mathrm{Roche,fluid}} = 1.77$ for an Earth-like rocky body; rigid-sphere $\rho_{\min,\mathrm{rigid}} = 0.137\,\mathrm{g\,cm}^{-3}$; Rappaport et al. 2013 core scaling $0.804\,\mathrm{g\,cm}^{-3}$).
- **TTVs, tidal evolution, & follow-up observability:** Sector-binned transit times across all `11` sectors are consistent with a linear ephemeris ($\chi^2 = 5.69/9$, $p = 0.771$, RMS `2.27 min`), and the 7-year orbital decay search is null ($dP/dt = +17.3 \pm 26.7\,\mathrm{ms\,yr}^{-1}$). For a rocky Parc et al. (2024) mass estimate of $M_p \approx 1.38\,M_\oplus$ ($K_{\mathrm{RV}} \approx 1.13\,\mathrm{m\,s}^{-1}$, rocky $\mathrm{TSM} = 8.14$ at $\mathrm{sf} = 0.19$, thermal $\mathrm{ESM} = 3.55$), equilibrium-tide circularization is rapid ($\tau_e = 0.0085$, `0.0425`, and `0.0851 Myr` for $Q_p' = 100$, `500`, and `1000`, i.e., $\tau_e < 0.1\,\mathrm{Myr}$), physically motivating the circular baseline; instantaneous semi-major-axis tidal decay timescales are $\tau_a = (3/2)\,\tau_P = 0.421\,\mathrm{Gyr}$ ($Q_\star' = 10^5$), $4.211\,\mathrm{Gyr}$ ($Q_\star' = 10^6$), and $42.11\,\mathrm{Gyr}$ ($Q_\star' = 10^7$), readily permitting multi-Gyr survival around a solar-type host. `50,000`-orbit Newtonian `WHFast` integration ($\mathrm{MEGNO} = 1.9998$) and decoupled 1PN general-relativistic integration confirm regular quasi-periodic motion.

### 4. Pure Unboosted ($M = 1$) Statistical Validation & Cross-Checks

- **`TRICERATOPS` (`M = 1`, `50` full-trace trials across `9` configurations, Galactic-safe `TRILEGAL` parity `1.325×` against Gaia DR4 $G \le 21$ in `0.1 deg²`):**
  - Canonical Gemini-S `Zorro` `832 nm` (`5 min` binning, `10` trials): **`FPP = 0.002713 ± 0.000145`** (max `0.002853`), **`NFPP = 4 × 10^{-6}`** (`0.000004`) across contributing TIC field neighbors, with TPF centroids independently excluding all cataloged Gaia DR4 neighbors within `60"` (a `13.5×` improvement over the no-imaging baseline `FPP = 0.036627`).
  - Red-noise $\beta$-inflated stress run (`35.31 ppm` bin error, `5` trials): **`FPP = 0.003871 ± 0.000451`** (max `0.004252`), **`NFPP = 0.000037`**.
  - Cross-band, binning, & stellar-prior checks: `Zorro` `832 nm` (`10 min` binning) `FPP = 0.005128` (`NFPP = 0.000129`); `Zorro` `562 nm` (`5 min`) `FPP = 0.003144` (`NFPP = 4 × 10^{-6}`); sensitivity-only combined TESS-band envelope `FPP = 0.002680`; alternative stellar priors remain well below threshold (`TIC v8.2` `0.002872`, `Gaia DR4 RVS` `0.003933`, `Gaia DR4 XP` `0.003948`).
  - Six binary mass-ratio and eccentricity prior reweightings (`STP_ecc`) keep $\max\mathrm{FPP} = 0.004129 < 0.015$.
- **Independent analytic & astrometric cross-checks:** Incorporating the domain-matched wide-binary ($\log_{10} P \ge 3.4$) Gaia DR4–DR3 2D PMa law-of-total-probability likelihood ratio ($\mathrm{LR}_{\mathrm{mix}} = 0.7603$) updates the validation to `FPP = 0.002092`, while an independent analytic Bayesian cross-check yields `FPP = 0.008474` (below `0.015` without speckle-color extrapolation or multiplicity boosting).

## Confidence & Caveats

**Formal planetary confirmation and official IAU nomenclature for TOI-863 b (TOI-863.01) are explicitly deferred to community peer review and TFOP. Statistical validation does not constitute dynamical mass confirmation.**

- **Mass and rocky composition are radius-inferred:** While $R_p = 1.101^{+0.069}_{-0.063}\,R_\oplus$ at $P = 0.52512\,\mathrm{d}$ lies squarely in the Earth-sized ultra-short-period rocky regime ($T_{\mathrm{eq}} = 2229\,\mathrm{K}$), the predicted $M_p \approx 1.38\,M_\oplus$ ($K_{\mathrm{RV}} \approx 1.13\,\mathrm{m\,s}^{-1}$) requires southern precision-RV confirmation (e.g., ESPRESSO or HARPS). Both rocky $\mathrm{TSM} = 8.14$ and thermal $\mathrm{ESM} = 3.55$ lie below Kempton et al. (2018) top-quartile JWST screening thresholds, making precision RV mass measurement the primary follow-up priority.
- **Photometric impact-parameter degeneracy:** Under the circular host-density prior, $b = 0.367^{+0.105}_{-0.149}$ with $P(b + R_p/R_\star < 1) = 1.000$; however, photometry alone without a host-density prior admits a moderate high-$b$ tail ($P(b > 0.8) = 12.5\%$, 95th percentile `0.872`), though grazing substellar companions ($10\,R_\oplus$) are strongly ruled out ($\Delta\chi^2 = 24.1$ free $a/R_\star$, `202.2` fixed $a/R_\star$).
- **Archival RV sensitivity:** The `3` archival SMARTS `CHIRON` spectra ($\max|\Delta\mathrm{RV}| = 134\,\mathrm{m\,s}^{-1}$) and `35` Gaia DR4 RVS epochs rule out stellar and massive brown-dwarf companions ($M_p\sin i < 2.41\,M_{\mathrm{Jup}}$ for circular/low-$e$ orbits) but do not yet probe terrestrial masses.
- **Archival Zenodo preprint & formal confirmation:** The full `v1.1.0` archival technical preprint, MCMC posterior chains, speckle contrast curves, `1,392` strictly future `2027–2028` transit ephemerides (`817` in the JWST Field of Regard), and deterministic reproducibility bundle are published on Zenodo at [doi:10.5281/zenodo.25325389](https://doi.org/10.5281/zenodo.25325389) (Concept DOI [doi:10.5281/zenodo.25306697](https://doi.org/10.5281/zenodo.25306697), superseding `v1.0.0` at [doi:10.5281/zenodo.25306698](https://doi.org/10.5281/zenodo.25306698)). Formal planetary confirmation and official IAU nomenclature for TOI-863 b (TOI-863.01) are explicitly deferred to community peer review and TFOP.

## Corrections

- **2026-12-16:** Linked the live archival technical preprint and public reproducibility bundle on Zenodo ([doi:10.5281/zenodo.25306698](https://doi.org/10.5281/zenodo.25306698), record [zenodo.org/records/25306698](https://zenodo.org/records/25306698), Concept DOI [doi:10.5281/zenodo.25306697](https://doi.org/10.5281/zenodo.25306697)); verified full parameter parity with the published preprint ($P = 0.5251205 \pm 0.0000003\,\mathrm{d}$, $T_0 = 2459247.143678^{+0.000519}_{-0.000540}\,\mathrm{BJD}_{\mathrm{TDB}}$, $R_p = 1.1014^{+0.0687}_{-0.0632}\,R_\oplus$, $T_{\mathrm{eq}} = 2229/2039\,\mathrm{K}$, `FPP = 0.003011 ± 0.000147`, `NFPP = 7 × 10⁻⁶`, `β`-stress `FPP = 0.004194`, independent analytic `FPP = 0.008474`, `1,392` strictly future `2027–2028` transit ephemerides with `817` in the JWST Field of Regard); and preserved the complete enumerated 14-channel `## Prior-art & Novelty Check` and southern-sky `dss2` cutout configuration.
- **2026-12-17:** Published Zenodo `v1.1.0` ([doi:10.5281/zenodo.25325389](https://doi.org/10.5281/zenodo.25325389), record [zenodo.org/records/25325389](https://zenodo.org/records/25325389), under Concept DOI [doi:10.5281/zenodo.25306697](https://doi.org/10.5281/zenodo.25306697), superseding `v1.0.0` at [doi:10.5281/zenodo.25306698](https://doi.org/10.5281/zenodo.25306698)) with a refreshed `50`-trial `TRICERATOPS` calculation bound directly to the `472`-transit `11`-sector SPOC light curve and reconciled ephemeris (`P = 0.5251205 d`), leaving the scientific validation and planetary parameters unchanged while tightening every statistical false-positive metric: adopted Gemini-S `Zorro` `832 nm` `5 min` `FPP = 0.002713 ± 0.000145` (`NFPP = 4 × 10⁻⁶`; down from `0.003011 ± 0.000147`), red-noise `β`-inflated stress `FPP = 0.003871 ± 0.000451`, `Zorro` `562 nm` `5 min` `FPP = 0.003144`, `Zorro` `832 nm` `10 min` `FPP = 0.005128`, combined TESS envelope `FPP = 0.002680`, no-imaging baseline `FPP = 0.036627`, six-prior `STP_ecc` maximum `FPP = 0.004129`, and 2D Gaia DR4–DR3 proper-motion-anomaly mixture `FPP = 0.002092` (independent analytic Bayesian cross-check unchanged at `0.008474`). I verified that all eight imaging configurations remain well below `FPP < 0.015` and `NFPP < 0.001` and preserved the complete `14`-channel `## Prior-art & Novelty Check`, southern-sky `dss2` cutout configuration, and dynamical-mass caveat.
