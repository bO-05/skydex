---
id: tic-343247662-white-dwarf-eclipse-candidate
name: "TIC 343247662 (Gaia DR3 5822665516561099008)"
short_description: "All five TESS sectors and ATLAS show dips every 3.17 h near the white dwarf TIC 343247662, but the host is uncertain."
claim: "All five TESS sectors and ATLAS show dips every 3.17 h near the white dwarf TIC 343247662, but the host is uncertain."
claim_type: new discovery
status: candidate
kind: white-dwarf-eclipse-candidate
moving: false

discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-13"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: dss2
  blink_surveys: ["dss2", "unwise"]
  scale_label: '60" field; the known wide M-dwarf companion is 25.3" away, just east of due south'
  figure: null
  figure_caption: null

coords:
  ra_deg: 240.865616
  dec_deg: -65.864097
  epoch_mjd: null

identifiers:
  - "TIC 343247662"
  - "Gaia DR3 5822665516561099008"
  - "Gaia DR2 5822665516561099008"
  - "VHS J160327.76-655150.6"

summary_rows:
  - label: Period (TESS)
    value: "P = 0.1320661355 d (3.169587 h)"
    dim: "+- 0.0000000045 d. T0 = BJD_TDB 2460975.319594 +- 0.0000107 d (0.92 s)"
  - label: TESS dip
    value: "PDCSAP trapezoid fit depth 0.72, T14 3.3 min"
    dim: "No global fit errors. Sector fits 0.65-0.88. SAP 2.4-3.0% using 20 s in S101/S103. S103 at 120 s reaches 3.17%."
  - label: Also seen by ATLAS
    value: "c depth 0.371 ± 0.025 (9 core samples), o 0.306 ± 0.055 (17)"
    dim: "Approximate jackknife errors at fixed baselines. With the TESS ephemeris and 0.99 min core half-width, c 0/499 and o 2/500 nonempty NumPy phase trials reach these depths."
  - label: VISTA VHS DR5 Ks
    value: "No significant Ks excess. Extra light at the WD distance has M_Ks >= 12.7-13.0"
    dim: "Single-DA fits at 121.4 ± 0.7 pc. Limits use only linearized photometric errors at 3 sigma. Disfavours the M5.5 and M8 examples."
  - label: Known wide pair
    value: "Gaia DR3 5822665452155660160 at 25.3 arcsec"
    dim: "Listed by El-Badry & Rix (2018); about 3,070 au projected"
  - label: Host test
    value: "Resolved imaging in and out of eclipse"
    dim: "Spectroscopy can separately test for orbital motion of the white dwarf."

