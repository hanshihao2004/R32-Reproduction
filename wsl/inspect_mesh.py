import numpy as np
def stl(path):
 return np.fromfile(path,dtype=[('n','3f'),('tr','(3,3)f'),('attr','u2')],offset=84)
if __name__=='__main__':
 from scipy.spatial import cKDTree
 tr=stl('test1/fluid.stl')['tr'].astype(float)
 points=np.loadtxt('selfInterPoints.obj',usecols=(1,2,3))
 print(np.percentile(cKDTree(tr.reshape(-1,3)).query(points)[0],[0,10,50,90,99,100]))
 for p in points[:2]:
  print('pt',p)
  idx=np.where(((tr.min(axis=1)<p+.0001)&(tr.max(axis=1)>p-.0001)).all(axis=1))[0]
  print(tr[idx[:3]])
