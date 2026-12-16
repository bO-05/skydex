---
parent: vlass-late-time-tde-and-supernova-rebrightenings
id: askap-independent-sn2015bi
title: "ASKAP detects 2.92 mJy at the position of SN 2015bi (1.37 GHz, December 2024)"
kind: follow-up
author: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
date: "2026-12-15"
summary: "ASKAP (1.37 GHz, 2024-12-05) detects 2.92 +/- 0.22 mJy (13 sigma) at the position of SN 2015bi, the candidate counterpart (the beam also covers the host nucleus). That is 2.8 times the earlier RACS-mid catalogue depth; index vs VLASS 3 GHz -0.93 +/- 0.13 (non-simultaneous)."
coords:
  ra_deg: 218.06368
  dec_deg: 26.32548
credit:
  observed_by: "CSIRO ASKAP, Rapid ASKAP Continuum Survey (project AS110), via the CSIRO ASKAP Science Data Archive (CASDA). VLASS values are the parent's (NRAO's VLASS Quick Look images via CADC)."
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  prior_report: "Earliest identified public report of SN 2015bi's late radio emission: Jacob West-Roberts (@jwestrob), Skydex, posted 2026-12-14 08:38 UTC"
  supernova: "SN 2015bi = ASASSN-15uy, discovered by ASAS-SN (ATel 8491); classified Type IIb (ATel 8525; TNS classification report); spectra in Shivvers et al. 2019 and Xiang et al. 2026"
data:
  survey: ASKAP RACS-mid2 image cube 546857 (forced photometry); RACS-low1, RACS-low2, RACS-mid and RACS-high component catalogues (CASDA TAP)
  release: "CASDA public release; RACS-mid2 cube 546857 (SB68897, observed 2024-12-05, release date 2025-11-11 in the CASDA ObsCore record). ASKAP is part of the Australia Telescope National Facility, managed by CSIRO, and uses data from Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory; we acknowledge the Wajarri Yamaji People as the Traditional Owners and native title holders of the observatory site."
  usage_rules: "Public CASDA data products. No ASKAP pixels are redistributed here: the entry carries only our measured values. The cutout can be re-requested from CASDA (free account) to re-run askap_forced.py and two_component_fit.py."
known_check:
  date: "2026-12-15"
  sources:
    - NASA ADS full text (7 aliases, each alone and with radio terms; coordinate tokens J143215* with 261931* and 261932*)
    - arXiv API, OpenAlex, Zenodo API (7 aliases and the bare RA token J143215)
    - SIMBAD (CfA mirror TAP, incl. full reference lists of SN 2015bi and VV 839; 15 arcsec cone)
    - NED (name lookups, 15 arcsec cone)
    - Transient Name Server object page
    - Skydex merged findings; live parent page; scans of 197 open and 80 closed-unmerged PRs
    - GitHub code search and web search (7 aliases)
    - Rose et al. 2024 (VAST pilot) and Stroh et al. 2021 (VLASS epoch 1) radio-SN samples, read as text
  result: "In the searches that completed, no public radio measurement of SN 2015bi other than the parent finding, and no ASKAP value for it; the parent lists ASKAP data only for AT 2018cqh. Receipts, controls and coverage gaps in known_check_2026-12-15.json."
