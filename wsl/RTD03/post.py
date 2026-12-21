from pathlib import Path
import numpy as np,sys,datetime,json,re
out=Path(Path('destination').read_text().strip())
def data(p,k):
 a=[]
 for f in sorted((p/'postProcessing'/k).glob('*/*.dat'),key=lambda x:float(x.parent.name)):
  start=float(f.parent.name)
  rows=[line for line in f.read_text().splitlines(keepends=True) if line.endswith('\n') and not line.startswith('#') and line.strip()]
  if not rows:continue
  b=np.loadtxt(rows,ndmin=2)
  a=[r for r in a if r[0]<=start]+list(b)
 return np.array(a)
def analyze(n,final=False,test=False):
 p=Path(('testG' if test else 'G')+n)
 fields=[data(p,k) for k in ['outF','outQ','hold','limits']]
 count=min(map(len,fields))
 assert count>1
 t,f=fields[0][:count].T
 assert all(np.array_equal(t,b[:count,0]) for b in fields)
 q,V=fields[1][:count,1],fields[2][:count,1]
 lo,hi=fields[3][:count,1:].T
 Q=(17.56 if n=='empty' else 12.21)/6e7
 dt=np.diff(np.r_[0,t])
 assert dt.min()>0
 bal=(V+np.cumsum(q*f*dt)-t*Q)/(t*Q)
 name=('pilot_' if test else '')+n
 target=out/(name+'.csv')
 tmp=target.with_suffix('.tmp')
 np.savetxt(tmp,np.c_[t,f,f*20,np.gradient(f,t),q,V,lo,hi,bal],delimiter=',',header='time_s,F,Cout_mol_m3,dF_dt_s_inv,Qout_m3_s,inventory_m3,minC_norm,maxC_norm,advective_balance_rel',comments='',fmt='%.12g')
 tmp.replace(target)
 m=dict(time_s=t[-1],F=f[-1],minimum=lo.min(),maximum=hi.max(),max_flow_error=max(abs(q/Q-1)),balance_end=bal[-1])
 for v in [10,50,90]:
  m['t%d'%v]=float(np.interp(v/100,np.maximum.accumulate(f),t)) if max(f)>=v/100 else None
 if final:
  assert abs(t[-1]-900)<.05
  m['quality_review']=bool(lo.min()<-.005 or hi.max()>1.005 or m['max_flow_error']>.001 or abs(bal[-1])>.001)
  (out/(name+'.json')).write_text(json.dumps(m,indent=2))
  import matplotlib
  matplotlib.use('Agg')
  import matplotlib.pyplot as plt
  fig,ax=plt.subplots(1,2,figsize=(11,4),layout='constrained')
  for k in ['empty','smx']:
   if not (out/(k+'.json')).exists():continue
   x,y=np.loadtxt(out/(k+'.csv'),delimiter=',',skiprows=1,usecols=(0,1)).T
   u=np.arange(901);z=np.interp(u,np.r_[0,x],np.r_[0,y])
   for a,l in zip(ax,[z,np.gradient(z)]):a.plot(u,l,label=k)
  for a,l in zip(ax,['F(t)','dF/dt (1/s), 1 s sampling']):a.set(xlabel='Time (s)',ylabel=l);a.legend();a.grid(alpha=.2)
  fig.savefig(out/'RTD03.png',dpi=180)
 return m
if __name__=='__main__':print(analyze(sys.argv[1],True))
