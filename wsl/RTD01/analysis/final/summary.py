import numpy as np,json,csv
from pathlib import Path
def refs(j):
 a=json.load(open('../fig%d.json'%j))
 x0,x1,y0,y1=(475.652,643.092,659.53,567.22) if j==5 else (475.385,643.062,167.389,74.95)
 ans=[]
 for color in ([1,0,0],[0,0,1],[0,1,0]):
  paths=[p for c,p in a if c==color]
  if color[0]:paths=[p for p in paths if abs(p[0][1]-(596.8 if j==5 else 98.8))>.12 or p[0][0]<566]
  else:paths=[p for p in paths if len(p)>15]
  x,y=np.vstack(paths).T
  t=(x-x0)*3000/(x1-x0);f=(y0-y)/(y0-y1)
  ii=np.argsort(t,kind='stable');ans.append((t[ii],f[ii]))
 return ans
def times(t,f):
 return [np.interp(k,np.maximum.accumulate(f),t) for k in [.01,.1,.5,.9,.99]]
def calc(name,j):
 a=np.loadtxt(name+'2.5.csv',skiprows=1,delimiter=',')
 t,f,V,bal,sweeps,lo,hi=a.T
 assert t[-1]==14400 and lo.min()>-1e-5 and hi.max()<1.0001
 dt=np.diff(t);tm=t[:-1]+dt*.5;df=np.diff(f);e=df/dt
 mu=np.trapz(1-f,t);m1=(tm@df)/df.sum()
 std=np.sqrt(((tm-m1)**2@df)/df.sum())
 E=np.gradient(f,t)
 tau=json.load(open('../../'+name+'/flow.json'))['tau']
 metrics=dict(t01=times(t,f)[0],t10=times(t,f)[1],t50=times(t,f)[2],t90=times(t,f)[3],t99=times(t,f)[4],width=times(t,f)[3]-times(t,f)[1],peak_time=tm[e.argmax()],peak_per_s=e.max(),mean_trunc=m1,mean_survival=mu,std_trunc=std,cv=std/m1,F300=np.interp(300,t,f),F450=np.interp(450,t,f),F600=np.interp(600,t,f),tail1200=1-np.interp(1200,t,f),Fend=f[-1],max_balance=abs(bal).max(),tau=tau,min_dF=df.min(),minC=lo.min(),maxC=hi.max())
 t5,f5=np.loadtxt('../'+name+'5.csv',delimiter=',',skiprows=1).T[:2]
 metrics['start_and_dt_max_F_change']=abs(np.interp(t5,t,f)-f5).max()
 assert abs(mu-tau)<.5
 np.savetxt(name+'_RTD.csv',np.c_[t,f,20*f,E,1-f,V,bal],header='time_s,F,Cout_mol_m3,E_per_s,one_minus_F,inventory_div_Q_s,balance_div_Q',delimiter=',',comments='',fmt='%.10g')
 ref=refs(j)
 comp=[]
 for key,(x,y) in zip(['sim_no_gravity','experiment_1','experiment_2'],ref):
  tt=np.arange(0,1101,10)
  err=np.interp(tt,t,f)-np.interp(tt,x,y)
  comp.append([name,key,*times(x,y)[1:4],abs(err).mean(),np.sqrt(np.mean(err**2))])
 return metrics,comp
if __name__=='__main__':
 allstats={};c=[]
 for i,name in enumerate(('empty','smx')):
  m,comp=calc(name,5+i)
  print(name,m,comp);allstats[name]=m;c+=comp
 Path('metrics.json').write_text(json.dumps(allstats,indent=2))
 for fname,rows in [('comparison.csv',[['case','R32_curve','t10_s','t50_s','t90_s','F_MAE_0_1100','F_RMSE_0_1100']]+c),('metrics.csv',[['case',*m.keys()]]+[[k,*v.values()] for k,v in allstats.items()])]:
  with open(fname,'w') as f:csv.writer(f).writerows(rows)
