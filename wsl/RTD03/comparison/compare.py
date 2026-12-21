import numpy as np,json,csv
from pathlib import Path
def refs(j):
 a=json.load(open('fig%d.json'%j))
 x0,x1,y0,y1=(475.652,643.092,659.53,567.22) if j==5 else (475.385,643.062,167.389,74.95)
 ans=[]
 for color in ([0,0,0],[1,0,0],[0,0,1],[0,1,0]):
  paths=[p for c,p in a if c==color]
  if color==[0,0,0]:paths=paths[39:124 if j==5 else 118]
  elif color[0]:paths=[p for p in paths if abs(p[0][1]-(596.8 if j==5 else 98.8))>.12 or p[0][0]<566]
  else:paths=[p for p in paths if len(p)>15]
  x,y=np.vstack(paths).T
  t=(x-x0)*3000/(x1-x0);f=(y0-y)/(y0-y1)
  ii=np.argsort(t,kind='stable');ans.append((t[ii],f[ii]))
 return ans
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
fm.fontManager.addfont(font)
plt.rcParams.update({'font.family':fm.FontProperties(fname=font).get_name(),'axes.spines.right':False,'axes.spines.top':False,'axes.unicode_minus':False,'axes.edgecolor':'#aabbcc','text.color':'#183752'})
fig,ax=plt.subplots(2,2,figsize=(12,7.6),sharex=True,gridspec_kw={'height_ratios':[1.7,1]})
fig.subplots_adjust(top=.83,bottom=.135,left=.082,right=.97,wspace=.17,hspace=.22)
t=np.arange(901)
names=['RTD01','RTD03','paper_gravity','paper_no_gravity','exp1','exp2']
labs=['RTD01 无重力','RTD03 含重力','论文含重力','论文无重力','实验 1','实验 2']
rows=[];errs=[]
for j,n in enumerate(['empty','smx']):
 raw=[np.loadtxt(n+x,skiprows=1,delimiter=',',usecols=(0,1)).T for x in ['_RTD.csv','.csv']]+refs(j+5)
 a=np.array([np.interp(t,x,y) for x,y in raw])
 np.savetxt(n+'_aligned.csv',np.c_[t,a.T],delimiter=',',header='s,'+','.join(names),comments='',fmt='%.8g')
 for i,(x,y) in enumerate(raw):
  f=a[i]
  tt=[np.interp(k,np.maximum.accumulate(y),x) if f[-1]>=k else np.nan for k in [.1,.5,.9]]
  e=(f[10:]-f[:-10])/10
  rows.append([n,names[i],*tt,tt[2]-tt[0],f[450],f[600],f[-1],5+np.argmax(e),max(e),min(e)])
  print(n,names[i],np.round(rows[-1][2:],5))
  if i<2:
   for k in range(2,6):
    d=f-a[k];errs.append([n,names[i],names[k],np.sqrt(np.mean(d*d)),np.mean(abs(d)),np.sqrt(np.mean(d[600:]**2))])
   print('rmse',np.round([r[3] for r in errs[-4:]],4),'late',np.round([r[5] for r in errs[-4:]],4))
  ax[0,j].plot(t,f,['-', '-', '--','--','-',':'][i],lw=[2,2.7,1.6,1.6,1.25,1.8][i],color=['#dd7727','#007c7e','#303649','#a46649','#5075db','#794da4'][i],label=labs[i],zorder=7-i)
 ax[0,j].set(ylim=(-.025,1.045),title=['空管   ·   图 5a','SMX   ·   图 6a'][j])
 for i in range(2):
  ax[1,j].plot(t,a[i]-(a[4]+a[5])/2,color=['#dd7727','#007c7e'][i],lw=2)
 ax[1,j].axhline(0,lw=.8,color='#3d5065');ax[1,j].set(xlabel='时间 (s)',ylim=(-.70,.56),xticks=range(0,901,150))
 for b in ax[:,j]:
  b.set_xlim(0,900);b.grid(alpha=.2);b.axvline(600,color='gray',ls=':',lw=.9)
for name,cols,r in [('metrics','case,curve,t10,t50,t90,width,F450,F600,F900,peak10_s,peak10_rate,min10_rate',rows),('errors','case,model,reference,RMSE,MAE,RMSE600_900',errs)]:
 with open(name+'.csv','w') as f:
  f.write(cols+'\n');csv.writer(f).writerows(r)
ax[0,0].set_ylabel('出口浓度比 F(t)');ax[1,0].set_ylabel('模拟 F − 两次实验均值')
fig.text(.08,.94,'R32   |   重力耦合前后的出口阶跃响应',size=19)
fig.legend(*ax[0,0].get_legend_handles_labels(),ncol=6,loc='upper center',bbox_to_anchor=(.515,.925),frameon=False)
fig.text(.08,.025,'竖点线表示名义停留时间 600 s。论文曲线由 PDF 矢量图提取。下排正值表示模拟出口浓度偏高。',size=10)
fig.savefig('comparison.png',dpi=190);fig.savefig('preview.png',dpi=80)