viewer_data:
  export_pill: "All five TESS sectors and ATLAS show dips every 3.17 h near the white dwarf TIC 343247662, but the host is uncertain."
  plot:
    mode: scatter
    title: "TIC 343247662: ATLAS 2022-2026 forced photometry at the fixed TESS period, epoch and window"
    x_label: "Minutes from predicted mid-eclipse (TESS ephemeris)"
    y_label: "Relative flux (bars show formal survey errors)"
    x_min: -12
    x_max: 12
    y_min: 0.2
    y_max: 1.5
    y_ref: 1.0
    highlight_x: [-1.65, 1.65]
    legend_pos: bottom-right
    annotations:
      - x: 0.0
        y: 0.28
        text: "Shaded: TESS fitted T14 = 3.3 min"
        align: center
    series:
      - label: "ATLAS c (68 points, formal errors)"
        color: "#0e7490"
        style: points
        points:
          - [-11.933, 0.987, 0.017]
          - [-11.333, 1.062, 0.033]
          - [-11.312, 1.014, 0.021]
          - [-11.202, 1.028, 0.015]
          - [-10.673, 0.922, 0.019]
          - [-10.568, 1.058, 0.019]
          - [-10.105, 1.073, 0.018]
          - [-9.236, 0.984, 0.016]
          - [-8.645, 0.936, 0.022]
          - [-8.511, 0.910, 0.021]
          - [-8.336, 1.058, 0.019]
          - [-7.984, 1.069, 0.018]
          - [-7.847, 0.991, 0.018]
          - [-7.686, 1.028, 0.016]
          - [-7.094, 1.010, 0.017]
          - [-7.084, 1.054, 0.017]
          - [-6.148, 0.935, 0.016]
          - [-5.955, 1.036, 0.015]
          - [-5.930, 1.031, 0.015]
          - [-5.688, 1.093, 0.024]
          - [-5.277, 1.074, 0.020]
          - [-5.277, 0.959, 0.026]
          - [-5.014, 1.041, 0.016]
          - [-4.426, 0.969, 0.020]
          - [-4.053, 1.038, 0.025]
          - [-3.801, 0.983, 0.018]
          - [-3.799, 1.077, 0.016]
          - [-3.289, 1.001, 0.019]
          - [-2.649, 1.012, 0.016]
          - [-2.126, 0.866, 0.021]
          - [-1.431, 0.861, 0.017]
          - [-1.420, 0.889, 0.019]
          - [-1.310, 0.776, 0.016]
          - [-1.001, 0.631, 0.021]
          - [-0.956, 0.687, 0.016]
          - [-0.951, 0.599, 0.024]
          - [-0.757, 0.511, 0.042]
          - [-0.688, 0.543, 0.021]
          - [-0.617, 0.571, 0.018]
          - [-0.614, 0.570, 0.015]
          - [0.358, 0.620, 0.015]
          - [0.524, 0.675, 0.016]
          - [0.567, 0.863, 0.025]
          - [1.104, 0.994, 0.018]
          - [1.292, 1.017, 0.018]
          - [1.498, 1.030, 0.017]
          - [2.597, 0.921, 0.022]
          - [3.259, 0.823, 0.030]
          - [3.357, 1.047, 0.017]
          - [3.470, 0.975, 0.016]
          - [4.268, 0.836, 0.030]
          - [4.964, 0.981, 0.020]
          - [5.061, 0.973, 0.020]
          - [5.761, 1.043, 0.017]
          - [5.883, 0.885, 0.018]
          - [6.450, 1.123, 0.022]
          - [6.821, 1.039, 0.029]
          - [7.247, 0.963, 0.017]
          - [7.310, 1.030, 0.019]
          - [8.139, 0.963, 0.017]
          - [8.401, 0.909, 0.017]
          - [9.243, 1.072, 0.030]
          - [9.344, 0.936, 0.020]
          - [9.784, 1.045, 0.018]
          - [9.957, 1.060, 0.017]
          - [10.449, 0.887, 0.021]
          - [10.864, 1.078, 0.016]
          - [11.411, 0.915, 0.022]
      - label: "ATLAS o (210 points, formal errors)"
        color: "#c2410c"
        style: points
        points:
          - [-11.985, 0.938, 0.046]
          - [-11.859, 1.021, 0.025]
          - [-11.843, 0.974, 0.026]
          - [-11.761, 1.146, 0.030]
          - [-11.600, 0.938, 0.025]
          - [-11.513, 0.982, 0.032]
          - [-11.317, 1.067, 0.028]
          - [-10.984, 1.040, 0.051]
          - [-10.588, 1.017, 0.023]
          - [-10.561, 0.983, 0.033]
          - [-10.509, 0.956, 0.048]
          - [-10.468, 0.926, 0.038]
          - [-10.447, 1.121, 0.028]
          - [-10.366, 0.880, 0.026]
          - [-10.261, 0.973, 0.030]
          - [-10.184, 0.957, 0.030]
          - [-10.177, 1.108, 0.055]
          - [-10.142, 1.015, 0.032]
          - [-9.994, 1.043, 0.030]
          - [-9.948, 0.896, 0.025]
          - [-9.908, 0.999, 0.065]
          - [-9.401, 1.009, 0.017]
          - [-9.284, 0.890, 0.044]
          - [-9.204, 1.096, 0.058]
          - [-9.121, 1.202, 0.029]
          - [-9.080, 1.012, 0.057]
          - [-9.043, 0.944, 0.051]
          - [-8.991, 0.961, 0.026]
          - [-8.984, 1.266, 0.062]
          - [-8.959, 0.977, 0.025]
          - [-8.946, 0.996, 0.028]
          - [-8.757, 0.961, 0.022]
          - [-8.266, 0.998, 0.039]
          - [-8.201, 0.850, 0.035]
          - [-8.126, 1.018, 0.041]
          - [-8.086, 0.867, 0.055]
          - [-8.059, 1.181, 0.030]
          - [-7.852, 1.014, 0.030]
          - [-7.757, 0.937, 0.029]
          - [-7.730, 1.076, 0.036]
          - [-7.684, 0.712, 0.042]
          - [-7.673, 0.950, 0.025]
          - [-7.426, 1.069, 0.032]
          - [-7.412, 0.947, 0.070]
          - [-7.381, 1.078, 0.026]
          - [-7.361, 0.995, 0.033]
          - [-7.134, 0.996, 0.049]
          - [-7.100, 1.109, 0.029]
          - [-6.814, 1.121, 0.045]
          - [-6.762, 0.908, 0.020]
          - [-6.618, 1.040, 0.052]
          - [-6.614, 0.899, 0.045]
          - [-6.430, 1.075, 0.060]
          - [-6.392, 0.871, 0.025]
          - [-6.388, 1.069, 0.025]
          - [-6.359, 0.921, 0.033]
          - [-6.338, 1.056, 0.052]
          - [-6.303, 0.922, 0.036]
          - [-6.253, 0.998, 0.054]
          - [-6.010, 0.960, 0.025]
          - [-5.933, 1.075, 0.033]
          - [-5.798, 0.941, 0.058]
          - [-5.753, 0.947, 0.028]
          - [-5.685, 1.003, 0.036]
          - [-5.534, 1.111, 0.033]
          - [-5.489, 1.078, 0.035]
          - [-5.121, 0.966, 0.058]
          - [-5.083, 0.865, 0.055]
          - [-4.986, 0.976, 0.054]
          - [-4.848, 1.011, 0.046]
          - [-4.778, 1.111, 0.045]
          - [-4.666, 1.038, 0.026]
          - [-4.643, 1.025, 0.023]
          - [-4.526, 1.062, 0.038]
          - [-4.469, 1.156, 0.026]
          - [-4.388, 1.067, 0.030]
          - [-4.331, 0.966, 0.041]
          - [-3.903, 1.018, 0.025]
          - [-3.209, 0.982, 0.055]
          - [-3.011, 1.123, 0.028]
          - [-2.938, 0.989, 0.036]
          - [-2.924, 0.887, 0.045]
          - [-2.666, 0.924, 0.022]
          - [-2.624, 1.082, 0.029]
          - [-2.522, 1.018, 0.030]
          - [-2.394, 0.960, 0.038]
          - [-2.387, 1.043, 0.026]
          - [-2.355, 0.976, 0.032]
          - [-2.340, 0.916, 0.035]
          - [-2.329, 1.006, 0.044]
          - [-2.237, 1.005, 0.042]
          - [-2.205, 0.948, 0.030]
          - [-2.202, 1.025, 0.052]
          - [-2.194, 1.059, 0.042]
          - [-2.167, 0.996, 0.067]
          - [-2.148, 0.836, 0.055]
          - [-1.901, 0.899, 0.039]
          - [-1.883, 1.011, 0.032]
          - [-1.792, 0.883, 0.038]
          - [-1.737, 1.059, 0.060]
          - [-1.711, 1.115, 0.073]
          - [-1.574, 0.954, 0.033]
          - [-1.381, 1.031, 0.036]
          - [-0.909, 0.626, 0.030]
          - [-0.905, 0.773, 0.030]
          - [-0.738, 0.693, 0.041]
          - [-0.704, 0.630, 0.038]
          - [-0.526, 0.491, 0.033]
          - [-0.102, 0.620, 0.033]
          - [-0.055, 0.450, 0.023]
          - [0.084, 0.539, 0.057]
          - [0.162, 0.613, 0.026]
          - [0.166, 0.550, 0.026]
          - [0.186, 0.610, 0.062]
          - [0.349, 0.688, 0.054]
          - [0.436, 0.716, 0.036]
          - [0.757, 0.941, 0.023]
          - [0.843, 0.729, 0.044]
          - [0.870, 0.895, 0.026]
          - [0.924, 1.014, 0.030]
          - [1.052, 0.832, 0.025]
          - [1.084, 0.887, 0.030]
          - [1.897, 0.906, 0.035]
          - [1.965, 1.002, 0.033]
          - [2.294, 0.993, 0.068]
          - [2.337, 0.912, 0.051]
          - [2.376, 0.977, 0.032]
          - [2.457, 1.095, 0.032]
          - [2.464, 1.034, 0.038]
          - [2.618, 1.051, 0.087]
          - [2.624, 0.868, 0.078]
          - [2.687, 0.947, 0.026]
          - [2.697, 0.945, 0.048]
          - [2.811, 1.057, 0.057]
          - [2.847, 0.873, 0.029]
          - [2.847, 0.841, 0.023]
          - [2.861, 0.985, 0.051]
          - [2.981, 0.860, 0.057]
          - [3.301, 0.864, 0.029]
          - [3.336, 0.909, 0.017]
          - [3.573, 0.985, 0.026]
          - [3.699, 1.035, 0.064]
          - [3.701, 0.976, 0.032]
          - [4.124, 1.027, 0.041]
          - [4.205, 1.080, 0.028]
          - [4.255, 0.977, 0.036]
          - [4.260, 1.050, 0.045]
          - [4.511, 0.899, 0.028]
          - [4.547, 0.913, 0.032]
          - [4.588, 1.072, 0.030]
          - [4.612, 1.172, 0.023]
          - [4.669, 1.137, 0.036]
          - [4.745, 1.002, 0.028]
          - [5.066, 1.008, 0.033]
          - [5.395, 0.983, 0.042]
          - [5.456, 0.938, 0.058]
          - [5.472, 1.093, 0.025]
          - [5.715, 1.173, 0.049]
          - [5.773, 1.021, 0.058]
          - [6.160, 1.070, 0.055]
          - [6.186, 1.449, 0.045]
          - [6.217, 1.017, 0.025]
          - [6.334, 0.831, 0.035]
          - [6.433, 0.880, 0.035]
          - [6.745, 0.855, 0.041]
          - [7.010, 1.057, 0.060]
          - [7.034, 1.179, 0.016]
          - [7.036, 0.931, 0.025]
          - [7.219, 1.025, 0.025]
          - [7.229, 0.964, 0.028]
          - [7.512, 0.815, 0.029]
          - [7.542, 1.082, 0.038]
          - [7.937, 1.118, 0.033]
          - [8.083, 0.956, 0.028]
          - [8.209, 0.993, 0.028]
          - [8.510, 1.137, 0.073]
          - [8.625, 1.172, 0.029]
          - [8.648, 1.035, 0.032]
          - [8.732, 1.075, 0.029]
          - [8.828, 0.938, 0.039]
          - [9.086, 1.040, 0.033]
          - [9.124, 1.207, 0.035]
          - [9.131, 0.902, 0.057]
          - [9.237, 0.890, 0.025]
          - [9.298, 0.893, 0.033]
          - [9.466, 1.086, 0.038]
          - [9.689, 1.003, 0.042]
          - [9.864, 1.062, 0.026]
          - [10.026, 1.191, 0.096]
          - [10.246, 0.989, 0.044]
          - [10.450, 0.974, 0.032]
          - [10.504, 0.905, 0.030]
          - [10.629, 0.771, 0.065]
          - [11.018, 1.018, 0.045]
          - [11.032, 0.992, 0.032]
          - [11.057, 1.015, 0.046]
          - [11.058, 1.141, 0.030]
          - [11.088, 1.112, 0.054]
          - [11.228, 0.944, 0.026]
          - [11.244, 0.944, 0.029]
          - [11.277, 0.915, 0.033]
          - [11.287, 0.977, 0.026]
          - [11.302, 1.056, 0.041]
          - [11.329, 1.162, 0.030]
          - [11.330, 1.069, 0.028]
          - [11.406, 1.014, 0.035]
          - [11.474, 0.973, 0.033]
          - [11.522, 1.070, 0.041]
          - [11.796, 0.979, 0.038]
          - [11.966, 0.870, 0.035]

