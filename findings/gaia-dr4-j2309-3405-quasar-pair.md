---
id: gaia-dr4-j2309-3405-quasar-pair
name: "DR4Gaia230936.743-340523.55 (J2309-3405)"
short_description: "Two quasars 3.6 arcseconds apart: a binary quasar or a gravitational lens, with no lens galaxy seen"
claim: "J2309-3405 is a 3.61-arcsec pair of Gaia DR4 quasars (QSOC z = 1.763 and 1.863; 2dFGRS z = 1.75 from a fibre 0.43 arcsec from the midpoint) with proper motions and parallaxes consistent with zero, and no deflector to r > 24.15 (5 sigma) in Legacy Surveys DR10 South. It remains a candidate binary quasar or wide-separation lens pending separate spectra of both images; its Gaia DR4 per-transit light curves are anti-correlated (r = -0.45), unlike four known lenses (r = +0.28 to +0.91), which disfavours a simple lens unless flux exchange or microlensing dominates."
claim_type: "independent assessment"
status: candidate
kind: quasar-pair
uat:
  - Double quasars
  - Strong gravitational lensing
  - Quasars
moving: false

discoverer: "bingbangboom-lab (@bingbangboom-lab)"
github: [bingbangboom-lab]
discovered_date: "2026-12-10"

viewer: data-plot

images:
  cutout: findings/assets/gaia-dr4-j2309-3405-quasar-pair/cutout.webp
  cutout_label: "Legacy Surveys DR10 South (g, r, z; 16.8″ × 16.8″, N up, E left)"
  crosshair: true
  fov_arcsec: 16.8
  scale_label: "A (upper left) and B (lower right), 3.61″ apart"

coords:
  ra_deg: 347.402548
  dec_deg: -34.090093
  epoch_mjd: null

identifiers:
  - "DR4Gaia230936.743-340523.55"
  - "J2309-3405"
  - "Gaia DR4 6556117700165252224"
  - "Gaia DR4 6556117700166085120"
  - "TGS487Z342"
  - "WISEA J230936.69-340524.2"
  - "[VV2006] J230936.7-340524"

summary_rows:
  - label: Separation
    value: "3.614″"
  - label: Gaia G (A / B)
    value: "19.61 / 19.98"
    dim: "gaia_source mean G (GravLens component G: 19.61 / 19.92)"
  - label: Gaia QSOC z (A / B)
    value: "1.763 / 1.863"
  - label: 2dFGRS z
    value: "1.75"
    dim: "fibre 0.43″ from midpoint; not assigned to A or B"
  - label: Deflector limit
    value: "r > 24.15"
    dim: "5σ point source, DR10 South residual"
  - label: Light-curve correlation
    value: "r = −0.45"
    dim: "64 paired Gaia transits; known lenses +0.28 to +0.91"
  - label: Chance pairs expected
    value: "~0.98"
    dim: "3.5–4.0″, |Δz| < 0.11, whole |b| > 20° sky"

