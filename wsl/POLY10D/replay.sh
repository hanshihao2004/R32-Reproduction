#!/bin/bash
source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
sed -i "s|EXE = .*|EXE = $PWD/poly10|" Make/files
wmake >build.log 2>&1 || { tail -20 build.log;exit 1; }
mpirun --bind-to none -np 8 ./poly10 -parallel >run.log 2>&1
reconstructPar -latestTime >recon.log 2>&1
