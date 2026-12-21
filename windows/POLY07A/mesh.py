import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
from pathlib import Path
from scipy.spatial import cKDTree
from scipy.ndimage import label
exec(Path('../POLY02/prep.py').read_text().split('Sf=np')[0])
a=o[nf:]-o[nf];x=pts[ids[o[nf]:]]*1000;y=np.roll(x,-1,axis=0);y[a[1:]-1]=x[a[:-1]]
sf=np.add.reduceat(np.cross(x,y),a[:-1],axis=0)/2
area=np.linalg.norm(sf,axis=1)
cf=np.add.reduceat(x,a[:-1],axis=0)/np.diff(a)[:,None]
normal=sf/area[:,None]
h=.30
org=np.array([-42.017,-28.019,-41.023])
dim=np.ceil([84/h,44/h,169/h]).astype(int)
def raster(name):
 t=np.fromfile('../V2/final/models/'+name+'.stl',offset=84,dtype=[('n','3f'),('t','(3,3)f'),('c','u2')])['t'].astype(float)
 t=(t-org)/h
 out=np.zeros(tuple(dim[::-1]),'i1')
 lo=np.ceil(t.min(1)).astype(int);hi=np.floor(t.max(1)).astype(int)
 for i in np.flatnonzero(np.all(lo[:,1:]<=hi[:,1:],axis=1)):
  a,b,c=t[i];b=b-a;c=c-a
  det=b[1]*c[2]-b[2]*c[1]
  if abs(det)<1e-12:continue
  z,y=np.mgrid[lo[i,2]:hi[i,2]+1,lo[i,1]:hi[i,1]+1]
  u=((y-a[1])*c[2]-(z-a[2])*c[1])/det;v=((z-a[2])*b[1]-(y-a[1])*b[2])/det
  mask=(u>=0)&(v>=0)&(u+v<=1)
  x=np.ceil(a[0]+u[mask]*b[0]+v[mask]*c[0]).astype(int)
  out[z[mask],y[mask],x]^=1
 return np.logical_xor.accumulate(out.astype(bool),axis=2,dtype=bool) if False else (np.cumsum(out,axis=2,dtype='i1')%2).astype(bool)
s=raster('reactor');f=raster('fluid')
print('volumes',s.sum()*h**3/1000,f.sum()*h**3/1000,'overlap',(s&f).sum(),flush=True)
lab,nlab=label(s);print('components',nlab,sorted(np.bincount(lab[s]))[-6:],flush=True)
s=lab==np.bincount(lab[s]).argmax();del lab
ids=np.flatnonzero(s); xyz=np.stack(np.unravel_index(ids,s.shape)[::-1],axis=1)*h+org
from scipy.ndimage import binary_fill_holes
f=binary_fill_holes(s|f)
ind=np.full(s.size,-1,'i4');ind[ids]=np.arange(len(ids))
n=np.empty((len(ids),6),'i4');ext=np.zeros(len(ids),'i4')
for k,d in enumerate([1,-1,dim[0],-dim[0],dim[0]*dim[1],-dim[0]*dim[1]]):
 n[:,k]=ind[ids+d];ext+=((n[:,k]<0)&~f.ravel()[ids+d])
print('bath area mm2',ext.sum()*h*h,flush=True)
# exterior contact only. Interpolate interface to nearby solid cell centers on PP side
tree=cKDTree(xyz)
dist,ix=tree.query(cf+normal*.15,k=4,workers=4)
weights=1/(dist**2+.04**2);weights/=weights.sum(1)[:,None]
print('offset percentiles mm',np.percentile(dist[:,0],[0,50,95,99,100]),'area',area.sum(),flush=True)
np.savez('grid.npz',xyz=xyz.astype('f4'),cf=cf.astype('f4'),area=area,ext=ext,h=h,ix=ix.astype('i4'),weights=weights)
with open('solid.bin','wb') as file:
 for v in [np.array([len(ids),len(cf)],'i4'),n,ext,ix.astype('i4'),weights]:v.tofile(file)
seq=[]
for r in range(8):
 b=Path('processor%d/constant/polyMesh'%r)
 count,start=map(int,re.search(r'walls\s*\{[^}]*?nFaces\s+(\d+);\s*startFace\s+(\d+);',(b/'boundary').read_text()).groups())
 z=read(b/'faceProcAddressing','<i4')[0][start:start+count]-1-nf
 z.tofile('iface%d'%r);seq.extend(z)
assert np.array_equal(np.sort(seq),np.arange(len(cf)))