reproduce:
  command: "python3 -I -B findings/code/tic-343247662-white-dwarf-eclipse-candidate/verify.py"
  files:
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/verify.py
      label: "Standard-library verifier combines tabulated TESS fits, reads crowding and checks timing, ATLAS, Gaia, VHS and orbital models"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/tess_eclipse_times.csv
      label: "Five TESS per-sector mid-eclipse times with errors (BTJD)"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/tess_sector_depths.csv
      label: "Per-sector SPOC crowding keywords and PDCSAP/SAP eclipse depths at the final ephemeris"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/tess_sector_depths.py
      label: "Refits seven SPOC curves with NumPy and Astropy and copies two historical columns from the dated extract"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/search_log_extracts_2026-12-13.json
      label: "2026-12-13 search gate, calibration, per-file, triage and exploratory fold records"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/atlas_forced_photometry_fold.csv
      label: "ATLAS forced photometry at a fixed position near the white dwarf, 1,958 points after cuts, BJD_TDB and phase"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/measurements.json
      label: "Gaia DR3 astrometry, VHS DR5 photometry and models, search benchmarks, pixel test, NEOWISE, RV and geometry assumptions, table notes"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/gaia_dr3_neighbours_10arcsec.csv
      label: "Gaia DR3 via VizieR I/355, 10 arcsec cone. The _r column measures distance from the cone centre."
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/eclipse_predictions_2026-12-14_to_2027-06-30.csv
      label: "Predicted eclipse times to 2027-06-30 (exclusive) with 1-sigma errors and Cerro Pachon altitudes (degrees)"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/known_check_2026-12-15.json
      label: "Known-object and literature checks with hit counts, positive controls and errors"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/wdtransit.py
      label: "White-dwarf transit models, detrending and box search (PyTorch, SciPy)"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/tessidx.py
      label: "MAST SPOC light-curve index and retrieval routines"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/wd_fold.py
      label: "Historical exploratory fold and shape tests using wdtransit.py, light curves and triage.csv"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/wd_pixvet.py
      label: "Historical TESS pixel and high-cadence checks using tessidx.py, a light-curve index and Gaia DR3"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/dossier_ephem.py
      label: "Historical TESS timing and prediction script using per-sector light curves"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/tic343247662_ephemeris.json
      label: "Recorded TESS timing fit and sector rows for export_tables.py and dossier_rv.py"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/fold_atlas.py
      label: "ATLAS reduced-image photometry cuts, barycentric times, fold, jackknife and NumPy phase trials"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/timing_scan.py
      label: "Phase offset scan and seasonal checks on the ATLAS fold"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/plot_fold.py
      label: "ATLAS fold plot with estimated band medians"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/phase_summary.py
      label: "Phase bins from a locally regenerated ATLAS fold"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/export_tables.py
      label: "Export the ATLAS fold and TESS timing table from the fold with barycentric times and the recorded ephemeris"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/wd_ir_excess.py
      label: "VHS DR5 comparison with Montreal DA photometry and companion examples"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/dossier_rv.py
      label: "Illustrative radial velocities and observing windows for TIC 343247662"
    - path: findings/code/tic-343247662-white-dwarf-eclipse-candidate/dossier_finder.py
      label: "Finder chart using DSS2 Red and Gaia DR3"
  repo: null
  data_inputs: "TESS SPOC light curves and target-pixel files for TIC 343247662 from MAST (2-min: S65, S66, S93, S101, S103; 20-s: S101, S103); ATLAS forced-photometry server, reduced images, RA 240.86550 Dec -65.86417, MJD 59610-61325, cuts err == 0, 0 < duJy < 200, mag5sig > 18, chi/N < 1e4; VizieR II/367 (VHS DR5) 20-arcsec cone; Gaia DR3 and DR4 via the ESA Gaia archive, plus VizieR I/355/gaiadr3 within 10 arcsec of (240.865620, -65.864100) deg at 2016.0; Montreal DA cooling-model photometry (Bedard et al. 2020); NEOWISE-R single-exposure table (IRSA AWS copy). The bundled scripts cover search, fold, pixel, timing, ATLAS and VHS analyses. See Reproduce for missing inputs."

