import numpy as np,csv
from pathlib import Path
with open('regions.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Case','Zone','volume_ml','Tmin','Tmean_V','Tmax','Xmean_V_pct','Xmax_pct','volume_Xgt90_ml','volume_Tgt60.01_ml'])
 for root in (Path('../POLY07A'),Path('A'),Path('B')):
  if not (root/'fields.npz').exists():continue
  d=np.load(root/'fields.npz');x,y,z=d['C'].T*1000
  v=d['V']*1e6;X=d['X']*100;t=d['T']
  print(root, v.sum(),v.sum()/12.21*60, v[X>90].sum(),d['C'][np.argmax(X)]*1e3)
  for label,m in [('all',x==x),('inlet_leg',(x<=0)&(z<89.3142857)),('top_turn',z>=89.3142857),('return_leg',(x>0)&(z<89.3142857)&(z>=0)),('bottom_outlet',(x>0)&(z<0))]:
   w.writerow([root.name,label,v[m].sum(),t[m].min(),np.average(t[m],weights=v[m]),t[m].max(),np.average(X[m],weights=v[m]),X[m].max(),v[m&(X>90)].sum(),v[m&(t>60.01)].sum()])
