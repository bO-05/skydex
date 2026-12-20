#!/bin/zsh
# Nuisance grid (FROZEN.md): baseline quad, trim 30 min, u1 free; Eureka! tool. Variants named <tag>_<var>.
cd "$(dirname $0)/.." || exit 1
for t in o004 o007 o005 o006; do for d in nrs1 nrs2; do
  lc=$(ls runs/jw02372-$t/$d/frozen/Stage4/*/*/*LCData.h5)
  ./.venv/bin/python src/fit_lc.py $lc k218b spectra/${t}quad_${d}_eureka.csv --ldfile ld/k218_$d.csv --baseline 2 > /dev/null 2>&1
  ./.venv/bin/python src/fit_lc.py $lc k218b spectra/${t}trim30_${d}_eureka.csv --ldfile ld/k218_$d.csv --trim_min 30 > /dev/null 2>&1
  ./.venv/bin/python src/fit_lc.py $lc k218b spectra/${t}u1free_${d}_eureka.csv --ldfile ld/k218_$d.csv --ld u1free > /dev/null 2>&1
done; done
for v in quad trim30 u1free; do
  ./.venv/bin/python src/combine.py new_$v eureka o005$v o006$v | tail -1
  ./.venv/bin/python src/combine.py all4_$v eureka o004$v o007$v o005$v o006$v | tail -1
done
./.venv/bin/python src/band_index.py spectra/combined_{new,all4}_{quad,trim30,u1free}_eureka.csv
