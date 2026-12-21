#!/bin/bash
source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
sed -i "s|EXE = .*|EXE = $PWD/poly07|" Make/files
wmake >build.log 2>&1
mpirun --bind-to none -np 8 ./poly07 -parallel >run.log 2>&1
reconstructPar -latestTime >recon2.log 2>&1

