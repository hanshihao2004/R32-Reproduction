from pathlib import Path
s=Path('../POLY03_audit/full.cpp').read_text()
r=s.split('const double kd=')[1].split(';')[0]
s=s.replace('333.15','temp').replace('double k(double','double temp=333.15; double k(double').replace('const double kd='+r+';','').replace(' auto &[I',' const double kd='+r+';\n auto &[I')
s=s.replace('F old=field[i];','temp=318.15+15.*i/n; F old=field[i];')
s=s.replace('double err=0;for','double err=0;for')
Path('bench.cpp').write_text(s)
