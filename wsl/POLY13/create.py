from pathlib import Path
s=Path('../POLY07A/poly07.C').read_text()
s='#include "thermal.H"\n'+s
s=s[:s.index('volScalarField heat')]+'''volScalarField ratio(IOobject("rhoRel",runTime.timeName(),mesh,IOobject::NO_READ,IOobject::AUTO_WRITE),mesh,dimensionedScalar(dimless,1.),"zeroGradient");
volScalarField cap(IOobject("capRel",runTime.timeName(),mesh,IOobject::NO_READ,IOobject::AUTO_WRITE),mesh,dimensionedScalar(dimless,1.),"zeroGradient");
volScalarField alpha(IOobject("alpha",runTime.timeName(),mesh,IOobject::NO_READ,IOobject::AUTO_WRITE),mesh,dimensionedScalar(dimViscosity,1.e-7),"zeroGradient");
const double rc=chem::rho*2000;
''' + s[s.index('int wall='):]
s=s[:s.index('const double ks=')]+'''const double ks=kppt(333.15), step=.0003,gs=ks*step;
''' + s[s.index('int ns='):]
s=s[:s.index(' FILE* prior')]+s[s.index('diag.resize(ns)'):]
s=s[:s.index(' for(int j=0;j<4*nf;j++)diag')]+s[s.index(' for(auto& v:diag'):]
s=s.replace('auto solid=[&](int it){','''std::vector<double> sf;
if(Pstream::master()) sf.assign(ns+1,15.);
auto solid=[&](int it){
 cond=0.;
 forAll(tw,j){
 double lam=rc*alpha[mesh.boundary()[wall].faceCells()[j]];
 double frac=1./(1.+lam*dc[j]*step*.5/kppt(318.15+ts[id[j]]));
 tw.valueFraction()[j]=frac;
 cond[id[j]]=frac*lam*dc[j]*mesh.magSf().boundaryField()[wall][j];
 }
 reduce(cond,sumOp<scalarField>());''')
s=s.replace('+=tf[j/4]*cond', '+=(tf[j/4]-sf[ix[j]])*cond')
s=s.replace('it==351?60:6','it==801?20:6')
s=s.replace(' for(int j=0;j<4*nf;j++)ts[j/4]+=w[j]*st[ix[j]];', ''' for(int i=0;i<ns;i++) sf[i]=solidT(st[i]);
 for(int j=0;j<4*nf;j++)ts[j/4]+=w[j]*sf[ix[j]];''')
s=s.replace('std::max(mx,st[i])','std::max(mx,sf[i])').replace('std::min(mn,st[i])','std::min(mn,sf[i])').replace('fwrite(st.data()','fwrite(sf.data()')
s=s.replace('dimensionedScalar alpha(dimViscosity,.15/(chem::rho*2000));','''for(int i=0;i<n;i++)theta[i]=std::min(15.,theta[i]);
for(int k=0;k<17;k++)Y[k].boundaryFieldRef()[in]==chem::feed[k];
const dimensionedVector grav("grav",dimAcceleration,vector(0,0,-9.81));''')
s=s.replace(' double mix=', ''' auto m=props(t,ba);ratio[i]=m.rho/chem::rho;cap[i]=m.rho*m.cp/rc;alpha[i]=m.k/rc;
 double mix=''')
s=s.replace(' nu.correctBoundaryConditions();',''' nu.correctBoundaryConditions();ratio.correctBoundaryConditions();cap.correctBoundaryConditions();alpha.correctBoundaryConditions();
 alpha.boundaryFieldRef()[in]==props(318.15,.4).k/rc;''')
s=s.replace(' fvVectorMatrix mom(fvm::div(phi,U)-fvm::laplacian',''' const double ramp=std::min(1.,(it-800)/60.);
 volVectorField body(grav*(ratio-1.)*ramp);
 fvVectorMatrix mom(ratio*fvm::div(phi,U)-fvm::laplacian''')
s=s.replace('solve(mom==-fvc::grad(p))','solve(mom==body-fvc::grad(p))').replace('constrainHbyA(rAU*mom.H(),U,p)','constrainHbyA(rAU*(mom.H()+body),U,p)')
s=s[:s.index(' heat[i]=')]+s[s.index('\n }\n for(int k=0;k<17;k++){',s.index(' heat[i]=')):]
s=s.replace('eq(fvm::div(phi,theta)-fvm::laplacian(alpha,theta)==heat)','eq(cap*fvm::div(phi,theta)-fvm::laplacian(alpha,theta))')
s=s[:s.index(' double src=')]+''' double src=0;
 double wallW=gSum(tw.snGrad()*mesh.magSf().boundaryField()[wall]*alpha.boundaryField()[wall])*rc;
 double inW=gSum(theta.boundaryField()[in].snGrad()*mesh.magSf().boundaryField()[in]*alpha.boundaryField()[in])*rc;
 double adv=gSum((cap*fvc::div(phi,theta))().primitiveField()*mesh.V().field())*rc;
''' + s[s.index(' Info<<"RESULT'):]
s=s.replace('avg(theta,out)*q*chem::rho*2000','adv')
Path('A/poly13.C').write_text(s)
c=Path('../POLY07A/chem.H').read_text()
c=c.replace('1/(.4/(920-1.04*60)+.5/(925-1.23*60)+.1/(806-.97*60))','props(318.15,.4).rho')
c=c.replace('std::exp(14.5)*1e-3,30.1','1.58e3,35.1').replace('std::exp(17.8),30.6','5.38e7,30.6')
Path('A/chem.H').write_text(c+'\n')
