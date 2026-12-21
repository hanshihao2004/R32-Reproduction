set -e
bash perf/bench.sh emptyM 8 tuned
bash perf/bench.sh emptyM 10 tuned
bash perf/bench.sh smxC 4 base
bash perf/bench.sh smxC 8 tuned
bash perf/bench.sh smxC 10 tuned
