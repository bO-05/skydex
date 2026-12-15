# How to rebuild

All inputs are public. Python environment: numpy, pandas, astropy, astroquery, requests, finufft, pyyaml.

```
python -I scripts/h01_stage1.py          # Gaia DR4 ids and summary statistics for Culpan et al. (2022); top-15% cut
python -I scripts/h02_vsx.py             # VSX label for every stage-1 star
python -I scripts/04_get_gaia_epochs.py results/targets_north.csv data/gaia_epoch 10
python -I scripts/05_get_ztf.py results/stage1_targets.csv source_id ra dec data/ztf 1.5 3
python -I scripts/06_peaks.py results/targets_north.csv source_id data/gaia_epoch data/ztf results/peaks.csv 16
python -I scripts/08_match.py results/peaks.csv results/hsd 10
python -I scripts/h04_permutation.py results/perm_list.csv results/hsd_tierA.csv
python -I scripts/h05_characterise.py
python -I scripts/h03b_novelty_local.py ; python -I scripts/h03c_ztf_atlas.py
python -I scripts/h06_final.py
```

`PREREGISTRATION.md` holds the frozen rules and one dated amendment.
