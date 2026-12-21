set -e
for name in fluid reactor small large stack empty_fluid empty_reactor shell fins cutaway; do
 ./opt ../release/models/$name.stl raw.stl .065
 python3 -s improve.py raw.stl better.stl .025 .014
 python3 -s relax.py better.stl trial/$name.stl .001
done
bash check.sh trial/*.stl
