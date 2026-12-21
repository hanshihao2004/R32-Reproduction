#include "fvCFD.H"
#include "simpleControl.H"
#include "mixedFvPatchFields.H"
#include "chem.H"
int main(int argc,char** argv){
#include "setRootCase.H"
#include "createTime.H"
#include "createMesh.H"
simpleControl simple(mesh);
#define READ(n) IOobject(n,runTime.timeName(),mesh,IOobject::MUST_READ,IOobject::AUTO_WRITE),mesh
volScalarField p(READ("p")),theta(READ("theta")),outer(READ("outer")),ranks(READ("rankCell"));
volVectorField U(READ("U"));
#include "createPhi.H"
mesh.setFluxRequired(p.name());
PtrList<volScalarField> Y(17);
for(int k=0;k<17;k++)Y.set(k,new volScalarField(READ("Y"+Foam::name(k))));
volScalarField nu(IOobject("nuLocal",runTime.timeName(),mesh,IOobject::NO_READ,IOobject::AUTO_WRITE),mesh,dimensionedScalar(dimViscosity,0.001),"zeroGradient");
volScalarField heat(IOobject("heat",runTime.timeName(),mesh,IOobject::NO_READ,IOobject::AUTO_WRITE),mesh,dimensionedScalar(dimless/dimTime,0));
int wall=mesh.boundaryMesh().findPatchID("walls"),in=mesh.boundaryMesh().findPatchID("inlet"),out=mesh.boundaryMesh().findPatchID("outlet");
auto& tw=refCast<mixedFvPatchScalarField>(theta.boundaryFieldRef()[wall]);
const auto& dc=mesh.deltaCoeffs().boundaryField()[wall];
const int nf=211608;
std::vector<int> id(tw.size()),nb,ext,ix;
std::vector<double> w,st,diag,rhs;
auto load=[](FILE* f,auto& v){if(!f||fread(v.data(),sizeof(v[0]),v.size(),f)!=v.size())std::abort();};
FILE* file=fopen(("iface"+std::to_string(Pstream::myProcNo())).c_str(),"rb");load(file,id);fclose(file);
scalarField cond(nf,0.),ts(nf,15.);
const double ks=.22, step=.0003,gs=ks*step;
forAll(tw,j){
 double frac=1./(1.+.15*dc[j]*step*.5/ks);
 tw.valueFraction()[j]=frac;
 cond[id[j]]=frac*.15*dc[j]*mesh.magSf().boundaryField()[wall][j];
}
reduce(cond,sumOp<scalarField>());
int ns=0;
if(Pstream::master()){
 file=fopen("solid.bin","rb");int m;
 if(!file||fread(&ns,4,1,file)!=1||fread(&m,4,1,file)!=1||m!=nf)std::abort();
 nb.resize(ns*6);ext.resize(ns);ix.resize(nf*4);w.resize(nf*4);
 load(file,nb);load(file,ext);load(file,ix);load(file,w);fclose(file);
 st.assign(ns+1,15.);st[ns]=0;
 FILE* prior=fopen(("pp"+std::to_string(runTime.timeIndex())+".bin").c_str(),"rb");
 if(prior){if(fread(st.data(),8,ns,prior)!=size_t(ns))std::abort();fclose(prior);}diag.resize(ns);rhs.resize(ns);
 for(int i=0;i<ns;i++){
 diag[i]=2*ext[i];
 for(int j=6*i;j<6*i+6;j++){if(nb[j]<0)nb[j]=ns;else diag[i]+=1;}
 }
 for(int j=0;j<4*nf;j++)diag[ix[j]]+=cond[j/4]*w[j]/gs;
 for(auto& v:diag)v=1./v;
}
auto solid=[&](int it){
 scalarField tf(nf,0.);
 forAll(tw,j)tf[id[j]]=theta[mesh.boundary()[wall].faceCells()[j]];
 reduce(tf,sumOp<scalarField>());
 ts=0.;
 if(Pstream::master()){
 for(int i=0;i<ns;i++)rhs[i]=30.*ext[i];
 for(int j=0;j<4*nf;j++)rhs[ix[j]]+=tf[j/4]*cond[j/4]*w[j]/gs;
 double change=0;
 for(int pass=0;pass<(it==351?60:6);pass++){
 change=0;
 for(int i=0;i<ns;i++){
 const int *a=&nb[i*6];
 double v=(rhs[i]+st[a[0]]+st[a[1]]+st[a[2]]+st[a[3]]+st[a[4]]+st[a[5]])*diag[i]-st[i];
 st[i]+=1.52*v;change=std::max(change,std::abs(v));
 }}
 for(int j=0;j<4*nf;j++)ts[j/4]+=w[j]*st[ix[j]];
 double bath=0,wi=0,mx=-1e9,mn=1e9;
 for(int i=0;i<ns;i++){bath+=2*gs*ext[i]*(st[i]-15.);mx=std::max(mx,st[i]);mn=std::min(mn,st[i]);}
 for(int i=0;i<nf;i++)wi+=cond[i]*(tf[i]-ts[i]);
 Info<<"SOLID "<<it<<" "<<bath<<" "<<wi<<" "<<mx+45<<" "<<mn+45<<" "<<change<<endl;
 if(it%50==0){file=fopen(("pp"+std::to_string(it)+".bin").c_str(),"wb");fwrite(st.data(),8,ns,file);fwrite(tf.data(),8,nf,file);fwrite(ts.data(),8,nf,file);fwrite(cond.data(),8,nf,file);fclose(file);}
 }
 reduce(ts,sumOp<scalarField>());
 forAll(tw,j)tw.refValue()[j]=ts[id[j]];
 theta.correctBoundaryConditions();
};
theta.correctBoundaryConditions();
int n=mesh.nCells();
std::vector<int> ord(n);
std::vector<chem::F> x(n),y(n);
std::vector<double> h(n);
struct Pair{int j;double g;};
std::vector<std::vector<Pair>> nei(n);
for(int i=0;i<n;i++){
 ord[i]=i;for(int k=0;k<17;k++)x[i][k]=Y[k][i];
}
std::sort(ord.begin(),ord.end(),[&](int i,int j){return ranks[i]<ranks[j];});
dimensionedScalar alpha(dimViscosity,.15/(chem::rho*2000));
auto update=[&](){
 for(int i=0;i<n;i++){
 double t=318.15+theta[i],ba=.4*x[i][2]/chem::feed[2];
 double mix=.5*std::exp(-8.8+558/t-.00198*t-3.68e-6*t*t)+.1*std::exp(-14+2440/t-.000637*t-1.56e-6*t*t)+ba*2.65e-5*std::exp(799/(t-64.4))+(.4-ba)*.00064*std::exp(1400/(t-171));
 nu[i]=(.00027+.72*std::exp(1.92*mix))/chem::rho;
 }
 nu.correctBoundaryConditions();
};
update();

while(simple.loop()){
 int it=runTime.timeIndex();
 Info<<"step "<<it<<endl;
 update();
 fvVectorMatrix mom(fvm::div(phi,U)-fvm::laplacian(nu,U)-fvc::div(nu*dev2(T(fvc::grad(U)))));
 mom.relax();solve(mom==-fvc::grad(p));
 volScalarField rAU(1./mom.A());
 volVectorField HbyA(constrainHbyA(rAU*mom.H(),U,p));
 surfaceScalarField ph("ph",fvc::flux(HbyA));
 adjustPhi(ph,U,p);
 constrainPressure(p,U,ph,rAU);
 fvScalarMatrix pe(fvm::laplacian(rAU,p)==fvc::div(ph));
 pe.solve();phi=ph-pe.flux();p.relax();U=HbyA-rAU*fvc::grad(p);U.correctBoundaryConditions();
 if(it>=1){
 solid(it);
 for(int i=0;i<n;i++){h[i]=0;nei[i].clear();}
 for(int f=0;f<mesh.nInternalFaces();f++){
 int i=mesh.owner()[f],j=mesh.neighbour()[f];double g=1e-9*mesh.magSf()[f]*mesh.deltaCoeffs()[f];
 double a=(g+std::max(-phi[f],0.))/mesh.V()[i],b=(g+std::max(phi[f],0.))/mesh.V()[j];
 nei[i].push_back({j,a});nei[j].push_back({i,b});h[i]+=a;h[j]+=b;
 }
 double change=0;
 for(int pass=0;pass<4;pass++){
 change=0;
 for(int i=0;i<n;i++)y[i].fill(0.);
 forAll(mesh.boundary(),patch){
 if(patch!=in&&!mesh.boundary()[patch].coupled())continue;
 auto& faces=mesh.boundary()[patch].faceCells();
 forAll(faces,f){
 int i=faces[f];
 double a=(1e-9*mesh.magSf().boundaryField()[patch][f]*mesh.deltaCoeffs().boundaryField()[patch][f]+std::max(0.,-phi.boundaryField()[patch][f]))/mesh.V()[i];
 if(!pass)h[i]+=a;
 for(int k=0;k<17;k++)y[i][k]+=a*Y[k].boundaryField()[patch][f];
 }}
 for(int i:ord){
 for(auto e:nei[i])for(int k=0;k<17;k++)y[i][k]+=e.g*x[e.j][k];
 double old=x[i][2];
 chem::local(x[i],y[i],h[i],2,318.15+theta[i]);
 change+=std::abs(x[i][2]-old)*mesh.V()[i];
 heat[i]=chem::reaction(x[i],318.15+theta[i])*.12817*604000/(chem::rho*2000);
 }
 for(int k=0;k<17;k++){
 auto& a=Y[k].primitiveFieldRef();
 for(int i=0;i<n;i++)a[i]=x[i][k];
 Y[k].correctBoundaryConditions();
 }
 }
 reduce(change,sumOp<scalar>());
 scalarField oldT(theta.primitiveField());
 fvScalarMatrix eq(fvm::div(phi,theta)-fvm::laplacian(alpha,theta)==heat);
 eq.solve();
 scalar err=gMax(mag(theta.primitiveField()-oldT));
 theta.primitiveFieldRef()=.64*theta.primitiveField()+.36*oldT;theta.correctBoundaryConditions();
 double q=gSum(phi.boundaryField()[out]);
 auto avg=[&](const volScalarField& a,int j){return gSum(phi.boundaryField()[j]*a.boundaryField()[j])/gSum(phi.boundaryField()[j]);};
 double X=1-avg(Y[2],out)/chem::feed[2];
 double src=gSum(heat.primitiveField()*mesh.V().field())*chem::rho*2000;
 double wallW=gSum(tw.snGrad()*mesh.magSf().boundaryField()[wall])*.15;
 double inW=gSum(theta.boundaryField()[in].snGrad()*mesh.magSf().boundaryField()[in])*.15;
 Info<<"RESULT "<<it<<" "<<X<<" "<<avg(theta,out)+45<<" "<<gMax(theta.primitiveField())+45<<" "<<avg(p,in)*chem::rho<<" "<<avg(nu,out)*chem::rho<<" "<<src<<" "<<wallW<<" "<<inW<<" "<<avg(theta,out)*q*chem::rho*2000<<" "<<err<<" "<<change<<" "<<q<<" "<<gMax(nu.primitiveField())*chem::rho<<endl;
 }
 runTime.write();runTime.printExecutionTime(Info);
}
return 0;}
