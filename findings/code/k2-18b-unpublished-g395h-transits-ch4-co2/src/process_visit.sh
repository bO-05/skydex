#!/bin/zsh
# Download -> Eureka S2-S4 -> tool-2 box extraction -> delete raw + Stage2 (only if both outputs exist).
# Usage: src/process_visit.sh jw02372-o007
set -u
V=$1
cd "$(dirname $0)/.." || exit 1
ROOT=$PWD
export CRDS_PATH=$PWD/crds_cache CRDS_SERVER_URL=https://jwst-crds.stsci.edu
got=0; for i in 1 2 3 4 5; do ./.venv/bin/python src/download.py $V > runs/dl_$V.log 2>&1 && { got=1; break; }; sleep 60; done
[ $got = 1 ] || { echo "$V DOWNLOAD FAILED"; exit 1; }
cd $ROOT/data/$V || exit 1; mkdir -p nrs1 nrs2 ta && (mv *02101*rateints.fits ta/ 2>/dev/null; for d in nrs1 nrs2; do mv *_${d}_rateints.fits $d/ 2>/dev/null; done); cd $ROOT
echo "$V downloaded: $(ls data/$V/nrs1 | wc -l) nrs1, $(ls data/$V/nrs2 | wc -l) nrs2 files"
ok=1
for d in nrs1 nrs2; do
  for i in 1 2 3; do ./.venv/bin/python src/run_eureka.py $V $d --stages 234 > runs/${V}_$d.log 2>&1; rc=$?; echo "$V $d eureka try$i exit=$rc"; [ $rc = 0 ] && break; rm -rf runs/$V/$d/frozen; done
  ./.venv/bin/python src/box_extract.py $V $d wavemaps/g395h_sub2048_$d.npy 2>&1 | tail -1
  ls runs/$V/$d/frozen/Stage4/*/*/*LCData.h5 >/dev/null 2>&1 && ls runs/$V/$d/box_hw4/lc.npz >/dev/null 2>&1 || ok=0
done
if [ $ok = 1 ]; then rm -rf data/$V runs/$V/*/frozen/Stage2; echo "$V cleaned"; else echo "$V OUTPUTS MISSING, raw kept"; fi
df -h . | tail -1 | awk '{print "free",$4}'
