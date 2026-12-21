#pragma once
#include <cmath>
// SI (39)-(43) deg C; all other polynomials here use K. V65 grouped with EA.
struct Props { double rho,cp,k; };
inline Props props(double t,double b){
 double c=t-273.15,u=.4-b;
 double rho=1/(.5/(925-1.23*c)+.1/(806-.97*c)+b/(920-1.04*c)+u/(1070-1.1*c));
 double ea=.249+t*(-3.47e-4+t*(1.40e-8+t*(-1.38e-10+t*2.89e-13)));
 double ipa=.203+t*(-2.24e-4+t*(-3.10e-8+t*(8.30e-11-t*6.90e-14)));
 double k=.5*ea+.1*ipa+b*(.14-2.58e-4*c)+u*.19;
 double cp=1e6*(.5*(2.56e-3+t*(-7.01e-6+t*(1.64e-8+t*3.20e-13)))+
 .1*(6.01e-3+t*(-5.06e-5+t*(1.84e-7-t*1.78e-10)))+
 b*(1.37e-3+t*(-3.66e-6+t*(2.57e-8-t*2.80e-11)))+
 u*(1.15e-4+t*(5.03e-6+t*(-2.67e-9+t*5.81e-13))));
 return {rho,cp,k};
}
constexpr bool literal=false;
inline double kppt(double t){return literal? -1.84+t*(.0173+t*(5.60e-5+t*(8.08e-8+t*4.32e-11))):.22;}
inline double primitive(double t){return literal?t*(-1.84+t*(.0173/2+t*(5.60e-5/3+t*(8.08e-8/4+t*4.32e-11/5)))):.22*t;}
// st is 15 + integral_333.15^T lambda(T)dT / lambda(333.15)
inline double solidT(double z){
 if(!literal)return z;
 double t=318.15+z;
 for(int j=0;j<3;j++)t-=(primitive(t)-primitive(333.15)-(z-15)*kppt(333.15))/kppt(t);
 return t-318.15;
}
