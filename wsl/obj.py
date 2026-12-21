from inspect_mesh import *
for key in ('fluid','reactor','large','small'):
 p=np.loadtxt((s for s in open('t5/'+key+'64.stl') if s.startswith('vertex')),usecols=(1,2,3))
 v,idx=np.unique(p,axis=0,return_inverse=True)
 with open(key+'.obj','w') as f:
  np.savetxt(f,v*.001,fmt='v %.13f %.13f %.13f')
  np.savetxt(f,idx.reshape(-1,3)+1,fmt='f %d %d %d')
