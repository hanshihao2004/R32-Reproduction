#!/bin/bash
cd /home/han123/Polymer-ReactorLab/RTD03 || exit
exec 8>batch.lock
flock -n 8 || exit 2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec >> batch.log 2>&1
set -e
trap 'echo "$(date) Exit $?"' EXIT
echo "$(date) Start"
for n in empty smx; do
 d=G$n
 if [ ! -d "$d" ];then python3 -s case.py "$n" "$d" 900 0.003;fi
 if [ ! -e "$d/complete" ];then
 echo "$(date) running $d"
 bash run.sh "$d"
 python3 -s post.py "$n"
 touch "$d/complete"
 fi
done
