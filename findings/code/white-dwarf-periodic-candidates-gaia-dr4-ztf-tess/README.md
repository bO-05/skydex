# Rebuild

Run from a project folder with `scripts/`, `results/` and `data/` (the scripts expect `pnlib.py` and the numbered
scripts in a sibling `pn-binaries/scripts/` folder). Python 3.11+, numpy, pandas, astropy, astroquery, scipy, requests, pyyaml.

1. Download the Gentile Fusillo et al. (2021) main catalogue rows with Pwd > 0.75 and G < 19 from VizieR
   (J/MNRAS/508/3877/maincat; columns WDJname, GaiaEDR3, RA_ICRS, DE_ICRS, Plx, Gmag, BP-RP, Pwd, TeffH, MassH) to `data/catalogs/gf21_pwd075_g19.tsv`.
2. `w01_stage1.py` (Gaia DR4 summary statistics, top 15%), `w02_vsx.py`, `w02b_vsx_retry.py`.
3. `04_get_gaia_epochs.py results/stage1_targets.csv data/gaia_epoch 10`, `05_get_ztf.py results/stage1_targets.csv source_id ra dec data/ztf 1.5 4`.
4. `06_peaks.py results/stage1_targets.csv source_id data/gaia_epoch data/ztf results/peaks.csv 16`, `08_match.py results/peaks.csv results/wd 10`.
5. `w10_annot.py`, `h04_permutation.py results/perm_list.csv results/wd_tierA.csv 12`, `w05_characterise.py`.
6. `25_tierA3_tess.py results/tierB.csv data/gaia_epoch data/tess results/tierA3_tess.csv 4 adaptive`,
   `h14_a3_null.py results/tierA3_tess.csv data/gaia_epoch data/tess results/a3_null.csv 10`,
   `h12_a3_permutation.py results/tierA3_tess.csv results/tierB.csv results/a3_perm.csv 12`.
7. `w11_candidates.py`, `h13_a3_vet.py`, `h15_vizier_lit.py`, `h16_zenodo_openalex.py`, `h16b_openalex_retry.py`, `h18_classify.py`, `w12_package.py`.

`summary.json` holds every number quoted on the page.
