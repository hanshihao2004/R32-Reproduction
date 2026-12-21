exec(open('baseline.py').read().split('sol=solve_ivp')[0])
with open('rates.csv','w') as f:
 writer=csv.writer(f);writer.writerow(['variant','kbb_s-1','kpt_m3_mol_s','kptM_s-1','kps_over_kpt','X_PFR','Mn','Mw','D'])
 for name,Abb,Ap,Ep in [('R32',5.38e7,1580,35.1),('bb_only',np.exp(17.8),1580,35.1),('pt_only',5.38e7,np.exp(14.5)*1e-3,30.1),('Vir_pair',np.exp(17.8),np.exp(14.5)*1e-3,30.1)]:
  b=k(Abb,30.6);pt=k(Ap,Ep)
  sol=solve_ivp(rates,[0,600],feed,method='BDF',rtol=1e-9,atol=1e-16)
  assert sol.success
  row=[name,b,pt,pt*feed[2],p/pt,*summary(sol.y[:,-1]).values()]
  writer.writerow(row);print(row)
