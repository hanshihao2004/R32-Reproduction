from pathlib import Path
p=Path("mesh.py")
s=p.read_text()
p.write_text(s[:s.index(' r=vtk')]+""" t=np.fromfile('../V2/final/models/'+name+'.stl',offset=84,dtype=[('n','3f'),('t','(3,3)f'),('c','u2')])['t'].astype(float)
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
"""+s[s.index("s=raster"):])

