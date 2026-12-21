set -e
for n in empty smx; do
 python3 -s case.py "$n" "testG$n" 1.5 0.003
 bash run.sh "testG$n"
done
