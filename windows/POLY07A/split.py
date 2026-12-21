exec(open("mesh.py").read().split('s=raster')[0])
a=np.load('grid.npz');xyz=a['xyz']
ix=np.rint((xyz-org)/h).astype(int)
sh=raster('shell')[tuple(ix[:,::-1].T)]
bath=np.load('ext_new.npy')
print('nonshell mL',(~sh).sum()*h**3/1000,'nonwall bath',bath[~sh].sum(),bath.sum())
# classification of fluid interfaces using majority nearest neighbour
sc=(sh[a['ix']]*a['weights']).sum(1)>=.5
print('shell area',a['area'][sc].sum(),'smx area',a['area'][~sc].sum())
np.save('ppShell.npy',sh)

