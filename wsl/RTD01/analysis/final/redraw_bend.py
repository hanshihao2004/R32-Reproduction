from pathlib import Path
Path("render").mkdir(exist_ok=True)
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
if Path(font).exists():
 fm.fontManager.addfont(font);plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
plt.rcParams.update({'axes.unicode_minus':False,'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#a0aab5','axes.titlelocation':'left','axes.titlepad':11,'axes.labelcolor':'#38505e','text.color':'#15354a','xtick.color':'#486177','ytick.color':'#486177'})
from pathlib import Path
import vtk,numpy as np
from vtk.util.numpy_support import vtk_to_numpy as arr,numpy_to_vtk
from matplotlib.collections import LineCollection
fig,axes=plt.subplots(2,3,figsize=(13.5,7.3))
fig.subplots_adjust(left=.117,right=.974,top=.795,bottom=.20,wspace=.06,hspace=.12)
fig.text(.035,.92,'上弯管内的 KCl 示踪剂分布',fontsize=21,weight='bold')
fig.text(.974,.926,'中心截面  y = 0 mm     /     无重力模拟',ha='right',fontsize=12,color='#526878')
fig.add_artist(plt.Line2D([.035,.974],[.894,.894],color='#ccd7df',lw=1))
for i,name in enumerate(['empty','smx']):
 r=vtk.vtkOpenFOAMReader()
 r.SetFileName(f'../../{name}/{name}.foam')
 r.Update()
 mesh=r.GetOutput().GetBlock(0)
 v=np.load('../../'+name+'/flow.npz')['V']
 base=[129.4,89.3143][i]
 mask=np.load('../../'+name+'/flow.npz')['C'][:,2]*1000>=base
 for t in [300,600,1200]:
  c=np.fromfile(f'{name}2.5_{t}.bin')
  assert mesh.GetNumberOfCells()==len(c)==len(v)
  a=numpy_to_vtk(c,deep=True);a.SetName(str(t));mesh.GetCellData().AddArray(a)
 interp=vtk.vtkCellDataToPointData();interp.SetInputData(mesh)
 plane=vtk.vtkPlane();plane.SetNormal(0,1,0)
 cut=vtk.vtkCutter();cut.SetCutFunction(plane);cut.SetInputConnection(interp.GetOutputPort());cut.Update()
 tf=vtk.vtkTriangleFilter();tf.SetInputConnection(cut.GetOutputPort());tf.Update();p=tf.GetOutput()
 x,y,z=arr(p.GetPoints().GetData()).T*1000
 z=z-base
 tri=arr(p.GetPolys().GetData()).reshape(-1,4)[:,1:]
 tri=tri[z[tri].max(axis=1)>-8]
 surf=vtk.vtkDataSetSurfaceFilter();surf.SetInputData(mesh)
 border=vtk.vtkCutter();border.SetInputConnection(surf.GetOutputPort());border.SetCutFunction(plane);border.Update()
 b=border.GetOutput();coords=arr(b.GetPoints().GetData())[:,[0,2]]*1000-[0,base]
 outline=coords[arr(b.GetLines().GetData()).reshape(-1,3)[:,1:]]
 for j,t in enumerate([300,600,1200]):
  ax=axes[i,j]
  val=arr(p.GetPointData().GetArray(str(t)))
  im=ax.tripcolor(x,z,tri,val,shading='gouraud',cmap='viridis',vmin=0,vmax=1,rasterized=True)
  ax.add_collection(LineCollection(outline,color='#25394b',linewidths=.4))
  ax.set(xlim=(-41,41),ylim=(-8,37),aspect='equal')
  ax.axis('off')
  if not i:ax.set_title(f'{t} s',fontsize=15,loc='center',pad=7)
  if not j:ax.text(-.05,.5,['空管','SMX'][i],transform=ax.transAxes,ha='right',va='center',fontsize=16)
  c=np.fromfile(f'{name}2.5_{t}.bin')
  ax.text(0,-4,f'{np.average(c[mask],weights=v[mask]):.1%}',ha='center',va='center',fontsize=12)
cb=fig.colorbar(im,cax=fig.add_axes([.32,.104,.36,.019]),orientation='horizontal')
cb.outline.set_visible(False)
cb.ax.tick_params(length=0,pad=5)
fig.text(.50,.033,'归一化浓度  C / C₀'.replace('₀','0'),ha='center',fontsize=11)
fig.text(.035,.108,'图内数值为上弯管全域\n体积加权平均浓度比',va='center',fontsize=10,color='#526878')
ax=axes[1,2];ax.plot([25,35],[-16,-16],clip_on=False,lw=2,color='#15354a');ax.text(30,-20,'10 mm',ha='center')
for ext,dpi in [('png',300),('pdf',300),('_preview.png',78)]:
 fig.savefig('render/bend'+('' if ext.startswith('_') else '.')+ext,dpi=dpi)
