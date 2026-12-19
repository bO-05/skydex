#!/bin/zsh
cd "$(dirname $0)/.." || exit 1
run() { ./.venv/bin/python src/retrieve.py spectra/combined_$1_eureka.csv retrievals/$2.json ${@:3} --nlive 250 --ncpu 5 2>&1 | grep '^{'; }
run new new_full
run new new_noCO2 --drop CO2
run all4 all4_full
run all4 all4_noCO2 --drop CO2
run new new_noCH4 --drop CH4
run new new_noCO --drop CO
