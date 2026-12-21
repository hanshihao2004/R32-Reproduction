from pathlib import Path
import re,csv,numpy as np
rows=[]
for p in sorted(Path('.').glob('G_*_a')):
 s=(p/'log.run').read_text()
 if 'Finalising parallel run' not in s:continue
 _,n,k,mode,_=p.name.split('_')
 def get(key):return np.loadtxt(next((p/'postProcessing'/key).glob('0/*.dat')))
 t,v=get('hold').T
 q=get('outQ')[:,1]
 lo,hi=get('limits')[:,1:].T
 Q=(17.56 if n=='emptyM' else 12.21)/6e7
 clk=np.array(re.findall('ExecutionTime = ([.0-9]+) s  ClockTime = ([.0-9]+)',s),float)
 local=np.array(re.findall('continuity errors : sum local = (.*?),',s),float)
 its=np.array(re.findall('Solving for p_rgh, .*?No Iterations (\d+)',s),float)
 assert len(t)==len(clk)==len(local)//4
 rows.append(dict(mesh=n,ranks=int(k),mode=mode,steps=len(t),physical_s=t[-1],clock_s=clk[-1,1],cpu_s=clk[-1,0],cpu_per_step_after2=(clk[-1,0]-clk[1,0])/(len(t)-2),p_iters_per_step=its.sum()/len(t),max_Q_err=max(abs(q/Q-1)),max_final_continuity=max(local[3::4]),lo=min(lo),hi=max(hi),inventory=v[-1]))
for a in rows:
 b=next(r for r in rows if r['mesh']==a['mesh'] and r['ranks']==4)
 a.update(speedup=b['clock_s']/a['clock_s'],inventory_rel=abs(a['inventory']/b['inventory']-1))
 print(a['mesh'],a['ranks'],a['mode'],a['steps'],a['clock_s'],round(a['cpu_per_step_after2'],3),a['max_Q_err'],a['inventory_rel'],a['max_final_continuity'])
with open('perf/bench.csv','w') as h:
 w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