viewer_data:
  plot:
    mode: timeseries
    title: "Gaia DR4 per-transit G light curves (grav_lens_observation)"
    x_label: "Gaia DR4 epoch (BJD − 2455197.5, d)"
    y_label: "Gaia G (mag)"
    invert_y: true
    series:
      - label: "Component A (6556117700165252224)"
        points:
          - [1779.80588, 19.370949, 0.0322]
          - [1807.29278, 19.349815, 0.0276]
          - [1807.36678, 19.364098, 0.0288]
          - [1949.12059, 19.324068, 0.0260]
          - [1976.11489, 19.25027, 0.0241]
          - [2003.61094, 19.24805, 0.0258]
          - [2182.33864, 19.331423, 0.0277]
          - [2182.41265, 19.317139, 0.0271]
          - [2324.99260, 19.38789, 0.0315]
          - [2356.65652, 19.488731, 0.0373]
          - [2356.73053, 19.42419, 0.0263]
          - [2379.23349, 19.445036, 0.0247]
          - [2379.40965, 19.432669, 0.0277]
          - [2506.65528, 19.608664, 0.0258]
          - [2506.72928, 19.682266, 0.0929]
          - [2538.45703, 19.644762, 0.0247]
          - [2557.13330, 19.664904, 0.0284]
          - [2557.20731, 19.668259, 0.0349]
          - [2651.54818, 19.682796, 0.0376]
          - [2651.62219, 19.66343, 0.0342]
          - [2662.05399, 19.695988, 0.0264]
          - [2662.12801, 19.667282, 0.0305]
          - [2701.02465, 19.682398, 0.0292]
          - [2701.09866, 19.689262, 0.0567]
          - [2738.50739, 19.592335, 0.0322]
          - [2738.75755, 19.655632, 0.0279]
          - [2738.83156, 19.670738, 0.0286]
          - [2753.51398, 19.66891, 0.0332]
          - [2753.58799, 19.66161, 0.0276]
          - [2753.76414, 19.671097, 0.0278]
          - [2834.27967, 19.729353, 0.0278]
          - [2834.35367, 19.71201, 0.0406]
          - [2834.52981, 19.739721, 0.0333]
          - [2834.60381, 19.703035, 0.0309]
          - [2834.77995, 19.73007, 0.0288]
          - [2834.85395, 19.700918, 0.0343]
          - [2835.10408, 19.715633, 0.0284]
          - [2842.35763, 19.707542, 0.0260]
          - [2842.53377, 19.697042, 0.0307]
          - [2842.60777, 19.7111, 0.0323]
          - [2842.78391, 19.747587, 0.0320]
          - [2842.85791, 19.733728, 0.0287]
          - [2882.51024, 19.747145, 0.0326]
          - [2882.58425, 19.729574, 0.0310]
          - [2917.80288, 19.681093, 0.0331]
          - [2930.98305, 19.696892, 0.0339]
          - [2931.05705, 19.696335, 0.0317]
          - [3025.16421, 19.669182, 0.0296]
          - [3025.34038, 19.689915, 0.0507]
          - [3042.34491, 19.662943, 0.0268]
          - [3042.41893, 19.66742, 0.0270]
          - [3077.32386, 19.557722, 0.0254]
          - [3077.39787, 19.502806, 0.0290]
          - [3206.82454, 19.55801, 0.0263]
          - [3206.89854, 19.580751, 0.0243]
          - [3225.65124, 19.581463, 0.0252]
          - [3225.82738, 19.621218, 0.0355]
          - [3258.13150, 19.569143, 0.0536]
          - [3298.34272, 19.5711, 0.0280]
          - [3298.59289, 19.588066, 0.0349]
          - [3298.76905, 19.60679, 0.0247]
          - [3298.84305, 19.552872, 0.0304]
          - [3302.77158, 19.654728, 0.0270]
          - [3302.84559, 19.585161, 0.0436]
          - [3303.02175, 19.61976, 0.0248]
          - [3303.09576, 19.604767, 0.0424]
          - [3399.95922, 19.5916, 0.0324]
          - [3422.20942, 19.616365, 0.0370]
          - [3453.62320, 19.64607, 0.0252]
          - [3453.69721, 19.570223, 0.0400]
          - [3586.94757, 19.640024, 0.0316]
          - [3587.02157, 19.673706, 0.0265]
          - [3608.72702, 19.660858, 0.0259]
          - [3608.80102, 19.648586, 0.0603]
          - [3638.27873, 19.618574, 0.0282]
      - label: "Component B (6556117700166085120)"
        points:
          - [2003.43478, 20.39862, 0.0371]
          - [2003.61094, 20.436203, 0.0571]
          - [2182.33864, 19.951307, 0.0333]
          - [2182.41265, 20.04761, 0.0444]
          - [2324.99260, 19.991325, 0.0478]
          - [2356.73053, 20.001291, 0.0303]
          - [2379.23349, 20.043226, 0.0336]
          - [2379.40965, 19.984062, 0.0384]
          - [2506.72928, 19.958826, 0.0472]
          - [2538.45703, 19.867836, 0.0279]
          - [2557.13330, 19.860323, 0.0302]
          - [2557.20731, 19.837187, 0.0310]
          - [2651.54818, 19.889303, 0.0365]
          - [2651.62219, 19.94859, 0.0554]
          - [2662.05400, 19.894167, 0.0306]
          - [2662.12801, 19.760199, 0.2495]
          - [2701.09866, 19.929, 0.0540]
          - [2738.50739, 19.959457, 0.0456]
          - [2738.58140, 19.963127, 0.0592]
          - [2738.75755, 19.948732, 0.0301]
          - [2738.83156, 19.959948, 0.0304]
          - [2753.51398, 19.86301, 0.0354]
          - [2753.58799, 19.877789, 0.0440]
          - [2753.76414, 19.920576, 0.0355]
          - [2834.27966, 19.835688, 0.0416]
          - [2834.35366, 19.853601, 0.0351]
          - [2834.52980, 19.79507, 0.0543]
          - [2834.77994, 19.845745, 0.0352]
          - [2834.85394, 19.847137, 0.0298]
          - [2835.10408, 19.876844, 0.0253]
          - [2842.35763, 19.852343, 0.0304]
          - [2842.53377, 19.843706, 0.0307]
          - [2842.60777, 19.921501, 0.0357]
          - [2842.78391, 19.798212, 0.0306]
          - [2842.85791, 19.891043, 0.0628]
          - [2882.51024, 19.903786, 0.0333]
          - [2882.58424, 19.881819, 0.0332]
          - [2917.80288, 19.860897, 0.0368]
          - [2930.98305, 19.820372, 0.0405]
          - [2931.05705, 19.833487, 0.0322]
          - [3025.16421, 19.776896, 0.0377]
          - [3025.34039, 19.68079, 0.0319]
          - [3042.34492, 19.7054, 0.0256]
          - [3042.41893, 19.69573, 0.0273]
          - [3077.32387, 19.7257, 0.0339]
          - [3077.39788, 19.759668, 0.0443]
          - [3206.82453, 19.796091, 0.0274]
          - [3206.89853, 19.77542, 0.0315]
          - [3225.65123, 19.811148, 0.0273]
          - [3225.82737, 19.780746, 0.0358]
          - [3258.13150, 19.833345, 0.0368]
          - [3298.34272, 19.963564, 0.0327]
          - [3298.51888, 19.94954, 0.0301]
          - [3298.59289, 19.945913, 0.0535]
          - [3298.76905, 19.945818, 0.0347]
          - [3298.84305, 19.875809, 0.0523]
          - [3302.77158, 19.963886, 0.0404]
          - [3302.84559, 19.932327, 0.0484]
          - [3303.02175, 19.948088, 0.0302]
          - [3303.09576, 19.928753, 0.0377]
          - [3399.95922, 20.152199, 0.0411]
          - [3422.20942, 20.017904, 0.0633]
          - [3453.69721, 20.08746, 0.0608]
          - [3587.02156, 20.116306, 0.0376]
          - [3608.72702, 20.131195, 0.0376]
          - [3608.80102, 20.222271, 0.0554]
          - [3638.27873, 20.143646, 0.0361]

