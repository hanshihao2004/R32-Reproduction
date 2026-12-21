#!/bin/bash
name=$1; np=$2; mode=$3; stop=${4:-0.07}; tag=${5:-a}
set --
source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
d=G_${name}_${np}_${mode}_$tag
python3 -s case.py "$name" "$d" "$stop" 0.003
cd "$d"
sed -i "s/numberOfSubdomains 4/numberOfSubdomains $np/" system/decomposeParDict
if [[ $mode == tuned ]]; then
 sed -i 's/tolerance 1e-8; relTol 0.02/tolerance 1e-7; relTol 0.05; nFinestSweeps 2; nCellsInCoarsestLevel 80/' system/fvSolution
fi
decomposePar > log.decomp 2>&1
nice -n 8 mpirun --use-hwthread-cpus --bind-to none -np "$np" buoyantBoussinesqPimpleFoam -parallel > log.run 2>&1
tail -3 log.run
grep 'ExecutionTime' log.run|tail -1
