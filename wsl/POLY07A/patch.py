from pathlib import Path
import numpy as np
p=Path('poly07.C')
s=p.read_text().replace('st[ns]=0;','''st[ns]=0;
 FILE* prior=fopen(("pp"+std::to_string(runTime.timeIndex())+".bin").c_str(),"rb");
 if(prior){if(fread(st.data(),8,ns,prior)!=size_t(ns))std::abort();fclose(prior);}''').replace('it==1?60:5','it==351?60:6').replace('=.35*theta.primitiveField()+.65*oldT','=.64*theta.primitiveField()+.36*oldT')
p.write_text(s)
e=np.load('ext_new.npy')
with open('solid.bin','r+b') as f:f.seek(8+24*len(e));e.tofile(f)
p=Path('mesh.py')
p.write_text(p.read_text().replace('ind=np.full','from scipy.ndimage import binary_fill_holes\nf=binary_fill_holes(s|f)\nind=np.full'))

