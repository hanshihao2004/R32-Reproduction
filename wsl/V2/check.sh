files=("$@");set --
source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
for f in "${files[@]}"; do
 ../audit "$f" || true
 surfaceCheck -checkSelfIntersection "$f" >"$f.log"
 grep -E 'min |self-intersecting|closed\.|illegal triangles' "$f.log"
done
