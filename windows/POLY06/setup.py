from pathlib import Path
s=Path('../POLY05/poly05.C').read_text()
s=s.replace('update();\nif(runTime.timeIndex()==0)p*=1400.;',"""char mode=std::getenv("CONTROL")[0];
bool fixed=mode=='B'||mode=='C';
double power=(mode=='A'||mode=='C')?0.:1.;
update();
if(!fixed)p*=(mode=='D'?100.:1400.);""").replace('auto update','char variant=std::getenv("CONTROL")[0];\nauto update').replace('nu[i]=','nu[i]=(variant==\'D\')?mix/chem::rho:(variant==\'B\'||variant==\'C\')?1.004e-6:').replace(' fvVectorMatrix mom',' if(!fixed){\n fvVectorMatrix mom').replace(' if(it>=15){',' }\n if(it>=15){').replace('==heat);','==power*heat);').replace('avg(p,in)*chem::rho','avg(p,in)*(fixed?998.2:chem::rho)').replace('<<src<<','<<power*src<<').replace('<<chem::rho<<endl','<<chem::rho<<endl')
Path('poly06.C').write_text(s)
Path('Make/files').write_text('poly06.C\n\nEXE = '+str(Path.cwd())+'/poly06\n')
Path('run.sh').write_text("""source /usr/lib/openfoam/openfoam2606/etc/bashrc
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
""")
