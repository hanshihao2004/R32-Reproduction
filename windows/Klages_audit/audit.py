"""Frozen POLY07-A field diagnostics only. Units mol, m3, s, K."""
from pathlib import Path
import numpy as np, csv
root=Path(__file__).resolve().parent
data=np.load(root.parent/'POLY07A/fields.npz')
x,v,y,T=[data[key] for key in ('X','V','Y','T')]
s,t=y[:,5],y[:,8]+y[:,11]
def rates(c):
    def k(a,e): return a*np.exp(-1000*e/(8.314462618*(c+273.15)))
    return k(1.3e7,8.4),k(4.83e5,6.86),k(1.8e4,5.6),k(2.21e4,17.9),k(np.exp(14.5)*1e-3,30.1),k(4.88e5,6.68)
ss,st,tt,p,pt,_=rates(T)
events=np.array([.5*ss*s*s,st*s*t,.5*tt*t*t])*v
assert np.all(events>=0) and np.all(np.isfinite(events))
with (root/'diagnostics.csv').open('w',newline='') as f:
    def row(*args):
        csv.writer(f).writerow(args)
        print(*args)
    row('metric','ss','st','tt','all')
    row('event_share_pct',*list(events.sum(axis=1)/events.sum()*100),100)
    for key,u in [('X',x),('0.4X',.4*x)]:
        m=events[:,(u>=.1)&(u<=.7)].sum(axis=1)
        row('fraction_in_0.1_to_0.7_pct_'+key,*(100*m/events.sum(axis=1)),100*m.sum()/events.sum())
    a,b,c,d,e,g=rates(60)
    row('kt_60C_m3_mol_s',a,b,c,'')
    row('1250kp_s_over_kt_60C_U0',1250*d/a,1250*d/b,1250*d/c,'')
    row('1250kp_t_over_kt_60C_U0',1250*e/a,1250*e/b,1250*e/c,'')
    row('Klages_st_vs_case_pct','',100*(g/b-1),'','')
    row('Xmax','','','',x.max())
