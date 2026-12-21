from pathlib import Path
import numpy as np,sys,re,json
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
p=Path("../RTD01/smx"); base=p/'constant/polyMesh'
s=(p/'log.flow').read_text()
t=p/re.search(r'SIMPLE solution converged in (\d+)',s).group(1)
def read(f,d='<f8',nc=1):
 b=f.read_bytes()
 return [np.frombuffer(b,d,int(m[1])*nc,m.end()) for m in re.finditer(rb'\n(\d+)\n\(',b)]
own=read(base/'owner','<i4')[0];j=read(base/'neighbour','<i4')[0];i=own[:len(j)]
o,ids=read(base/'faces','<i4'); pts=read(base/'points',nc=3)[0].reshape(-1,3)
C=read(t/'C',nc=3)[0].reshape(-1,3);U=read(t/'U',nc=3)[0].reshape(-1,3); V=read(t/'V')[0];P=read(t/'p')[0]*998.2
phi,fi,fo=read(t/'phi')
N=len(V);L=len(phi);nf=L+len(fi)+len(fo)
assert L==len(j) and min(fo)>0 and max(fi)<0,(len(j),fo.min(),fi.max())
ib=own[L:L+len(fi)];ob=own[L+len(fi):nf]
Sf=np.empty((nf,3));cf=np.empty_like(Sf)
for lo in range(0,nf,100000):
 hi=min(nf,lo+100000)
 a=o[lo:hi+1]-o[lo];x=pts[ids[o[lo]:o[hi]]];y=np.roll(x,-1,axis=0);y[a[1:]-1]=x[a[:-1]]
 Sf[lo:hi]=np.add.reduceat(np.cross(x,y),a[:-1],axis=0)/2
 cf[lo:hi]=np.add.reduceat(x,a[:-1],axis=0)/np.diff(a)[:,None]
area=np.linalg.norm(Sf,axis=1)
D=1e-9
delta=np.vstack([C[j]-C[i],cf[L:]-C[own[L:nf]]]);dist=(delta*Sf).sum(1)/area
assert dist.min()>0
g=D*area/dist
F=np.r_[phi,fi,fo]
div=np.bincount(own[:nf],F,minlength=N)-np.bincount(j,phi,minlength=N)
q=fo.sum()
st=dict(step=int(t.name),N=N,volume_ml=V.sum()*1e6,Q_ml_min=q*6e7,tau=V.sum()/q,Q_error=abs(fi.sum()+q)/q,maxU=np.linalg.norm(U,axis=1).max(),in_mm2=area[L:L+len(fi)].sum()*1e6,out_mm2=area[-len(fo):].sum()*1e6,dp_Pa=np.average(P[ib],weights=-fi)-np.average(P[ob],weights=fo),div_L1=abs(div).sum()/q)
print(st,flush=True);assert st['Q_error']<1e-5
(Path("flow.json")).write_text(json.dumps(st,indent=2))
np.savez_compressed(Path("flow.npz"),U=U,C=C,V=V,p=P,ib=ib,ob=ob,fo=fo)
# Use continuity-consistent outflow diagonal corrected for residual cell divergence.
w1=g[:L]+np.maximum(0,-phi);w2=g[:L]+np.maximum(0,phi)
B=coo_matrix((np.r_[w1,w2],(np.r_[i,j],np.r_[j,i])),shape=(N,N)).tocsr()
rhs=np.bincount(ib,g[L:L+len(fi)]-fi,minlength=N)
out=np.bincount(ob,fo,minlength=N)
graph=B.T.tocsr(copy=True);graph.data=1/graph.data
times=dijkstra(graph,indices=ib,min_only=True)
order=np.argsort(times).astype('i4')
A=B[order,:][:,order].tocsr()
with (Path("input.bin")).open('wb') as f:
 for a in [np.array([N,A.nnz],'i4'),order,A.indptr,A.indices,A.data,V[order],rhs[order],out[order]]:a.tofile(f)
