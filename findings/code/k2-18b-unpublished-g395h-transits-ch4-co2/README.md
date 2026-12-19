# Rebuild: K2-18 b GO 2372 o005/o006 G395H analysis

The analysis plan was frozen before any K2-18 b pixel was examined. FROZEN.md holds it, with five dated, logged deviations. RESULTS.md has the full results; LIT.md has the novelty checks.

**Environment:** Python 3.12 with jwst 3.0.0, Eureka! (GitHub), batman, ExoTiC-LD, petitRADTRANS 3.4.0 (correlated-k, R = 1000) and dynesty. ENV.md has build notes for osx-64.

**Steps:**
1. `src/process_visit.sh jw02372-o00N`. It downloads the rateints from MAST, runs Eureka! Stage 2–4 (`src/run_eureka.py`) and tool 2 (`src/box_extract.py`), then deletes the raw files.
2. `src/ld.py` computes the limb-darkening coefficients. Then run `src/fit_lc.py <LCData.h5|lc.npz> k218b spectra/<visit>_<det>_<tool>.csv --ldfile ld/k218_<det>.csv` for each visit, detector and tool.
3. Combine the visits and compute the band indices:
   - `src/combine.py new eureka o005 o006`;
   - `src/combine.py all4 eureka o004 o007 o005 o006`;
   - `src/band_index.py spectra/combined_*.csv`.
4. Empirical nulls: `src/nulls.py eureka 2 o004 o007 o005 o006` (and the same with `4`).
5. Nuisance grid: `src/nuisance.sh`.
6. Retrievals: `src/retrieval_queue.sh`, plus `src/retrieve.py spectra/combined_bench_eureka.csv retrievals/bench_full.json` and the same with `--drop CO2`.
7. Injections:
   - `src/inject.py retrievals/hu_background.json CO2 lc o005 o006`;
   - the `mc` mode, as in injection_mc.txt.
8. Figure: `src/make_figure.py`.

**Benchmarks:**
- WASP-39 b, jw01366-o003, through the same pipeline.
- `src/compare_hu.py` checks o004 and o007 against the Hu+2025 per-visit spectra (OSF hpu8g).