credit:
  observed_by: "NASA TESS via MAST (SPOC light curves; short-cadence target of TESS Guest Investigator programs led by D. Martin, 'White Dwarfs In Binaries': G05071 for S65/S66 at 2 min, G07009 with G07092 for S93 at 2 min, G08082 with G08002 and G08062 for S101/S103 at 20 s); ATLAS (Tonry et al. 2018); ESO VISTA Hemisphere Survey DR5 (McMahon et al. 2013 and 2020, CASU/WFAU processing); ESA Gaia DR3 and DR4; NASA NEOWISE (IPAC/IRSA)"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"

data:
  survey: "TESS SPOC 2-min and 20-s; ATLAS forced photometry; VISTA VHS DR5; Gaia DR3/DR4; NEOWISE-R"
  release: "TESS via MAST: S65 and S66 (2023, 2-min, GI G05071), S93 (2025, 2-min, G07009/G07092), S101 and S103 (2026, 20-s and 2-min, G08082/G08002/G08062); ATLAS forced-photometry service (Tonry et al. 2018; Heinze et al. 2018; Shingles et al. 2021), reduced images 2022-01-31 to 2026-10-12 UTC; VHS DR5 (VizieR II/367), single epoch 2015-05-22 UTC, VISTA photometric system transformation from Gonzalez-Fernandez et al. 2018; Gaia DR3 (2022) and Gaia DR4; NEOWISE-R years 1-11 (IRSA public AWS copy)."
  usage_rules: "All inputs are public archives. No survey pixels are redistributed (images.cutout is null, so Skydex fetches its own live cutout). TESS light curves and VHS catalogue rows are not redistributed; fetch them from MAST and VizieR. The ATLAS table is our forced-photometry measurement from the public ATLAS server; please acknowledge ATLAS when reusing it."

known_check:
  date: "2026-12-15"
  sources:
    - "NASA ADS full text (TIC id; Gaia DR3 ids of the white dwarf and the wide companion; J-name forms; period strings): 0 relevant hits; positive controls WD 1856+534 / TIC 267574918 / Gaia DR3 4373465352415301632 returned 115 / 6 / 17"
    - "arXiv API (title/abstract/comments only): 0 hits for TIC id, Gaia id, J1603-6551; control WD 1856+534 returned 15"
    - "OpenAlex: 0 hits for TIC id, Gaia id, J1603-6551; controls WD 1856+534 / Gaia BH1 returned 103 / 269"
    - "Zenodo: 0 hits for TIC id, Gaia id, J160327; control (a Gaia-id Zenodo record) returned 1"
    - "SIMBAD (CfA TAP): WD*, identifiers Gaia DR2/DR3 only; full bibcode list = 6 catalogue papers (2018MNRAS.480.4505J, 2018MNRAS.480.4884E, 2019MNRAS.482.4570G, 2021MNRAS.508.3877G, 2023A&A...677A.159T, 2024A&A...682A...5V); no WDS or SB9 identifier"
    - "NED (TAP): 10 untyped 2MASS/WISEA point sources within 30 arcsec (2MASS J16032789-6551498 is a possible blended counterpart without a unique match); control M31 returned 168"
    - "ExoFOP-TESS (checked 2026-12-15): 0 observing notes, 0 TOIs, 0 CTOIs, 0 imaging, 0 spectroscopy, 0 time-series, 0 files; control pi Men (TOI-144) returned 1 TOI, 3 notes, 44 files"
    - "Gaia DR4 (ESA TAP): no NSS two-body orbit for the 8 sources within 15 arcsec; no vari_eclipsing_binary row for the white dwarf (query repeated after a 503); vari_classifier_result best class WD (0.9967478), eclipsing-class probability 0.010076702; vari_summary row exists but its columns timed out; the positive control returned one orbit and one EB row. The 25.3 arcsec wide star was outside the orbit search"
    - "TESS GI target lists (HEASARC, tessgi GitHub mirror): the star is a short-cadence target of D. Martin's white-dwarf-binary programs (G05071, G07009, G08082, with G07092, G08002, G08062); the lists state no result"
    - "AAVSO VSX (VizieR CfA, retried later on 2026-12-15 after an earlier outage): within 60 arcsec only Gaia DR3 5822665417795931008 (ROT) at 39.3 arcsec; control Algol returned bet Per"
    - "WDS (VizieR CfA): 0 entries within 60 arcsec; control alpha Cen returned 2. SB9 (VizieR B/sb9): 0 rows within 60 arcsec, but the Algol control also returned 0 rows, so this path is not validated"
    - "TNS lookup failed with HTTP 401 for target and control"
    - "Prsa et al. 2022 TESS EB catalogue (Sectors 1-26) and eRASS1 (30 arcsec): not listed (checked 2026-12-13)"
    - "Cavalier et al. 2026 (arXiv:2606.03850): none of its 11 TESS white-dwarf eclipse candidates is this star"
    - "Web search (TIC id, Gaia id, J160327 forms) and GitHub code/issue/repo search (TIC id, Gaia id, 2MASS and J-name forms): only the TESS GI target lists; these initial searches lacked controls"
    - "Skydex 26503cd6 refresh on 2026-12-15 found no aliases or field IDs in 1,151 top-level findings and 835 related Markdown files. No match within 60 arcsec among 943 findings and 22 follow-ups with parsed positions, including nonadjacent keys. The earlier PR scans found no match in 197 open PRs (650 files) or 80 closed-unmerged PRs (183 files) using only the TIC number and adjacent RA/Dec fields within 10 arcsec."
    - "Indexed web refresh on 2026-12-15 by position, TIC, Gaia IDs including the wide companion, VHS J160327.76-655150.6 and possible 2MASS J16032789-6551498 found no independent report at P or 2P. The WD 1856+534 control recovered the published transit. The 18 field IDs searched do not cover all faint neighbours."
  result: "No earlier independent eclipse report found in successful searches through 2026-12-15. El-Badry & Rix (2018) catalogued the wide pair. Gaia DR4 classifies the variable as WD, which neither identifies nor vetoes an eclipse. PR and neighbour period coverage remain incomplete. An already known blended binary could account for the dip and overturn novelty."

reported_to: "not yet"
---

## Evidence

**All five TESS sectors and ATLAS show dips every 3.17 h near the white dwarf TIC 343247662, but the host is uncertain.**

