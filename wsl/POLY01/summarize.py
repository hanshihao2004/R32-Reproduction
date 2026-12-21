import numpy as np,csv,json
from pathlib import Path
rows=[]
for n in ['empty','smx']:
 f=np.load('../RTD01/'+n+'/flow.npz')
 for t in [20,45,60]:
  tag=n+str(t)
  a=json.load(open(tag+'.json'))
  I,M,P=np.load(tag+'.npy').T
  assert np.allclose(M+P,a['M0']) and min(P)>=0
  flux=np.average(P[f['ob']],weights=f['fo'])/a['M0']
  assert abs(flux-a['X'])<1e-10
  a['integrated_X']=np.dot(f['V'],(a['kp']+a['ktr'])*np.sqrt(a['kd']*I/a['kt'])*M+a['kd']*I)/a['monomer_in']
  assert abs(a['integrated_X']-a['X'])<1e-5
  a['field_min_X']=min(P)/a['M0'];a['field_max_X']=max(P)/a['M0']
  rows.append(a)
  print(tag,*[round(a[k],8) for k in ('X','PFR','I_conversion','closure','seconds','field_max_X')])
with open('summary.csv','w') as h:
 w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