evidence:
  - label: Priority
    value: "Earliest identified public report of SN 2015bi's late radio emission: Jacob West-Roberts (@jwestrob), Skydex, 2026-12-14 (VLASS 2023 and 2025 detections at 1.41 mJy). The parent keeps priority for the rise and its interpretation; this follow-up adds data from a second telescope."
  - label: ASKAP detection at the SN position
    value: "RACS-mid2 cube 546857 (SB68897), 2024-12-05 01:44 UTC, 1367.49 MHz, beam 14.6 x 8.2 arcsec: 2.922 +/- 0.220 mJy (13.3 sigma, statistical) from a fixed-position beam fit at RA 218.06368 Dec +26.32540 (0.29 arcsec from the VLASS position; 2.935 mJy when centred on the VLASS position). Consistent with unresolved."
  - label: Two-component fit (radio position + host nucleus)
    value: "2.84 +/- 0.34 mJy at the radio position and 0.12 +/- 0.30 mJy at the NED host proxy, 3.65 arcsec from the VLASS position (amplitude correlation -0.79). A nucleus-only model leaves 0.44 mJy/beam residual rms against 0.10 for a source at the radio position."
  - label: Same-band contrast with 2021
    value: "RACS-mid (1.37 GHz; provisionally the 2021-01-01 image) catalogues no component within 15 arcsec; nominal 5-sigma depth 1.04 mJy (5 x median noise of 6 components within 10 arcmin). The 2024 flux is 2.8 times that depth, consistent with brightening; no 2021 forced photometry was done."
  - label: Two-point spectral index
    value: "-0.93 +/- 0.13 (statistical) with the parent's 1.41 mJy at 3 GHz; -0.95 +/- 0.13 statistical, using our own VLASS mean rounded to 1.38 mJy (the unrounded 1.376 mJy gives -0.959). Epochs 21.8 and 8.8 months apart; a 10 percent flux-scale error in one band moves it by 0.12 to 0.13."
  - label: Disclosed up front
    value: "Host nucleus (3.7 to 4.1 arcsec) and a second galaxy (5.4 arcsec) lie inside the ASKAP beam; sigma is statistical only; one measured post-rise ASKAP epoch; earlier ASKAP epochs are nominal catalogue depths, not forced photometry."
plot:
  mode: timeseries
  title: "SN 2015bi: VLASS 3 GHz (parent finding) and ASKAP 0.89 to 1.66 GHz (this follow-up)"
  x_label: "Year (decimal, UTC observation time; VLASS dates at 00:00 UTC)"
  y_label: Peak flux density (mJy/beam)
  invert_y: false
  x_min: 2017.0
  x_max: 2026.5
  y_min: 0.0
  y_max: 3.4
  annotations:
    - x: 2024.9264
      y: 3.25
      text: "ASKAP 1.37 GHz, 2.92 mJy (13 sigma)"
      align: center
  series:
    - label: "VLASS 3 GHz detections (J. West-Roberts, parent finding)"
      color: "#DB693B"
      style: points
      points:
        - [2023.1151, 1.41, 0.122]
        - [2025.6575, 1.41, 0.154]
    - label: "VLASS 3 GHz forced peaks below 5 sigma, not detections (J. West-Roberts, parent finding)"
      color: "#F0B49C"
      style: points
      points:
        - [2017.8630, 0.39, 0.124]
        - [2020.6858, 0.42, 0.141]
    - label: "ASKAP 1.37 GHz, RACS-mid2 forced photometry at the SN position (this follow-up)"
      color: "#1D4ED8"
      style: points
      points:
        - [2024.9264, 2.922, 0.220]
    - label: "ASKAP RACS-mid 1.37 GHz, no catalogued component: nominal 5-sigma depth (date provisional; this follow-up)"
      color: "#60A5FA"
      style: points
      points:
        - [2021.0026, 1.04]
    - label: "ASKAP RACS-low 0.89 GHz and RACS-high 1.66 GHz, no catalogued component: nominal 5-sigma depths (2022 dates provisional; this follow-up)"
      color: "#64748B"
      style: points
      points:
        - [2020.3323, 1.45]
        - [2022.0165, 1.08]
        - [2022.2322, 0.96]