- **Host assignment.** Forced photometry measures light at a chosen position. No measured localisation radius excludes other neighbours, including the wide companion. A blended compact or grazing eclipsing binary could produce the dip.
- **Blends.**
  - SPOC estimates the target fraction of aperture light (CROWDSAP) as 0.030, 0.033, 0.035, 0.036 and 0.040 in S65, S66, S93, S101 and S103. Raw aperture (SAP) flux falls by 2.4-3.0% using 120 s in S65/S66/S93 and 20 s in S101/S103. The S103 120-s fit reaches 3.17%. The all-sector PDCSAP fit depth of 0.72 depends on that crowding correction. Agreement of SAP depths with CROWDSAP times PDCSAP depths to within 2.7% checks pipeline consistency and cannot independently validate crowding.
  - The VizieR I/355 Gaia DR3 table gives distances from the cone centre in `_r`. The entries at 1.093 and 7.303 arcsec lie 1.096 and 7.302 arcsec from the white dwarf. Within 10 arcsec the brightest Gaia source is a G = 15.89 star 7.3 arcsec away, brighter than the white dwarf (G = 16.62). Others lie at 3.7 arcsec (G 18.17), 4.7 arcsec (G 18.71), 7.5 and 9.4 arcsec (G about 20.5). Brighter stars lie farther out, for example G 14.49 at 39.4 arcsec.
  - Gaia DR3 5822665520875144064, about 1.1 arcsec away, has no G magnitude. Its RP (16.80) may include an unknown contribution from the white dwarf, and its parallax is 1.1 +- 0.8 mas. It is unresolved in TESS, ATLAS and VHS, and its optical flux is not constrained.
  - In each 2-min TESS target-pixel file, the maximum difference SNR (13-18) lies on or adjacent to the target pixel. Flux-weighted centroids of positive, clipped **out-minus-in** residuals lie 0.16, 0.38, 0.72, 0.51 and 0.07 pixels from the light-curve header target projected through the pixel-file WCS, in sector order. Other stars are closer to the centroids in S66, S93 and S101. Only 12 bright comparison rows survive from the Gaia G < 19 comparison. No position errors were measured. A PSF fit would need those errors to distinguish hosts.
- **Noise and systematics checks done.**
  - At the joint search threshold, 0/400 inverted and 1/400 six-hour block-shuffled held-out white-dwarf light curves passed. These fractions cannot establish a false-alarm probability for this target.
  - ATLAS random-phase counts test recurrence. The plotted bars show formal survey errors. Excess scatter outside eclipse limits depth precision.
  - Ephemeris errors are scaled by the square root of the reduced chi-square (1.42).
  - Recurrence in two surveys (TESS and ATLAS) weakens a purely instrumental explanation. Pointing, detrending, seeing-dependent blending and possible background over-subtraction were not modelled in either survey.
- **Checks not done.** No time-correlated (red-noise) timing model. No per-target TESS injection-recovery test. No resolved in/out-of-eclipse imaging. No difference-image PSF fit. The empirical trapezoid fit included depth and shape. No joint physical fit to them was made.
- **Archive limits.**
  - The 2-min TESS data (S65, S66, S93) under-resolve a 3.3-min eclipse. Only S101 and S103 have 20-s data.
  - ATLAS takes 30-s exposures, and the core window holds 9 (c) and 17 (o) samples.
  - VHS is a single epoch with Ks S/N about 8.
  - NEOWISE gives no secure isolated WD detection.

**1. TESS (2023-2026).** The five logged SPOC search files have 120-s cadence. The search required SNR > 8 and SNR > 2 times the inverted-flux SNR.
- **Search benchmarks.** The bundled `search_log_extracts_2026-12-13.json` records the gate, calibration summary, target rows, triage and exploratory fold.
  - The historical triage coordinates, parallax and J/K magnitudes are separate catalogue inputs. The position is 0.694 arcsec from Gaia at 2016.0, consistent with propagation to 2000.0. The analysis below uses Gaia DR3 astrometry and VHS DR5 photometry.
  - The gate summary gives Earth-size injection recoveries of 25/26 at Tmag ≤ 15, 43/68 at 15 < Tmag ≤ 16, 23/157 at 16 < Tmag ≤ 17 and 0/49 above 17 through 20. The target rows give Tmag 16.77.
  - The calibration summary records SDSS J132925.21+123025.4 (TIC 95475692) at P = 0.08096625 d and SNR 87.2. Its blind status is author-reported, unverified.
  - Recovery of WD 1856+534 b is author-reported, unverified. No result log survives.
- **Recurrence.** All five sectors passed (S65, S66, S93, S101, S103), with search SNR 16.5-22.9 against 5.3-6.2 for inverted flux. The extract includes individual periods, epochs, widths and depths.
- **Ephemeris.** One linear ephemeris fits the five per-sector mid-times (20-s data preferred in S101 and S103). The largest O-C is 3.8 s, over 8,191 cycles between the first and last sector times. Sector times came from a 2-s scan grid using a shared fixed trapezoid. Formal errors omit shared-template uncertainty.
- **Shape (author-reported, unverified from the timing table).** An all-sector, cadence-integrated trapezoid fit to crowding-corrected PDCSAP flux gives depth 0.72, T14 3.30 min and T23 0.83 min (ingress about 1.2 min). No uncertainties on these three were saved. A separate 20-s binned profile (S101 + S103) gives a minimum-bin depth of 0.69, FWHM 2.0 min and a threshold width of 3.0 min.
- **Per-sector PDCSAP fits.** At the final ephemeris, fixed-shape depths in sector order are 0.88 +- 0.05, 0.77 +- 0.04, 0.72 +- 0.03, 0.65 +- 0.02 and 0.75 +- 0.03 (20 s for S101 and S103). Their weighted mean is 0.720 +- 0.014. The scatter exceeds the approximate errors (chi-square 22.0 for 4 degrees of freedom). Crowding uncertainty could contribute.
- **Symmetry.** Pooled odd and even depths are 0.733 +- 0.020 and 0.708 +- 0.020 (0.9 sigma apart). At phase 0.5 the depth is 0.006 +- 0.014. These tests are approximate.
  - **S65 warrants caution.** Its odd fit exceeds unity at 1.007 +- 0.072 versus even 0.758 +- 0.071 (2.46 sigma). The earlier global weighting gave odd 1.033 +- 0.074 and a 2.61 sigma contrast. The revised fits propagate the local trend into the weights and include baseline covariance. Neither fit establishes a physical loss above 100%.

**2. Also seen by ATLAS (2022-01-31 to 2026-10-12).** The fixed forced-photometry position (RA 240.86550°, Dec -65.86417°) is 0.313 arcsec from the epoch-2016 Gaia position, consistent with motion to about 2023.5. Of 2,144 points, 1,958 passed cuts. At the fixed TESS period and epoch we estimated inverse-variance means outside 3.3 min and inside 0.99 min of mid-eclipse. The plot shows flux and formal survey errors divided by the corresponding baseline.
- **Depths.** The 9 c and 17 o core samples give depths of 0.371 ± 0.025 and 0.306 ± 0.055. Errors are approximate leave-one-core-point-out jackknife errors with the fitted baselines held fixed.
- **Scatter.** Outside ±3.3 min, the robust scatter (1.4826 × median absolute deviation) is 55 µJy in c and 62 µJy in o. Median reported errors are only 18 and 24 µJy. This limits depth precision while the dip still recurs across seasons.
- **Random phases.** With NumPy seed 0, 0 of 499 nonempty c trials and 2 of 500 nonempty o trials reach the observed depths (standardized scores 11.4 and 8.3). Both o exceedances include the same −974 µJy out-of-eclipse point.
- The shaded +-1.65-min window in the plot holds 16 (c) and 21 (o) samples.
- **Timing.** The pooled c+o depth scan peaks 0.25 min before the prediction (half-maximum centroid -0.13 min). No per-season timing precision is claimed.
- **Seasons.** The dip is present in every season 2022-2026, with mean in-eclipse relative flux 0.60-0.73 from 4-6 core samples per season.
- **Colour.** c is deeper than o, but only weakly: a leave-one-point-out jackknife gives a difference of 0.065 +- 0.061.
- **Depth.** The ATLAS depths are shallower than the 0.72 PDCSAP trapezoid integrated over 30-s exposures at the actual core times (about 0.58 and 0.59 before dilution). Blending, passband, timing and the TESS crowding correction may all contribute.

