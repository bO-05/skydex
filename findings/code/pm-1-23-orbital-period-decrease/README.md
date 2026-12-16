# How to rebuild

Needs the light curves fetched by the parent search (`gaia-dr4-ztf-pn-binary-central-stars`): Gaia DR4 epoch photometry
in `data/gaia_epoch/`, ZTF in `data/ztf/`. Then, from the project root:

```
uv run python -I etv/scripts/e01_sample.py          # 63 systems that passed the earlier frozen tests
uv run python -I etv/scripts/e02_get_tess.py 3      # every TESS sector, via TESScut
uv run python -I etv/scripts/e03_timing.py          # per-epoch timing
uv run python -I etv/scripts/e04_models.py          # frozen detection rule, shuffle test, plots
uv run python -I etv/scripts/e05_injection.py       # injected drifts through the whole pipeline
uv run python -I etv/scripts/e06_orbital_recheck.py "PM 1-23" 0.7918853 4
uv run python -I etv/scripts/e07_asas.py data/asas/065413-1045.6.txt 0.631397 2021.4 -1.474834e-08 0.09e-08
uv run python -I etv/scripts/e08_kvvel_check.py
```

`PREREGISTRATION_ETV.md` holds the rules, written before any timing was measured. Scripts e06 to e08 are checks added after the run and are labelled as such.
