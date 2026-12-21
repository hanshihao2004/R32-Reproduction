#include <CGAL/Exact_predicates_inexact_constructions_kernel.h>
#include <CGAL/Surface_mesh.h>
#include <CGAL/Polygon_mesh_processing/self_intersections.h>
#include <CGAL/boost/graph/IO/STL.h>
#include <iostream>
using K=CGAL::Exact_predicates_inexact_constructions_kernel;
using Mesh=CGAL::Surface_mesh<K::Point_3>;
int main(int argc,char**argv){
 int err=0;
 for(int i=1;i<argc;i++){
 Mesh m; bool ok=CGAL::IO::read_STL(argv[i],m)&&CGAL::is_closed(m)&&m.number_of_faces()>0&&CGAL::is_valid_polygon_mesh(m);
 bool inter=ok && CGAL::Polygon_mesh_processing::does_self_intersect(m);
 std::cout<<argv[i]<<" faces="<<m.number_of_faces()<<" closed_valid="<<ok<<" intersects="<<inter<<std::endl;
 if(!ok||inter)err++;
 }
 return err;
}
