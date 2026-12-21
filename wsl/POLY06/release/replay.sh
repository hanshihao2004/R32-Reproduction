#!/bin/bash
source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
sed -i "s|EXE = .*|EXE = $PWD/poly06|" Make/files
wmake >build.log 2>&1
for mode in A B C D; do
 export CONTROL=$mode
 mkdir "$mode"
 cp -r 0 constant system "$mode"/
 (
 cd "$mode"
 decomposePar >decomp.log 2>&1
 mpirun --bind-to none -np 8 ../poly06 -parallel >run.log 2>&1
 reconstructPar -latestTime >recon.log 2>&1
 )
done

