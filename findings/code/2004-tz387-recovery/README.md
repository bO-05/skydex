# Testing the proposed recovery of 2004 TZ387

The main test predicts positions in DECam data excluded from the orbit fit. Its inputs end in June 2016. The separate reverse calculation uses the April 2017 centroid and removes the 2016 observations from the fit.

## Rebuild

Use a writable copy of this directory and Python 3.12. The first run uses only the supplied astrometry, JPL vectors, field centers and measured score maps. The optional second run also fetches the public calibrated pixels. Both runs write intermediate arrays in the working copy.

```sh
python3 -m pip install -r requirements.txt
python3 replay.py
python3 replay.py --images
python3 panels.py
```

The last command needs the pixel run and creates the three image panels. Archive URLs and original gzip hashes are in inputs.json. A dynamic cutout server may regenerate gzip metadata or change reference images. Recheck any differences. The March pair shares one download. May uses DR9, the other dates use DR10. Exposure identifiers, NOIRLab file MD5s, UTC midpoints, TDB dates and topocentric coordinates in degrees are in fields.csv. The Horizons columns use JPL solution 4 for W84 at the corresponding UTC midpoints, astrometric coordinates, with the formal three-sigma major axis in arcseconds. The September 2027 comparison uses the same solution for geocenter 399 at 00:00 UTC.

## Astrometry and dynamics

The [MPC observation service](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/get-obs/) provided the 51 assigned MPC80 lines in pre2015.mpc. The 2016 files preserve the [Minor Planet Center](https://minorplanetcenter.net/) Isolated Tracklet File lines exactly, including the unusual June identifier. A separate orbit program can read the positions after grouping them as one test object. The original observer designations are preserved for audit. No DECam measurement was added to those records. The April centroid and formal flux error come from april.csv with tangent-plane east and north offsets in arcseconds relative to fields.csv. Input sites use the MPC observatory list.

The state starts at the [JPL SBDB](https://ssd-api.jpl.nasa.gov/doc/sbdb.html) covariance epoch. force.py integrates the Sun, planetary and lunar perturbations on the particle using DE421, including solar relativity, light time and topocentric parallax. The jov directory contains [Horizons](https://ssd.jpl.nasa.gov/horizons/) JUP365 geometric vectors for 599 and 501–504 relative to 5 in J2000 ecliptic AU and AU/day, hourly from March 20 to May 29, 2015 TDB. The full model resolves the Galilean moons and includes Jupiter's J2 and J4 within 34 days of the window center. Small perturbers, nongravitational forces and some catalog biases remain unmodeled.

The early weights use 0.23 arcseconds per coordinate for F51 and 0.45 elsewhere, plus 0.20 shared within each observatory and UTC date. The 2016 values are 0.22 and 0.17. The robust fits give negligible weight to a single 2012 measurement selected using only early data. model-comparison.csv includes variants, with linearized fits for the simpler gravity models. The reverse test treats the June run as a single night. It linearizes around the joint state and repropagates the central case. The April image was found using the 2016 data, so this test measures consistency. The viewer depicts a single heliocentric osculating ellipse at the April midpoint and only marks the post-encounter dates. It cannot represent the encounter.

## Image test

A tilted local sky plus the supplied point spread function is fit within 11 pixels. The flux is measured at a fixed position. A separate fit allows the centroid to move. validation.py estimates the static sky from other exposures, excluding all targeted frames. The reference model is fit outside the central eight pixels. The difference and reference panels are smoothed and scaled in local sky units. The holdout panel displays the sum of five clipped scores. All three panels are 9.69 arcseconds across with north up and east left.

Each column of scores.csv after x and y gives a mask-aware, inverse-variance noise-normalized measurement using a zero-mean point-source kernel within ten pixels. x increases east and y north in 0.262 arcsecond steps. The April score differs from the tilted-sky measurement because the filters differ. stats.py excludes April and sums values clipped to ±3 or transformed to normal scores by local rank. The controls shift the entire path by a common offset, excluding radii below nine pixels. Nearby samples overlap. The split tests and control design followed image inspection.

## Optional catalog test

The [MPCORB](https://www.minorplanetcenter.org/iau/MPCORB/MPCORB.DAT) header and bulk hashes are included. To reproduce the approximate alternative-object screen, supply the corresponding uncompressed mpcorb.dat in this directory. A newer release will change the answer and may have a different common epoch. The December 14 snapshot uses K2669.

```sh
c++ -std=c++17 -O3 -shared -fPIC -pthread cat.cpp -o libpropagate.so
python3 makeindex.py
python3 catalog.py
python3 other.py
```

The common-epoch calculation uses 18-day and 9-day initial steps, then 3 days for objects within one degree or with perihelion below 1.35 AU, then 0.75 days within 180 arcseconds. The 1,817 remaining entries use their own epochs and 3-day steps. Output columns apr, jun and feb are unit-vector chord lengths scaled to arcseconds, accurate angles only at small separation. The Sun and eight planet systems are represented by point masses here, so even TZ387 misses the April position. This is a nominal-orbit screen with no uncertainty sampling.

Credit to the original observers, the MPC, JPL, [NOIRLab](https://astroarchive.noirlab.edu/) and the [DESI Legacy Imaging Surveys](https://www.legacysurvey.org/acknowledgment/). The [DECam field](https://www.legacysurvey.org/viewer/exposures/?ra=205.25206&dec=-4.01941&size=100&layer=ls-dr10) was observed with the Blanco 4 m at Cerro Tololo under program 2014B-0404.
