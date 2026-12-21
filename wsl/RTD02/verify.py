import pipeline as a, tempfile,numpy as np
from pathlib import Path
import charts
with tempfile.TemporaryDirectory() as s:
 a.out=charts.out=Path(s)
 t=np.arange(.01,1500.001,.01)
 f=1-np.exp(-t/400)
 q=np.full_like(t,17.56/6e7)
 a.data=lambda p:np.c_[t,f,q,np.cumsum(q*(1-f)*.01),0*t,1+t*0]
 x=a.analyze(Path('LemptyC'),1500)
 print(x[0],a.compare(x,x))
 assert abs(x[0][1]-400*np.log(2))<.01
