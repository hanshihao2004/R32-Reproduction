from pathlib import Path
s=Path('../POLY07A/chem.H').read_text().split('double reaction')[0]
s=s.replace('namespace chem {','').replace('double temp;','thread_local double temp;').replace('const double ce','thread_local double ce')
a=s.index('temp=t;');b=s.index(' auto &[I')
r=s[a:b].replace('temp=t;const double ','temp=t;return {').replace(';\n','};\n')
names='kd p pt a at b g l ss st tt'.split()
for n in names:r=r.replace(n+'=k(','k(',1) if False else r
import re
r=re.sub(r'\b\w+=k\(','k(',r)
s=s[:s.index('void local')]+'using Rates=array<double,11>; Rates rates(double t){'+r+'}\nthread_local double ff;\n'+s[s.index('void local'):a].replace('double t','const Rates& rates')+'auto ['+','.join(names)+']=rates;\n'+s[b:].replace('kd*I)','ff*kd*I)')
t=Path('../POLY03_audit/full.cpp').read_text()
s='#include <bits/stdc++.h>\n#include <omp.h>\n'+s+t[t.index('template<class T>'):t.index('void show')]+ 'int main(){\n'+t[t.index(' FILE*f=fopen("input.bin"'):t.index(' if(argc>2)')].replace('fclose(f);','auto T=read<double>(f,n);auto init=read<F>(f,n);fclose(f);').replace('vector<F> field(n,feed);','')
Path('run.cpp').write_text(s+Path('sweep.txt').read_text())

