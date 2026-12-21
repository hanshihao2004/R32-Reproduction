from pathlib import Path
s=Path('../POLY11/verify.py').read_text().replace('POLY11','POLY13')
s=s.replace('1/(.4/857.6+.5/851.2+.1/747.8)','1/(.4/(920-1.04*45)+.5/(925-1.23*45)+.1/(806-.97*45))')
s=s.replace('k(np.exp(14.5)*.001,30.1)','k(1580,35.1)').replace("hp=V@mass*.12817*604000 if key not in ['A','C'] else 0.","hp=0.")
s=s.replace('adv=q*rho*2000*(avg(T)-45)','adv=z[-1,9]')
s=s[:s.index(' base=lambda')]+''' mu49=.00027+.72*np.exp(1.92*mix)
 rhof=field('rhoRel')*rho
 cp=field('capRel')*rho*2000/rhof
 lam=field('alpha')*rho*2000
 b=.4*(1-A)
 rr=1/(.5/(925-1.23*T)+.1/(806-.97*T)+b/(920-1.04*T)+(.4-b)/(1070-1.1*T))
 poly=lambda cf:np.polynomial.polynomial.polyval(tc,cf)
 cp0=(.5*poly([.00256,-7.01e-6,1.64e-8,3.2e-13])+.1*poly([.00601,-5.06e-5,1.84e-7,-1.78e-10])+b*poly([.00137,-3.66e-6,2.57e-8,-2.8e-11])+(.4-b)*poly([1.15e-4,5.03e-6,-2.67e-9,5.81e-13]))*1e6
 k0=.5*poly([.249,-3.47e-4,1.4e-8,-1.38e-10,2.89e-13])+.1*poly([.203,-2.24e-4,-3.1e-8,8.3e-11,-6.9e-14])+b*(.14-2.58e-4*T)+(.4-b)*.19
 def limits(x):return [float(x.min()),float(x.max())]
 assert np.isfinite(x).all() and np.isfinite(T).all()
 np.savez_compressed(root/'thermal.npz',rho=rhof,cp=cp,k=lam,mu=mu)
 s.update(rhoFeed=rho,muErr=max(abs(mu49/mu-1)),rhoErr=max(abs(rr/rhof-1)),cpErr=max(abs(cp0/cp-1)),kErr=max(abs(k0/lam-1)),rhoRange=limits(rhof),cpRange=limits(cp),kRange=limits(lam),Tmin=T.min(),Tmean=V@T/V.sum(),muMax=mu.max(),iter=int(z[-1,0]),iterations=len(z),massChainError=(o[2]+o[6]+o[9]+o[12]+o[15])/(.4*rho/.12817)-1)
'''+s[s.index(' print(key,'):]
s=s.replace('bath=ext*2*.0003*.22*(solid-60)',"""tsolid=solid+273.15
prim=lambda t:np.polynomial.polynomial.polyval(t,[0,-1.84,.0173/2,5.60e-5/3,8.08e-8/4,4.32e-11/5])
ksolid=np.polynomial.polynomial.polyval(tsolid,[-1.84,.0173,5.60e-5,8.08e-8,4.32e-11]) if key=='POLY13A' else np.full_like(solid,.22)
bath=ext*2*.0003*((prim(tsolid)-prim(333.15)) if key=='POLY13A' else .22*(solid-60))""")
s=s.replace('r.update(ppMax','r.update(kPP=limits(ksolid),ppMax').replace('bath.sum())/r[\'Qrxn\']','bath.sum())/abs(r[\'Qadv\'])')
s=s.replace("T=solid,shell=sh","T=solid,k=ksolid,shell=sh")
Path('verify.py').write_text(s)
