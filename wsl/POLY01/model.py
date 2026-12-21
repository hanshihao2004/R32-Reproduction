import numpy as np,ctypes as ct,sys,time
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator,bicgstab
from pathlib import Path
sweep=ct.CDLL('./gs.so').sweep
sweep.argtypes=[ct.c_int]+[ct.c_void_p]*6
sweep.restype=None
name=sys.argv[1]
base=Path('../RTD01')/name
with open(base/'input.bin','rb') as h:
 def get(k,d='<f8'):return np.fromfile(h,d,k)
 n,m=get(2,'<i4')
 order,r,c=get(n,'<i4'),get(n+1,'<i4'),get(m,'<i4')
 w,v,b,o=get(m),get(n),get(n),get(n)
W=csr_matrix((w,c,r),shape=(n,n))
Q=o.sum()
diag=W@np.ones(n)+b
def inv(d,a):
 x=np.zeros(n)
 sweep(n,*[i.ctypes.data for i in (r,c,w,d,a,x)])
 return x
if sys.argv[2]=='bench':
 t=time.perf_counter()
 for _ in range(50):y=inv(diag,b+W@v)
 print(n,(time.perf_counter()-t)/50)
 quit()
def solve(k,source):
 d=diag+v*k
 A=LinearOperator((n,n),lambda x:d*x-W@x,dtype=float)
 pre=LinearOperator((n,n),lambda a:inv(d,np.ascontiguousarray(a)),dtype=float)
 its=[]
 from scipy.sparse.linalg import gmres
 y,info=gmres(A,(b-source+v*k)/Q,M=pre,tol=1e-9,restart=45,maxiter=40,callback_type="pr_norm",callback=lambda x:its.append(1))
 x=1-y*Q
 err=np.linalg.norm(A@x-source,1)/Q
 print('solve',len(its),info,err,x.min(),x.max(),flush=True)
 assert err<1e-7 and info==0
 return x,err
import json
for C in [20,45,60]:
 start=time.perf_counter()
 # SI density fits in Celsius. Assign trace V65 the carrier EA volume.
 rho=1/(.40/(920-1.04*C)+.5/(925-1.23*C)+.1/(806-.97*C))
 I0=.002*rho/.24837; M0=.40*rho/.12817
 def rate(a,e):return a*np.exp(-1000*e/(8.314462618*(C+273.15)))
 kd,kp,kt,ktr=rate(2.02e14,117.8),rate(2.21e4,17.9),rate(1.30e7,8.40),rate(2.90e2,32.6)
 I,e1=solve(kd,b)
 # SI 21-26, f=0.5, no tertiary radicals
 init=kd*I0*I
 radical=np.sqrt(init/kt)
 K=(kp+ktr)*radical
 M,e2=solve(K,b-v*init/M0)
 assert min(M)>0 and max(M)<1.00001
 X=1-o@M/Q
 volume_rate=v@(K*M+init/M0)/Q
 # PFR exact initiator decay and integration
 from scipy.integrate import solve_ivp
 tau=v.sum()/Q
 pfr=1-solve_ivp(lambda t,x:-(kp+ktr)*np.sqrt(kd*I0*np.exp(-kd*t)/kt)*x-kd*I0*np.exp(-kd*t)/M0,[0,tau],[1.],rtol=1e-10,atol=1e-12).y[0,-1]
 results=dict(case=name,degC=C,rho=rho,I0=I0,M0=M0,kd=kd,kp=kp,kt=kt,ktr=ktr,Q=Q,tau=tau,X=X,PFR=pfr,I_conversion=1-o@I/Q,volume_rate=volume_rate,closure=volume_rate-X,monomer_in=Q*M0,monomer_out=o@M*M0,err_I=e1,err_M=e2,seconds=time.perf_counter()-start)
 print(results,flush=True)
 tag=name+str(C)
 Path(tag+'.json').write_text(json.dumps(results,indent=2))
 a=np.empty((n,3));a[order]=np.column_stack((I*I0,M*M0,(1-M)*M0))
 np.save(tag+'.npy',a)
