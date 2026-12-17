# Reproduce the two orbit fits

This script checks proposed links G026 and G011 in the supplied `catalog.json`. It fits only observing seasons with at least two distinct nights, then predicts the positions from every omitted season. All 85 positions were already available during candidate selection. This is a stability test on archival observations. Identity and discovery status remain unresolved.

## Setup

Use Python 3.12 in a clean virtual environment with a C compiler for [ASSIST](https://assist.readthedocs.io/en/latest/installation/). The tested packages are pinned below.

```sh
python -m pip install assist==1.2.3 rebound==4.6.0 astropy==8.0.3 astropy-iers-data==0.2026.12.14.0.39.43 pyerfa==2.0.1.5 scipy==1.18.1 numpy==2.5.5
```

Save the following public files alongside `catalog.json` and `reproduce.py`, preserving each filename.

- NASA/JPL [linux_p1550p2650.440](https://ssd.jpl.nasa.gov/ftp/eph/planets/Linux/de440/linux_p1550p2650.440) and [sb441-n16.bsp](https://ssd.jpl.nasa.gov/ftp/eph/small_bodies/asteroids_de441/sb441-n16.bsp)
- Minor Planet Center [ObsCodes.html](https://minorplanetcenter.net/iau/lists/ObsCodes.html)
- Minor Planet Center [itf.txt.gz](https://minorplanetcenter.net/iau/ITF/itf.txt.gz) if the catalog omits MPC80 observations

The MPC file changes over time. The 2026-12-15 23:27 UTC ITF snapshot has SHA-256 `66952f2d1c8532d9fed6c56839b3749c14fda56d149713a9544e9680e4cff9b9`. Other snapshots work if the same observations remain available. The script verifies the matched observations, training IDs, station coordinates and JPL kernels. A missing or changed tracklet will stop the run.

## Run locally

```sh
python reproduce.py
```

The script uses Astropy for observing locations and times, ASSIST with REBOUND IAS15 for planetary and asteroid perturbations, and SciPy for six-parameter least squares. Each fit begins with a deliberate displacement from its supplied starting state. The output includes a heliocentric equatorial ICRF state in AU and AU/day at a TDB epoch, plus radial residuals in arcseconds.

| Group | Fit positions | Fit RMS | Fit maximum | Omitted positions | Omitted RMS | Omitted maximum |
|---|---:|---:|---:|---:|---:|---:|
| G026 | 26 | 0.1418 | 0.3358 | 16 | 0.2459 | 0.4281 |
| G011 | 36 | 0.1724 | 0.3838 | 7 | 0.2870 | 0.4556 |

Small platform-dependent differences in the last decimal are possible. All positions come from previously reported survey observations in the MPC Isolated Tracklet File.

## Recheck the 1999 SDSS frames

The six entries in `frames.json` are Sloan Digital Sky Survey DR17 corrected frames. Download each public URL under its supplied filename. Keep the .bz2 compression. Run `python -m pip install pillow==13.0.0` in the same environment and run `python plates.py` beside the data. It verifies file digests, fits centroids on unaltered pixels, and generates the 42″ fields. Compare the output `centroids.json` with `measurements.json`. The latter is the original measurement record. Approximate UTC epochs include a row-dependent drift-scan correction. These are image checks only. The motion calculation uses image WCS. Catalog-calibrated measurements can differ slightly.

The six reference-star checks in gaia-check.json use a separate calibration. The measured plate RMS excludes target and time uncertainties. Matching nearby station 645 records on the two 1999 nights suggests times about 27 s earlier than our row estimates. The resulting shift is about 0.26″. Under that convention, offsets range from 0.34″ to 0.47″ against the full orbit and from 0.53″ to 0.66″ against the restricted orbit. The two motion-vector errors change by less than 0.001″. Absolute astrometry remains provisional. The precomputed positions in frames.json came from propagating the separate full ITF fit for G026, with topocentric correction at Apache Point. The two scripts check the restricted orbit fits and the image measurements respectively. They do not reproduce the larger discovery search. The 1999 positions were excluded from all orbit fits.

Image credit goes to the [Sloan Digital Sky Survey](https://www.sdss4.org/dr17/). See the [SDSS data and image policy](https://www.sdss4.org/science/image-gallery/). For the underlying survey catalogs, credit the original observers, the [Minor Planet Center](https://minorplanetcenter.net/), and the [NOIRLab Source Catalog](https://datalab.noirlab.edu/).

## Verification inputs

The subsequent MPC ITF snapshot from 2026-12-16 06:28 UTC has SHA-256 `5c33cbe686209eb2ec170ffb0d7a52ca9c8aa62841f6892b4fb58bcaa0078423`. It came from the same rolling URL as the original. The 85 observation records for these two candidates were identical. The live file can change after assignment.

In decam.csv the exposure name is an identifier. For mid-exposure times I used the NSC DR2 measurement MJD plus half the integration time, in days. Match by measid in nsc_dr2.meas. The four earlier exposure names contain times later than the recorded midpoints. No image measurement in this table was used in a submitted orbit.
