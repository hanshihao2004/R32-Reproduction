#include <bits/stdc++.h>
#include <omp.h>
#include <array>

using namespace std;
using F=array<double,17>;
thread_local double temp; double k(double a,double e){return a*std::exp(-1000*e/(8.314462618*temp));}

const double rho=1/(.4/(920-1.04*60)+.5/(925-1.23*60)+.1/(806-.97*60));
const F feed={.002*rho/.24837,0,.4*rho/.12817,.498*rho/.088106,.1*rho/.060096};
thread_local double ce=4e-5,ca=.00141,ds=.1,dx=.7,dt=.9;
// y = incoming transport per cell volume, h = diagonal transport frequency
using Rates=array<double,13>; Rates rates(double t){temp=t;return {k(2.02e14,117.8),k(2.21e4,17.9),k(std::exp(14.5)*1e-3,30.1),k(2.9e2,32.6),k(2e2,46.1),k(std::exp(17.8),30.6),k(6.92e12,89.5),k(6.7e4,43.3),k(1.3e7,8.4),k(4.83e5,6.86),k(1.8e4,5.6),0,0};
}
thread_local double ff;
void local(F &x,const F &y,double h,int loops,const Rates& rates){auto [kd,p,pt,a,at,b,g,l,ss,st,tt,cs,ct]=rates;
 auto &[I,J,M,E,A,S,U,V,T,W,Z,B,H,K,Q,L,N]=x;
 I=y[0]/(h+kd);
 for(int pass=0;pass<loops;pass++){
  J=(y[1]+ff*kd*I)/(h+p*M);
  double j=p*M*J, u=p*M,v=pt*M,r=a*M+p*(ce*E+cs*A),rt=at*M+pt*(ce*E+ct*A),z=l*L;
  // scalar Newton by eliminating the two tertiary zeroth moments
  double Y=B+T;
  for(int i=0;i<5;i++){
   double D=h+v+rt+st*S+tt*Y;
   T=(y[8]+z*S)/(D+g); B=(y[11]+b*S)/D; Y=T+B;
   double w=T/(D+g)+B/D;
   double yp=(z/(D+g)+b/D-st*w)/(1+tt*w);
   double R=h*(S+Y)+ss*S*S+2*st*S*Y+tt*Y*Y-y[5]-y[8]-y[11]-j;
   double d=R/(h+2*ss*S+2*st*Y+yp*(h+2*st*S+2*tt*Y));
   S=std::max(0.,S-d);
   if(std::abs(d)<1e-12*S) break;
  }
  double D=h+v+rt+st*S+tt*Y,Ds=h+r+z+b+ss*S+st*Y;
  double tr=r*S+rt*Y;
  Q=(y[14]+tr+g*T+0.5*(1+ds)*ss*S*S+(1+dx)*st*S*Y+.5*(1+dt)*tt*Y*Y)/h;
  W=(y[9]+l*S*N)/(D+g);
  U=(y[6]+u*S+j+tr+v*(Y+W+y[12]/D)+.5*g*W)/(Ds-v*b/D);
  H=(y[12]+b*U)/D;
  double deadS=ss*S+st*Y+r+z,deadT=tt*Y+st*S+rt;
  L=(y[15]+deadS*U+deadT*(W+H)+.5*g*W)/(h+l*S*N/std::max(L,1e-25));
  double coeff=L>1e-18 && Q>1e-18 ? std::max(0.,2*N/L-L/Q):0;
  Z=(y[10]+l*S*N*coeff)/(D+g);
  double cut=g*(2*Z-W)/6;
  V=(y[7]+u*(2*U+S)+j+tr+v*(Y+2*(W+H)+Z+y[13]/D)+cut)/(Ds-v*b/D);
  K=(y[13]+b*V)/D;
  N=(y[16]+deadS*V+deadT*(Z+K)+cut+(1-ds)*ss*U*U+2*(1-dx)*st*U*(W+H)+(1-dt)*tt*(W+H)*(W+H))/(h+l*S*coeff);
  M=y[2]/(h+p*J+(p+a)*S+(pt+at)*Y);
  E=y[3]/(h+ce*(p*S+pt*Y));A=y[4]/(h+cs*p*S+ct*pt*Y);
 }
}
template<class T>vector<T> read(FILE*f,int n){vector<T>x(n);assert(fread(x.data(),sizeof(T),n,f)==size_t(n));return x;}
int main(){
 FILE*f=fopen("input.bin","rb");auto sz=read<int>(f,2);int n=sz[0],m=sz[1];
 auto ord=read<int>(f,n),row=read<int>(f,n+1),col=read<int>(f,m);
 auto w=read<double>(f,m),vol=read<double>(f,n),in=read<double>(f,n),out=read<double>(f,n);auto T=read<double>(f,n);auto init=read<F>(f,n);fclose(f);
 vector<double> h(n);
 double q=accumulate(out.begin(),out.end(),0.);
 for(int i=0;i<n;i++){
  in[i]/=vol[i];h[i]=in[i];
  for(int j=row[i];j<row[i+1];j++)h[i]+=(w[j]/=vol[i]);
 }
vector<string> labels={"R32","slope25.5","slope-16.5","Meisel9","Meisel8","Ketelsen","slope25.5_secondaryOnly"};
vector<Rates> base(n);for(int i=0;i<n;i++)base[i]=rates(T[i]);
cout<<"key,anchorDeltaE_kJ_if_used,iter,Xpct,Mn,Mw,D,err,sourceError,time"<<endl;
double t0=omp_get_wtime();
auto solve=[&](int key,double scale){
 vector<F> field=init;vector<Rates> R=base;
 ce=4e-5;ds=.1;dx=.7;dt=.9;ff=1;
 for(int i=0;i<n;i++){
 auto &r=R[i];temp=T[i];
 r[11]=r[12]=.00141*exp(-1000*scale/8.314462618*(1/temp-1/353.15));
 if(key==3){r[11]=k(.336,1.4)/r[1];r[12]=k(1.26,265)/r[2];}
 if(key==4){r[11]=k(4.90e5,43.4)/r[1];r[12]=k(3.55e4,54.1)/r[2];}
 if(key==5)r[11]=r[12]=.00245;
 if(key==6)r[12]=.00141;
 }
 double prev[4]={};int stable=0;
 for(int it=1;it<=600;it++){
 F sum{},diff{},norm{};
 for(int i=0;i<n;i++){
 F y=feed;for(double &v:y)v*=in[i];
 for(int j=row[i];j<row[i+1];j++)for(int k=0;k<17;k++)y[k]+=w[j]*field[col[j]][k];
 auto old=field[i];local(field[i],y,h[i],2,R[i]);
 for(int k:{2,14,15,16}){
 double v=field[i][k];diff[k]+=vol[i]*abs(v-old[k]);norm[k]+=vol[i]*v;sum[k]+=out[i]*v;
 }}
 double err=0;for(int k:{2,14,15,16}){err=max(err,diff[k]/norm[k]);sum[k]/=q;}
 double X=1-sum[2]/feed[2],mn=128.17*sum[15]/sum[14],mw=128.17*sum[16]/sum[15];
 double vals[]={X,mn,mw,mw/mn};double dif=0;
 for(int k=0;k<4;k++){dif=max(dif,abs(prev[k]/vals[k]-1));prev[k]=vals[k];}
 stable=(err<2e-6 && dif<2e-8)?stable+1:0;
 if(stable>=6||it==600||key==0&&it==8){
 double source=0;
 for(int i=0;i<n;i++){
 auto &r=R[i];auto &x=field[i];
 for(auto v:x)if(!isfinite(v)||v<0)abort();
 source+=vol[i]*x[2]*(r[1]*x[1]+(r[1]+r[3])*x[5]+(r[2]+r[4])*(x[8]+x[11]));}
 double de=source/q/feed[2]-X;
 if(abs(de)>1e-6&&it<600&&key!=0)continue;
 #pragma omp critical
 cout<<setprecision(12)<<labels[key]<<","<<scale<<","<<it<<","<<100*X<<","<<mn<<","<<mw<<","<<mw/mn<<","<<err<<","<<de<<","<<omp_get_wtime()-t0<<endl;
 if(key==0&&(abs(X-.47605934784)>1e-5||abs(mn-69129.21)>4||abs(mw-172178.74)>10))exit(3);
 break;
 }
 }
};
solve(0,0);
double de[]={0,25.5,-16.5,0,0,0,25.5};
#pragma omp parallel for num_threads(6)
for(int i=1;i<=6;i++)solve(i,de[i]);
}