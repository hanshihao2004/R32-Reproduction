from pathlib import Path
import numpy as np,json
from numpy.polynomial.hermite import hermgauss
z,w=hermgauss(48)
# Independently evaluate mass-weighted fractional moment of a lognormal distribution.
def moment(mw,D):
 logvar=np.log(D)
 logs=np.log(mw)-1.5*logvar
 M=np.exp(logs[:,None]+(2*logvar[:,None])**.5*z)
 mn=(M@w)/np.sqrt(np.pi)
 assert np.allclose(mw,(M**2@w)/(M@w),rtol=1e-10)
 assert np.allclose(D,mw/mn,rtol=1e-10)
 return (M**1.7@w)/(M@w)
ref=moment(np.array([172178.73525315087]),np.array([2.4906799643613864]))
stats={}
for name in ['A','B']:
 r=np.load(name+'/rheology.npz')
 ix=np.linspace(0,len(r['Mw'])-1,4096,dtype=int)
 err=max(abs(moment(r['Mw'][ix],r['D'][ix])/ref/(r['fw'][ix]*r['fd'][ix])-1))
 assert err<1e-10
 a=json.loads(Path(name+'/result.json').read_text())
 f=np.load(name+'/fields.npz')
 last=np.loadtxt(name+'/moments.csv',delimiter=',',skiprows=1)
 stats[name]=dict(quadrature_relative_error=err,flow=a['qerr'],monomer=a['Xerr'],energy=a['Etotal'],chain_units=a['massChainError'],dMn50=last[-1,2]-last[-2,2],dMw50=last[-1,3]-last[-2,3],dX50pp=100*a['deltaX50'],dT50=a['deltaT50'],muMaxRelativeError=a['muErr'])
 assert np.allclose(last[-1,2:],[a['Mn'],a['Mw'],a['D']],rtol=1e-9)
 assert np.isfinite(f['Y']).all() and np.all(f['Y']>=0)
 assert np.allclose(r['mu'],f['nu']/(.4/857.6+.5/851.2+.1/747.8))
 assert abs(a['Etotal'])<1e-5 and abs(a['Xerr'])<1e-5 and abs(a['deltaX50'])<1e-5 and abs(a['deltaT50'])<.001
print(json.dumps(stats,indent=2))
Path('checks.json').write_text(json.dumps(stats,indent=2))
