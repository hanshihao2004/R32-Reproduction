"""Read-only postprocessing. Same-temperature ratios are hypotheses, not S2."""
from pathlib import Path
import numpy as np,csv
root=Path(__file__).resolve().parent
data=np.load(root.parent/'POLY07A/fields.npz')
t=data['T']+273.15
x=data['X']
def mix(t,x):
    return (.5*np.exp(-8.8+558/t-.00198*t-3.68e-6*t*t)+.1*np.exp(-14+2440/t-.000637*t-1.56e-6*t*t)+.4*(1-x)*2.65e-5*np.exp(799/(t-64.4))+.4*x*.00064*np.exp(1400/(t-171)))
def fit(m):return .00027+.71574*np.exp(1.9192*m)
def r32(m):return .00027+.72*np.exp(1.92*m)
m=mix(t,x)
m0=mix(t,0)
rho=1/(.4/(920-1.04*60)+.5/(925-1.23*60)+.1/(806-.97*60))
print('relative discrepancy vs saved nu',abs(r32(m)/(rho*data['nu'])-1).max())
a=mix(318.15,0)
print('45C feed',a,fit(a),r32(a))
with (root/'S2_check.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['metric','min','p50_cell','max','volume_mean'])
 for key,z in [('mix_Pa_s',m),('FigS2_Pa_s',fit(m)),('eq49_Pa_s',r32(m)),('eq49_over_fit_minus_one_pct',100*(r32(m)/fit(m)-1)),('candidate_fit_ratio',fit(m)/fit(m0)),('candidate_raw_ratio',m/m0)]:
    row=[key,*np.percentile(z,[0,50,100]),np.average(z,weights=data['V'])]
    print(*row)
    w.writerow(row)
