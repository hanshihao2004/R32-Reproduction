from pathlib import Path
p=Path('prep.py')
s=p.read_text()
p.write_text(s[:s.index('import trimesh')]+"""t=np.fromfile('../V2/final/models/empty_fluid_m.stl',offset=84,dtype=[('n','3f'),('t','(3,3)f'),('c','u2')])['t']
u,v,w=t.transpose(1,0,2)
area=np.linalg.norm(np.cross(v-u,w-u),axis=1).astype(float)
np.random.seed(1)
r=np.random.exponential(size=(1400000,3))
points=np.einsum('ij,ijk->ik',r/r.sum(1)[:,None],t[np.random.choice(len(t),len(r),p=area/area.sum())])
dist=cKDTree(points).query(cf,workers=4)[0]
"""+s[s.index('mask='):])
p=Path('system/fvSolution')
s=p.read_text().replace('solvers {','solvers {\n theta {solver PBiCGStab; preconditioner DILU; tolerance 1e-10; relTol 0.03;}')
p.write_text(s.split('residualControl')[0]+'}\nrelaxationFactors'+s.split('relaxationFactors')[1])
p=Path('system/fvSchemes')
p.write_text(p.read_text().replace('default none;', 'default Gauss linear; div(phi,theta) Gauss upwind;'))

