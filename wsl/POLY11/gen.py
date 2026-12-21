from pathlib import Path
s=Path('../POLY07A/verify.py').read_text()
s=s[:s.index('sys.argv=')]+'''key=sys.argv[1]
assert key in ['A','B']
import re
'''+s[s.index('def read'):s.index('own=read')]+"""geo=np.load('geometry.npz')
C,V,own=[geo[j] for j in ('C','V','own')]
root=Path(key)
for key in ['POLY11'+key]:
"""+s[s.index(' t=root/str'):]
s=s.replace("root/'grid.npz'","'grid.npz'").replace("root/'ext_new.npy'","'ext_new.npy'").replace("root/'ppShell.npy'","'ppShell.npy'").replace("root/'shell.npy'","'shell.npy'")
s=s.replace(" print(key,", """ tc=T+273.15
 m0=.5*np.exp(-8.8+558/tc-.00198*tc-3.68e-6*tc**2)+.1*np.exp(-14+2440/tc-.000637*tc-1.56e-6*tc**2)+.4*2.65e-5*np.exp(799/(tc-64.4))
 mix=m0+.4*A*(.00064*np.exp(1400/(tc-171))-2.65e-5*np.exp(799/(tc-64.4)))
 base=lambda m:.00027+.72*np.exp(1.92*m)
 mw=128.17*N/L1
 mn=128.17*L1/Q
 D=mw/mn
 fw=(mw/172178.73525315087)**.70
 fd=(D/2.4906799643613864)**(-.105)
 f=fw*fd if key=='POLY11B' else fw
 pred=base(m0)+f*(base(mix)-base(m0))
 assert np.isfinite(x).all() and np.all(mu>0) and np.all(D>0.999999)
 np.savez_compressed(root/'rheology.npz',Mn=mn,Mw=mw,D=D,mu=mu,factor=f,fw=fw,fd=fd,mu_uncorrected=base(mix))
 s.update(muErr=max(abs(pred/mu-1)),volumeMeanMu=V@mu/V.sum(),muMax=mu.max(),muMin=mu.min(),iter=int(z[-1,0]),iterations=len(z),massChainError=(o[2]+o[6]+o[9]+o[12]+o[15])/(.4*rho/.12817)-1,Dmin=D.min(),Dmax=D.max(),MwMin=mw.min(),MwMax=mw.max(),Fmean=V@f/V.sum(),Fmax=f.max(),Fmin=f.min())
 print(key,""")
Path('verify.py').write_text(s)
