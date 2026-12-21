from pathlib import Path
import re,numpy as np,csv
def read(file,d='d'):
 b=file.read_bytes()
 return [np.frombuffer(b,d,int(m[1]),m.end()) for m in re.finditer(rb'\n(\d+)\n\(',b)]
ps=[Path('processor%d'%i) for i in range(8)]
outs=[]
for p in ps:
 base=p/'constant/polyMesh'
 b=(base/'boundary').read_text()
 patch=re.search(r'\boutlet\s*\{([^}]*)',b)[1]
 n,start=[int(re.search(k+r'\s+(\d+)',patch)[1]) for k in ('nFaces','startFace')]
 outs.append(read(base/'owner','<i4')[0][start:start+n])
print([len(o) for o in outs])
rows=[]
for step in sorted(int(p.name) for p in ps[0].iterdir() if p.name.isdigit()):
 m=np.zeros(3);flow=0
 for p,idx in zip(ps,outs):
  if not len(idx):continue
  t=p/str(step)
  b=(t/'phi').read_bytes().split(b'outlet')[-1]
  match=re.search(rb'\n(\d+)\n\(',b)
  q=np.frombuffer(b,'d',len(idx),match.end())
  flow+=q.sum()
  m+=[q@read(t/('Y%d'%i))[0][idx] for i in (14,15,16)]
 rows.append([step+350,flow,128.17*m[1]/m[0],128.17*m[2]/m[1],m[0]*m[2]/m[1]**2])
print(rows)
with open('moments.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['iteration','flow_m3_s','Mn','Mw','D']);w.writerows(rows)
