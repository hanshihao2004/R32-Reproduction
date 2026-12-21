exec(open('report.py').read().split('mu=field')[0])
for name,x,temp,f in [('03',np.load('../POLY03_audit/fields.npy'),np.full_like(T,60.),np.load('../POLY02/flow.npz')['fo']),('05',X,T,fo)]:
 I,J,M,E,A,S,U,B,P,W,Z,H,_,_,Q,L,N=x.T
 Y=P+H
 def k(a,e):return a*np.exp(-1000*e/(8.314462618*(temp+273.15)))
 p,pt=k(2.21e4,17.9),k(np.exp(14.5)*.001,30.1)
 parts=np.array([.55*k(1.3e7,8.4)*S*S+1.7*k(4.83e5,6.86)*S*Y+.95*k(1.8e4,5.6)*Y**2,k(6.92e12,89.5)*P,(k(290,32.6)*S+k(200,46.1)*Y)*M,.00141*A*(p*S+pt*Y),4e-5*E*(p*S+pt*Y)])
 src=parts.sum(0)
 init=k(2.02e14,117.8)*I
 mass=M*(p*J+(p+k(290,32.6))*S+(pt+k(200,46.1))*Y)
 avg=lambda a:f@a[ob]/sum(f)
 D=avg(N)*avg(Q)/avg(L)**2
 between=avg(L**2/Q)*avg(Q)/avg(L)**2-1
 print(name,'D between within Q L N I_loss',D,between,D-1-between,avg(Q),avg(L),avg(N),1-avg(I)/(.002*rho/.24837))
 print('parts mol/m3',parts@V/sum(f),'sum',src@V/sum(f))
 print('Dlocal',np.percentile((N*Q/L**2)[ob],[0,50,100]))
 for lo,hi in [(0,80),(80,100),(100,150)]:
  v=V*((temp>=lo)&(temp<hi))
  print(lo,'vol init Q BA',*[round(v@a/(V@a),5) for a in (np.ones_like(V),init,src,mass)])

