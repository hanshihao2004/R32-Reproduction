from pathlib import Path
import numpy as np, json,csv
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,matplotlib.font_manager as fm
font='/mnt/c/Windows/Fonts/msyh.ttc'
fm.fontManager.addfont(font)
plt.rcParams['font.family']=fm.FontProperties(fname=font).get_name()
base=Path('../POLY07A')
d=[np.load(x/'fields.npz') for x in [base,Path('A'),Path('B')]]
results=[json.load(open(x/'result.json')) for x in [base,Path('A'),Path('B')]]
v=d[0]['V']
rho=1/(.4/857.6+.5/851.2+.1/747.8)
for i,row in enumerate(results):
 assert np.array_equal(d[i]['C'],d[0]['C'])
 mu=d[i]['nu']*rho
 row.update(muMax=mu.max(),muMean=v@mu/v.sum(),meanSpeed=v@np.linalg.norm(d[i]['U'],axis=1)/v.sum())
keys=['X','Mn','Mw','D','Tout','Tmax','ppMax','dp','muOut','muMean','muMax','meanSpeed','Qrxn','Qbath','Etotal','Xerr','qerr']
with open('summary.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['metric','07A','11A','11B','A_minus_base','B_minus_A','B_minus_base'])
 for key in keys:
  b,a,c=[r[key] for r in results]
  w.writerow([key,b,a,c,a-b,c-a,c-b])
def norm(y):
 return np.sqrt(v@(np.sum(y*y,axis=1) if y.ndim==2 else y*y))
with open('field_changes.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['change','L2_speed_vector_pct','L2_viscosity_pct','abs_dmu_max_Pa_s','abs_dT_max_K','abs_dX_max_pp','vol_pct_mu_change_gt5pct','mu_min_delta_pct','mu_max_delta_pct'])
 for i,j,label in [(0,1,'Mw'),(1,2,'distribution'),(0,2,'both')]:
  r,t=d[i],d[j];diff=t['nu']/r['nu']-1
  row=[label,100*norm(t['U']-r['U'])/norm(r['U']),100*norm(t['nu']-r['nu'])/norm(r['nu']),np.max(abs(t['nu']-r['nu']))*rho,np.max(abs(t['T']-r['T'])),100*np.max(abs(t['X']-r['X'])),100*v[abs(diff)>.05].sum()/v.sum(),100*diff.min(),100*diff.max()]
  print(row);w.writerow(row)
r=np.load('B/rheology.npz')
delta=100*(d[2]['nu']/d[0]['nu']-1)
dw=100*(d[2]['nu']/d[1]['nu']-1)
with open('zones.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['X_base_low','X_base_high','volume_pct','Mw_local_mean','D_local_mean','mu_base_mean','mu_B_mean','delta_mu_pct_mean','delta_width_pct_mean'])
 for l,h in zip([0,.05,.1,.2,.3,.4,.5,.6,.7],[.05,.1,.2,.3,.4,.5,.6,.7,1.]):
  m=(d[0]['X']>=l)&(d[0]['X']<h)
  avg=lambda a:v[m]@a[m]/v[m].sum()
  w.writerow([l,h,100*v[m].sum()/v.sum(),avg(r['Mw']),avg(r['D']),avg(d[0]['nu']*rho),avg(d[2]['nu']*rho),avg(delta),avg(dw)])
import vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy as arr
reader=vtk.vtkOpenFOAMReader();reader.SetFileName('../RTD01/smx/smx.foam');reader.Update()
mesh=reader.GetOutput().GetBlock(0)
for i,val in enumerate([r['Mw']/1000,r['D'],delta,dw]):
 a=numpy_to_vtk(val,deep=True);a.SetName(str(i));mesh.GetCellData().AddArray(a)
it=vtk.vtkCellDataToPointData();it.SetInputData(mesh)
pl=vtk.vtkPlane();pl.SetNormal(0,1,0)
cu=vtk.vtkCutter();cu.SetCutFunction(pl);cu.SetInputConnection(it.GetOutputPort())
tf=vtk.vtkTriangleFilter();tf.SetInputConnection(cu.GetOutputPort());tf.Update()
p=tf.GetOutput();x,y,z=arr(p.GetPoints().GetData()).T*1000
tri=arr(p.GetPolys().GetData()).reshape(-1,4)[:,1:]
fig,axes=plt.subplots(1,4,figsize=(14.2,7.6))
fig.subplots_adjust(left=.035,right=.965,top=.805,bottom=.175,wspace=.125)
fig.text(.042,.922,'POLY11   分子量与分布宽度如何影响局部黏度',size=21,color='#153751')
fig.text(.043,.86,'纵向中截面  /  前两图为双因素算例 B 的局部死链矩结果，后两图为不同稳态解的相对差值',size=12,color='#496679')
for i,(ax,title) in enumerate(zip(axes,['重均分子量 (kg/mol)','分散系数 Đ','B 相对基准的黏度变化 (%)','B 相对 A 的黏度变化 (%)'])):
 val=arr(p.GetPointData().GetArray(str(i)))
 lo,hi=val.min(),val.max()
 print(title,lo,hi)
 if i>=2:
  hi=max(abs(lo),abs(hi));lo=-hi
 im=ax.tripcolor(x,z,tri,val,shading='gouraud',cmap=['viridis','magma','RdBu_r','RdBu_r'][i],vmin=lo,vmax=hi)
 ax.axis('off');ax.set_aspect('equal');ax.set_xlim(-43,43);ax.set_ylim(-42,129);ax.set_title(title,size=12)
 box=ax.get_position()
 fig.colorbar(im,cax=fig.add_axes([box.x0,.122,box.width,.017]),orientation='horizontal',ticks=np.linspace(lo,hi,5),format='%.2f' if i in (1,3) else '%.1f')
fig.text(.5,.03,'A 仅反馈 Mw，B 同时反馈 Mw 和 Đ。蓝色表示黏度降低，红色表示升高。两幅差值图的色标不同。',ha='center',size=11)
fig.savefig('section.png',dpi=180)
fig.savefig('preview.png',dpi=72)
