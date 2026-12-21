#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1
[ ! -e A/run.log ] && [ ! -e B/run.log ] || exit 1
(cd A;bash replay.sh;python3 -s ../moments.py)
python3 -s verify.py A
cp -r A/{system,constant,0,solid.bin,iface?} B/
sed -i 's/endTime 800/endTime 1200/' B/system/controlDict
bash startB.sh
(cd B;python3 -s ../moments.py)
python3 -s verify.py B