**3. VISTA VHS DR5: a test for extra near-infrared light.**
- **Detection.** VHS J160327.76-655150.6 lies 0.158 arcsec from Gaia, resolved from the 3.8, 4.8 and 7.4 arcsec neighbours. J = 16.8266 +- 0.0273 and Ks = 17.0770 +- 0.1262 (Vega, 2-arcsec aperture). It was observed on 2015-05-22 UTC at extrapolated phases 0.080 (J) and 0.050 (Ks), assuming UTC timestamps, constant P and primary eclipse at zero (formal phase error about 0.001).
- **White-dwarf-alone prediction.** We used single-DA fits from Gentile Fusillo et al. (2021: 14,500 K, log g 7.85) and Vincent et al. (2024: 16,300 K, log g 8.00) with Montreal model colours (Bedard et al. 2020). These were scaled to Gaia G and transformed to VISTA with Gonzalez-Fernandez et al. (2018), assuming negligible extinction. Predicted Ks is 17.02 or 17.11.
- **Result.** There is no significant Ks excess. The two fits give −0.05 ± 0.11 and +0.03 ± 0.12 in fractions of the predicted white-dwarf flux. We linearized magnitude errors as σ_F/F = 0.4 ln(10) σ_mag. For extra light at 121.4 ± 0.7 pc (formal parallax error only), the respective 3-sigma limits are M_Ks ≥ 12.99 and 12.70, assuming a correct deblend. Only photometric errors enter those limits.
- **What it disfavours.** With WD Ks = 17.0 as in `wd_ir_excess.py`, a Proxima-like M5.5 or TRAPPIST-1-like M8 companion would give system Ks 14.15 or 15.05, 2.9 or 2.0 mag brighter than observed. Both examples are strongly disfavoured. Two examples do not map the hydrogen-burning boundary, age or metallicity, so no spectral-type cutoff is claimed.
- **Caveats.** The formal J excess (+0.093 ± 0.027 or +0.172 ± 0.029 in fractions of the predicted white-dwarf J flux) could reflect blending, the model temperature or the zero point. Unknown contamination of Gaia G affects the scaling. The white-dwarf fits themselves use Gaia data. The deblend was not checked visually.

**4. Known wide companion.** Gaia DR3 5822665452155660160 (G = 16.76, BP-RP = 2.83) lies 25.3 arcsec away, about 3,070 au projected.
- Its parallax is 8.34 +- 0.05 mas against 8.24 +- 0.05 mas for the white dwarf (1.4 sigma). The proper motions differ by 0.25 mas/yr (0.14 km/s).
- El-Badry & Rix (2018) list the pair as a wide binary.
- The system would be a hierarchical triple if the dip comes from an inner binary containing the white dwarf.

## Measured

| Quantity | Value | Source |
|---|---|---|
| Position (ICRS, epoch 2016.0) | RA 240.865616, Dec -65.864097; proper motion (-23.57, -36.28) mas/yr | Gaia DR3 |
| White dwarf photometry, astrometry | G = 16.619, BP-RP = -0.13, parallax 8.24 +- 0.05 mas, RUWE 0.98 | Gaia DR3 |
| Period | P = 0.1320661355 +- 0.0000000045 d (3.169587 h) | TESS, 5 sector mid-times |
| Reference eclipse | T0 = BJD_TDB 2460975.319594 +- 0.0000107 d (0.92 s); reduced chi-square 1.42 | TESS |
| Per-sector O-C | S65 -3.8 s, S66 +2.0 s, S93 +0.9 s, S101 -0.9 s, S103 +2.7 s | TESS |
| Dip shape (fit) | PDCSAP trapezoid fit, depth 0.72, T14 3.30 min, T23 0.83 min (no errors available) | TESS |
| Sector PDCSAP fits (approximate errors) | 0.88 +- 0.05, 0.77 +- 0.04, 0.72 +- 0.03, 0.65 +- 0.02 and 0.75 +- 0.03. SAP 2.4-3.0% using 20 s in S101/S103. S103 at 120 s reaches 3.17% | TESS (tess_sector_depths.csv) |
| Phase 0.5 | 0.006 +- 0.014 (approximate) | TESS |
| ATLAS depths | c 0.371 ± 0.025 (9 core samples), o 0.306 ± 0.055 (17) | Approximate fixed-baseline jackknife, 2022-01-31 to 2026-10-12 |
| ATLAS random phases | c 0/499, o 2/500 nonempty trials reached the observed depth | NumPy, seed 0 |
| Near-IR | J = 16.8266 +- 0.0273, Ks = 17.0770 +- 0.1262 (Vega), 2015-05-22 UTC, extrapolated phases 0.080 (J), 0.050 (Ks) | VHS DR5 |
| Wide companion | Gaia DR3 5822665452155660160: 25.3 arcsec, parallax 8.34 +- 0.05 mas, G = 16.76, BP-RP = 2.83 | Gaia DR3 |
| NEOWISE irradiation test | W1 +0.13 +- 0.75%, W2 +1.0 +- 2.0% of the carrier star's flux (template-only 3-sigma limits 2.4% and 6.9%) | NEOWISE-R (author-reported, unverified) |

## Inferred

The companion scenarios below assume that the white dwarf participates in the eclipse. A blended binary would change the interpretation.

