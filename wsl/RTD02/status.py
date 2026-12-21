from pipeline import *
import time,os
def tail(p):
 with open(p,'rb') as f:
  f.seek(max(0,p.stat().st_size-16384))
  return f.read().decode(errors='replace')
def report():
 s=['# RTD02 计算进度','',str(datetime.datetime.now().replace(microsecond=0)),'','## 网格与稳态流场','']
 for n in ['empty','smx']:
  for k in 'CMF':
   p=Path('../RTD01',n) if k=='C' else Path(n+k)
   c=(p/'log.check').read_text() if (p/'log.check').exists() else ''
   u=tail(p/'log.flow') if (p/'log.flow').exists() else ''
   cells=re.findall('cells: +([0-9]+)',c)
   s.append('- '+n+k+' '+(cells or ['待完成'])[0]+' '+('Mesh OK' if 'Mesh OK' in c else '待核验')+' '+('稳态收敛' if 'SIMPLE solution converged' in u else ''))
 s+=['','## 示踪剂计算','']
 for p in sorted(Path('.').glob('[LG]*')):
  if not (p/'log.run').exists():continue
  log=tail(p/'log.run')
  t=re.findall(r'^Time = (\S+)',log,re.M)
  end=3000 if p.name[0]=='G' else 1500
  F=re.findall('weightedAverage.* = (.*)',log)
  limits=re.findall('min/max.* = (.*)',log)
  s.append(f"- {p}  {(t or ['0'])[-1]} / {end} s，出口 F = {(F or ['-'])[-1]}，浓度范围 {(limits or ['-'])[-1]}")
 s+=['','L 表示固定流场，G 表示重力耦合。C、M、F 分别表示粗、中、细。时间为模拟物理时间。','','最近的队列记录','', '    '+tail(Path('queue.log')).strip().splitlines()[-1]]
 (out/'progress.tmp').write_text('\n'.join(s))
 (out/'progress.tmp').replace(out/'progress.md')
if __name__=='__main__':
 while True:
  try:
   report()
   if ' STOP code=' in tail(Path('queue.log')).strip().splitlines()[-1]:break
  except Exception as e:print(e,flush=True)
  time.sleep(60)
