from pathlib import Path
src=Path('../POLY03_audit/baseline.py').read_text().split('sol=solve_ivp')[0]
exec(src.replace('kd*I-j','2*f*kd*I-j'))
keys='kd p pt a at b g l ss st tt'.split()
f=.5
base={i:globals()[i] for i in keys}
E=dict(zip(keys,[117.8,17.9,35.1,32.6,46.1,30.6,89.5,43.3,8.4,6.86,5.6]))
I0=feed[0]
def calc(name='',factor=1,temp=60):
 global f
 for key,val in base.items():
  globals()[key]=val*np.exp(E[key]*1000/8.314462618*(1/333.15-1/(temp+273.15)))*(factor if key==name else 1)
 f=.5*(factor if name=='f' else 1)
 feed[0]=I0*(factor if name=='I' else 1)
 sol=solve_ivp(rates,[0,600*(factor if name=='tau' else 1)],feed,method='BDF',rtol=1e-9,atol=1e-16)
 assert sol.success
 return 100*summary(sol.y[:,-1])['X']
with open('screen.csv','w',newline='') as file:
 w=csv.writer(file);w.writerow(['model','parameter','value','Xminus10_pct','Xbase_pct','Xplus10_pct','elasticity'])
 for model in ['POLY02','POLY03']:
  if model=='POLY03':
   base.update(pt=k(np.exp(14.5)*.001,30.1),b=k(np.exp(17.8),30.6));E['pt']=30.1
  x=calc()
  assert abs(x-100*json.load(open('../'+('POLY02' if model=='POLY02' else 'POLY03_audit')+'/result.json'))['PFR600']['X'])<1e-5
  for key in keys+['f','I','tau']:
   low,high=[calc(key,i) for i in [.9,1.1]]
   w.writerow([model,key,dict(base,f=.5,I=I0,tau=600)[key],low,x,high,(high-low)/(.2*x)])
   print(model,key,round(low,4),round(x,4),round(high,4))
  with open(model+'.csv','w',newline='') as extra:
   writer=csv.writer(extra);writer.writerow(['scenario','X_pct'])
   for label,v in [('Wako_V65',calc('kd',k(np.exp(34.18),28.97*4.184)/base['kd'])),('actual_tau',calc('tau',598.735013/600)),*[(str(t)+'C',calc(temp=t)) for t in [45,55,59,60,61,65,70]]]:
    print(model,label,v);writer.writerow([label,v])
