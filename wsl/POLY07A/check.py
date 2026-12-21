import numpy as np,re
from scipy.spatial import cKDTree
a=np.load('grid.npz')
o=open('0/outer','rb').read();sel=np.frombuffer(o,'d',211608,re.search(rb'\n211608\n\(',o).end())>0
print('shell',sel.sum(),a['area'][sel].sum(), 'smx',a['area'][~sel].sum())
ext=a['ext']>0
d=cKDTree(a['xyz'][ext]).query(a['cf'],workers=3)[0]
print('bath dist, shell, SMX',np.percentile(d[sel],[0,1,10,50,99]),np.percentile(d[~sel],[0,1,10,50,99]))
print('smx faces near exterior',sum(d[~sel]<.5))
np.save('shell.npy',sel)

