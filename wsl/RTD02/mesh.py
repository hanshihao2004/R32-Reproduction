from pathlib import Path
import numpy as np,sys,shutil
name=sys.argv[1];empty=name.startswith('empty')
p=Path(name);p.mkdir();shutil.copytree('source/system',p/'system')
d=p/'constant/triSurface';d.mkdir(parents=True)
s=np.fromfile('source/'+('empty_' if empty else '')+'fluid_m.stl',offset=84,dtype=[('n','3f'),('t','(3,3)f'),('c','u2')])
cap=s['t'][:,:,2].max(axis=1)<-.03910
left=s['t'][:,0,0]<0
with open(d/'tube.stl','w') as f:
 for key,mask in [('inlet',cap&left),('outlet',cap&~left),('wall',~cap)]:
  print(key,mask.sum())
  f.write('solid '+key+'\n')
  for row in s[mask]:f.write(('facet normal %g %g %g\nouter loop\n'+'vertex %.10g %.10g %.10g\n'*3+'endloop\nendfacet\n')%tuple(np.r_[row['n'],row['t'].ravel()]))
  f.write('endsolid '+key+'\n')
b=p/'system/blockMeshDict'
H=168 if empty else 128
dim='(70 37 175)' if empty else '(84 44 170)'
scale={"M":1.32,"F":1.70}[name[-1]];dim="("+" ".join(str(round(int(x)*scale)) for x in dim[1:-1].split())+")"
b.write_text(b.read_text().replace('128',str(H)).replace('(84 44 170)',dim))
sn=p/'system/snappyHexMeshDict'
sn.write_text(sn.read_text().replace('snap false','snap true').replace('fluid_m.stl','tube.stl').replace('name tube;','name tube; regions { inlet {name inlet;} outlet {name outlet;} wall {name walls;} }').replace('patchInfo {type wall;}','patchInfo {type wall;} regions {inlet {level (1 1); patchInfo {type patch;}} outlet {level (1 1); patchInfo {type patch;}}} ')+'''
snapControls {nSmoothPatch 3; nSolveIter 30; nRelaxIter 4; nFeatureSnapIter 0; tolerance 1.2;}
''')
