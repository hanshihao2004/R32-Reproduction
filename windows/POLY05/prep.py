from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
exec(Path('../POLY02/prep.py').read_text().split('Sf=np')[0])
a=o[nf:]-o[nf];pts1=pts[ids[o[nf]:]]
cf=np.add.reduceat(pts1,a[:-1],axis=0)/np.diff(a)[:,None]
t=np.fromfile('../V2/final/models/empty_fluid_m.stl',offset=84,dtype=[('n','3f'),('t','(3,3)f'),('c','u2')])['t']
u,v,w=t.transpose(1,0,2)
area=np.linalg.norm(np.cross(v-u,w-u),axis=1).astype(float)
np.random.seed(1)
r=np.random.exponential(size=(1400000,3))
points=np.einsum('ij,ijk->ik',r/r.sum(1)[:,None],t[np.random.choice(len(t),len(r),p=area/area.sum())])
dist=cKDTree(points).query(cf,workers=4)[0]
mask=dist<.00032
print(mask.sum(),len(mask),np.percentile(dist,[10,25,50,75,90]))
# thermal diffusivity 0.15 / (842 * 2000), wall conductance 0.22/0.002
def scalar(name,x,inlet,wall='type zeroGradient;'):
 data='FoamFile { version 2.0; format binary; class volScalarField; object '+name+'; }\ndimensions [0 0 0 0 0 0 0];\ninternalField nonuniform List<scalar>\n%d\n('%N
 Path('0/'+name).write_bytes(data.encode()+np.array(x,'d').tobytes()+(')\n;\nboundaryField { inlet {type fixedValue; value uniform '+str(inlet)+';} outlet {type zeroGradient;} walls {'+wall+'} }\n').encode('latin1'))
scalar('outer',np.zeros(N),0,'type fixedValue; value nonuniform List<scalar>\n%d\n('%len(mask)+np.array(mask,'d').tobytes().decode('latin1')+');')
scalar('theta',np.full(N,15.),0,'type mixed; refValue uniform 15; refGradient uniform 0; valueFraction uniform 0; value uniform 15;')
X=np.load('../POLY03_audit/fields.npy')
for k in range(17):scalar('Y'+str(k),X[:,k],[.002/.24837,0,.4/.12817,.498/.088106,.1/.060096][k]*(1/(.4/857.6+.5/851.2+.1/747.8)) if k<5 else 0)
order=np.fromfile('../POLY03_audit/input.bin','i4',N,offset=8)
scalar('rankCell',np.argsort(order),0)

