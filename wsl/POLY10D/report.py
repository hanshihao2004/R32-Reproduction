import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
import numpy as np,csv,json
font='/mnt/c/Windows/Fonts/msyh.ttc'
fm.fontManager.addfont(font)
plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
a,b=[json.load(open(k+'.json')) for k in ['result','baseline']]
with open('comparison.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['metric','POLY07A','POLY10D','delta','relative_pct'])
 for k in ['X','Mn','Mw','D','Tout','Tmax','ppMax','Qrxn','Qbath','Qadv','muOut','dp','Iused','Xmax','QsmxNet','QshellNet']:
  w.writerow([k,b[k],a[k],a[k]-b[k],'' if k in ('Tmax','Tout','ppMax') else 100*(a[k]/b[k]-1)])
h=np.loadtxt('history.csv',skiprows=1,delimiter=',')
fig,axs=plt.subplots(2,2,figsize=(10,6))
for ax,(i,key,name,factor) in zip(axs.flat,[(1,'X','出口转化率 (%)',100),(3,'Tmax','流体最高温度 (℃)',1),(6,'Qrxn','聚合放热 (W)',1),(4,'dp','压降 (Pa)',1)]):
 ax.axhline(b[key],ls='--',color='#a65423',lw=1.5)
 ax.plot(h[:,0]-800,h[:,i]*factor,color='#086579',lw=2)
 ax.spines[['top','right']].set_visible(False)
 ax.grid(axis='y',alpha=.18)
 ax.set_title(name,loc='left',size=12)
 ax.set_title('%.2f'%a[key],loc='right',color='#086579',weight='bold')
 ax.set_xlim(0,len(h))
fig.suptitle('POLY10-D   稳态迭代收敛过程',x=.065,y=.97,ha='left',fontsize=16)
fig.text(.94,.924,'虚线为 POLY07-A 基准',ha='right',color='#a65423')
fig.text(.5,.035,'从基准解继续的迭代次数（非物理时间）',ha='center')
fig.tight_layout(rect=[.02,.06,.98,.94],h_pad=2,w_pad=3)
fig.savefig('convergence.png',dpi=160)
