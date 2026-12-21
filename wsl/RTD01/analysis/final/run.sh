set -e
g++ -march=native -O3 step.cpp -o step
for c in empty smx; do time nice -n 10 ./step "$c" 2.5;done
