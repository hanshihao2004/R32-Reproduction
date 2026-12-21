import numpy as np,csv,json
from pathlib import Path
def audit(path,gel):
 f=np.load(path/'fields.npz')
 v,T=f['V'],f['T']+273.15
 I,J,M,E,A,S,U,B,P,W,Z,H,_,_,Q,L,N=f['Y'].T
 y=P+H
 k=lambda a,e:a*np.exp(-1000*e/(8.314462618*T))
 p=k(2.21e4,17.9);pt=k(np.exp(14.5)*.001,30.1)
 rates=np.load(path/'gel.npz')['kt'] if gel else [k(1.3e7,8.4),k(4.83e5,6.86),k(1.8e4,5.6)]
 ss,st,tt=rates
 src=dict(IPA=.00141*A*(p*S+pt*y),EA=4e-5*E*(p*S+pt*y),BA=M*(k(290,32.6)*S+k(200,46.1)*y),beta=k(6.92e12,89.5)*P,ss=.55*ss*S*S,st=1.7*st*S*y,tt=.95*tt*y*y)
 vals={key:float(v@a*1e9) for key,a in src.items()}
 vals['sum']=sum(vals.values())
 return vals
b=audit(Path('../POLY07A'),False)
a=audit(Path('.'),True)
with open('chains.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['dead_chain_source','base_nmol_s','gel_nmol_s','delta_nmol_s','delta_share_pct'])
 for key in a:
  d=a[key]-b[key]
  row=[key,b[key],a[key],d,100*d/(a['sum']-b['sum'])]
  print(*row);w.writerow(row)

