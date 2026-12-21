#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1
c=$1
(cd "$c";python3 -s ../moments.py)
python3 -s verify.py "$c" > "$c/verify.log"
cp "$c"/{result.json,*.csv,*.npz,poly11.C,chem.H,run.log,verify.log,replay.sh} /mnt/c/Users/14581/Documents/Codex/2026-11-19/referenced-chatgpt-conversation-this-is-an/outputs/Polymer-ReactorLab/POLY11/"$c"/
