import numpy as np,csv
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc';fm.fontManager.addfont(font);plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
Tref=353.15;R=8.314462618
def values(t):
 T=t+273.15
 k=lambda A,E:A*np.exp(-1000*E/R/T)
 p=k(22100,17.9);pt=k(np.exp(14.5)*.001,30.1)
 c=lambda de:.00141*np.exp(-1000*de/R*(1/T-1/Tref))
 return [t,p,pt,c(0),c(25.5),c(-16.5),p*c(0),p*c(25.5),p*c(-16.5),k(4.90e5,43.4),k(.336,1.4),k(3.55e4,54.1),k(1.26,265)]
with open('rates.csv','w') as fp:
 w=csv.writer(fp);w.writerow('T_C,kps,kpt,C0,Cpos,Cneg,ks0,ksPos,ksNeg,ks8,ks9,kt8,kt9'.split(','))
 for t in sorted(list(range(45,86))+[72.03,75.7,82.67]):w.writerow(values(t))
print(values(80),values(60))
for de in [0,25.5,-16.5]:print(de,22100*.00141*np.exp(1000*de/R/Tref))
t=np.linspace(45,85,201);a=values(t)
fig,ax=plt.subplots(figsize=(9,5));fig.subplots_adjust(left=.11,right=.96,top=.87,bottom=.17)
for j,label,color in [(5,'负斜率假设  ΔE = −16.5','#b15a33'),(3,'固定比值  ΔE = 0','#455570'),(4,'正斜率假设  ΔE = +25.5','#008479')]:
 ax.plot(t,a[j]*1000,label=label,lw=2.7,color=color)
ax.axvspan(75,85,alpha=.07,color='k');ax.scatter([80],[1.41],color='black',s=46,zorder=5)
ax.set(xlabel='温度 (℃)',ylabel='IPA 链转移常数 × 1000',xlim=(45,85));ax.set_title('以 80 ℃ 参考值为约束的三种假设',size=16);ax.legend(frameon=False);ax.spines[['top','right']].set_visible(False);ax.grid(alpha=.18)
fig.text(.11,.025,'ΔE 单位为 kJ/mol。阴影标出 Meisel 表 12 的温度范围；曲线为构造情景，未由本配方拟合。')
fig.savefig('temperature.png',dpi=175)

