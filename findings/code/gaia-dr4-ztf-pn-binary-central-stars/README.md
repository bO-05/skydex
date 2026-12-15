# How to rebuild

All inputs are public. Nothing here needs a login.

```
uv sync                                              # numpy, scipy, astropy, astroquery, pandas, matplotlib, finufft, pyvo, pyyaml
uv run python -I scripts/01_get_catalogs.py data/catalogs data/web/bcspn.html     # needs the saved drdjones.net/bcspn page
uv run python -I scripts/03_build_targets.py data/catalogs/chornay2021_tablea1.tsv data/catalogs/targets.csv
uv run python -I scripts/04_get_gaia_epochs.py data/catalogs/targets.csv data/gaia_epoch 20
uv run python -I scripts/05_get_ztf.py data/catalogs/targets.csv source_id ra dec data/ztf 1.5 3
uv run python -I scripts/07_known_and_controls.py data/catalogs
uv run python -I scripts/06_peaks.py data/catalogs/targets.csv source_id data/gaia_epoch data/ztf results/peaks_targets.csv 16
uv run python -I scripts/08_match.py results/peaks_targets.csv results/targets 10
uv run python -I scripts/09_permutation.py results/targets_screen.csv data/gaia_epoch data/ztf results/targets_tierA.csv 20 1000
```

Controls use the same three last commands on `data/catalogs/controls.csv`.
Scripts 13 to 26 are the per-candidate kill tests and the two extensions (neighbours, Pan-STARRS1, ephemeris,
shape, split halves, scan angle, Amendment 2 with Pan-STARRS1, Amendment 3 with TESS). `22_package.py` writes every number quoted in the entry.
`PREREGISTRATION.md` holds the rules, frozen before the periodograms were run.

The Chornay & Walton (2021) table was read from the VizieR mirror vizier.idia.ac.za
(`J/A+A/656/A110/tablea1`) because the Strasbourg service was down on the day.
