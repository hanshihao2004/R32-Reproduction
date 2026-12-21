set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -O3 -march=native -shared -fPIC gs.cpp -o gs.so
for n in smx empty;do python3 -s model.py "$n" solve;done
