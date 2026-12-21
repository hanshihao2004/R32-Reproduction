cases=("$@")
set --
source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
for c in "${cases[@]}";do
 python3 -s setup.py "$c"
 (
 cd "$c"
 decomposePar >log.decomp 2>&1
 mpirun --bind-to none -np 10 simpleFoam -parallel >log.flow 2>&1
 reconstructPar -latestTime >log.reconstruct 2>&1
 postProcess -func writeCellCentres -latestTime >log.C 2>&1
 postProcess -func writeCellVolumes -latestTime >log.V 2>&1
 )
done
