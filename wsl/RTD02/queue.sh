#!/bin/bash
cd /home/han123/Polymer-ReactorLab/RTD02 || exit
exec 8>lock
flock -n 8 || exit 2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec >>queue.log 2>&1
set -e
trap 'echo "$(date) STOP code=$?"' EXIT
echo "$(date) START"
if [ ! -f LemptyC/done ];then
 [ -d LemptyC ] || python3 case.py emptyC LemptyC 1500 0.01
 bash run LemptyC
 touch LemptyC/done
fi
python3 -s pipeline.py
