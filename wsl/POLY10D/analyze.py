from pathlib import Path
import sys,json,numpy as np
sys.argv=['audit','POLY10D']
s=Path('POLY06/audit.py').read_text().replace('==int(t.name)','==int(t.name)+350').replace("Path(key+'.json')","(root/'result.json')")
exec(s)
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
