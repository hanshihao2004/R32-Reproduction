#!/usr/bin/env bash
set -e
# Run from the V2 distribution folder with the V1 models folder as argument.
src=$(realpath "${1:?pass V1 models directory}")
d=$(mktemp -d "$PWD/rebuilt.XXXXXXXX")
echo "$d"
mkdir "$d"/{checks,models}
cp -r src "$d/"
cd "$d"
for t in opt audit distance; do
 g++ -DNDEBUG -O2 -std=c++17 src/$t.cpp -lgmp -lmpfr -o "$t"
done
for name in fluid reactor small large stack empty_fluid empty_reactor shell fins cutaway; do
 ./opt "$src/$name.stl" raw.stl .065
 python3 -s src/improve.py raw.stl better.stl .025 .014
 python3 -s src/relax.py better.stl "models/$name.stl" .001
done
python3 -s src/scale.py
./audit models/*.stl > checks/CGAL.txt
./distance "$src/fluid.stl" models/fluid.stl >checks/deviation.txt
set --
source /usr/lib/openfoam/openfoam2606/etc/bashrc
for f in models/*.stl; do
 surfaceCheck -checkSelfIntersection "$f" > "checks/$(basename "$f").log"
 grep -q 'Surface is not self-intersecting' "checks/$(basename "$f").log"
done
