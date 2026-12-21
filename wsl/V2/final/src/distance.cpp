#include <CGAL/Exact_predicates_inexact_constructions_kernel.h>
#include <CGAL/Surface_mesh.h>
#include <CGAL/Polygon_mesh_processing/self_intersections.h>
#include <CGAL/boost/graph/IO/STL.h>
#include <iostream>
using K=CGAL::Exact_predicates_inexact_constructions_kernel;
using Mesh=CGAL::Surface_mesh<K::Point_3>;
#include <CGAL/AABB_tree.h>
#include <CGAL/AABB_traits.h>
#include <CGAL/AABB_face_graph_triangle_primitive.h>
using Tree=CGAL::AABB_tree<CGAL::AABB_traits<K,CGAL::AABB_face_graph_triangle_primitive<Mesh>>>;
void compare(Mesh&a,Mesh&b){
 Tree tree(faces(b).first,faces(b).second,b);
 tree.accelerate_distance_queries();
 std::vector<double>d;
 for(auto v:a.vertices())d.push_back(sqrt(tree.squared_distance(a.point(v))));
 for(auto f:a.faces()){
 auto h=a.halfedge(f);
 d.push_back(sqrt(tree.squared_distance(CGAL::centroid(a.point(a.source(h)),a.point(a.target(h)),a.point(a.target(a.next(h)))))));
 }
 std::sort(d.begin(),d.end());
 std::cout<<" samples="<<d.size()<<" p99="<<d[d.size()*99/100]<<" max="<<d.back()<<std::endl;
}
int main(int argc,char**argv){
 Mesh a,b;if(!CGAL::IO::read_STL(argv[1],a)||!CGAL::IO::read_STL(argv[2],b))return 1;
 compare(a,b);compare(b,a);
}
