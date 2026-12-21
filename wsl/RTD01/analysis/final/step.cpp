#include <algorithm>
#include <cstdio>
#include <cmath>
#include <vector>
#include <numeric>
#include <string>
#include <cassert>
using namespace std;
template<class T> vector<T> read(FILE*f,int n){vector<T> a(n);if(fread(a.data(),sizeof(T),n,f)!=size_t(n))abort();return a;}
int main(int argc,char**argv){
 string name=argv[1],tag=name+argv[2];double dt=atof(argv[2]);
 FILE*f=fopen(("../../"+name+"/input.bin").c_str(),"rb");auto sz=read<int>(f,2);int n=sz[0],m=sz[1];
 auto order=read<int>(f,n),row=read<int>(f,n+1),col=read<int>(f,m);
 auto w=read<double>(f,m),v=read<double>(f,n),in=read<double>(f,n),out=read<double>(f,n);fclose(f);
 vector<double>x(n),y(n),z(n),diag(n),b(n),inv(n),snap(n);
 double Q=accumulate(out.begin(),out.end(),0.);
 for(int i=0;i<n;i++)diag[i]=in[i]+accumulate(w.begin()+row[i],w.begin()+row[i+1],0.);
 FILE*csv=fopen((tag+".csv").c_str(),"w");
 fprintf(csv,"t_s,F,inventory_over_Q_s,balance_over_Q,sweeps,min,max\n0,0,0,0,0,0,0\n");
 double t=0,h0=0;
 while(t<14400){
 double h=t<60?0.5:t<90?1.25:t<1200?dt:t<2400?dt*2:t<4800?dt*4:dt*8;
 double r=t<61?0:h/h0,alpha=(1+2*r)/(1+r)/h,bb=(1+r)/h,cc=-r*r/(1+r)/h;
 for(int i=0;i<n;i++){
 inv[i]=1/(diag[i]+alpha*v[i]);b[i]=in[i]+v[i]*(bb*y[i]+cc*z[i]);
 x[i]=y[i]+r*(y[i]-z[i]);
 }
 int it=0;
 for(;it<4000;it++){
 double e=0;
 for(int i=0;i<n;i++){
 double a=b[i];
 for(int j=row[i];j<row[i+1];j++)a+=w[j]*x[col[j]];
 double u=a*inv[i];e+=fabs(x[i]-u)*v[i];x[i]=u;
 }
 if(e<Q*h*2e-9)break;
 }
 if(it>=4000)return 2;
 double flux=0,inventory=0,change=0,lo=1,hi=0;
 for(int i=0;i<n;i++){
 flux+=out[i]*x[i];inventory+=v[i]*x[i];change+=v[i]*(alpha*x[i]-bb*y[i]-cc*z[i]);lo=min(lo,x[i]);hi=max(hi,x[i]);
 }
 t+=h;h0=h;
 fprintf(csv,"%.8g,%.13g,%.13g,%.10g,%d,%.8g,%.8g\n",t,flux/Q,inventory/Q,(change+flux-Q)/Q,it+1,lo,hi);fflush(csv);
 if(t==300||t==600||t==1200){
 for(int i=0;i<n;i++)snap[order[i]]=x[i];
 FILE*ff=fopen((tag+"_"+to_string(int(t))+".bin").c_str(),"wb");fwrite(snap.data(),8,n,ff);fclose(ff);}
 z.swap(y);y.swap(x);
 }
 fclose(csv);
}
