from pathlib import Path
import csv,numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
fm.fontManager.addfont(font)
plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
names=dict(zip('ca ce a at l g p pt b ss st tt ds dx dt kd f'.split(),'IPA 链转移系数|EA 链转移系数|二级向单体转移|三级向单体转移|向聚合物转移|β 断裂|二级自由基增长|三级自由基增长|回咬|二级–二级终止|二级–三级终止|三级–三级终止|二级–二级歧化比例|交叉终止歧化比例|三级–三级歧化比例|V65 分解|引发效率'.split('|')))
base=[.00141,4e-5,290,200,6.70e4,6.92e12,2.21e4,np.exp(14.5)/1000,np.exp(17.8),1.30e7,4.83e5,1.8e4,.1,.7,.9,2.02e14,.5]
data=list(csv.DictReader(open('screen.csv')))
def get(k,i):
 row=next(r for r in data if r['key']==k and float(r['factor'])==i)
 return np.array([float(row[j]) for j in ['Xpct','Mn','Mw','D']])
y=get('base',1)
res=[]
for (k,name),v in zip(names.items(),base):
 if sum(r['key']==k for r in data)<2: continue
 lo=get(k,.9);hi=get(k,1.1)
 S=(hi-lo)/(.2*y)
 dx=max(abs(lo[0]-y[0]),abs(hi[0]-y[0]))
 dm=np.maximum(abs(lo/y-1),abs(hi/y-1))*100
 group='优先' if dx<=.1 and max(dm[1:3])>=1 else '次选' if dx<=.1 else '转化率联动'
 res.append([name,k,v,group,dx,*dm[1:],*lo,*hi,*S])
res.sort(key=lambda row:-max(row[5:7]))
with open('sensitivity.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow('参数,代码,基准值,筛查,max_abs_dX_pp,max_abs_Mn_pct,max_abs_Mw_pct,max_abs_D_pct,X_low_pct,Mn_low,Mw_low,D_low,X_high_pct,Mn_high,Mw_high,D_high,S_X,S_Mn,S_Mw,S_D'.split(','));w.writerows(res)
for r in res:print(r[1],r[3],*(round(v,6) for v in r[4:8]))
if len(res)!=17:quit()
fig,ax=plt.subplots(1,3,figsize=(13.6,8.5))
fig.subplots_adjust(left=.205,right=.97,wspace=.18,top=.83,bottom=.11)
fig.text(.045,.93,'POLY08    三维固定场动力学敏感度',size=20,weight='bold',color='#143650')
fig.text(.045,.875,'各参数分别降低和提高 10%，图中取两个方向的最大绝对变化。橙色表示转化率变化超过 0.10 个百分点。',size=12,color='#324f63')
yy=np.arange(17)
for i,a in enumerate(ax):
 v=np.array([r[[5,6,4][i]] for r in res]);color=['#b55732' if r[4]>.10 else '#117776' for r in res]
 a.barh(yy,v,color=color,height=.57);a.set_yticks(yy);a.set_yticklabels([r[0] for r in res] if i==0 else ['']*17)
 a.set_ylim(16.65,-.75);a.set_xlim(0,v.max()*1.28)
 a.set_title(['Mn 变化 (%)','Mw 变化 (%)','转化率变化 (百分点)'][i],fontsize=13,pad=12)
 a.spines[:].set_visible(False);a.tick_params(length=0,pad=7);a.grid(axis='x',alpha=.22);a.set_axisbelow(True)
 for j,x in enumerate(v):a.text(x+.018*v.max(),j,('%.3f'%x if x>=.001 else '<0.001'),va='center',fontsize=9)
fig.text(.045,.025,'基准为 POLY07-A，冻结速度和温度场。歧化比例按相对值扰动，终止总速率保持不变。',size=11,color='#324f63')
fig.savefig('ranking.png',dpi=175);fig.savefig('preview.png',dpi=65)
