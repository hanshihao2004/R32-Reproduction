source /usr/lib/openfoam/openfoam2606/etc/bashrc
set -e
wmake >build.log 2>&1
for mode in A B C D;do
 export CONTROL=$mode
 mkdir "$mode"
 cd "$mode"
 cp -r ../../POLY05/{0,constant,system} .
 for i in {0..7};do mkdir processor$i; cp -r ../../POLY05/processor$i/{0,constant} processor$i/;done
 sed -i 's/endTime 350/endTime 200/' system/controlDict
 date >>../status
 if mpirun --bind-to none -np 8 ../poly06 -parallel >run.log 2>&1;then
 reconstructPar -time 200 >recon.log 2>&1
 echo "$mode reconstructed" >>../status
 else echo "$mode failed" >>../status;fi
 cd ..
done
