set -e
for n in 4 8 12;do bash perf/bench.sh emptyM $n base;done
