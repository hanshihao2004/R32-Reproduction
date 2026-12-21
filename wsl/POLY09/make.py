from pathlib import Path
s=Path('../POLY08/run.cpp').read_text().replace('array<double,11>','array<double,13>').replace('k(1.8e4,5.6)}','k(1.8e4,5.6),0,0}').replace('ss,st,tt]=','ss,st,tt,cs,ct]=').replace('ce*E+ca*A','ce*E+cs*A',1).replace('ce*E+ca*A','ce*E+ct*A').replace('ca*(p*S+pt*Y)','cs*p*S+ct*pt*Y')
s=s[:s.index('vector<string> labels')]+'''vector<string> labels={"R32","slope25.5","slope-16.5","Meisel9","Meisel8","Ketelsen","slope25.5_secondaryOnly"};
'''+s[s.index('vector<Rates> base'):]
s=s[:s.index(' if(key<11)')]+''' ce=4e-5;ds=.1;dx=.7;dt=.9;ff=1;
 for(int i=0;i<n;i++){
 auto &r=R[i];temp=T[i];
 r[11]=r[12]=.00141*exp(-1000*scale/8.314462618*(1/temp-1/353.15));
 if(key==3){r[11]=k(.336,1.4)/r[1];r[12]=k(1.26,265)/r[2];}
 if(key==4){r[11]=k(4.90e5,43.4)/r[1];r[12]=k(3.55e4,54.1)/r[2];}
 if(key==5)r[11]=r[12]=.00245;
 if(key==6)r[12]=.00141;
 }
'''+s[s.index(' double prev'):]
s=s[:s.index('solve(17,1);')].replace('key==17','key==0').replace('key!=17','key!=0').replace('key,factor','key,anchorDeltaE_kJ_if_used')+'''solve(0,0);
double de[]={0,25.5,-16.5,0,0,0,25.5};
#pragma omp parallel for num_threads(6)
for(int i=1;i<=6;i++)solve(i,de[i]);
}'''
Path('ipa.cpp').write_text(s)
