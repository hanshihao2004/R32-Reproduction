from pathlib import Path
import re,numpy as np
for n,q in [('empty',17.56),('smx',12.21)]:
 p=Path('testG'+n)
 s=(p/'log.run').read_text()
 assert 'Finalising parallel run' in s
 def read(k):return np.loadtxt(next((p/'postProcessing'/k/'0').glob('*.dat')))
 t,u,v=read('limits').T
 err=max(abs(read('outQ')[:,1]*6e7/q-1))
 co=np.array(re.findall('Courant Number mean: .*? max: (.*)',s),float)
 print(n,len(t),t[-1],min(u),max(v),err,max(co),re.findall('ClockTime = (.*?) s',s)[-1])
 assert t[-1]>1.45 and min(u)>-.005 and max(v)<1.005 and err<.001 and max(co)<1.1
