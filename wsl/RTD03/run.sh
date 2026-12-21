d=$1
set --
source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
cd "$d"
if [ ! -d processor0 ];then decomposePar >log.decomp 2>&1;fi
nice -n 8 mpirun --bind-to none -np 10 buoyantBoussinesqPimpleFoam -parallel >>log.run 2>&1
