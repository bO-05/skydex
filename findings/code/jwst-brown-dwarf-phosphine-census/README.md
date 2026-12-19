# PH3 census of public JWST NIRSpec brown-dwarf spectra

Pipeline frozen in `FROZEN.md` before any object was fitted.
Run from this directory, with numpy, scipy, astropy, astroquery, pandas, hitran-api and matplotlib installed.

    python3 src/mast_programs.py && python3 src/mast_x1d.py && python3 src/download.py   # stage-3 x1d only, about 180 MB, into data/x1d
    python3 src/inventory.py && python3 src/targets.py
    # HITRAN lines: in data/hitran, hapi.fetch(mol, id, 1, 2000, 2700) for PH3 28, CO2 2, CO 5, CH4 6, H2O 1, NH3 11
    python3 src/run_census.py results/census_raw.csv
    python3 src/controls_inject.py 8
    python3 src/analyze.py && python3 src/audit_kothari.py

The three extragalactic MSA spectra (PIDs 8060, 5997, 5224) are stage-3 `_s0*_x1d` products, fetched by coordinates (see targets.csv).
Note: targets.py re-curates object metadata by hand; the shipped targets.csv is the frozen version.
