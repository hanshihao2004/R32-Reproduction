name=$1
set --
source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
ulimit -v 11010048
python3 -s mesh.py "$name"
cd "$name"
blockMesh > log.block 2>&1
snappyHexMesh -overwrite >log.snap 2>&1
checkMesh >log.check 2>&1
touch "$name.foam"
