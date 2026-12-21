import numpy as np, json,csv,vtk
from pathlib import Path
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy as arr
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
fm.fontManager.addfont(font)
plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
fig,axes=plt.subplots(2,5,figsize=(11.5,8.8))
fig.subplots_adjust(left=.03,right=.90,top=.85,bottom=.065,hspace=.19,wspace=.05)
labels=['C  固定流场','A  式（49）','B  固定流场','D  式（48）','POLY05  式（49）']
keys=['C','A','B','D','05']
rs=[json.loads(Path(k+'.json').read_text()) for k in keys]
with open('comparison.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
r=vtk.vtkOpenFOAMReader();r.SetFileName('../RTD01/smx/smx.foam');r.Update()
mesh=r.GetOutput().GetBlock(0)
for i,k in enumerate(keys):
 a=np.load((Path(k) if k!='05' else Path('../POLY05'))/'fields.npz')
 for j,v in enumerate([a['T'],a['X']*100]):
  val=numpy_to_vtk(v,deep=True);val.SetName(str(i*2+j));mesh.GetCellData().AddArray(val)
it=vtk.vtkCellDataToPointData();it.SetInputData(mesh)
pl=vtk.vtkPlane();pl.SetNormal(0,1,0)
cu=vtk.vtkCutter();cu.SetCutFunction(pl);cu.SetInputConnection(it.GetOutputPort())
tf=vtk.vtkTriangleFilter();tf.SetInputConnection(cu.GetOutputPort());tf.Update()
p=tf.GetOutput();x,y,z=arr(p.GetPoints().GetData()).T*1000
tri=arr(p.GetPolys().GetData()).reshape(-1,4)[:,1:]
for j in range(2):
 for i,k in enumerate(keys):
  ax=axes[j,i]
  val=arr(p.GetPointData().GetArray(str(i*2+j)))
  im=ax.tripcolor(x,z,tri,val,shading='gouraud',cmap=['inferno','viridis'][j],vmin=[45,0][j],vmax=[140,100][j])
  ax.axis('off');ax.set_aspect('equal')
  if not j:ax.set_title(labels[i],fontsize=12,pad=9)
  ax.text(.5,-.062,('峰值 %.1f ℃'%rs[i]['Tmax'] if not j else '出口 %.2f%%'%rs[i]['X']),ha='center',transform=ax.transAxes,fontsize=11)
 pos=axes[j,4].get_position()
 cb=fig.colorbar(im,cax=fig.add_axes([.914,pos.y0+.02,.014,pos.height-.04]),ticks=([45,60,80,100,120,140] if not j else [0,20,40,60,80,100]))
 cb.ax.set_title(['温度 (℃)','转化率 (%)'][j],size=10)
fig.text(.04,.951,'SMX 反应器中心截面  |  温度与 BA 转化率',fontsize=18,color='#143850',weight='bold')
for pos,width,lab,col in [(.03,.34,'关闭聚合放热','#246882'),(.384,.51,'计入聚合放热','#a64c1a')]:
 fig.text(pos+width/2,.906,lab,ha='center',size=13,color=col)
 fig.add_artist(plt.Line2D([pos,pos+width],[.898,.898],color=col,linewidth=1.4))
fig.text(.04,.009,'左下进料，右下出料。峰值取全域最高温度，出口转化率按通量加权。固定流场两组复用相同水流场。',size=10,color='#354e60')
fig.savefig('comparison.png',dpi=190);fig.savefig('preview.png',dpi=65)
