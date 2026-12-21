#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1
c=$1
(cd "$c"; python3 -s ../moments.py)
python3 -s verify.py "$c" > "$c/check.log"
cp "$c"/{*.npz,*.csv,*.json,poly13.C,thermal.H,chem.H,replay.sh,run.log,check.log} /mnt/c/Users/14581/Documents/Codex/2026-11-19/referenced-chatgpt-conversation-this-is-an/outputs/Polymer-ReactorLab/POLY13/"$c"/
cat "$c/result.json"
