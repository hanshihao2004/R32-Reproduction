from stats import *
p=stl(sys.argv[1]);v,idx=np.unique(p['tr'].reshape(-1,3),axis=0,return_inverse=True)
f=idx.reshape(-1,3);v=v.astype(float)
def length(x):return np.linalg.norm(x,axis=-1)
avg=np.zeros_like(v);wt=np.zeros(len(v))
for i,j in [(0,1),(1,2),(2,0)]:
 a,b=f[:,i],f[:,j]
 weight=1/length(v[b]-v[a])
 np.add.at(avg,a,(v[b]-v[a])*weight[:,None]); np.add.at(wt,a,weight)
off=avg/wt[:,None]
limit=float(sys.argv[3])
move=off*.12
move/=np.maximum(1,length(move)/limit)[:,None]
v+=move
p['tr']=v[f];a,b,c=p['tr'].astype(float).transpose(1,0,2)
cr=np.cross(b-a,c-a)
assert np.all((cr*p['n']).sum(axis=1)>0)
p['n']=cr/length(cr)[:,None]
with open(sys.argv[2],'wb') as fh:
 fh.write(bytes(80));fh.write(len(p).to_bytes(4,'little'));fh.write(p.tobytes())
