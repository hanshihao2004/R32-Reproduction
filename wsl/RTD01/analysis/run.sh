set -e
g++ -march=native -O3 step.cpp -o step
for dt in 5 2.5;do for c in empty smx;do time nice -n 10 ./step "$c" "$dt";done;done
