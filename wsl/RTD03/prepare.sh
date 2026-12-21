set -e
for n in empty smx;do
 bash mesh.sh "$n"
 grep 'Mesh OK' "$n/log.check" && bash solve.sh "$n"
done
