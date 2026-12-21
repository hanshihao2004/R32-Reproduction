from summary import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from scipy.spatial import cKDTree
font='/mnt/c/Windows/Fonts/msyh.ttc'
if Path(font).exists():
 fm.fontManager.addfont(font);plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
plt.rcParams.update({'axes.unicode_minus':False,'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#a0aab5','axes.titlelocation':'left','axes.titlepad':11,'axes.labelcolor':'#38505e','text.color':'#15354a','xtick.color':'#486177','ytick.color':'#486177'})
colors=['#cc5828','#007e80'];labels=['空管','SMX'];names=['empty','smx']
fig,axes=plt.subplots(2,2,figsize=(12,8.3))
fig.subplots_adjust(left=.083,right=.97,top=.852,bottom=.115,hspace=.47,wspace=.24)
fig.text(.075,.941,'R32   |   出口阶跃响应与停留时间分布',fontsize=19,weight='bold')
fig.text(.075,.898,'20 ℃    ·    入口 KCl 从 0 升至 20 mol/m³    ·    名义停留时间 600 s    ·    固定流场，不计浮力',fontsize=11)
for ax in axes.ravel():
 ax.grid(axis='y',color='#e4ebef');ax.set(xlim=(0,1500),xlabel='时间 (s)');ax.axvline(600,color='#8b9dae',lw=1,ls=':')
for i,n in enumerate(names):
 t,f,_,e,*rest=np.loadtxt(n+'_RTD.csv',delimiter=',',skiprows=1).T
 for ax,vals in zip(axes[0],[f,e*1000]):
  ax.plot(t,vals,color=colors[i],lw=2.3,label=labels[i])
  ax.legend(frameon=False,loc='lower right' if ax==axes[0,0] else 'upper right')
 ax=axes[1,i]
 for k,(x,y) in enumerate(refs(i+5)):
  ax.plot(x,y,color=['#354466','#7589c4','#909ba2'][k],lw=[1.7,1.25,1.25][k],ls=['--','-','-.'][k],label=['论文无重力模拟','实验 1','实验 2'][k])
 ax.plot(t,f,color=colors[i],lw=2.1,label='本次模拟')
 ax.set(xlim=(0,1100),ylim=(-.015,1.04),ylabel='F(t)',title=['C    空管与论文图 5a 对比','D    SMX 与论文图 6a 对比'][i])
 ax.legend(frameon=False,loc='lower right',fontsize=9)
axes[0,0].set(title='A    累积分布 F(t)',ylabel='出口浓度 / 入口浓度')
axes[0,1].set(title='B    停留时间密度 E(t)',ylabel='E(t)  (0.001/s)',ylim=(0,None))
fig.text(.078,.025,'竖点线标记 600 s。底排参考曲线从 R32 原文矢量图提取，存在图读误差。全部计算延伸至 14,400 s。',fontsize=9)
fig.savefig('RTD.png',dpi=170);fig.savefig('preview.png',dpi=68)
fig,axes=plt.subplots(2,3,figsize=(12,5.6))
fig.subplots_adjust(left=.067,right=.97,top=.82,bottom=.21,wspace=.095,hspace=.12)
fig.text(.065,.914,'上弯管示踪剂分布   |   y = 0 附近的单元采样',fontsize=17,weight='bold')
rows=[]
for i,n in enumerate(names):
 a=np.load('../../'+n+'/flow.npz')
 xyz=a['C']*1000;v=a['V'];base=[129.4,89.3143][i];above=xyz[:,2]>=base
 X,Z=np.meshgrid(np.arange(-40,40,.12),np.arange(-10,37,.12))
 dist,ix=cKDTree(xyz).query(np.c_[X.ravel(),X.ravel()*0,Z.ravel()+base])
 for k,tt in enumerate([300,600,1200]):
  c=np.fromfile(n+'2.5_'+str(tt)+'.bin')
  field=c[ix];field[dist>1.05*np.cbrt(v[ix])*1000]=np.nan
  rows.append([n,tt,np.average(c[above],weights=v[above]),1e6*v[above&(c<.1)].sum(),1e6*((1-c[above])@v[above]),1e6*((1-c)@v)])
  ax=axes[i,k];im=ax.imshow(field.reshape(X.shape),origin='lower',extent=(-40,40,-10,37),cmap='viridis',vmin=0,vmax=1)
  ax.axis('off')
  if i==0:ax.set_title(str(tt)+' s',loc='center',pad=3)
  if k==0:ax.text(-.04,.5,labels[i],ha='right',transform=ax.transAxes)
fig.colorbar(im,cax=fig.add_axes([.32,.13,.39,.022]),orientation='horizontal')
fig.text(.515,.028,'归一化 KCl 浓度  C / C0',ha='center')
fig.savefig('bend.png',dpi=155);fig.savefig('bend_preview.png',dpi=65)
with open('bend.csv','w') as f:csv.writer(f).writerows([['case','t_s','bend_mean_F','bend_under_10pct_ml','bend_unfilled_equiv_ml','total_unfilled_equiv_ml']]+rows)
