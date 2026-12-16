---
id: ngc4490-lbv-eruption
name: "EQ J123031.86+413802.7 (NGC 4490)"
short_description: "Unpublished 23-year massive-star LBV eruption (4.4x flare, 7.5x crash, H-alpha/Pa-alpha/Br-alpha outflow) in NGC 4490"
claim: "Differential 23-year HST (2001–2019) and JWST NIRCam (2024) photometry calibrated against 15 constant local field stars identifies an uncataloged massive-star eruption in NGC 4490 (d = 7.80 Mpc) at RA = 187.632747 deg, Dec = +41.634086 deg (113\" from AT 2011kp / NGC 4490-OT): the progenitor flared -1.606 mag (4.4x) from F814W = 24.434 (2001) to F814W = 22.828 (2013, M_I = -6.63; verified to 4.6% across two DQ=0 uncombined raw _flc.fits frames), showed a +0.804 mag (2.1x) H-alpha (F657N - F547M) outflow excess in 2014, crashed +2.183 mag (7.5x) to F814W = 25.011 by 2019, and persists in 2024 JWST NIRCam with strong +2.01 mag Pa-alpha (F187N = 23.68, 27.1 sigma) and +1.42 mag Br-alpha (F405N = 24.27, 9.6 sigma) hydrogen emission above F300M = 25.69."
claim_type: new discovery
status: candidate
kind: luminous-blue-variable-eruption
moving: false
hunt: episodic-mass-ejections-massive-stars
discoverer: "Marce Coll (@MarceColl)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 2.4
  survey: auto
  scale_label: "2.4\" (~91 pc at NGC 4490, 7.80 Mpc)"
  figure: "findings/assets/ngc4490-lbv-eruption/figure.webp"
  figure_caption: "Top left: 23-year differential HST F814W light curve (calibrated via 15 constant local field stars) showing the 2001->2013 4.4x flare, 2014 H-alpha (F657N) 2.1x wind excess above F547M continuum, 2019 7.5x crash, and 2024 JWST Pa-alpha persistence. Top right: Multi-band SED evolution from 2013–2014 outburst to 2019–2024 hydrogen-line-dominated quiescence. Bottom: Local tie-star-locked 2.4\"x2.4\" north-up cutouts across 2001–2024."

coords:
  ra_deg: 187.632747
  dec_deg: 41.634086
  epoch_mjd: null

identifiers:
  - "EQ J123031.86+413802.7"
  - "NGC 4490"

summary_rows:
  - label: Host galaxy
    value: "NGC 4490 (d = 7.80 Mpc, DM = 29.46)"
  - label: Baseline
    value: "22.3 yr (2001-11-13 HST -> 2024-02-12 JWST)"
  - label: F814W eruption
    value: "24.43 (2001) -> 22.83 (2013 peak, -1.606 mag / 4.4x) -> 25.01 (2019 crash, +2.183 mag / 7.5x)"
  - label: Optical outflow
    value: "2014 HST H-alpha excess: F657N = 23.380 (19.5 sigma) vs F547M = 24.184 (27.7 sigma), +0.804 mag (2.1x)"
  - label: JWST IR hydrogen
    value: "2024 JWST Pa-alpha F187N = 23.675 (27.1 sigma) & Br-alpha F405N = 24.266 (9.6 sigma) vs F300M = 25.685 (+2.01 & +1.42 mag excess!)"
  - label: Single-frame proof
    value: "2013 raw DQ=0 _flc.fits frames match to 4.6% (7.61 vs 7.27 e-/s, 86 & 83 sigma)"
  - label: Literature check
    value: "113\" from AT 2011kp / NGC 4490-OT; zero matches within 2.5\" in TNS, SIMBAD, NED, or Gaia"
---

## Summary

We report an uncataloged 23-year Luminous Blue Variable (LBV) / episodic massive-star eruption in the starburst galaxy **NGC 4490** ($d = 7.80\text{ Mpc}$, $\mu = 29.460$) at $\text{RA} = 187.632747^\circ$, $\text{Dec} = +41.634086^\circ$ (J2000; `EQ J123031.86+413802.7`), located $113''$ away from the well-known luminous red nova `AT 2011kp` (`NGC 4490-OT`).

Calibrating all archival HST `F814W` epochs differentially against **15 constant local field stars** within $2''\text{--}14''$ ($\text{MAD} = 0.006\text{--}0.142\text{ mag}$), the star brightened by **$-1.606\text{ mag}$ ($4.39\times$ in flux)** between November 2001 (`F814W = 24.434`, $23.7\sigma$) and October 2013 (`F814W = 22.828`, $146.6\sigma$, $M_I = -6.63$), before crashing **$+2.183\text{ mag}$ ($7.47\times$ fainter)** to `F814W = 25.011` ($18.5\sigma$) by May 2019. One year after the 2013 peak (October 2014), HST narrowband imaging captures a **$+0.804\text{ mag}$ ($2.1\times$) H$\alpha$ emission excess** (`F657N = 23.380` vs. line-free `F547M = 24.184`). Deep 2024 JWST NIRCam FEAST imaging (`jw01783`) aligned locally to $8\text{--}24\text{ mas}$ reveals that the star survived and remains surrounded by a bright ionized hydrogen shell with **$+2.01\text{ mag}$ ($6.4\times$) Pa$\alpha$** (`F187N = 23.675`, $27.1\sigma$) and **$+1.42\text{ mag}$ ($3.7\times$) Br$\alpha$** (`F405N = 24.266`, $9.6\sigma$) emission above the `F300M = 25.685` continuum.

