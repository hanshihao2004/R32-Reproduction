import numpy as np,json,re,csv,sys,os
from pathlib import Path
exec(Path('../POLY02/prep.py').read_text().split("phi,fi,fo=")[0])
for key in sys.argv[1:]:
 root=Path(key) if key!='05' else Path('../POLY05')
 t=root/str(max(int(i.name) for i in root.iterdir() if i.name.isdigit()))
 phi,fi,fo=read(t/'phi')
 L=len(phi)
 ib=own[L:L+len(fi)];ob=own[L+len(fi):L+len(fi)+len(fo)]
 def field(n):return read(t/n)[0]
 x=np.stack([field('Y'+str(k)) for k in range(17)],1)
 rho=1/(.4/857.6+.5/851.2+.1/747.8)
 T=field('theta')+45
 q=fo.sum()
 avg=lambda a:fo@a[ob]/q
 o=avg(x)
 A=1-x[:,2]/(.4*rho/.12817)
 I,J,M,E,IPA,S,U,B,P,W,Z,H,_,_,Q,L1,N=x.T
 Y=P+H
 def k(a,e):return a*np.exp(-1000*e/(8.314462618*(T+273.15)))
 p,pt=k(2.21e4,17.9),k(np.exp(14.5)*.001,30.1)
 term=.55*k(1.3e7,8.4)*S*S+1.7*k(4.83e5,6.86)*S*Y+.95*k(1.8e4,5.6)*Y**2
 mass=M*(p*J+(p+k(290,32.6))*S+(pt+k(200,46.1))*Y)
 src=V@mass/(.4*rho/.12817*q)
 hp=V@mass*.12817*604000 if key not in ['A','C'] else 0.
 log=(root/'run.log').read_text()
 z=np.array([line.split()[1:] for line in log.splitlines() if line.startswith('RESULT')],float)
 assert int(z[-1,0])==int(t.name)
 mu=field('nuLocal')*rho if key not in ['B','C'] else np.zeros_like(T)
 dp=fi@field('p')[ib]/fi.sum()*(998.2 if key in ['B','C'] else rho)
 adv=q*rho*2000*(avg(T)-45)
 s=dict(case=key,steps=int(t.name),sec=float(re.findall(r'ClockTime = ([0-9.]+)',log)[-1]),X=avg(A)*100,Tout=avg(T),Tmax=T.max(),hot=100*V[T>=100].sum()/V.sum(),Mn=128.17*o[15]/o[14],Mw=128.17*o[16]/o[15],D=o[16]*o[14]/o[15]**2,Iused=100*(1-o[0]/(.002*rho/.24837)),term=100*(V@term)/(q*o[14]),dp=dp,muOut=avg(mu) if mu.max()>0 else '',Qrxn=hp,QwallOut=-z[-1,7],QinletDiff=-z[-1,8],Qadv=adv,Eerror=(hp+z[-1,7]+z[-1,8]-adv)/max(hp,abs(adv)),Xerr=src-avg(A),qerr=q/2.035e-7-1,deltaX50=avg(A)-z[-51,1],deltaT50=T.max()-z[-51,3],minY=x.min(),Xmin=A.min(),Xmax=A.max())
 print(key,[(k,round(s[k],7)) for k in ('X','Tmax','D','Eerror','Xerr','deltaX50','deltaT50','minY')])
 if key!='05':
  np.savetxt(root/'history.csv',z,delimiter=',',header='iteration,X,Tout,Tmax,dp,muDiagnostic,Qrxn,QwallIn,QinDiff,Qadv,dT,change,Qout,muDiagMax',comments='')
  np.savez_compressed(root/'fields.npz',C=C,V=V,Y=x,T=T,X=A,U=read(t/'U',nc=3)[0].reshape(-1,3),p=field('p')*(998.2 if key in ['B','C'] else rho),nu=np.full_like(T,1.004e-6) if key in ["B","C"] else field('nuLocal'))
 Path(key+'.json').write_text(json.dumps(s,indent=2))

