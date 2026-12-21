exec(open('mesh.py').read().split('lab,nlab=')[0])
from scipy.ndimage import binary_fill_holes
g=binary_fill_holes(s|f)
print('holes',np.count_nonzero(g&~(s|f)))
inds=np.flatnonzero(s)
ext=np.zeros(len(inds),'i4')
for d in [1,-1,dim[0],-dim[0],dim[0]*dim[1],-dim[0]*dim[1]]:
 ext+=~g.ravel()[inds+d]
old=np.load('grid.npz')['ext']
print('removed faces',sum(old-ext))
print('coords',np.load('grid.npz')['xyz'][old!=ext][::10][:15])
np.save('ext_new.npy',ext)

