from stats import *
p=stl(sys.argv[1])
v,idx=np.unique(p['tr'].reshape(-1,3),axis=0,return_inverse=True)
f=idx.reshape(-1,3);v=v.astype(float);old=v.copy()
target=float(sys.argv[3]);limit=float(sys.argv[4])
t=v[f];a,b,c=t.transpose(1,0,2);norm=np.cross(b-a,c-a)
def length(x):return np.linalg.norm(x,axis=-1)
norm/=length(norm)[:,None]
todo=np.where(length(np.cross(b-a,c-a))/length(t-np.roll(t,1,axis=1)).max(axis=1)<target+2.1*limit)[0]
for step in range(60):
 t=v[f[todo]];a,b,c=t.transpose(1,0,2)
 mid=np.cross(b-a,c-a)
 d=length(t-np.roll(t,1,axis=1)).max(axis=1)
 N=norm[todo]
 h=(mid*N).sum(axis=1)/d
 bad=h<target
 if not bad.any():break
 # Raise the projected altitude, sharing motion according to the triangle area gradient
 grad=np.cross(np.roll(t[bad],-1,1)-np.roll(t[bad],1,1),N[bad,None,:])/d[bad,None,None]
 shift=grad*((target-h[bad])*.32)[:,None,None]
 ii=f[todo[bad]].ravel()
 ids,inverse=np.unique(ii,return_inverse=True)
 dv=np.zeros((len(ids),3))
 np.add.at(dv,inverse,shift.reshape(-1,3))
 dv/=np.bincount(inverse)[:,None]
 off=v[ids]+dv-old[ids]
 v[ids]=old[ids]+off/np.maximum(1,length(off)/limit)[:,None]
p['tr']=v[f];a,b,c=p['tr'].astype(float).transpose(1,0,2)
cr=np.cross(b-a,c-a)
print('reversed',((cr*norm).sum(axis=1)<=0).sum(),'maxmove',length(old-v).max())
p['n']=cr/length(cr)[:,None]
with open(sys.argv[2],'wb') as fh:
 fh.write(bytes(80));fh.write(len(p).to_bytes(4,'little'));fh.write(p.tobytes())
