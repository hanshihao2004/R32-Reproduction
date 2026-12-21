cd /home/han123/Polymer-ReactorLab/RTD02 || exit
exec 7>watch.lock
flock -n 7 || exit
OPENBLAS_NUM_THREADS=1 python3 status.py >>watch.log 2>&1
