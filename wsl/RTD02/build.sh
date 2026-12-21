set -e
for n in emptyM emptyF smxM smxF;do
 echo "$n $(date)"
 if [ ! -d "$n" ]; then bash mesh.sh "$n"; fi
 if ! grep -q 'Mesh OK' "$n/log.check";then echo "mesh failure $n"; continue; fi
 if [ ! -e "$n/log.reconstruct" ];then bash solve.sh "$n";fi
done
