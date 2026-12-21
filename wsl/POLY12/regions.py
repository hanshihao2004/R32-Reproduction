import numpy as np
a=np.load('../POLY07A/fields.npz')
x,y,z=a['C'].T*1000
t=a['T'];v=a['V']
H=6*(2*7.142857142857143+.6)
reg=np.zeros(len(x),dtype='i4')
reg[(x>8.425)&(z>=H)]=1
reg[(x>0)&(z>=0)&(z<H)]=2
reg[(x>0)&(z<0)&(z>=-17.115)]=3
reg[(x>0)&(z< -17.115)]=4
reg.tofile('zones.bin')
with open('input.bin','rb') as f:
 n,m=np.fromfile(f,'i4',2)
 o=np.fromfile(f,'i4',n)
 f.seek((n+1+m)*4+(m+3*n)*8,1)
 assert np.allclose(np.fromfile(f,'d',n),t[o]+273.15)
print('zone,Tmax,Vol_ml,above80_ml,above75_ml')
for i in range(5):
 k=reg==i
 print(i,t[k].max(),v[k].sum()*1e6,v[k&(t>80)].sum()*1e6,v[k&(t>75)].sum()*1e6,sep=',')
print('peak_mm',a['C'][t.argmax()]*1000)
