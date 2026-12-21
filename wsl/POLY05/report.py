import numpy as np,json,re
from pathlib import Path
exec(Path('../POLY02/prep.py').read_text().split("phi,fi,fo=")[0])
t=Path('350')
phi,fi,fo=read(t/'phi')
L=len(phi)
ib=own[L:L+len(fi)];ob=own[L+len(fi):L+len(fi)+len(fo)]
U=read(t/'U',nc=3)[0].reshape(-1,3)
def field(n):return read(t/n)[0]
X=np.stack([field('Y'+str(k)) for k in range(17)],1)
rho=1/(.4/857.6+.5/851.2+.1/747.8)
M0=.4*rho/.12817
T=field('theta')+45
mu=field('nuLocal')*rho
A=1-X[:,2]/M0
q=fo.sum()
avg=lambda a:fo@a[ob]/q
o=avg(X)
H=V@field('heat')*rho*2000
source=H/(604000*.4*rho*q)
Tmax=T.argmax()
p=field('p')*rho
np.savez_compressed('fields.npz',C=C,U=U,p=p,T=T,X=A,mu=mu,Y=X,V=V)
np.save('vis.npy',np.array([T,100*A,mu]))
z=np.array([line.split()[1:] for line in open('run.log') if line.startswith('RESULT')],float)
np.savetxt('history.csv',z,delimiter=',',header='iteration,X,Tout,Tmax,dp,muOutletCell,Qrxn,QwallIn,QinDiff,Qadv,dT,change,Qout,maxMu',comments='')
R=dict(rho=rho,X=avg(A),Xsource=source,flow_err=1+fi.sum()/q,Tout=avg(T),Tmax=T.max(),Tmin=T.min(),hotspot_mm=(C[Tmax]*1e3).tolist(),fraction_over100=V[T>100].sum()/V.sum(),Qrxn=H,Qout=(avg(T)-45)*q*rho*2000,Qwall=-z[-1,7],QinletDiff=-z[-1,8],balance=(H+z[-1,7]+z[-1,8]-z[-1,9])/H,muMax=mu.max(),muOut=avg(mu),muMin=mu.min(),dp=fi@p[ib]/fi.sum(),Mn=128.17*o[15]/o[14],Mw=128.17*o[16]/o[15],D=o[16]*o[14]/o[15]**2,deltaX50=z[-1,1]-z[-51,1],Xmin=A.min(),Xmax=A.max(),minY=X.min(),q=q)
print(R)
Path('result.json').write_text(json.dumps(R,indent=2))
s=Path('../POLY02/plot.py').read_text().replace("fields.npy","vis.npy").replace("[20,83,165]","[130,100,3]").replace("[0,55,110]","[45,0,0.7]")
s=s[:s.index('for i,y in')]+'for i,y in enumerate(a):\n'+s[s.index(' val=numpy'):]
s=s.replace('SMX 反应器内的转化率与分子量','POLY05   SMX 反应器非等温聚合').replace('RTD01 固定三维流场','稳态变黏度流场').replace('实验 5，60 ℃ 等温','实验 5，45 ℃ 入口，60 ℃ 水浴').replace("'BA 转化率 (%)','Mn (kg/mol)','Mw (kg/mol)'","'温度 (℃)','BA 转化率 (%)','动力黏度 (Pa·s)'").replace('分子量取局部死链矩之比。色标之外的值显示为端点颜色。','单液相模型，外壁等效热阻，SMX 绝热。高温区需进一步核实相态。')
exec(s)