## Differential Photometry & Astrometric Lock

Every HST and JWST frame was locally registered to the 2013-10-30 WFC3 `F814W` peak frame (`hst_13364_42_wfc3_uvis_f814w_icdm42`) using 2D FFT cross-correlation over a $14''\times14''$ patch (masking the central $0.45''$), locking every epoch across 22.3 years to $2.4\text{--}24.1\text{ mas}$.

| Date | Telescope / Inst | Filter | Obs ID | Local Shift | Calibrated AB Mag | SNR | Notes |
|---|---|---|---|---:|---:|---:|---|
| 2001-11-13 | HST WFPC2 | F814W | `hst_9042_67_wfpc2_pc_f814w_u6ea67` | 14.3 mas | $24.434 \pm 0.046$ | 23.7 | Pre-outburst baseline ($N_\text{ref}=15$) |
| 2013-10-30 | HST WFC3 | F336W | `hst_13364_42_wfc3_uvis_f336w_icdm42` | 2.4 mas | $23.906 \pm 0.018$ | 59.8 | Outburst UV |
| 2013-10-30 | HST WFC3 | F438W | `hst_13364_42_wfc3_uvis_f438w_icdm42` | 5.4 mas | $23.507 \pm 0.015$ | 72.8 | Outburst B |
| 2013-10-30 | HST WFC3 | F555W | `hst_13364_42_wfc3_uvis_f555w_icdm42` | 4.9 mas | $23.250 \pm 0.007$ | 151.1 | Outburst V |
| 2013-10-30 | HST WFC3 | F814W | `hst_13364_42_wfc3_uvis_f814w_icdm42` | 0.0 mas | $22.828 \pm 0.007$ | 146.6 | **Outburst peak ($-1.606$ mag / $4.4\times$)** |
| 2014-10-23 | HST WFC3 | F547M | `hst_13773_19_wfc3_uvis_f547m_icnk19` | 10.5 mas | $24.184 \pm 0.039$ | 27.7 | Rapidly fading continuum |
| 2014-10-23 | HST WFC3 | F657N | `hst_13773_19_wfc3_uvis_f657n_icnk19` | 5.6 mas | $23.380 \pm 0.056$ | 19.5 | **Strong H$\alpha$ outflow ($+0.804$ mag / $2.1\times$)** |
| 2019-05-10 | HST ACS | F814W | `jdxk15010` | 9.1 mas | $25.011 \pm 0.059$ | 18.5 | **Post-eruption crash ($+2.183$ mag / $7.5\times$)** ($N_\text{ref}=13$) |
| 2024-02-12 | JWST NIRCam | F187N | `jw01783-o005_t007_nircam_clear-f187n` | 24.1 mas | $23.675 \pm 0.040$ | 27.1 | **Persistent Pa$\alpha$ ($+2.01$ mag above F300M)** |
| 2024-02-09 | JWST NIRCam | F300M | `jw01783-o005_t007_nircam_clear-f300m` | 8.4 mas | $25.685 \pm 0.126$ | 8.6 | Quiescent NIR continuum |
| 2024-02-12 | JWST NIRCam | F444W;F405N | `jw01783-o005_t007_nircam_f405n-f444w` | 17.7 mas | $24.266 \pm 0.113$ | 9.6 | **Persistent Br$\alpha$ ($+1.42$ mag above F300M)** |

## Artifact, Foreground & Literature Vetting

1. **Raw uncombined single-exposure check (kills cosmic rays / hot pixels):** Individual uncombined 2013-10-30 `_flc.fits` frames confirm the outburst cleanly at `DQ = 0` across two independent 377 s exposures 8.4 minutes apart: `icdm42oqq_flc.fits` (`05:59:51`, $7.612\text{ e}^-/\text{s}$, $86.3\sigma$) and `icdm42osq_flc.fits` (`06:08:16`, $7.266\text{ e}^-/\text{s}$, $83.4\sigma$) — agreeing to **4.6%**. (A third 223 s exposure, `icdm42ouq_flc.fits`, had a `DQ = 4096` cosmic-ray flag rejected by AstroDrizzle.)
2. **Foreground star veto:** Zero Gaia DR3 sources lie within $5''$, and the star remains stationary to $<25\text{ mas}$ over 22.3 years.
3. **Prior literature & AT 2011kp check:** Located $113''$ from `AT 2011kp` / `NGC 4490-OT` ($\text{RA} = 12^\text{h}30^\text{m}41.25^\text{s}$, $\text{Dec} = +41^\circ37'49.8''$). NED lists only an unrelated H II region `NGC 4490:[VS65] 10` ($2.8''$ away) and a star cluster `NGC 4485:[DBT2008] 0273` ($3.5''$ away); zero transient, LBV, or variable star matches exist at this coordinate in TNS, SIMBAD, NED, or VizieR.

## Companion Data

- Full vetted multi-epoch photometry table and raw `_flc.fits` verification receipts: `findings/code/ngc4490-lbv-eruption/vetted_photometry.json`
- Publication figure: `findings/assets/ngc4490-lbv-eruption/figure.webp`
