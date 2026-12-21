import numpy as np,csv
from pathlib import Path
f=np.load('../POLY07A/fields.npz')
t=f['T'];v=f['V']
I,J,M,E,A,S,U,B,P,W,Z,H,F,K,Q,L,N=f['Y'].T
Y=P+H
def k(a,e,t=t):return a*np.exp(-1000*e/8.314462618/(t+273.15))
p=k(2.21e4,17.9);pt=k(np.exp(14.5)*.001,30.1)
ss=k(1.30e7,8.4);st=k(4.83e5,6.86);tt=k(1.8e4,5.6)
ipa=.00141*A*(p*S+pt*Y)
poly=k(6.7e4,43.3)*L*S
cross=st*S*Y
total=ipa+4e-5*E*(p*S+pt*Y)+M*(k(290,32.6)*S+k(200,46.1)*Y)+k(6.92e12,89.5)*P+.55*ss*S*S+1.7*cross+.95*tt*Y*Y
for name,r in [('IPA',ipa),('poly',poly),('cross',cross)]:
 print(name,'mol/s',v@r,'event weighted T',v@(r*t)/(v@r))
print('IPA share of Q0',v@ipa/(v@total),'cross share of Q0',1.7*(v@cross)/(v@total),'tertiary IPA share',v@(.00141*A*pt*Y)/(v@ipa))
with open('bins.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['T_low','T_high_exclusive','vol_pct','IPA_events_pct','poly_events_pct','cross_events_pct'])
 for a,b in [(45,60),(60,70),(70,75),(75,80),(80,83)]:
  mask=(t>=a)&(t<b)
  row=[a,b]+[100*(v[mask]@r[mask])/(v@r) for r in [np.ones_like(v),ipa,poly,cross]]
  print(row);w.writerow(row)
for T in [45,60,75.7,80,82.67]:print(T,k(2.21e4,17.9,T)*.00141,k(np.exp(14.5)*.001,30.1,T)*.00141,k(6.7e4,43.3,T))

