#!/bin/bash
set -e
for c in A B; do
 [ ! -e "$c/run.log" ] || { echo "Use fresh extraction"; exit 1; }
 if [ "$c" = B ]; then
 cp -r common/{constant,system,0,iface?,solid.bin,pp800.bin,processor[0-7]} B/
 else
 cp -r common/{constant,system,0,iface?,solid.bin,pp800.bin,processor[0-7]} A/
 fi
 (cd "$c"; bash replay.sh; python3 -s ../moments.py)
 OPENBLAS_NUM_THREADS=1 python3 -s verify.py "$c"
done
