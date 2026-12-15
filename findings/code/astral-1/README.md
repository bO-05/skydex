# Astral 1 · Reproducing the orbit and prediction test

Aaron Ng · 14 December 2026 · [Full paper](https://aaronn.substack.com/p/an-unidentified-asteroid-in-the-main)

We propose that ten tracks reported to the Minor Planet Center (MPC) and six detections in earlier CFHT images trace one asteroid. The most direct test here is to fit an orbit through 2022, then see how well it predicts the four nights we set aside in 2025 and 2026.

Run the commands below from `findings/code/astral-1/`. Both scripts read local files and print their results. Neither sends observations anywhere. The MPC has already received the proposed identification and the six CFHT measurements.

## Check the observations

```sh
python3 verify.py
```

This check uses only the Python standard library. It decodes the 35 original MPC records, matches them to the observation table and checks the six CFHT exposures. It then calculates the summary statistics from the reported errors and checks that every combination in the Vesta comparison appears once.

## Fit the orbits

Use Python 3.12 in a clean environment. We used the following versions.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install numpy==2.3.5 astropy==8.0.3 astropy-iers-data==0.2026.12.7.0.34.41 rebound==4.6.0 assist==1.2.3
```

Download the two JPL ephemerides to a directory named `kernels`, keeping their original filenames. The script checks the SHA-256 digest of each file before fitting. If the files are already installed, pass their directory instead.

- [DE440 planetary ephemeris · linux_p1550p2650.440](https://ssd.jpl.nasa.gov/ftp/eph/planets/Linux/de440/linux_p1550p2650.440)
- [SB441 asteroid ephemeris · sb441-n16.bsp](https://ssd.jpl.nasa.gov/ftp/eph/small_bodies/asteroids_de441/sb441-n16.bsp)

```sh
python3 refit.py kernels
```

The first three rows below measure the error on the same 14 withheld positions. The last two measure the residuals on the positions used for each fit. In both cases we take the root mean square of the angular distances on the sky, with one distance per observation.

| Fit | Positions fitted | Positions scored | RMS |
| --- | ---: | ---: | ---: |
| 2014–2022 | 21 | 14 withheld | 3.221″ |
| Add six CFHT peaks | 27 | 14 withheld | 0.155″ |
| Add five CFHT peaks, omitting 765426 | 26 | 14 withheld | 0.162″ |
| All ten MPC tracks | 35 | 35 fitted | 0.227″ |
| All ten tracks and six CFHT profile fits | 41 | 41 fitted | 0.221″ |

### What enters the calculation

`positions.csv` lists one row per observation. It gives UTC midpoints, Julian dates in UTC, MPC station codes and equatorial coordinates in degrees. Use `jd_utc` for the calculation. The ISO timestamps are rounded to milliseconds. The 35 rows with a tracklet ID correspond in order to the 80-column records in `itf.mpc`. The six rows with an exposure number each contain two estimates of **one** position.

- For the prediction test, use `peak_ra_deg` and `peak_dec_deg` for CFHT. We located peaks before ranking possible tracks. On each night we took the triplet with the smallest maximum separation from the 2014–2022 predictions.
- For the final orbit, use `ra_deg` and `dec_deg` throughout. For CFHT we fitted a stellar profile extended along the predicted motion. We retained the fit precision before rounding the coordinates for reporting.
- `itf_prediction_offset_arcsec` gives the separation of each CFHT profile position from the prediction based on the 35 MPC positions. `injection_p68_arcsec` gives the 68th percentile of the errors in recovering artificial moving sources in that exposure. These describe the images. We gave each position equal weight.

The ten tracks guided our choice of archival fields, so this is a retrospective test. The code starts with the measured positions. It does not repeat the search for tracklets, reduce the detector images or repeat the catalog searches.

### How the fits work

The starting state in `refit.py` comes from the March and April 2018 observations alone. The original search started that trial at 2.5 au with zero radial velocity. We refine the state with the 2019 observations and then fit all 21 positions from 2014 through 2022. Each variant with CFHT starts from this same baseline. We use the four later nights for scoring only after fitting all three variants.

The model uses the six observatory records in `stations.txt` and the JPL ephemerides to calculate the direction from each observer, allowing for light travel time. It adjusts the six Cartesian state components by least squares. The signed residuals are predicted minus observed, east and north. The distances in `forecast.csv` are their magnitudes in arcseconds.

Once the prediction test is complete, the script restores the four nights and fits the 35- and 41-position solutions. `orbit.json` gives their heliocentric osculating elements at MJD 61200.0 TDB in the J2000.0 ecliptic frame. The columns are semimajor axis in au, eccentricity, inclination, longitude of the ascending node, argument of perihelion and mean anomaly. All angles are in degrees.

The formal one-sigma errors come from propagating the full state covariance. We estimate the common coordinate variance by dividing the residual sum of squares by `2N − 6` for `N` positions. This assumes independent coordinate errors of equal variance. The two orbits share 35 measurements.

### Comparing results

The reference tables serve as checks after fitting. The script compares all 42 forecast errors, the six CFHT offsets, both fitted RMS values, all twelve elements and their formal uncertainties. It exits with an error on a mismatch. Compare the environment and input files first if a result differs.

| Quantity | Numerical comparison tolerance |
| --- | ---: |
| Forecast error | 0.0001″ |
| CFHT offset relative to the ten-night fit | 0.001″ |
| Fitted RMS | 0.00001″ |
| Orbital element | 0.01 of its reported formal standard error |
| Formal standard error | 0.1% relative |

These tolerances allow for small numerical differences between implementations. They describe the replay and carry no statistical significance for the identification.

## Vesta comparison

`vesta.csv` records an earlier analysis of three overlapping samples of 24, 35 and 65 positions. It predates the 41-position solution. Each sample has 16 combinations of integration step (64 or 96 steps per year), time window (full, early, middle or late) and filter (planetary vectors or fixed frequencies).

The table gives proper semimajor axis in au, proper eccentricity and the sine of proper inclination. The final columns give the distance in orbital-element space to the nearest connected Vesta family member and the number of direct links at the [published 35 m/s threshold](https://doi.org/10.3847/1538-4365/ae4bd4). This distance measures orbital similarity. The table lets readers inspect the stability of the classification. Repeating the long-term integrations is outside the scope of these scripts.

## Observations and credit

The [MPC Isolated Tracklet File](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz) changes over time. We include the 35 records used here with their original identifiers from Pan-STARRS 1 and 2 (F51, F52), Mount Lemmon (G96), Kitt Peak–Bok (V00) and Lowell Discovery Telescope (G37). Images from the Zwicky Transient Facility led us to the tracks. None of the ZTF search positions enters either final fit.

The [CFHT Legacy Survey](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/cfhtls.html) obtained the MegaPrime/MegaCam i-band exposures under program 04BL06 at station T14. We used Gaia DR3 for astrometric calibration.

| UTC date | CFHT exposure numbers |
| --- | --- |
| 4 October 2004 | 764630, 764646, 764662 |
| 13 October 2004 | 765410, 765426, 765445 |

We thank the [CFHT staff and partners](https://www.cfht.hawaii.edu/en/science/Publications/index.php#ACK), the MegaPrime collaboration between CFHT and CEA/DAPNIA, and the NRC and CNRS teams behind the Legacy Survey. We acknowledge TERAPIX and the Canadian Astronomy Data Centre for the survey products. CFHT is operated by NRC Canada, INSU/CNRS and the University of Hawaiʻi on Maunakea, a site sacred to Native Hawaiians.