- **Distance and luminosity.** The inverse parallax gives 121.4 ± 0.7 pc (formal parallax error only), and M_G = 11.20 assumes no extinction. The wide companion's spectral type (about M4V) is inferred from its colour and absolute magnitude.
- **Density.** For a body filling its Roche lobe on a circular, synchronous 3.17-h orbit, the mean density is about 11 g/cm^3 (110 / P_h^2 approximation; Eggleton radii give 11.1-11.3 for 0.05-0.08 Msun around 0.57 Msun). The original derivation of our earlier estimate of >= 16 g/cm^3 is missing. It agrees numerically with the classical fluid disruption model with coefficient 2.44 (15.8 g/cm^3). Density alone does not classify the body. For example, 0.010 Msun inside 0.090 Rsun has about 19 g/cm^3.
- **Scenario (a).** On a circular 3.17-h orbit, take 0.57 + 0.05 Msun, radii 0.01285 and 0.10 Rsun and inclination 84 deg. For separation a, `T14 = (P/pi) asin(sqrt((R1+R2)^2 - a^2 cos^2 i) / (a sin i))` gives 3.74 min. A dark disk crossing a uniform white dwarf then removes about 0.62 at peak. This illustration gives no joint physical fit to depth and shape.
- **Scenario (b): an equal double white dwarf on a circular 6.34-h orbit (2P, two identical eclipses per orbit).** For two ordinary 0.55 Msun WDs of radius 0.014 Rsun each, even a central eclipse lasts only 1.90 min, strongly disfavoring this model against the 3.30 min fit.
  - The 0.55 + 0.55 Msun pair at i = 88 deg used for our velocity scale does not eclipse at all: it needs i > 89.10 deg.
  - An equal-light pair can lose at most 50% of its combined light, against the 0.72 PDCSAP fit. That comparison holds only if the dilution correction is reliable.
  - Odd/even agreement cannot rescue this geometry.
  - Other masses, inflated radii, and unequal or optically faint white-dwarf companions need separate tests. With no T14 uncertainty, no formal exclusion significance is given.
- **Companion type.** The VHS test strongly disfavours the two M-dwarf examples. A brown dwarf, or a white dwarf in some other configuration, remains possible. The companion is unidentified.
- **White-dwarf parameters.** These are published photometric fits, not ours: 14,500 K, log g 7.85, 0.53 Msun (Gentile Fusillo et al. 2021), or 16,300 K, log g 8.00, 0.62 Msun (Vincent et al. 2024).

## Confidence

- **Recurrent dimming at the predicted phase: high (judgment).** All five TESS sectors follow one ephemeris, and ATLAS shows the dip at the fixed TESS ephemeris in every season 2022-2026. Random-phase trials: c 0/499, o 2/500.
- **Host assignment remains uncertain.** The short ingress is compatible with a compact source. Neither the pixel tests nor the ATLAS pointing securely locates the dip on the white dwarf.
- **Companion type: open.** No computed probability is offered.

## Left out

- **TESS data handling.**
  - Full-frame images were not analysed. Light curves are not redistributed.
  - The sector builder requires QUALITY == 0, finite times, fluxes and errors, positive SAP flux and positive PDCSAP error. It divides flux and error by the same local trend and propagates the full baseline and amplitude covariance for depth D/B. Errors omit uncertainty in trend and shape. The original search used a 5-sigma upward-outlier mask. All five 120-s search rows report zero flare-masked samples.
  - The ephemeris fit used 20-s rather than the duplicate 2-min light curves in S101 and S103. The pixel tests used 2-min target-pixel files in all five sectors.
- **Superseded exploratory fold.** The recorded 1.998-min box at 0.13206641888 d gave depth 0.379, odd/even contrast 0.6 sigma and sector depths 0.03, 0.06, 0.43, 0.49 and 0.57. The script adjusts the S103 search epoch by a phase offset that was not saved. Relative to the S103 sector time the longer period implies approximate drifts of 3.34, 3.25, 0.99 and 0.16 min in S65, S66, S93 and S101. This plausibly explains the shallow early values and only partly displaces S93.
  - Delta BIC -664.7 compares only the box with a two-harmonic sinusoid. Rotation, pulsation and periodic obscuration remain possible. The fold script emits no secondary measurement. The old secondary estimate is author-reported, unverified.
- **Per-file search boxes.** The 0.47-0.60 depths average over about 4 min in S65 and 2 min elsewhere, each at its own period and epoch. These differ from both the exploratory fold and the fixed-shape PDCSAP fits.
- **No uncertainties** were saved for the all-sector depth, T14 and T23.
- **TESS centroids:** the offsets in S66, S93 and S101 (0.38-0.72 px) do not single out the white dwarf.
- **ATLAS cuts** dropped 186 of 2,144 points (18 c, 168 o). All 186 fail mag5sig > 18, and 46 also fail 0 < duJy < 200. Two dropped o points lie within 0.99 min of mid-eclipse.
- **Earlier near-IR.** Blending affects CatWISE and the possible 2MASS counterpart. The VSA GetImage request timed out, preventing a visual check of the VHS deblend.
- **NEOWISE irradiation test (author-reported, unverified).**
  - No secure isolated WD detection. Direct IRSA access failed. The public AWS copy returned 341 rows in a 24-arcsec square, 260 passing quality cuts and 252 within 2 arcsec of the 7.3-arcsec neighbour (the carrier) over 21 visits. Neither outlier beyond 12 arcsec from the WD (12.27 and 14.10 arcsec) entered the fit.
  - Alias: P is close to 2:1 commensurate with WISE's 94.6-min orbit, so each visit samples about two phases.
  - For a template peaking at phase 0.5, the 3-sigma limits are 2.4% (W1) and 6.9% (W2) of carrier flux. These limits apply only to this template. Random-period, local-period and visit-phase tails are 0.42/0.42/0.42 and 0.31/0.29/0.28.
  - A separate sine and cosine fit at P with free phase was inconclusive. Its empirical random-period tails were 0.981 (W1) and 0.839 (W2).
  - The 137 single-component rows give z = -1.45 and -0.43. Fluxes and errors were divided by each visit's median flux before cleaning and injecting 0.2-3% signals. Visit normalization can attenuate a real signal. The injections bypassed this step. A 1% injection raises z by 1.32 and 0.51 respectively.
  - Assume the white dwarf is 2.9 mag fainter than the carrier in W1 and 2.7 mag fainter in W2. A blackbody brown dwarf of radius 0.08–0.10 R☉ with no heat redistribution and Gaussian PSF overlap of 0.19 (W1) and 0.22 (W2) would give about 0.5-1.0% and 1.2-2.2% after dilution. Full redistribution gives about zero.
  - Two CB-quality rows within 2 arcsec of the white dwarf (W2 band B) are unreliable blends or noise.
  - These data do not adequately test day-side heating.
- **Lookup limits.** On 2026-12-15, the Gaia DR4 vari_summary columns timed out, TNS failed with HTTP 401 and the SB9 control returned no rows. VSX and WDS succeeded on retry, including Algol and alpha Cen respectively. The earlier VSX search lists only a ROT source at 39.3 arcsec with no period in the log. The Gaia EB lookup covered only the white dwarf. The 60-arcsec Gaia field and EB queries, VSX period queries, their controls and the PR API were inaccessible on refresh.
  - **At submission**, refresh by position, TIC, both Gaia IDs, VHS J160327.76-655150.6 and possible 2MASS J16032789-6551498 where supported. Parse nonadjacent coordinates in PRs. Check variability and orbits across at least 60 arcsec, including the 25.3-arcsec companion, against P and 2P (0.1320661355 and 0.264132271 d). Log dates, controls, failures and earlier credit.

## Open questions

