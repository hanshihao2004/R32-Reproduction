import os,sys
if __name__=="__main__" and not sys.flags.no_user_site:os.execv(sys.executable,[sys.executable,"-s",*sys.argv])
from pathlib import Path
import numpy as np,subprocess as sp,json,re,datetime
out=Path(Path('destination').read_text().strip())
def get(p,key):
 files=sorted((p/'postProcessing'/key).glob('*/*.dat'),key=lambda x:float(x.parent.name))
 a=np.zeros((0,3 if key=='limits' else 2))
 for f in files:
  b=np.loadtxt(f,ndmin=2)
  if b.size:a=np.vstack((a[a[:,0]<=float(f.parent.name)],b))
 return a
def data(p):
 f,q,v,l=[get(p,k) for k in ('outF','outQ','hold','limits')]
 assert all(np.array_equal(f[:,0],b[:,0]) for b in [q,v,l])
 return np.column_stack([f,q[:,1],v[:,1],l[:,1:]])
def analyze(p,end):
 a=data(p)
 assert np.isfinite(a).all() and abs(a[-1,0]-end)<1e-5
 t,f,q,v,lo,hi=a.T
 h=np.diff(np.r_[0,t])
 assert min(h)>0 and max(h)<0.101
 Q=(17.56 if 'empty' in p.name else 12.21)/6e7
 balance=(v+np.cumsum(h*q*f)-Q*t)/(Q*t)
 np.savetxt(out/(p.name+'.csv'),np.c_[a,balance],delimiter=',',header='t_s,F,Qout_m3_s,inventory_m3,minT,maxT,cumulative_advective_imbalance',comments='',fmt='%.11g')
 assert lo.min()>-0.005 and hi.max()<1.005 and abs(balance[-1])<0.001 and np.max(abs(q/Q-1))<0.005,(p,lo.min(),hi.max(),balance[-1],max(abs(q/Q-1)))
 assert f.max()>=.90,(p,'t90 not reached')
 ts=np.interp([.1,.5,.9],np.maximum.accumulate(f),t)
 m=dict(zip(['t10','t50','t90'],ts))
 m.update(width=ts[2]-ts[0],tail1200=1-np.interp(1200,t,f),endF=f[-1],minT=lo.min(),maxT=hi.max(),advective_balance=balance[-1],integral_1mF_truncated=np.trapz(np.r_[1,1-f],np.r_[0,t]))
 (out/(p.name+'.json')).write_text(json.dumps(m,indent=2))
 from charts import plot
 plot("empty" if "empty" in p.name else "smx")
 return ts,np.interp(np.arange(1501),np.r_[0,t],np.r_[0,f]),m
def run(n,g=False):
 p=Path(('G' if g else 'L')+n)
 end=3000 if g else 1500
 print(datetime.datetime.now(),p,flush=True)
 if not p.exists():sp.run(['python3','case.py',n,str(p),str(end),'0.003' if g else '0.01'],check=True)
 if not (p/'done').exists():
  sp.run(['bash','run',str(p)],check=True)
  (p/'done').touch()
 return analyze(p,end)
def compare(a,b):
 rel=abs(a[0]/b[0]-1)
 return dict(max_time_rel=float(max(rel)),width_rel=abs(a[2]['width']/b[2]['width']-1),rmse=np.sqrt(np.mean((a[1]-b[1])**2)),max_F=abs(a[1]-b[1]).max())
def main():
 choices={}
 for n in ['empty','smx']:
  c,m,f=[run(n+k) for k in 'CMF']
  cm,mf=compare(c,m),compare(m,f)
  ok=mf['max_time_rel']<=.02 and mf['width_rel']<=.03 and mf['rmse']<=.01 and mf['max_F']<=.03 and (mf['rmse']<=cm['rmse'] or mf['rmse']<.003)
  choices[n]=dict(CM=cm,MF=mf,pass_M=bool(ok),selected=n+('M' if ok else 'F'),status='M within tolerance' if ok else 'finest available only, independence unconfirmed')
  (out/'selection.json').write_text(json.dumps(choices,indent=2))
 for a in choices.values():run(a['selected'],True)
if __name__=='__main__':main()
