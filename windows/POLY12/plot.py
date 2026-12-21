from pathlib import Path
import numpy as np, json,csv
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
fm.fontManager.addfont(font)
plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()

d=np.load('../POLY07A/fields.npz')

import vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy as arr
reader=vtk.vtkOpenFOAMReader();reader.SetFileName('../RTD01/smx/smx.foam');reader.Update()
mesh=reader.GetOutput().GetBlock(0)

a=numpy_to_vtk(d['T'],deep=True);a.SetName('temp');mesh.GetCellData().AddArray(a)
it=vtk.vtkCellDataToPointData();it.SetInputData(mesh)
pl=vtk.vtkPlane();pl.SetNormal(0,1,0)
cu=vtk.vtkCutter();cu.SetCutFunction(pl);cu.SetInputConnection(it.GetOutputPort())
tf=vtk.vtkTriangleFilter();tf.SetInputConnection(cu.GetOutputPort());tf.Update()
p=tf.GetOutput();x,y,z=arr(p.GetPoints().GetData()).T*1000
tri=arr(p.GetPolys().GetData()).reshape(-1,4)[:,1:]

fig=plt.figure(figsize=(11,5.6))
ax=fig.add_axes([.018,.12,.28,.75])
im=ax.tripcolor(x,z,tri,arr(p.GetPointData().GetArray('temp')),shading='gouraud',cmap='inferno',vmin=45,vmax=83)
ax.set_aspect('equal');ax.axis('off')
fig.colorbar(im,cax=fig.add_axes([.068,.084,.18,.016]),orientation='horizontal',ticks=[45,60,70,80])
ax.scatter(25.49,-6.51,marker='*',s=110,edgecolor='black',color='cyan',zorder=5)
for i,h in enumerate([106,50,-5,-32]):
 ax.text(48,h,str(i+1),va='center',ha='center',color='white',bbox=dict(boxstyle='circle,pad=.24',fc='#164967',ec='none'))
fig.text(.044,.927,'基准温度场 (℃)',size=15)
fig.text(.365,.927,'分别将各区动力学温度限制在 70 ℃ 以内',size=16)
r={v['key']:v for v in csv.DictReader(open('screen.csv'))}
keys=['upper_bend','return_leg','outlet_base','outlet_pipe','whole_return','all']
for n,(k,l) in enumerate([('Mn','出口 Mn 增量 (g/mol)'),('Xpct','转化率下降 (百分点)')]):
 ax=fig.add_axes([.455+n*.275,.18,.205,.6])
 vals=[(float(r[j][k])-float(r['base'][k]))*(1 if n==0 else -1) for j in keys]
 ax.barh(range(6),vals,color=['#508997','#d06631','#508997','#508997','#9eabb8','#9eabb8'],height=.58)
 ax.set_yticks(range(6),['1   顶部第二弯','2   回程直管','3   出口底座及收缩段','4   出口细管','整个回程侧','全反应器'] if not n else ['']*6)
 ax.invert_yaxis();ax.set_xlim(0,max(vals)*1.36);ax.set_title(l,fontsize=12,loc='left')
 for i,v in enumerate(vals):ax.text(v+max(vals)*.02,i,('%0.2f' if n else '%.0f')%v,va='center')
 ax.set_xticks([]);ax.tick_params(length=0,pad=8)
 for sp in ax.spines.values():sp.set_visible(False)
fig.text(.351,.062,'星号为三维温度峰值的投影。各工况独立计算，流场固定，未重算传热。',size=10)
fig.savefig('diagnostic.png',dpi=160);fig.savefig('small.png',dpi=82)