**Test for orbital motion with phase-resolved spectroscopy.** Take about 12 x 10-min spectra over one night of 6.34 h or more on a 4-8 m telescope, following the white dwarf's Balmer lines. This works only if the lines are detected and velocities reach a few km/s per spectrum.
- **Mass trials, not cutoffs** (circular orbits on P, M_WD = 0.57 Msun, i = 84 deg): K_WD = 28.6, 44.3 and 63.9 km/s for companions of 0.05, 0.08 (near the hydrogen-burning boundary) and 0.12 Msun (a stellar case). verify.py reproduces these, and at i = 90 deg they change by less than 1%.
- **Reading the result:** a white-dwarf velocity curve on the 3.17-h period, with K_WD in this range, would support a substellar or very-low-mass companion. The measured K_WD and mass function constrain the companion mass; a single visible line by itself cannot exclude an optically faint white-dwarf companion.
- **The 171 km/s figure** (each star of a 0.55 + 0.55 Msun pair on a circular 6.34-h orbit) is only a hypothetical velocity scale. That exact configuration cannot produce the observed eclipse.
- **When to observe:** from Cerro Pachon, the first night with at least 6.34 h of usable time is 2027-03-18 (local evening). The best months are April-June. Predicted eclipse times are in eclipse_predictions_2026-12-14_to_2027-06-30.csv (formal 1-sigma timing error up to 2.02 s).

**Other tests:**
- **Host assignment.** Compare resolved images in and out of eclipse or fit a PSF to TESS difference images with positional uncertainties.
- **High-speed photometry.** Multicolour observations of 2-3 eclipses at 5 s or faster could constrain radius and impact parameter jointly. Grazing geometry and dilution can leave both uncertain.
- **Resolved near-IR photometry.** On the proposed 3.17-h orbit, VHS sampled near the night side. Sample J or Ks at phase 0.5 and adjacent phases because the heated face could be occulted at 0.5.
- **Falsification.** Repeated sensitive non-detections at predicted times would challenge recurrence. Localising the dip on another star would overturn the white-dwarf interpretation alone.

## Reproduce

```bash
python3 -I -B findings/code/tic-343247662-white-dwarf-eclipse-candidate/verify.py
```

The standard-library verifier checks the recorded gate arithmetic and the two historical columns against the extract. It fits the five tabulated TESS times, reads the crowding keywords and combines tabulated sector depths, odd/even fits and phase-0.5 fits. It recomputes the ATLAS fold, scatter and fixed-baseline jackknife errors. It also checks Gaia separations, the inverse parallax, VHS limits from supplied model magnitudes, RV trials, lobe-filling density, fluid disruption density and circular eclipse geometry.

The separate standard-library null gives c z = 11.9 (0/500) and o z = 8.2 (2/500). The recorded NumPy run gives 11.4 (0/499) and 8.3 (2/500). Each draws 500 phase offsets per band with seed 0 using its own generator and omits empty windows.

To rebuild the sector table, run these commands from `findings/code/tic-343247662-white-dwarf-eclipse-candidate/` with NumPy and Astropy installed. Replace `lc_dir` and `out.csv` with scratch paths outside the repository.

```bash
python3 -I -B tess_sector_depths.py --fetch lc_dir
python3 -I -B tess_sector_depths.py lc_dir out.csv
```

The builder fits seven downloaded light curves and copies the last two historical columns from `search_log_extracts_2026-12-13.json` onto the 120-s rows. The corrected 2026-12-15 table `tess_sector_depths.csv` has SHA-256 `8692a2118324046e11af163b33c62d88d45236bc714cd47437b51265399a07b2`. The complete bundle has SHA-256 `43cf30271539a616797c09816bafed3eff47d996fce642b8109add234442cd3c` over the 24 attached files concatenated in ascending filename order.

The bundled `wdtransit.py` and `tessidx.py` provide the search and TESS retrieval routines. The historical `wd_fold.py`, `wd_pixvet.py` and `dossier_ephem.py` require external light curves, target pixels or intermediate files, including the light-curve index. The sweep inputs, full `triage.csv` and NEOWISE analysis are not bundled. Extracts document historical results without rerunning the search. The global shape, pixel summaries, original sector timing scans and NEOWISE results cannot be regenerated from these Skydex tables alone.

For `fold_atlas.py`, request the ATLAS forced-photometry reduced-image table (o and c, RA 240.86550 Dec -65.86417 deg, MJD 59610-61325, retrieved 2026-12-14). The uncut CSV `atlas_fp_reduced_MJD59610-61325.csv` is not bundled (SHA-256 `4b2c04fe1f6a5f208f6a39b78df36eae9489f356cdb6726fedfdb3019449ab94`). Run the script with that CSV followed by `240.86550 -65.86417 2460975.319594 0.1320661355 3.3`. Use its `_folded.csv` for `timing_scan.py`, `plot_fold.py` and `phase_summary.py`. In a scratch directory run `export_tables.py` on the `_with_bjd.csv` output. It reads the bundled `tic343247662_ephemeris.json`, also used by `dossier_rv.py`.

The bundled `wd_ir_excess.py` uses VHS DR5 aperture photometry from VizieR `II/367/vhs_dr5` (CfA ASU-TSV, 20 arcsec around 240.86562 -65.86410 deg, all columns, maximum 50 rows, 2026-12-15). The response (SHA-256 `da70ceaca5d0474410d8c6894a81995fc5aca22eeda6a252d51c08f8f0bfea24`) and its extract `vhs_dr5_cone20arcsec.csv` (SHA-256 `612eddbd7e2ad5935e5e8c1e095b85fa2a41d1f3c8547ffaae2bccf8aa47db9a`) are not bundled. For the model calculation place the full Montreal DA cooling-model photometry grid (Bedard et al. 2020, retrieved 2026-12-15) at `dl_bergeron/Table_DA` (not bundled, SHA-256 `85017c5d59255aa81d378b7e7ad32b8c3345bc07b3e01a5ced4dadcc97fa342b`).

## Corrections

- The candidate was found on 2026-12-13.
- **2026-12-15, before posting (independent review), revision 3.** The empirical trapezoid includes depth and shape. There is no joint physical fit.
  - The wide pair is separated by 25.3 arcsec.
  - The sector times span 8,191 cycles.
  - The VHS epoch is 2015-05-22 UTC.
  - Lobe filling gives about 11 g/cm^3. The original derivation of 16 is missing, though it agrees numerically with the 2.44 fluid disruption model.
  - The sector PDCSAP fits now use local error scaling and baseline covariance. The ATLAS core half-width is 0.99 min.
  - VHS limits reflect photometric errors only and apply to extra light at the WD distance under the stated fits.
  - Duration disfavours the equal-white-dwarf example. The historical RV label “2 eclipses” spans two cycles of P, but the 88° pair never eclipses. The ATLAS label “no free parameters” overlooks fitted baselines. The pixel image shows out-minus-in residuals despite its reversed label.
