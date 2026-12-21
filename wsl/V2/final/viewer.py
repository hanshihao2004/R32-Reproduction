import numpy as np,base64,json
from pathlib import Path
def encode(a):return base64.b64encode(a.tobytes()).decode()
def read(k):
 a=np.fromfile('models/'+k+'.stl',dtype=[('n','3f'),('tr','(3,3)f'),('attr','u2')],offset=84)
 v,f=np.unique(a['tr'].reshape(-1,3),axis=0,return_inverse=True)
 return [encode(v),encode(f.astype('uint32'))]
html=Path('page.txt').read_text()
for t,path in [('LIB','package/build/three.min.js'),('ORBIT','package/examples/js/controls/OrbitControls.js')]:html=html.replace('/*'+t+'*/',Path(path).read_text())
Path('R32_V2.html').write_text(html.replace('DATA_HERE',json.dumps({k:read(k) for k in 'stack shell fins small large fluid empty_reactor cutaway reactor'.split()})))
