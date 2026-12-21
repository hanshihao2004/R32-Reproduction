from pipeline import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def plot(n):
 fig,axes=plt.subplots(1,2,figsize=(12,4.5),layout='constrained')
 for k,color in zip(['C','M','F','GM','GF'],['#91a5b8','#00796b','#d75423','#332578','#332578']):
  name=('G' if k.startswith('G') else 'L')+n+k[-1]
  f=out/(name+'.csv')
  if not f.exists() or not f.with_suffix('.json').exists():continue
  a=np.loadtxt(f,delimiter=',',skiprows=1,usecols=(0,1))
  t=np.arange(0,a[-1,0]+.001,1)
  F=np.interp(t,np.r_[0,a[:,0]],np.r_[0,a[:,1]])
  for ax,y in zip(axes,[F,np.gradient(F,t)]):
   ax.plot(t,y,label=name,color=color,lw=1.5)
 for ax,y in zip(axes,['Normalized outlet response F','dF/dt (1/s), 1 s sampling']):
  ax.set(xlabel='Time (s)',ylabel=y);ax.grid(alpha=.2);ax.legend(frameon=False)
 fig.suptitle(n+'   |   KCl step response')
 fig.savefig(out/(n+'_RTD.png'),dpi=180);plt.close(fig)
