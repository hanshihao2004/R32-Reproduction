from pathlib import Path
import numpy as np, json,csv
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
fm.fontManager.addfont(font)
plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
roots=[Path('../POLY07A'),Path('A'),Path('B')]
d=[np.load(x/'fields.npz') for x in roots]
r=[json.load(open(x/'result.json')) for x in roots]
paper={'X':49.96,'Mn':93000,'Mw':216000,'D':2.34,'Qrxn':0}
with open('summary.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['metric','POLY07A','POLY13A','POLY13B','paper_sim_approx_Mn_Mw_D','A_minus_07','A_minus_paper','B_minus_A'])
 for k in ['X','Mn','Mw','D','Tout','Tmax','ppMax','Qrxn','Qbath','dp','muOut','Iused','Xerr','Etotal']:
  b,a,c=[y[k] for y in r]
  w.writerow([k,b,a,c,paper.get(k,''),a-b,a-paper[k] if k in paper else '',c-a])
for root in roots[1:]:
 f=np.load(root/'fields.npz');v=f['V'];a=json.load(open(root/'result.json'))
 h=np.loadtxt(root/'history.csv',delimiter=',',skiprows=1)
 mom=np.loadtxt(root/'moments.csv',delimiter=',',skiprows=1)
 print(root,'dMn,dMw,dD',mom[-1,2:]-mom[-2,2:], 'dXpp, dTout, dTmax, dP last 50, last dT',100*(h[-1,1]-h[-51,1]),h[-1,2:5]-h[-51,2:5],h[-1,10])
 print('V ml, tau',v.sum()*1e6,v.sum()/2.035e-7)
 assert np.isfinite(f['Y']).all() and f['Y'].min()>=-1e-12 and np.all(h[:,6]==0)
 assert np.allclose(mom[-1,2:],[a['Mn'],a['Mw'],a['D']],rtol=1.e-8)
 assert np.array_equal(d[0]['C'],f['C'])
import vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy as arr
reader=vtk.vtkOpenFOAMReader();reader.SetFileName('../RTD01/smx/smx.foam');reader.Update()
mesh=reader.GetOutput().GetBlock(0)
for i,val in enumerate([d[0]['T'],d[1]['T'],d[2]['T'],100*d[1]['X']]):
 a=numpy_to_vtk(val,deep=True);a.SetName(str(i));mesh.GetCellData().AddArray(a)
it=vtk.vtkCellDataToPointData();it.SetInputData(mesh)
pl=vtk.vtkPlane();pl.SetNormal(0,1,0)
cu=vtk.vtkCutter();cu.SetCutFunction(pl);cu.SetInputConnection(it.GetOutputPort())
tf=vtk.vtkTriangleFilter();tf.SetInputConnection(cu.GetOutputPort());tf.Update()
p=tf.GetOutput();x,y,z=arr(p.GetPoints().GetData()).T*1000
tri=arr(p.GetPolys().GetData()).reshape(-1,4)[:,1:]

fig,axes=plt.subplots(1,4,figsize=(14.2,7.6))
fig.subplots_adjust(left=.035,right=.965,top=.805,bottom=.175,wspace=.125)
fig.text(.042,.922,'POLY13   关闭聚合放热后，出口侧高温区消失',size=21,color='#153751')
fig.text(.043,.86,'纵向中截面   /   A 按补充材料式（56）计算 PP 导热系数，B 使用 0.22 W/(m·K)。前三图使用相同温标。',size=12,color='#496679')
for i,(ax,title) in enumerate(zip(axes,['POLY07-A 温度 (℃)','POLY13-A 温度 (℃)','POLY13-B 温度 (℃)','POLY13-A 局部转化率 (%)'])):
 val=arr(p.GetPointData().GetArray(str(i)))
 im=ax.tripcolor(x,z,tri,val,shading='gouraud',cmap='inferno' if i<3 else 'viridis',vmin=45 if i<3 else 0,vmax=83 if i<3 else 20)
 ax.axis('off');ax.set_aspect('equal');ax.set_xlim(-43,43);ax.set_ylim(-42,129);ax.set_title(title,size=12)
 box=ax.get_position()
 fig.colorbar(im,cax=fig.add_axes([box.x0,.122,box.width,.017]),orientation='horizontal',ticks=[45,55,60,70,83] if i<3 else [0,5,10,15,20],extend='neither' if i<3 else 'max')
fig.text(.5,.03,'入口 45 ℃，PP 外表面 60 ℃。右图局部转化率超过 20% 的区域按最高色阶显示。',ha='center',size=11)
fig.savefig('section.png',dpi=170)
fig.savefig('preview.png',dpi=72)
