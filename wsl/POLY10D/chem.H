#include <algorithm>
#include <array>
namespace chem {
#include "gel.H"
using namespace std;
using F=array<double,17>;
double temp; double k(double a,double e){return a*std::exp(-1000*e/(8.314462618*temp));}

const double rho=1/(.4/(920-1.04*60)+.5/(925-1.23*60)+.1/(806-.97*60));
const F feed={.002*rho/.24837,0,.4*rho/.12817,.498*rho/.088106,.1*rho/.060096};
const double ce=4e-5,ca=.00141,ds=.1,dx=.7,dt=.9;
// y = incoming transport per cell volume, h = diagonal transport frequency
void local(F &x,const F &y,double h,int loops,double t){temp=t;const double kd=k(2.02e14,117.8),p=k(2.21e4,17.9),pt=k(std::exp(14.5)*1e-3,30.1),a=k(2.9e2,32.6),at=k(2e2,46.1),b=k(std::exp(17.8),30.6),g=k(6.92e12,89.5),l=k(6.7e4,43.3);
 auto &[I,J,M,E,A,S,U,V,T,W,Z,B,H,K,Q,L,N]=x;
 I=y[0]/(h+kd);
 const double ss0=k(1.3e7,8.4),st0=k(4.83e5,6.86),tt0=k(1.8e4,5.6);
 const double m0=baseMix(t),dm=slopeMix(t),eta0=etaFit(m0);
 for(int pass=0;pass<loops;pass++){
  const double X=std::clamp(1-M/feed[2],0.,1.);
  const double invEta=eta0/etaFit(m0+X*dm);
  const double ss=ss0*factor(invEta,X,1250*p/ss0);
  const double st=st0*factor(invEta,X,625*(p+pt)/st0);
  const double tt=tt0*factor(invEta,X,1250*pt/tt0);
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
  E=y[3]/(h+ce*(p*S+pt*Y));A=y[4]/(h+ca*(p*S+pt*Y));
 }
}
double reaction(const F& x,double t){temp=t; const double kd=k(2.02e14,117.8),p=k(2.21e4,17.9),pt=k(std::exp(14.5)*1e-3,30.1),a=k(2.9e2,32.6),at=k(2e2,46.1),b=k(std::exp(17.8),30.6),g=k(6.92e12,89.5),l=k(6.7e4,43.3);return x[2]*(p*x[1]+(p+a)*x[5]+(pt+at)*(x[8]+x[11]));}}