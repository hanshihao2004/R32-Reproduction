import numpy as np, json,vtk,matplotlib as mpl
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy as arr
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
fm.fontManager.addfont(font)
plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
fig,axes=plt.subplots(1,4,figsize=(13.8,7.5))
fig.subplots_adjust(left=.035,right=.965,top=.80,bottom=.172,wspace=.08)
fig.text(.045,.921,'POLY10-D   凝胶效应与固液共轭传热',size=21,color='#153751')
fig.text(.045,.858,'流体与 PP 的纵向中截面   /   入口 45 ℃   ·   PP 外表面 60 ℃   ·   流量 12.21 mL/min',size=13,color='#496679')
r=vtk.vtkOpenFOAMReader();r.SetFileName('../RTD01/smx/smx.foam');r.Update()
mesh=r.GetOutput().GetBlock(0)
f=np.load('fields.npz')
for i,v in enumerate([np.load('../POLY07A/fields.npz')['T'],f['T'],100*f['X']]):
 val=numpy_to_vtk(v,deep=True);val.SetName(str(i));mesh.GetCellData().AddArray(val)
it=vtk.vtkCellDataToPointData();it.SetInputData(mesh)
pl=vtk.vtkPlane();pl.SetNormal(0,1,0)
cu=vtk.vtkCutter();cu.SetCutFunction(pl);cu.SetInputConnection(it.GetOutputPort())
tf=vtk.vtkTriangleFilter();tf.SetInputConnection(cu.GetOutputPort());tf.Update()
p=tf.GetOutput();x,y,z=arr(p.GetPoints().GetData()).T*1000
tri=arr(p.GetPolys().GetData()).reshape(-1,4)[:,1:]
a=np.load('solid.npz')
xx,yy,zz=a['mm'].T
sel=abs(yy)<.15
for i,(ax,label) in enumerate(zip(axes,['基准流体温度 (℃)','凝胶模型流体温度 (℃)','凝胶模型 PP 温度 (℃)','凝胶模型 BA 转化率 (%)'])):
 if i==2:
  img=np.full((564,280),np.nan)
  img[np.rint((zz[sel]+41.023)/.3).astype(int),np.rint((xx[sel]+42.017)/.3).astype(int)]=a['T'][sel]
  im=ax.imshow(img,extent=(-42.167,41.833,-41.173,128.027),origin='lower',cmap='inferno',vmin=45,vmax=95,interpolation='nearest')
 else:
  val=arr(p.GetPointData().GetArray(str(min(i,2))))
  im=ax.tripcolor(x,z,tri,val,shading='gouraud',cmap='inferno' if i<2 else 'viridis',vmin=45 if i<2 else 0,vmax=95 if i<2 else 100)
 ax.axis('off');ax.set_aspect('equal');ax.set_xlim(-43,43);ax.set_ylim(-42,129);ax.set_title(label,size=13)
 d=ax.get_position();fig.colorbar(im,cax=fig.add_axes([d.x0,.121,d.width,.016]),orientation='horizontal',ticks=[45,60,75,90] if i<3 else [0,25,50,75,100],format='%g')
fig.text(.5,.027,'前三幅共用温标。PP 图显示穿过中截面的壁面及内部混合元件。色彩图为稳态预测。',ha='center',size=12)
fig.savefig('comparison.png',dpi=185);fig.savefig('preview.png',dpi=65)
