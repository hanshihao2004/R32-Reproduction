import numpy as np, json,csv
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
T=333.15
def k(A,E):return A*np.exp(-1000*E/(8.314462618*T))
kd,p,pt,a,at,b,g,l,ss,st,tt=[k(*c) for c in [(2.02e14,117.8),(2.21e4,17.9),(1.58e3,35.1),(290,32.6),(200,46.1),(5.38e7,30.6),(6.92e12,89.5),(6.70e4,43.3),(1.30e7,8.40),(4.83e5,6.86),(1.8e4,5.60)]]
rho=1/(.4/857.6+.5/851.2+.1/747.8)
feed=np.array([.002/.24837,0,.4/.12817,.498/.088106,.1/.060096]+[0]*12)*rho
names='V65 Rinit BA EA IPA Ys0 Ys1 Ys2 Ytr0 Ytr1 Ytr2 Ybb0 Ybb1 Ybb2 Q0 Q1 Q2'.split()
def rates(t,x):
 I,J,M,E,A,S,U,V,P,W,Z,B,H,K,Q,L,N=x
 Y=B+P; R=H+W;D=Z+K
 L3=N*(2*N/np.maximum(L,1e-35)-L/np.maximum(Q,1e-35))
 j=p*M*J; u=p*M; v=pt*M
 r=a*M+p*(.00141*A+4e-5*E);rt=at*M+pt*(.00141*A+4e-5*E)
 Fs=ss*S+st*Y;Ft=tt*Y+st*S
 c=l*L; z=(2*Z-W)*g/6
 return np.array([-kd*I,kd*I-j,-j-(p+a)*M*S-(pt+at)*M*Y,-4e-5*E*(p*S+pt*Y),-.00141*A*(p*S+pt*Y),
 j+(v+rt)*Y+g*P-(Fs+c+b)*S,
 j+u*S+r*S+rt*Y+v*(Y+R)+g*W/2-(r+Fs+c+b)*U,
 j+u*(2*U+S)+r*S+rt*Y+v*(Y+2*R+D)+z-(r+Fs+c+b)*V,
 c*S-(v+rt+Ft+g)*P,l*S*N-(v+rt+Ft+g)*W,l*S*L3-(v+rt+Ft+g)*Z,
 b*S-(v+rt+Ft)*B,b*U-(v+rt+Ft)*H,b*V-(v+rt+Ft)*K,
 .55*ss*S*S+1.7*st*S*Y+.95*tt*Y*Y+r*S+rt*Y+g*P,
 (Fs+r+c)*U+(Ft+rt)*R+g*W/2-l*S*N,
 (Fs+r+c)*V+(Ft+rt)*D+z-l*S*L3+.9*ss*U*U+.6*st*U*R+.1*tt*R*R])
def summary(x):
 return dict(X=1-x[2]/feed[2],Mn=128.17*x[15]/x[14],Mw=128.17*x[16]/x[15],Dispersity=x[16]*x[14]/x[15]**2)
sol=solve_ivp(rates,[0,600],feed,method='BDF',rtol=1e-9,atol=1e-16)
assert sol.success
print('BDF',summary(sol.y[:,-1]))
print(p,pt,b,tt,ss)
b0=b
for b in [0,.1*b0,b0]:
 sol=solve_ivp(rates,[0,600],feed,method='BDF',rtol=1e-9,atol=1e-16)
 print(sol.success,b,summary(sol.y[:,-1]))
