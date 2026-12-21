from pathlib import Path
import sys,json,numpy as np
sys.argv=['audit','POLY10D']
import numpy as np,json,re,csv,sys,os
from pathlib import Path
from pathlib import Path
import numpy as np,sys,re,json
def read(f,d='<f8',nc=1):
 b=f.read_bytes()
 return [np.frombuffer(b,d,int(m[1])*nc,m.end()) for m in re.finditer(rb'\n(\d+)\n\(',b)]
geo=np.load('geometry.npz')
C,V,own=[geo[j] for j in ('C','V','own')]
for key in sys.argv[1:]:
 root=Path('.')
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
 tc=T+273.15
 m0=.5*np.exp(-8.8+558/tc-.00198*tc-3.68e-6*tc**2)+.1*np.exp(-14+2440/tc-.000637*tc-1.56e-6*tc**2)+.4*2.65e-5*np.exp(799/(tc-64.4))
 mix=m0+.4*A*(.00064*np.exp(1400/(tc-171))-2.65e-5*np.exp(799/(tc-64.4)))
 fit=lambda m:.00027+.71574*np.exp(1.9192*m)
 eta=fit(mix)/fit(m0)
 rates=np.array([k(1.3e7,8.4),k(4.83e5,6.86),k(1.8e4,5.6)])
 ar=1250*np.array([p,(p+pt)/2,pt])/rates
 factors=(1/eta+ar*(1-A))/(1+ar)
 events=np.array([.5*S**2,S*Y,.5*Y**2])*rates*factors
 term=np.array([1.1,1.7,1.9])@events
 np.savez_compressed('gel.npz',ratio=eta,factors=factors,kt=rates*factors)
 mass=M*(p*J+(p+k(290,32.6))*S+(pt+k(200,46.1))*Y)
 src=V@mass/(.4*rho/.12817*q)
 hp=V@mass*.12817*604000 if key not in ['A','C'] else 0.
 log=(root/'run.log').read_text()
 z=np.array([line.split()[1:] for line in log.splitlines() if line.startswith('RESULT')],float)
 assert int(z[-1,0])==int(t.name)+350
 mu=field('nuLocal')*rho if key not in ['B','C'] else np.zeros_like(T)
 dp=fi@field('p')[ib]/fi.sum()*(998.2 if key in ['B','C'] else rho)
 adv=q*rho*2000*(avg(T)-45)
 s=dict(case=key,steps=int(t.name),sec=float(re.findall(r'ClockTime = ([0-9.]+)',log)[-1]),X=avg(A)*100,Tout=avg(T),Tmax=T.max(),hot=100*V[T>=100].sum()/V.sum(),Mn=128.17*o[15]/o[14],Mw=128.17*o[16]/o[15],D=o[16]*o[14]/o[15]**2,Iused=100*(1-o[0]/(.002*rho/.24837)),term=100*(V@term)/(q*o[14]),dp=dp,muOut=avg(mu) if mu.max()>0 else '',Qrxn=hp,QwallOut=-z[-1,7],QinletDiff=-z[-1,8],Qadv=adv,Eerror=(hp+z[-1,7]+z[-1,8]-adv)/max(hp,abs(adv)),Xerr=src-avg(A),qerr=q/2.035e-7-1,deltaX50=avg(A)-z[-51,1],deltaT50=T.max()-z[-51,3],minY=x.min(),Xmin=A.min(),Xmax=A.max())
 s.update(eventShare=(events@V/(events@V).sum()).tolist(),fvolume=(factors@V/V.sum()).tolist(),ratioMean=float(eta@V/V.sum()),ratioMax=eta.max(),muError=np.max(abs(mu/(.00027+.72*np.exp(1.92*mix))-1)),iter=int(z[-1,0]),iterations=len(z),massChainError=(o[2]+o[6]+o[9]+o[12]+o[15])/(.4*rho/.12817)-1)
 print(key,[(k,round(s[k],7)) for k in ('X','Tmax','D','Eerror','Xerr','deltaX50','deltaT50','minY')])
 if key!='05':
  np.savetxt(root/'history.csv',z,delimiter=',',header='iteration,X,Tout,Tmax,dp,muDiagnostic,Qrxn,QwallIn,QinDiff,Qadv,dT,change,Qout,muDiagMax',comments='')
  np.savez_compressed(root/'fields.npz',C=C,V=V,Y=x,T=T,X=A,U=read(t/'U',nc=3)[0].reshape(-1,3),p=field('p')*(998.2 if key in ['B','C'] else rho),nu=np.full_like(T,1.004e-6) if key in ["B","C"] else field('nuLocal'))
 (root/'result.json').write_text(json.dumps(s,indent=2))


a=np.load(root/'grid.npz')
ix=a['ix'];w=a['weights'];ns=len(a['xyz']);ext=np.load(root/'ext_new.npy')
pp=np.fromfile(root/('pp%d.bin'%z[-1,0]),'d')
solid=pp[:ns]+45
tf,ts,g=pp[ns:].reshape(3,-1)
qf=(tf-ts)*g
qs=(((tf[:,None]+45)-solid[ix])*g[:,None]*w)
bath=ext*2*.0003*.22*(solid-60)
sh=np.load(root/'ppShell.npy')
prev=np.load(root/'shell.npy')
cl=(sh[ix]*w).sum(1)>=.5
r=json.loads((root/'result.json').read_text())
r.update(ppMax=solid.max(),ppMin=solid.min(),Qbath=bath.sum(),Qinterface=qf.sum(),QsmxNet=qs[~sh[ix]].sum(),QsmxAbsorb=qs[~sh[ix]].clip(min=0).sum(),QsmxReturn=-qs[~sh[ix]].clip(max=0).sum(),QshellNet=qs[sh[ix]].sum(),QbathCool=bath.clip(min=0).sum(),QbathWarm=-bath.clip(max=0).sum(),Qdiff=qf.sum()-bath.sum(),QfluidDiff=r['QwallOut']-qf.sum(),Etotal=(r['Qrxn']-r['Qadv']-r['QinletDiff']-bath.sum())/r['Qrxn'],Tpeak_mm=(1000*C[T.argmax()]).tolist(),shellArea_mm2=a['area'][cl].sum(),prevArea_mm2=a['area'][prev].sum(),lostArea_mm2=a['area'][cl&~prev].sum(),extraArea_mm2=a['area'][~cl&prev].sum())
print(json.dumps(r,indent=2))
(root/'result.json').write_text(json.dumps(r,indent=2))
np.savez_compressed(root/'solid.npz',mm=a['xyz'],T=solid,shell=sh,Qbath=bath)
np.savez_compressed(root/'interface.npz',mm=a['cf'],Q=qf,area_mm2=a['area'],shell=cl)
np.savetxt(root/'solid.csv',np.array([l.split()[1:] for l in log.splitlines() if l.startswith('SOLID')],float),delimiter=',',header='index,Qbath_W,Qinterface_W,Tmax_C,Tmin_C,change_K',comments='')
