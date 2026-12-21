#include "rheo.H"
#include <cassert>
int main(){
 double l=rheo::mw0/(128.17*rheo::d0),n=l*l*rheo::d0;
 assert(std::abs(rheo::factor(1,l,n,true)-1)<1e-12);
 assert(rheo::factor(2,l,n,true)<1);
 assert(rheo::factor(1,l,2*n,false)>1);
 assert(rheo::factor(0,0,0,true)==1);
 assert(rheo::mu(318.15,.4,2)==rheo::mu(318.15,.4,1));
}
