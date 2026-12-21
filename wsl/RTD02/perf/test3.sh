set -e
until [ "$(grep -c 'ClockTime' perf/test2.log)" = 5 ];do sleep 3;done
bash perf/bench.sh emptyM 12 tuned
bash perf/bench.sh smxC 12 tuned
