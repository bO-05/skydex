# Close pass of (615892) 2004 RB261 and (558284) 2015 AJ27, 19 March 2028

Copyright (c) 2026 Mars Projects LLC.

## Rerun

```
cd findings/code/asteroid-pass-615892-558284-2028
python3 -B run_numbers.py            # full rebuild, about 15 seconds on the test machine
python3 -B run_numbers.py --table    # only rewrite results.csv from numerical.json
```

Tested with Python 3.11.2, NumPy 2.4.6, SciPy 1.17.1 and PyERFA 2.0.1.5. No network access is needed.
The driver first checks the inputs against `inputs.sha256`, then rewrites `numerical.json`,
`fit_checks.json`, `tests.json`, `results.csv` and `later_positions.txt` (and a `viewer_data.json`
by-product, not part of the entry). A rerun on 2026-12-16 from a copy holding only the programs and in/ reproduced all five
result files byte for byte. Other library versions may change the last digits.

## Files

| File | What it holds |
|---|---|
| `dynamics.py` | Orbit conversions, force model (Sun, planets, large asteroids via ERFA and DE440 GM values), integrator, Horizons interpolation |
| `forecast.py` | 524,288 paired covariance clones per model (seed 20280319), closest approach, contact chance |
| `photocentres.py` | Differential fit of the Horizons tracks to the 405 MPC positions, 9 downweighted |
| `diagnostics.py` | Force omissions, free integrations from the 2020 and June 2026 JPL elements, accuracy tests |
| `reserve.py` | Later-position control: MPC positions after each solution's last observation (10 for 615892 at X05, 2 for 558284 at O18) |
| `results.csv` | The three rows quoted in the entry |
| `numerical.json` | Full results. `JPL.miss` is the recommended centre; `JPL.integrated_center` is the long free run from 2020 elements (138 km) |
| `tests.json` | `JPL_free_2026` is the independent check from June 2026 elements (185.21 km) |
| `in/` | Frozen inputs, as fetched on 2026-12-15 from the public JPL SBDB and Horizons APIs, AstDyS and the MPC |

Units: km, km/s, fractions. Quantile levels are 5, 16, 16.67, 50, 83.33, 84 and 95 percent; the
"middle two thirds" is 16.67 to 83.33. Times labelled `tdb_days` count from JD 2461200.5 TDB.
Contact chances assume spherical bodies; `one_in` follows the albedo grid 0.04, 0.14, 0.24, 0.36.

## Example measured rows (station G96)

| MPC number | UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") |
|---|---|---:|---:|---:|---:|
| 615892 | 2021-02-05T06:22:55.850Z | 136.968780 | 14.771890 | 0.479 | 0.479 |
| 558284 | 2021-03-18T07:03:21.929Z | 175.513380 | 17.958950 | 0.162 | 0.172 |

The Horizons files keep their original headers, which include JPL's published Horizons contact address.
