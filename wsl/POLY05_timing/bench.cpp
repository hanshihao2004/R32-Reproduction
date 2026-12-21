#include <bits/stdc++.h>
using namespace std;
using F=array<double,17>;
double temp=333.15; double k(double a,double e){return a*exp(-1000*e/(8.314462618*temp));}

const double rho=1/(.4/(920-1.04*60)+.5/(925-1.23*60)+.1/(806-.97*60));
const F feed={.002*rho/.24837,0,.4*rho/.12817,.498*rho/.088106,.1*rho/.060096};
const double ce=4e-5,ca=.00141,ds=.1,dx=.7,dt=.9;
// y = incoming transport per cell volume, h = diagonal transport frequency
void local(F &x,const F &y,double h,int loops){
 const double kd=k(2.02e14,117.8),p=k(2.21e4,17.9),pt=k(exp(14.5)*1e-3,30.1),a=k(2.9e2,32.6),at=k(2e2,46.1),b=k(exp(17.8),30.6),g=k(6.92e12,89.5),l=k(6.7e4,43.3),ss=k(1.3e7,8.4),st=k(4.83e5,6.86),tt=k(1.8e4,5.6);
 auto &[I,J,M,E,A,S,U,V,T,W,Z,B,H,K,Q,L,N]=x;
 I=y[0]/(h+kd);
 for(int pass=0;pass<loops;pass++){
  J=(y[1]+kd*I)/(h+p*M);
  double j=p*M*J, u=p*M,v=pt*M,r=a*M+p*(ce*E+ca*A),rt=at*M+pt*(ce*E+ca*A),z=l*L;
  // scalar Newton by eliminating the two tertiary zeroth moments
  double Y=B+T;
  for(int i=0;i<5;i++){
   double D=h+v+rt+st*S+tt*Y;
   T=(y[8]+z*S)/(D+g); B=(y[11]+b*S)/D; Y=T+B;
   double w=T/(D+g)+B/D;
   double yp=(z/(D+g)+b/D-st*w)/(1+tt*w);
   double R=h*(S+Y)+ss*S*S+2*st*S*Y+tt*Y*Y-y[5]-y[8]-y[11]-j;
   double d=R/(h+2*ss*S+2*st*Y+yp*(h+2*st*S+2*tt*Y));
   S=max(0.,S-d);
   if(abs(d)<1e-12*S) break;
  }
  double D=h+v+rt+st*S+tt*Y,Ds=h+r+z+b+ss*S+st*Y;
  double tr=r*S+rt*Y;
  Q=(y[14]+tr+g*T+0.5*(1+ds)*ss*S*S+(1+dx)*st*S*Y+.5*(1+dt)*tt*Y*Y)/h;
  W=(y[9]+l*S*N)/(D+g);
  U=(y[6]+u*S+j+tr+v*(Y+W+y[12]/D)+.5*g*W)/(Ds-v*b/D);
  H=(y[12]+b*U)/D;
  double deadS=ss*S+st*Y+r+z,deadT=tt*Y+st*S+rt;
  L=(y[15]+deadS*U+deadT*(W+H)+.5*g*W)/(h+l*S*N/max(L,1e-25));
  double coeff=L>1e-18 && Q>1e-18 ? max(0.,2*N/L-L/Q):0;
  Z=(y[10]+l*S*N*coeff)/(D+g);
  double cut=g*(2*Z-W)/6;
  V=(y[7]+u*(2*U+S)+j+tr+v*(Y+2*(W+H)+Z+y[13]/D)+cut)/(Ds-v*b/D);
  K=(y[13]+b*V)/D;
  N=(y[16]+deadS*V+deadT*(Z+K)+cut+(1-ds)*ss*U*U+2*(1-dx)*st*U*(W+H)+(1-dt)*tt*(W+H)*(W+H))/(h+l*S*coeff);
  M=y[2]/(h+p*J+(p+a)*S+(pt+at)*Y);
  E=y[3]/(h+ce*(p*S+pt*Y));A=y[4]/(h+ca*(p*S+pt*Y));
 }
}
template<class T>vector<T> read(FILE*f,int n){vector<T>x(n);assert(fread(x.data(),sizeof(T),n,f)==size_t(n));return x;}
void show(F x){
 double X=1-x[2]/feed[2],mn=128.17*x[15]/x[14],mw=128.17*x[16]/x[15];
 double err=(x[2]+x[6]+x[9]+x[12]+x[15]+x[3]+x[4]-feed[2]-feed[3]-feed[4])/feed[2];
 cout<<setprecision(10)<<X<<","<<mn<<","<<mw<<","<<mw/mn<<","<<err<<endl;
}
int main(int argc,char**argv){
 F x=feed;
 for(int i=0;i<6000;i++){F y=x;for(double &d:y)d*=10;local(x,y,10,10);}
 cerr<<"PFR "; show(x);
 assert(abs(x[15]+x[6]+x[9]+x[12]+x[2]+x[3]+x[4]-feed[2]-feed[3]-feed[4])<1e-4);
 if(argc==1)return 0;
 FILE*f=fopen("input.bin","rb");auto sz=read<int>(f,2);int n=sz[0],m=sz[1];
 auto ord=read<int>(f,n),row=read<int>(f,n+1),col=read<int>(f,m);
 auto w=read<double>(f,m),vol=read<double>(f,n),in=read<double>(f,n),out=read<double>(f,n);fclose(f);
 vector<F> field(n,feed);vector<double> h(n);
 double q=accumulate(out.begin(),out.end(),0.);
 for(int i=0;i<n;i++){
  in[i]/=vol[i];h[i]=in[i];
  for(int j=row[i];j<row[i+1];j++)h[i]+=(w[j]/=vol[i]);
 }
 if(argc>2){f=fopen("state.bin","rb");field=read<F>(f,n);fclose(f);}
 for(int it=1;it<=atoi(argv[1]);it++){
  F sum{},change{},total{};
  for(int i=0;i<n;i++){
   F y=feed;
   for(auto &d:y)d*=in[i];
   for(int j=row[i];j<row[i+1];j++)for(int k=0;k<17;k++)y[k]+=w[j]*field[col[j]][k];
   temp=318.15+15.*i/n; F old=field[i];local(field[i],y,h[i],2);
   for(int k=0;k<17;k++){
    double v=field[i][k];if(!isfinite(v)||v<0){cerr<<"invalid "<<it<<" "<<i<<" "<<k<<" "<<v<<endl;return 2;}
    change[k]+=vol[i]*abs(v-old[k]);total[k]+=vol[i]*v;sum[k]+=out[i]*v;
   }
  }
  double err=0;for(int k=0;k<17;k++){err=max(err,change[k]/total[k]);sum[k]/=q;}
  bool done=err<1e-9;
  if(it%20==0||it==1||done){cout<<it<<","<<clock()/1e6<<","<<err<<",";show(sum);}
  if(it%250==0||done||it==atoi(argv[1])){
   f=fopen("temp.bin","wb");assert(fwrite(field.data(),sizeof(F),n,f)==n);fclose(f);rename("temp.bin","state.bin");
   if(done)break;
  }
 }
}
