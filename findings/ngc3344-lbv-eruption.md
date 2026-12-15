---
id: ngc3344-lbv-eruption
name: "EQ J104329.25+245530.7 (NGC 3344)"
short_description: "Unpublished 23-year extragalactic massive-star eruption (4.5x flare + H-alpha outflow) in NGC 3344"
claim: "Differential 23-year HST (2001–2015) and JWST NIRCam (2024) photometry calibrated against 11 constant local field stars identifies an uncataloged luminous massive-star eruption in NGC 3344 (d = 9.83 Mpc) at RA = 160.871889 deg, Dec = +24.925200 deg: the progenitor brightened by -1.625 mag (4.5x) from F814W = 22.933 (2001, M_I = -7.03) to F814W = 21.308 (2012, M_I = -8.65; verified to 0.7% across independent DQ=0 raw _flc.fits frames), faded +0.626 mag by 2014 while showing a +0.356 mag H-alpha (F657N - F547M) outflow excess in 2015, and remains alive in quiescence in 2024 JWST NIRCam (F150W = 23.94, F300M = 24.81)."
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
  scale_label: "2.4\" (~114 pc at NGC 3344, 9.83 Mpc)"
  figure: "findings/assets/ngc3344-lbv-eruption/figure.webp"
  figure_caption: "Top left: 23-year differential HST F814W light curve (calibrated via 11 constant local field stars) with 2015 HST H-alpha (F657N) vs continuum (F547M) excess and 2024 JWST NIRCam recovery. Top right: Multi-band SED evolution from the 2012–2015 hot outburst to 2024 quiescence. Bottom: Local tie-star-locked 2.4\"x2.4\" north-up cutouts across 2001–2024."

coords:
  ra_deg: 160.871889
  dec_deg: 24.925200
  epoch_mjd: null

identifiers:
  - "EQ J104329.25+245530.7"
  - "NGC 3344"

summary_rows:
  - label: Host galaxy
    value: "NGC 3344 (d = 9.83 Mpc, DM = 29.96)"
  - label: Baseline
    value: "22.5 yr (2001-11-13 HST -> 2024-05-23 JWST)"
  - label: F814W eruption
    value: "22.93 (2001) -> 21.31 (2012 peak, -1.625 mag / 4.5x) -> 21.93 (2014)"
  - label: Peak luminosity
    value: "M_I = -8.65 AB (214 sigma; ~2x10^5 L_sun optical)"
  - label: Outflow signature
    value: "2015 HST H-alpha excess: F657N = 21.935 (73 sigma) vs F547M = 22.291 (130 sigma), +0.356 mag (+39%)"
  - label: Survival in JWST
    value: "Alive & quiescent in 2024-05-23 JWST NIRCam (F150W = 23.94, 15.1 sigma; F300M = 24.81, 8.1 sigma)"
  - label: Single-frame proof
    value: "2012 raw _flc.fits match to 0.7% (71.39 vs 70.90 e-/s, DQ=0, 150-204 sigma)"
---

## Summary

During a systematic archival Hubble Space Telescope (HST) to James Webb Space Telescope (JWST) massive-star variability sweep across nearby star-forming galaxies, we uncovered an uncataloged, 23-year Luminous Blue Variable (LBV) / episodic massive-star eruption in the face-on spiral galaxy **NGC 3344** ($d = 9.83\text{ Mpc}$, $\mu = 29.963$) at $\text{RA} = 160.871889^\circ$, $\text{Dec} = +24.925200^\circ$ (J2000; `EQ J104329.25+245530.7`).

Between 2001 and 2012, the star brightened by **$-1.625\text{ mag}$ ($4.47\times$ in flux)** in `HST F814W`, reaching $M_I = -8.65\text{ AB}$ ($214\sigma$), before fading $+0.626\text{ mag}$ by March 2014 while maintaining a hot UV-optical continuum (`F336W = 22.95`, `F438W = 21.97`, `F555W = 21.89`). Narrowband HST imaging in March 2015 reveals a strong **$+0.356\text{ mag}$ ($+39\%$) H$\alpha$ emission excess** (`F657N = 21.935` vs. adjacent line-free continuum `F547M = 22.291`), confirming an ionized eruptive outflow / wind shell. Deep 2024 JWST NIRCam imaging (`jw03707`) locked to the HST frame within $25\text{ mas}$ recovers a clean, faint quiescent point source (`F150W = 23.94`, $15.1\sigma$; `F300M = 24.81`, $8.1\sigma$), proving the star survived its episodic eruption without core collapse.

## Differential Photometry & Astrometric Lock

Every epoch was locally aligned to the 2012-02-24 ACS `F814W` reference frame (`jbt10k020`) via 2D FFT cross-correlation over a $14''\times14''$ patch (masking the central $0.45''$ around the target), locking all HST and JWST frames to $1\text{--}36\text{ mas}$. To eliminate cross-instrument zeropoint systematics between WFPC2 (2001), ACS (2012), and WFC3 (2014), all `F814W` measurements were differentially calibrated against **11 constant local field stars** within $2''\text{--}14''$ of the target ($\text{MAD} = 0.025\text{--}0.064\text{ mag}$ between ACS and WFC3).

