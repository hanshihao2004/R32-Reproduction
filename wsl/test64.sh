.venv/bin/python generate.py "$1" > "$1.log" || exit
source /usr/lib/openfoam/openfoam2606/etc/bashrc
for f in small large fluid reactor;do surfaceCheck -checkSelfIntersection "$1/${f}64.stl" > "$1/$f.check"; grep -E 'intersecting|no self|unconnected|not closed|illegal triangles' "$1/$f.check"; done
cat "$1.log" |head -14
