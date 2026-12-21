#include <cmath>
#include <cassert>
#include "chem.H"
int main(){
 for(double t:{318.15,333.15,360.,380.}){
 for(double a:{.07,.55,.02}){
 double prev=1;
 for(int j=0;j<=100;j++){
 double x=j*.01,m=chem::baseMix(t),r=chem::etaFit(m)/chem::etaFit(m+x*chem::slopeMix(t));
 double f=chem::factor(r,x,a);
 assert(f>0 && f<=prev && (j || f==1));prev=f;
 }}}
}
