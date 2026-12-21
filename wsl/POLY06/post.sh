set -e
export OPENBLAS_NUM_THREADS=1
dst=/mnt/c/Users/14581/Documents/Codex/2026-11-19/referenced-chatgpt-conversation-this-is-an/outputs/Polymer-ReactorLab/POLY06
mkdir -p "$dst"
cp *.C chem.H audit.py setup.py run.sh 05.json "$dst"
for i in A B C D; do
 while ! grep -q "^$i " status;do sleep 5;done
 if grep -q "$i failed" status;then continue;fi
 python3 -s audit.py $i >>stats.log 2>&1
 mkdir -p "$dst/$i"
 cp "$i"/{fields.npz,history.csv,run.log} "$i.json" "$dst/$i"
done
