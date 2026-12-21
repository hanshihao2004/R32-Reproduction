cd /home/han123/Polymer-ReactorLab/RTD02 || exit
exec 9>ensure.lock
flock -n 9 || exit
exec >>ensure.log 2>&1
set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
while pgrep -fx 'bash build.sh' >/dev/null;do sleep 45;done
for n in smxM smxF;do
 if grep -q 'SIMPLE solution converged' "$n/log.flow" 2>/dev/null && grep -q 'End' "$n/log.V" 2>/dev/null;then continue; fi
 if [ ! -e "$n" ];then bash mesh.sh "$n";fi
 if [ ! -d "$n/0" ] && grep -q 'Mesh OK' "$n/log.check";then bash solve.sh "$n";continue;fi
 mkdir -p recovery
 cp -r source mesh.sh mesh.py setup.py solve.sh recovery/
 cd recovery
 [ -d "$n" ] || bash mesh.sh "$n"
 bash solve.sh "$n"
 cd ..
done
