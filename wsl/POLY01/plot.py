from summarize import *
import vtk,matplotlib as mpl
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy as arr
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
if Path(font).exists():
 fm.fontManager.addfont(font);plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
fig,axes=plt.subplots(1,3,figsize=(11,6.1))
fig.subplots_adjust(top=.79,bottom=.16,left=.04,right=.96,wspace=.08)
fig.text(.054,.92,'SMX 反应器内的 BA 转化率',size=20,color='#153751')
fig.text(.054,.85,'RTD01 固定三维流场    /    y = 0 mm 中心截面    /    三个等温工况独立计算，各列色标不同',size=11,color='#3b6071')
r=vtk.vtkOpenFOAMReader();r.SetFileName('../RTD01/smx/smx.foam');r.Update()
mesh=r.GetOutput().GetBlock(0)
for a in rows[3:]:
 tag='smx'+str(a['degC'])
 val=numpy_to_vtk(np.load(tag+'.npy')[:,2]*100/a['M0'],deep=True);val.SetName(tag);mesh.GetCellData().AddArray(val)
it=vtk.vtkCellDataToPointData();it.SetInputData(mesh)
pl=vtk.vtkPlane();pl.SetNormal(0,1,0)
cu=vtk.vtkCutter();cu.SetCutFunction(pl);cu.SetInputConnection(it.GetOutputPort())
tf=vtk.vtkTriangleFilter();tf.SetInputConnection(cu.GetOutputPort());tf.Update()
p=tf.GetOutput();x,y,z=arr(p.GetPoints().GetData()).T*1000
tri=arr(p.GetPolys().GetData()).reshape(-1,4)[:,1:]
for ax,a,m in zip(axes,rows[3:],[3,25,65]):
 val=arr(p.GetPointData().GetArray('smx'+str(a['degC'])))
 im=ax.tripcolor(x,z,tri,val,shading='gouraud',cmap='viridis',vmin=0,vmax=m)
 ax.axis('off');ax.set_aspect('equal')
 ax.set_title('%d ℃     出口 %.2f%%'%(a['degC'],100*a['X']),size=13)
 b=ax.get_position();cb=fig.colorbar(im,cax=fig.add_axes([b.x0,.115,b.width,.015]),orientation='horizontal',ticks=np.linspace(0,m,5),format='%g%%')
 cb.ax.tick_params(length=0,labelsize=9)
fig.text(.5,.026,'左下进料，右下出料。超过色标上限的局部高值以黄色显示。',ha='center',size=10)
fig.savefig('smx.png',dpi=200);fig.savefig('preview.png',dpi=75)
