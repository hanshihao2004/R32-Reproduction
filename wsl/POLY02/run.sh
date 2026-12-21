set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -std=c++17 -march=native -O3 full.cpp -o full
./full 3000 >log 2>&1
python3 -s verify.py >check.log
python3 -s sensitivity.py >sensitivity.log
python3 -s plot.py