reproduce:
  command: "python3 findings/code/gaia-dr4-j2309-3405-quasar-pair/analyze.py"
  files:
    - path: findings/code/gaia-dr4-j2309-3405-quasar-pair/analyze.py
      label: Recomputes every number in this entry (geometry, WISE colours, light-curve statistics, controls, limits)
    - path: findings/code/gaia-dr4-j2309-3405-quasar-pair/measurements.json
      label: Catalogue values, spectroscopy metadata, control and benchmark inputs
    - path: findings/code/gaia-dr4-j2309-3405-quasar-pair/lightcurve.csv
      label: Gaia DR4 grav_lens_observation per-transit G photometry of A and B (143 rows)
  repo: null
  data_inputs: "ESA Gaia DR4 TAP (gaiadr4.gaia_source, qso_candidates, grav_lens_component, grav_lens_combination, grav_lens_observation; lens_source_id 6556117700165252224); Legacy Surveys DR10 South image/model/residual cutouts and ls_dr10.tractor; AllWISE; 2dFGRS spectrum 056829 and GAMA spectrum G23_Y7_105_234"

credit:
  observed_by: "ESA Gaia (Gaia DR4, DPAC); DESI Legacy Imaging Surveys DR10 South (DECam); WISE/NEOWISE (AllWISE, unWISE); 2dF Galaxy Redshift Survey and GAMA (Anglo-Australian Telescope)"
  measured_by: "bingbangboom-lab, with AI agents carrying out the analysis under the author's direction"
  found_by: "bingbangboom-lab (independent multi-pool selection from Gaia DR4, 2026-12-10); the two-component multiplet was first listed by Gaia DPAC in gaiadr4.grav_lens_combination"

data:
  survey: "Gaia DR4 GravLens + Legacy Surveys DR10 South + AllWISE + 2dFGRS/GAMA"
  release: "Gaia DR4 (2026-12-02); Legacy Surveys DR10; AllWISE; 2dFGRS final release; GAMA DR4"
  usage_rules: "All public archive data; cutout rendered from a public Legacy Surveys DR10 FITS cutout. Credit ESA/Gaia/DPAC, the Legacy Surveys, WISE, 2dFGRS and GAMA."