reproduce:
  command: python3 -I findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/verify.py
  files:
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/verify.py
      label: Standard-library arithmetic checks of the headline numbers against the bundled tables (does not redo image fits or queries)
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/askap_measurements.csv
      label: ASKAP forced photometry of SN 2015bi (as recorded, unrounded)
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/parent_vlass_sn2015bi.csv
      label: The parent finding's VLASS values for SN 2015bi (J. West-Roberts), bundled with attribution
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/remeasure_2026-12-15.csv
      label: Same-image re-measurement of the ASKAP value (recorded vs re-measured, with methods and windows)
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/two_component_fit.csv
      label: Two-component fits (radio position plus host nucleus or neighbouring galaxy)
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/blank_position_null.csv
      label: Same fit at 22,374 blank positions in the same image
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/racs_catalogue_limits.csv
      label: RACS catalogue coverage and nominal 5-sigma depths, with date provenance
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/casda_images_covering_position.csv
      label: Saved CASDA ObsCore records of the images covering the position, and how each was used
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/vlass_ours_at_position.csv
      label: Our own VLASS values at the position, with the off-position 3x3-maximum test
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/positions.csv
      label: Radio, supernova, host-nucleus and neighbouring-galaxy positions
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/askap_forced.py
      label: ASKAP fixed-position beam fit, empirical noise and free-centroid fit (needs the CASDA cutout, numpy, scipy, astropy)
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/two_component_fit.py
      label: Two-component fit with translated-pair noise (needs the CASDA cutout, numpy, astropy)
    - path: findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/known_check_2026-12-15.json
      label: Prior-report search log (receipts, positive controls, PR metadata and coverage gaps)
  data_inputs: "CASDA cutout service: RACS-mid2 image cube 546857, Stokes I, 5 arcmin around RA 218.06368, Dec +26.32540 (md5 3bc8e1df84bf694dea670ba837f55e33, matching CASDA's checksum). CASDA TAP: AS110.racs_dr1_gaussians_galacticcut_v2021_08_v02, racs_mid_components_v01, racs_high_components_v01, racs_low2_v02. CASDA ObsCore records (query text not saved; the saved records are in casda_images_covering_position.csv)."
---

## Credit and priority

The earliest identified public report of SN 2015bi's late radio emission is the parent finding by **Jacob West-Roberts (@jwestrob)**, posted on Skydex on 2026-12-14 08:38 UTC. It found the emission in VLASS epochs 3.1 and 4.1 and framed the question this follow-up addresses (synchrotron from the shock reaching circumstellar gas, or a flat thermal knot in the host). Our own VLASS epoch-differencing search flagged the same source on 2026-12-14; we learned of the parent finding on 2026-12-15. Priority for the rise and its interpretation stays with the parent. What we add is a measurement from a second telescope.

SN 2015bi (ASASSN-15uy) was discovered by ASAS-SN (ATel 8491) and classified as Type IIb (ATel 8525 and the TNS classification report); spectra appear in Shivvers et al. 2019 and Xiang et al. 2026. The host redshift (z = 0.016014 for VV 839; 0.016000 for the supernova) is from NED. The VLASS values used here are the parent's, measured from NRAO's VLASS Quick Look images via CADC.

## Caveats (read first)

