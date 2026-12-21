#pragma once
#include <cmath>
namespace rheo {
constexpr double mw0=172178.73525315087,d0=2.4906799643613864,a=.70;
inline double factor(double q,double l,double n,bool width){
 if(q<=0||l<=0||n<=0)return 1.;
 const double mw=128.17*n/l, d=q*n/(l*l);
 return std::pow(mw/mw0,a)*(width?std::pow(d/d0,0.5*a*(a-1)):1.);
}
inline double mu(double t,double ba,double f){
 double m0=.5*std::exp(-8.8+558/t-.00198*t-3.68e-6*t*t)+.1*std::exp(-14+2440/t-.000637*t-1.56e-6*t*t)+.4*2.65e-5*std::exp(799/(t-64.4));
 double dm=(.4-ba)*(.00064*std::exp(1400/(t-171))-2.65e-5*std::exp(799/(t-64.4)));
 double b=.72*std::exp(1.92*m0);
 return .00027+b*(1+f*std::expm1(1.92*dm));
}
}
