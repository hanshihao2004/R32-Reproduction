import sys,numpy as np
def stl(p):return np.fromfile(p,offset=84,dtype=[('n','3f'),('tr','(3,3)f'),('att','u2')])
def vol(t):return (t[:,0]*np.cross(t[:,1],t[:,2])).sum()/6000
if __name__=='__main__':
 for name in sys.argv[1:]:
  t=stl(name)['tr'].astype(float)
  a,b,c=t.transpose(1,0,2)
  v=np.cross(b-a,c-a); ds=np.linalg.norm(t-np.roll(t,1,axis=1),axis=2)
  alt=np.linalg.norm(v,axis=1)/ds.max(axis=1)
  print(name,vol(t),np.percentile(alt,[0,.1,1,5]),(alt<.01).sum(),ds.min())
