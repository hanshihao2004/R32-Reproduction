from pathlib import Path
s=Path('../POLY05/poly05.C').read_text()
s=s[:s.index('tw.valueFraction')]+r'''const int nf=211608;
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
 st.assign(ns+1,15.);st[ns]=0;diag.resize(ns);rhs.resize(ns);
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
 for(int pass=0;pass<(it==1?60:5);pass++){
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
'''+s[s.index('theta.correctBoundaryConditions();'):]
s=s.replace('if(runTime.timeIndex()==0)p*=1400.;','').replace('if(it>=15){','if(it>=1){\n solid(it);')
Path('poly07.C').write_text(s)

