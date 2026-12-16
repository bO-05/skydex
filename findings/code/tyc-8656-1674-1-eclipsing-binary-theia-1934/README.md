# How to rebuild

All inputs are public. From the project root, with the Python environment of the planetary-nebula search (numpy, pandas, astropy, astroquery, scipy, requests):

```
python -I scripts/o01_sample.py     # member sample from Hunt & Reffert (2023), VizieR J/A+A/673/A114
python -I scripts/o02_stage1.py     # Gaia DR4 summary statistics and the dip screen
python -I scripts/o03_stage2.py     # VSX labels, Gaia DR4 epoch photometry, dip transits
python -I scripts/o04_tess.py 4     # TESScut light curves (the first, superseded eclipse search is in here too)
python -I scripts/o06_recal.py 61   # recalibrated TESS statistic and Gaia-TESS link (Amendment 3)
python -I scripts/o08_ephemeris.py 6060403265071464576 results/ephemeris_theia1934.json
```

`PREREGISTRATION.md` holds the frozen rules and three dated amendments. `o05_link.py` is the first, underpowered link test, kept for the record.
