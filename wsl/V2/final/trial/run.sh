source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
ulimit -v 6291456
mkdir -p constant/triSurface
cp ../models/fluid_m.stl constant/triSurface/
blockMesh >log.block 2>&1
snappyHexMesh -overwrite >log.snappy 2>&1
checkMesh >log.check 2>&1
