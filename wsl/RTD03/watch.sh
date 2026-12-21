cd /home/han123/Polymer-ReactorLab/RTD03 || exit
exec 7>monitor.lock
flock -n 7 || exit
OPENBLAS_NUM_THREADS=1 python3 -s monitor.py >> monitor.log 2>&1