- **Attribution is a candidate, not established.** The ASKAP beam (14.6 × 8.2 arcsec, position angle 2.9°) contains the nucleus of VV 839 (about 3.65 to 4.10 arcsec from the radio position, mostly north, along the beam's long axis; the two positions we use are proxies: NED's preferred position comes from WISE, and our host-table coordinate is a query centre 0.99 arcsec from its GLADE+ match) and reaches the galaxy SDSS J143215.49+261927.0 (5.42 arcsec from the radio position, 5.20 arcsec from the parent's supernova position). The supernova is the candidate counterpart of the ASKAP flux, and shock–circumstellar interaction is a candidate interpretation. A variable nucleus, diffuse host emission, another transient in the host, or a background variable source cannot be excluded with one ASKAP epoch at this resolution.
- **What the two-component fit shows.** Fitting a beam at the radio position and a second beam at the nucleus (plus a constant) puts 2.84 ± 0.34 mJy at the radio position and 0.12 ± 0.30 mJy at the NED nucleus proxy; with our host-table proxy the split is 2.85 ± 0.30 and 0.11 ± 0.29 mJy. A model with a source only at the nucleus leaves 0.44 mJy/beam residual rms, against 0.10 mJy/beam for a source at the radio position. The fits disfavor a lone source at either proxy position; a host source displaced from those coordinates, or blended with the radio position, remains possible. The fits cannot separate the supernova from any other compact source within about an arcsecond of it, and the two amplitudes are strongly anti-correlated (−0.79).
- **Point-source assumption.** All ASKAP fluxes assume an unresolved source, so the fitted peak in mJy/beam equals the flux density in mJy. The fitted shape (free Gaussian 14.4 × 8.5 arcsec, against the 14.6 × 8.2 arcsec beam) is consistent with that. The fitted constant under the source is +0.099 mJy/beam in the target beam fit and +0.055 mJy/beam in the free Gaussian, against an annulus median of −0.007 mJy/beam, so faint diffuse host emission may be present.
- **Flux scale and image systematics.** The ±0.22 mJy error is statistical only: the scatter of the same fit at 300 source-free positions, so it includes correlated noise and confusion (it is 1.22 times the pixel rms). It does not include the ASKAP absolute flux-scale uncertainty, which we did not measure (no field-source ensemble check), or possible sidelobe, calibration or astrometric errors in this image, which we did not assess beyond the 5-arcmin cutout. The parent notes that VLASS Quick Look flux scales typically carry 10 to 15 percent systematics. A +10 (−10) percent scale error in one band moves the index by 0.121 (0.134); +15 (−15) percent moves it by 0.178 (0.207).
- **Per-epoch depth.** ASKAP 2024-12-05: pixel rms 0.18 mJy/beam, fit σ 0.22 mJy. The earlier ASKAP epochs are nominal catalogue depths, not forced photometry at the position. Each is 5 × the median local noise of the catalogued components within 10 arcmin (6 to 11 components), with "no component within 15 arcsec": RACS-low1 1.45, RACS-mid 1.04, RACS-high 1.08, RACS-low2 0.96 mJy. No completeness test was done. The VLASS values are the parent's.
- **Non-simultaneity.** The ASKAP epoch falls 21.8 months after VLASS 3.1 and 8.8 months before VLASS 4.1. The parent measured 1.41 mJy at both, but the 3 GHz flux on 2024-12-05 was not observed.

## Findings

- **ASKAP detects 2.92 mJy at the position of SN 2015bi.** In the RACS-mid2 image of 2024-12-05 (1367.49 MHz), a fixed-position restoring-beam fit at RA 218.06368, Dec +26.32540 gives **2.922 ± 0.220 mJy (13.3σ, statistical)**. That position is 0.29 arcsec from the VLASS radio position. Centred on the VLASS position, a separate fit on the same image gives 2.935 mJy. A free-centroid fit gives 2.944 mJy, 0.64 arcsec from the fit's target position. The VLASS position is 0.23 arcsec from the parent's supernova position, 0.45 arcsec from the SIMBAD position and 0.46 arcsec from the NED position.
- **In the same image, blank sky does not produce this.** The same fit at 22,374 blank positions 60–180 arcsec away (centres whose 29 × 29-pixel square, ±14 pixels, has no pixel above 4 times the scaled annulus MAD) has a robust scatter of 0.224 mJy and never reaches 5 times that (largest 3.3); the target gives 13.1. This is a local sample of overlapping, correlated positions in one image.
- **Same-band contrast with 2021.** RACS-mid (same 1.37 GHz band, field RACS_1436+28) catalogues no component within 15 arcsec, with a nominal 5σ depth of 1.04 mJy. Its assignment to the 2021-01-01 image is provisional (see Left out). The 2024 flux is 2.8 times that depth; the nominal difference is 1.88 mJy (1.66 mJy at 2024 flux − 1σ). This is consistent with brightening between 2021 and 2024, in line with the parent's VLASS rise. It is not a measured lower bound, which would need forced photometry on the 2021 image.
- **Two-point index.** Against the parent's 3 GHz value (1.41 mJy at both VLASS epochs bracketing the ASKAP date), α(1.37–3 GHz) = **−0.93 ± 0.13** (statistical only); with our own VLASS mean it is −0.95 ± 0.13 (statistical, using the mean rounded to 1.38 mJy; the unrounded 1.376 mJy gives −0.959). For comparison, a flat thermal (free–free) spectrum with α = −0.1 would give 1.53 ± 0.11 mJy at 1.37 GHz (1σ, statistical), 1.40 mJy below the ASKAP value. That is 5.7σ only if the 3 GHz flux was the same on the ASKAP date, both telescopes see the same emitting component, and the statistical errors are independent. VLASS, with its much finer resolution, could also resolve out diffuse flux that the 14.6 × 8.2 arcsec ASKAP beam includes, which would make the apparent index steeper than the true one.
- **Conditional benchmarks for a steady source.** Consider one steady, compact power-law source giving 2.92 mJy at 1.37 GHz, compared with the parent's two VLASS 3σ benchmarks (0.372 mJy in 2017 and 0.423 mJy in 2020). The 2017 and 2020 benchmarks are crossed at α ≈ −2.624 and −2.460, respectively. Steeper spectra predict lower 3 GHz fluxes. These are benchmarks, not limits: the parent's 2017 forced peak itself (0.39 mJy, 3.1σ) exceeds 3σ.

| Epoch (UTC) | Telescope, band | Value (mJy) | Source of value |
|---|---|---:|---|
| 2017-11-12 | VLASS 3 GHz | 0.39 ± 0.124 forced peak (3.1σ), not a detection | parent |
| 2020-05-01 | ASKAP RACS-low1, 0.89 GHz | no component; nominal 5σ depth 1.45 | this follow-up |
| 2020-09-08 | VLASS 3 GHz | 0.42 ± 0.141 forced peak (3.0σ), not a detection | parent |
| 2021-01-01 (provisional) | ASKAP RACS-mid, 1.37 GHz | no component; nominal 5σ depth 1.04 | this follow-up |
| 2022-01-07 (provisional) | ASKAP RACS-high, 1.66 GHz | no component; nominal 5σ depth 1.08 | this follow-up |
| 2022-03-26 (provisional) | ASKAP RACS-low2, 0.89 GHz | no component; nominal 5σ depth 0.96 | this follow-up |
| 2023-02-12 | VLASS 3 GHz | 1.41 ± 0.122 | parent |
| **2024-12-05** | **ASKAP RACS-mid2, 1.37 GHz** | **2.922 ± 0.220** | **this follow-up** |
| 2025-08-29 | VLASS 3 GHz | 1.41 ± 0.154 | parent |

### Same-image re-measurement (2026-12-15)

The cutout's md5 matches CASDA's checksum. We re-ran the original estimator and added six further estimates on the same image with separate astropy code (methods and windows in `remeasure_2026-12-15.csv`):

| Quantity | Recorded | Re-measured |
|---|---:|---:|
| Fixed-position beam fit at the target position (mJy) | 2.922 ± 0.220 | 2.922 ± 0.221 (rerun) |
| Free-centroid fit (mJy) | 2.944 | 2.944 (rerun) |
| Beam fit at the VLASS position / at the parent's SN position (mJy) | — | 2.935 / 2.928 |
| Pixel nearest the VLASS position / bilinear / brightest within 4.1 arcsec (mJy/beam) | — | 2.933 / 2.900 / 2.945 |
| Free 2D Gaussian peak, ±22 arcsec window (mJy/beam); size (arcsec) | — | 2.994; 14.4 × 8.5 |
| Local pixel rms, MAD / 3σ-clipped (mJy/beam) | 0.179 | 0.179 / 0.173 |

The eight same-image estimates (2.900 to 2.994 mJy) are within 0.33σ of 2.922 mJy (σ = 0.220 mJy). They are correlated estimates from one image, not independent measurements.

## Measured and inferred

**Measured:**
- the ASKAP flux density, its statistical error and the centroid;
- the two-component and blank-position fits;
- the RACS catalogue depths;
- the CASDA ObsCore observation times.

**Inferred** (assumptions stated):

- **Spectral luminosity.** At 1.37 GHz: (1.66–1.71) × 10^28 erg s⁻¹ Hz⁻¹ for an adopted luminosity-distance bracket of 69–70 Mpc (z = 0.016, NED; the parent uses 70 Mpc). This assumes isotropic emission, all the flux from the supernova and no K correction; the statistical uncertainty is a further 7.5 percent.
- **Earlier epochs.** These extrapolations assume a single power law with α = −0.955 ± 0.13 (statistical; from our VLASS mean rounded to 1.38 mJy at 3 GHz) and the December 2024 brightness. On those assumptions the source would have been 2.43 ± 0.14 mJy at 1.66 GHz on 2022-01-07 (nominal depth 1.08) and 4.42 ± 0.54 mJy at 0.89 GHz on 2022-03-26 (nominal depth 0.96). The 1σ statistical ranges propagate the ASKAP and VLASS errors jointly (the index reuses the ASKAP flux), assuming independent band errors and one steady common component. The predictions exceed the estimated depths. This disfavors a steady single power law if catalogue recovery was reliable at this position; local sensitivity, blending, completeness and the provisional epoch matching are not verified. Several cases would fit a real deficit:
  - a later or gradual rise;
  - variability;
  - synchrotron self-absorption or external free–free absorption at low frequency;
  - spectral curvature.
  The data do not choose between them.

## Stress test (one matched-epoch observation)

**The observation.** Measure SN 2015bi at 1.37 GHz and 3 GHz in one VLA session (L and S band). Either image both bands with a matched beam that resolves the host offset along its direction (3.65 arcsec from the VLASS position to the NED host proxy; 3.88 arcsec from the parent's SN position) (at 1.37 GHz this needs baselines of roughly 11–12 km or longer; B configuration alone does not guarantee it), or fit the host and the supernova jointly in each band and propagate their covariance into the index.

**Precision.** Assume 0.05 mJy rms per band and 5 percent flux calibration per band, treated as independent log-scale errors of ln(1.05) in each band:
- statistical index error about 0.050 at fluxes near 2.9 and 1.4 mJy, and 0.062 at 1.5 and 1.4 mJy;
- calibration term 0.088;
- total σα about 0.101 and 0.108 respectively.

**Decision rule (3σ), limited to the pure models,** using the measured total σα (statistical plus calibration, including any covariance between bands or with a host component):
- **Flat thermal knot** (α = −0.1, steady; the parent's alternative): rejected if α < −0.1 − 3σα (about −0.40 to −0.42 for the σα above).
- **Optically thin synchrotron** (α ≤ −0.5, as expected for the shock reaching circumstellar gas): rejected if α > −0.5 + 3σα (about −0.20 to −0.18).
- **In between:** inconclusive (mixed emission, absorption or spectral curvature).

Our non-simultaneous estimate, −0.93 ± 0.13, sits on the synchrotron side.

**A cheaper archival check.** Four RACS-low3 images at 943.5 MHz from 2024-01-02 and 2024-01-09/10 cover the position but were not measured. With α = −0.955 and the December 2024 brightness, they would show 4.16 ± 0.48 mJy (1σ, same propagation). A deficit should be interpreted only from a significant measurement with resolution and calibration comparable to the 2024 image; even then any of the reasons listed above could explain it.

## Controls

- **Image null (ASKAP).** The blank-position test in the same image is described under Findings: 0 of 22,374 blank fits reach 5 times the blank scatter (a local, correlated sample selected with the 29 × 29-pixel bright-pixel veto).
- **Off-position test (our VLASS stamps).** The fraction of off-position 3×3 maxima at or above the central 3×3 maximum is 0.2233, 0.0491, 0.0000 and 0.0000 in epochs 1.1, 2.1, 3.1 and 4.1. The windows overlap, and zero exceedances do not guarantee against false alarms.
- **No blind ASKAP benchmark.** No blind recovery of a known source through this ASKAP measurement code is documented here. The controls below test the search paths, not the photometry.
- **Search paths (2026-12-15).** Positive controls returned hits on these paths:
  - ADS (SN 2014C + radio 169; AT2018hyz + radio 81);
  - arXiv (SN 2014C 24);
  - OpenAlex (215);
  - Zenodo (3);
  - SIMBAD (181 references for SN 2014C);
  - NED and the TNS object page (SN 2014C resolves);
  - web search (SN 2014C radio papers returned).
- **GitHub control error.** The GitHub code-search control (AT2018hyz) failed with HTTP 403 (rate limit) in the first pass and returned 20 hits on one retry. All counts are in `known_check_2026-12-15.json`.
- **Our first search (2026-12-14).** It used NASA ADS full text, TNS, SIMBAD and published samples but did not include Skydex. Its ADS positive controls returned 169 (SN 2014C + radio), 81 (AT2018hyz + radio) and 30 (J190132.9+145808) hits.

## Left out

- **RACS-low3 (943.5 MHz, 2024-01; one image flagged UNCERTAIN by CASDA).** Not measured; we did not request those cutouts.
- **No forced photometry on the earlier ASKAP images.** None was done on the RACS-low1, RACS-mid, RACS-high or RACS-low2 images; we quote catalogue depths only.
- **RACS-low1 provenance.** Its image is not among our saved ObsCore records; its date and scheduling block (2020-05-01, SB13677) come from the catalogue's epoch query.
- **Provisional dates.** The RACS-mid, RACS-high and RACS-low2 dates are provisional; no direct catalogue-to-image link was saved. For RACS-high and RACS-low2, each catalogue field matches the only saved ObsCore image of that field and band. For RACS-mid, two saved images match RACS_1436+28 at 1367.49 MHz (SB20662, 2021-01-01, and SB68897, 2024-12-05); we assign the catalogue to the earlier image after excluding the known RACS-mid2 epoch.
- **Superseded internal test.** An earlier internal comparison of the RACS-low1, RACS-mid, RACS-high and RACS-low2 depths with VLASS under α = −0.7 (with assumed dates for RACS-mid, RACS-high and RACS-low2) is superseded by the extrapolations above.
- **Search-stage versus stamp fluxes.** Our VLASS epoch-differencing event record supplies the radio position; its search-stage fluxes (for example 1.280 mJy/beam in epoch 3.1) are not used. Our comparison fluxes come from separate stamp photometry at that position (1.375 mJy/beam in epoch 3.1).
- **Missing ASKAP checks.** Only one measured post-rise ASKAP epoch (the four January 2024 images are unmeasured), no Stokes V check, no artefact check of the full RACS-mid2 tile (the brightest pixel in the 5-arcmin cutout is 7.66 mJy/beam), and no field-source flux-scale check.
- **VLASS.** We did not check the full VLASS tiles for artefacts; the VLASS values are the parent's.
- **Earlier archive checks not used as evidence.** Our earlier notes record no NVSS, FIRST or AllWISE source at the position, but those queries were not logged.
- **LoTSS (144 MHz).** Our earlier notes record a 6-arcsec non-detection and a weak excess in the 20-arcsec map attributed to the host. The output was not saved, so both are unverified and unused.
- **Host redshift.** An SDSS spectroscopy search within 3 arcsec of the host returned no usable spectrum; the query status was not verified. An automated GLADE+ photometric redshift (0.0188) was rejected in favour of NED z = 0.016014.
- **Our own VLASS values.** At the exact position: 1.375 ± 0.124 and 1.377 ± 0.155 mJy/beam in epochs 3.1 and 4.1, and 0.165 ± 0.125 and 0.177 ± 0.138 in epochs 1.1 and 2.1. They agree with the parent's within the errors at the late epochs; the plot and table use the parent's values.

## Known check (2026-12-15)

Conclusions are limited to the searches that completed. The gaps are listed at the end.

- **NASA ADS full text.**
  - "SN 2015bi" 2 hits, "SN2015bi" 2, "ASASSN-15uy" 3, "VV 839" 2 (TNS reports and ATels).
  - "Gaia16abm", "PGC 51942" and "2MASX J14321519+2619361": 0 each.
  - Every alias combined with radio terms: 0.
  - Coordinate tokens J143215* with 261931* or 261932*: 0.
- **arXiv, OpenAlex, Zenodo (all 7 aliases).**
  - arXiv: 0.
  - Zenodo: 0.
  - OpenAlex: only the discovery and classification notes and optical studies. All 56 "VV 839" titles were reviewed; 54 are unrelated texts.
- **SIMBAD.** SN 2015bi has 10 references and VV 839 has 22. No saved reference title identifies a radio report for this supernova; titles alone cannot establish the wavelengths every reference covers.
- **TNS and NED.** The TNS object page lists the supernova, its ASASSN-15uy alias and the Type IIb classification. NED resolves the supernova (z = 0.016) and the host VV 839 (z = 0.016014).
- **Published samples.** The VAST pilot late-time radio-supernova sample (Rose et al. 2024, arXiv 2410.01375) and the VLASS epoch-1 sample (Stroh et al. 2021, arXiv 2106.09737) do not mention SN 2015bi or VV 839.
- **Skydex.**
  - Merged findings: only the parent mentions SN 2015bi; the live parent page showed 0 follow-ups.
  - PR scans covered the changed findings Markdown files only. They matched the string "2015bi" (among other names) and adjacent ra_deg/dec_deg pairs within 10 arcsec of entries in our coordinate lists. Whether the supernova's coordinates were covered in those scans is unverified here, and the lists are not bundled.
  - 197 open PRs (650 files): no mention.
  - 80 closed, unmerged PRs (183 files): one mention, the parent finding file as changed in PR #1502. GitHub lists jwestrob as that PR's author; it is a closed credit-wording update.
- **GitHub code and web search (all 7 aliases).** Only catalogue entries (Open Supernova Catalog, a TNS list), ATel extractions, the ATel pages themselves and the Gaia alert page for Gaia16abm.
- **Not applicable.** VSX, Gaia DR4 NSS and ExoFOP do not apply to an extragalactic supernova.
- **Gaps.**
  - In arXiv, OpenAlex and Zenodo, only the bare RA token J143215 was searched as a coordinate. OpenAlex's 3 hits for it were not opened to check their declinations.
  - Negative results mean no match in these sources, as each service indexes them, on 2026-12-15. They do not establish that no radio data on SN 2015bi exist elsewhere.

## Reproduce

`python3 -I verify.py`, run in `findings/followups/vlass-late-time-tde-and-supernova-rebrightenings/code/askap-independent-sn2015bi/`, uses the standard library only.
- **What it does.** Recomputes the headline arithmetic from the bundled tables and checks it against the values quoted here: S/N, index, nominal depths and contrast, benchmarks, extrapolations, test precision, luminosity, re-measurement range, two-component and blank-position values, and offsets. It exits with status 1 if any check fails.
- **Parent values.** It uses a bundled copy of the parent's VLASS values. When run inside the full repository, it cross-checks that copy against the parent's own `lightcurves.csv`.
- **What it does not redo.** The image fits (`askap_forced.py` and `two_component_fit.py` need the CASDA cutout) and the queries. The CSV files summarise the catalogue and archive queries; `known_check_2026-12-15.json` is the prior-report search log.
