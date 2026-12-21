#include <algorithm>
#include "A/thermal.H"
#include "A/chem.H"
#include <cstdio>
int main(){
printf("temperature_C,residence_s,dt,Xpct,Mn,Mw,D\n");
for(double c:{45.,55.,60.,70.,80.})for(int scale:{10,100}){
 chem::F x=chem::feed;
 for(int it=1;it<=600*scale;it++){
 chem::F y=x;for(double &v:y)v*=scale;
 chem::local(x,y,scale,8,c+273.15);
 }
 printf("%g,600,%.3f,%.9f,%.4f,%.4f,%.6f\n",c,1./scale,100*(1-x[2]/chem::feed[2]),128.17*x[15]/x[14],128.17*x[16]/x[15],x[14]*x[16]/x[15]/x[15]);
}}