known_check:
  date: "2026-12-17"
  sources:
    - "SIMBAD, NED, VizieR 15″ cones: Milliquas v8, Gaia DR3 QSO candidates, GraL II/III/VI/X (Ducourant+18, Delchambre+19, Stern+21, Ducourant+26), Lemon+23, Inada+12, Huang+21, O'Donnell+22, Eftekharzadeh+17, Hennawi+06/+10, Myers+08"
    - "Gaia DR4 grav_lens_combination / grav_lens_component (DPAC) and arXiv:2612.05683 (Galluccio et al.)"
    - "OpenAlex, Zenodo and arXiv by name, coordinates and Gaia IDs; arXiv lens/quasar-pair full text 2026-12-11 to 2026-12-17"
    - "Skydex entries (skydex.org/llms.txt, 2026-12-17), incl. gaia-dr4-light-curves-lensed-quasars-vs-look-alike-pairs and gaia-dr4-grav-lens-nine-new-quasar-time-delays"
    - "AAVSO VSX, TNS, NASA Exoplanet Archive, ExoFOP; MAST (no HST/JWST/Roman imaging); Euclid Q1/DR1, eRASS1, 4XMM-DR13, Chandra CSC 2.1 (all out of footprint); ROSAT 2RXS, NVSS, VLASS, RACS-low (covered, no match)"
  result: "No lens or binary-quasar classification found. The pair appears only as a two-component multiplet in DPAC's grav_lens_combination table, as a single QSO (z = 1.75) in 2dFGRS/SIMBAD, as a single galaxy-typed source with z = 1.750 in NED (WISEA J230936.69-340524.2). Unresolved: the pair-level Plens values of arXiv:2612.05683 Table 3 are not yet public (CDS link a placeholder), and five requested VizieR catalogue IDs (J/MNRAS/483/4242, J/MNRAS/494/3491, J/ApJS/268/7, J/ApJ/947/40, J/MNRAS/523/4413) returned CATALOG_NOT_FOUND; Euclid Q1/DR1, eRASS1, 4XMM-DR13, and Chandra CSC 2.1 have no coverage at this position."

reported_to: "not yet"
---

## Plain-language summary
Two quasars sit 3.6 arcseconds apart on the sky with nearly the same redshift. They could be two images of one quasar bent by an unseen galaxy (a gravitational lens), or two genuinely separate quasars in a rare close pair. The data so far favour neither strongly, and spectra of each image will decide.

## Introduction
Gaia DR4 lists about 1.25 million multi-component systems in its GravLens tables (Galluccio et al., arXiv:2612.05683). Gaia DPAC already lists this pair as a two-component multiplet, `DR4Gaia230936.743-340523.55`. What this entry adds is an independent selection and vetting of it as a lens or binary-quasar candidate.

## Methods
I selected the pair from Gaia DR4 with cuts that recover 83 of 141 (59%) known lenses resolved by Gaia GravLens at 0.45–4.5″ and |b| ≥ 20°, then checked Gaia astrometry, QSOC redshifts, Legacy Surveys DR10 South Tractor residuals, AllWISE/Tractor W1−W2, and archival spectra. After selection I added three tests: zero-lag and lagged (DCF) correlation of the 64 paired Gaia per-transit G measurements, run the same way on four known lensed doubles; a flux-exchange test comparing the scatter of A, B and A+B; and a chance-alignment estimate from 40 random Gaia quasar cones.

## Results
The images are 3.614″ apart, with G = 19.61 and 19.98, QSOC z = 1.763 and 1.863, P(quasar) > 0.99999, and proper motions and parallaxes consistent with zero (at most 1.41σ per coordinate). The Tractor W1−W2 colours are 1.088 and 1.008 Vega (0.448 and 0.368 AB), above the 0.8 AGN cut, although WISE blends the pair. A 2dFGRS fibre 0.43″ from the midpoint gives z = 1.75 (QSO, quality 4), but it cannot apportion light between A and B. No deflector is detected to r > 24.15 (5σ). The light curves are anti-correlated (r = −0.45, p = 1.6 × 10⁻⁴; yearly r = −0.44), and the DCF peaks at only 0.07. The four known lenses give r = +0.28 to +0.91 and DCF peaks of 0.74 to 1.22. The fractional intrinsic scatter of A+B (0.052) is half that of A or B (0.103 each).

## Discussion
The halved A+B scatter suggests that Gaia's per-transit deblending trades flux between the images, so the anti-correlation may be instrumental. Even so, these light curves show none of the correlated variability the control lenses show. This agrees with V. Mathur's Skydex calibration (gaia-dr4-light-curves-lensed-quasars-vs-look-alike-pairs), in which anti-correlated pairs disfavour lensing, although that sample stops at 3″. A lens with this splitting would need σ_v ≈ 280–400 km/s, a massive galaxy that the r-band limit argues against unless it lies at high redshift (an inference, not a measurement). About one unrelated quasar pair with |Δz| < 0.11 at this separation is expected over the |b| > 20° sky, so a chance projection is not excluded. Neither the Δz = 0.10 from blended BP/RP spectra nor the 2dFGRS redshift fixes the separate redshifts. The decisive test is a long-slit spectrum through both images, which would compare their redshifts and line profiles. This sweep's other candidate, J1339+6208, turned out to be a published binary quasar (Eftekharzadeh et al. 2017) and is not submitted.
