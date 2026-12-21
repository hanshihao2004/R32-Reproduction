#include <CGAL/Exact_predicates_inexact_constructions_kernel.h>
#include <CGAL/Surface_mesh.h>
#include <CGAL/boost/graph/IO/STL.h>
#include <CGAL/boost/graph/Euler_operations.h>
#include <iostream>
using K=CGAL::Exact_predicates_inexact_constructions_kernel;using Mesh=CGAL::Surface_mesh<K::Point_3>;
using namespace CGAL;
int main(int argc,char**argv){
 Mesh m;if(!IO::read_STL(argv[1],m))return 1;
 double tol=atof(argv[3]);
 for(double t=.002;t<tol*1.001;t=std::min(tol,t*1.8)){
 for(int pass=0;pass<4;pass++){
 int cnt=0;
 for(auto e:m.edges()){
 auto h=m.halfedge(e);auto a=m.source(h),b=m.target(h);
 auto x=m.point(a),y=m.point(b);
 if(squared_distance(x,y)>t*t||!Euler::does_satisfy_link_condition(e,m))continue;
 auto best=x;double score=1e10;
 for(auto p:{x,y,midpoint(x,y)}){
 double s=0;
 for(auto v:{a,b})for(auto g:halfedges_around_target(v,m)){
 auto u=m.source(g),r=m.target(m.next(g));
 if(r==a||r==b||u==a||u==b)continue;
 auto q=m.point(u),z=m.point(r);
 auto N=cross_product(q-m.point(v),z-m.point(v)),D=cross_product(q-p,z-p);
 double dp=N*D;
 if(dp<=0||dp*dp<.50*N.squared_length()*D.squared_length()){s=1e12;break;}
 s+=std::abs((p-m.point(v))*N)/std::sqrt(N.squared_length());
 }
 if(s<score){score=s;best=p;}
 }
 if(score<1e9){auto vv=Euler::collapse_edge(e,m);m.point(vv)=best;cnt++;}
 }
 if(!cnt)break;
 }
 if(t>=tol)break;
 }
#include "flip.inc"
 m.collect_garbage();
 IO::write_STL(argv[2],m,parameters::use_binary_mode(true));
}