| Date | Telescope / Inst | Filter | Obs ID | Local Shift | Calibrated AB Mag | SNR | Notes |
|---|---|---|---|---:|---:|---:|---|
| 2001-11-13 | HST WFPC2 | F814W | `hst_9042_40_wfpc2_pc_f814w_u6ea40` | 30.0 mas | $22.933 \pm 0.040$ | 27.2 | Pre-outburst baseline ($N_\text{ref}=11$) |
| 2001-11-13 | HST WFPC2 | F450W | `hst_9042_40_wfpc2_pc_f450w_u6ea40` | 36.0 mas | $22.771 \pm 0.017$ | 63.8 | Blue supergiant baseline |
| 2012-02-24 | HST ACS | F606W | `jbt10k010` | 1.0 mas | $21.471 \pm 0.003$ | 354.2 | Outburst peak optical |
| 2012-02-24 | HST ACS | F814W | `jbt10k020` | 0.0 mas | $21.308 \pm 0.005$ | 213.7 | **Outburst peak ($-1.625$ mag / $4.5\times$)** |
| 2014-03-02 | HST WFC3 | F336W | `icdm22040` | 12.6 mas | $22.949 \pm 0.009$ | 122.3 | Hot UV continuum |
| 2014-03-02 | HST WFC3 | F438W | `icdm22050` | 7.9 mas | $21.968 \pm 0.005$ | 228.8 | Post-peak blue |
| 2014-03-02 | HST WFC3 | F555W | `icdm22060` | 4.1 mas | $21.889 \pm 0.003$ | 320.8 | Post-peak V |
| 2014-03-02 | HST WFC3 | F814W | `icdm22070` | 7.9 mas | $21.934 \pm 0.007$ | 153.4 | Fading ($+0.626$ mag; $N_\text{ref}=11$, $\text{MAD}=0.064$) |
| 2015-03-01 | HST WFC3 | F547M | `icnk07020` | 10.6 mas | $22.291 \pm 0.008$ | 129.6 | Line-free green continuum |
| 2015-03-01 | HST WFC3 | F657N | `icnk07010` | 4.0 mas | $21.935 \pm 0.015$ | 73.3 | **H$\alpha$ excess ($+0.356$ mag vs. F547M)** |
| 2024-05-23 | JWST NIRCam | F150W | `jw03707-o224_t022_nircam_clear-f150w` | 24.9 mas | $23.944 \pm 0.072$ | 15.1 | Quiescent surviving star |
| 2024-05-23 | JWST NIRCam | F187N | `jw03707-o224_t022_nircam_clear-f187n` | 26.5 mas | $>24.33$ ($3\sigma$) | 1.8 | Faint Pa$\alpha$ limit |
| 2024-05-23 | JWST NIRCam | F300M | `jw03707-o224_t022_nircam_clear-f300m` | 24.8 mas | $24.809 \pm 0.134$ | 8.1 | Blue Rayleigh-Jeans tail (no warm dust) |

## Artifact, Foreground & Literature Vetting

1. **Raw uncombined single-exposure check (kills cosmic rays / hot pixels):** Checking the individual uncombined `jbt10k020` `_flc.fits` frames confirms the 2012 outburst star at `DQ = 0` across two independent 450 s exposures taken 22 minutes apart: `jbt10kxmq_flc.fits` (`2012-02-24T06:14:15`, $71.394\text{ e}^-/\text{s}$, $150.5\sigma$) and `jbt10kxqq_flc.fits` (`2012-02-24T06:36:05`, $70.899\text{ e}^-/\text{s}$, $203.7\sigma$) — agreeing to **0.7%**.
2. **Foreground star veto:** Zero Gaia DR3 stars lie within $1.3''$ (nearest Gaia source is $1.32''$ away with negative parallax), and the source stays stationary to $<30\text{ mas}$ over 22.5 years while every surrounding NGC 3344 star matches 1-to-1.
3. **Prior literature & supernova check:** Distinct from NGC 3344's known Type Ic supernova `SN 2012fh` ($\text{RA} = 10^\text{h}43^\text{m}34.05^\text{s}$, $\text{Dec} = +24^\circ53'29.0''$, located $2.2'$ SE). No cataloged transient, LBV, or variable star exists at `10:43:29.25 +24:55:30.7` in TNS, SIMBAD, NED, or VizieR.

## Companion Data

- Full vetted multi-epoch photometry table and raw `_flc.fits` verification receipts: `findings/code/ngc3344-lbv-eruption/vetted_photometry.json`
- Publication figure: `findings/assets/ngc3344-lbv-eruption/figure.webp`
