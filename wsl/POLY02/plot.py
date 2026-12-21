import numpy as np
from pathlib import Path
import vtk,matplotlib as mpl
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy as arr
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
if Path(font).exists():
 fm.fontManager.addfont(font);plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
fig,axes=plt.subplots(1,3,figsize=(11,6.1))
fig.subplots_adjust(top=.79,bottom=.16,left=.04,right=.96,wspace=.08)
fig.text(.054,.92,'SMX 反应器内的转化率与分子量',size=20,color='#153751')
fig.text(.054,.85,'RTD01 固定三维流场    /    y = 0 mm 中心截面    /    实验 5，60 ℃ 等温，左下进料，右下出料',size=11,color='#3b6071')
r=vtk.vtkOpenFOAMReader();r.SetFileName('../RTD01/smx/smx.foam');r.Update()
mesh=r.GetOutput().GetBlock(0)
a=np.load('fields.npy')
for i,y in enumerate([(1-a[:,2]/2627.97892657)*100,.12817*a[:,15]/a[:,14],.12817*a[:,16]/a[:,15]]):
 val=numpy_to_vtk(y,deep=True);val.SetName(str(i));mesh.GetCellData().AddArray(val)
it=vtk.vtkCellDataToPointData();it.SetInputData(mesh)
pl=vtk.vtkPlane();pl.SetNormal(0,1,0)
cu=vtk.vtkCutter();cu.SetCutFunction(pl);cu.SetInputConnection(it.GetOutputPort())
tf=vtk.vtkTriangleFilter();tf.SetInputConnection(cu.GetOutputPort());tf.Update()
p=tf.GetOutput();x,y,z=arr(p.GetPoints().GetData()).T*1000
tri=arr(p.GetPolys().GetData()).reshape(-1,4)[:,1:]
for i,(ax,m,label) in enumerate(zip(axes,[20,83,165],['BA 转化率 (%)','Mn (kg/mol)','Mw (kg/mol)'])):
 val=arr(p.GetPointData().GetArray(str(i)))
 low=[0,55,110][i]
 im=ax.tripcolor(x,z,tri,val,shading='gouraud',cmap='viridis',vmin=low,vmax=m)
 ax.axis('off');ax.set_aspect('equal');ax.set_title(label,size=13)
 d=ax.get_position();fig.colorbar(im,cax=fig.add_axes([d.x0,.115,d.width,.015]),orientation='horizontal',ticks=np.linspace(low,m,5),format='%g')
fig.text(.5,.023,'分子量取局部死链矩之比。色标之外的值显示为端点颜色。',ha='center')
fig.savefig('fields.png',dpi=180);fig.savefig('preview.png',dpi=70)
