#include <CGAL/Exact_predicates_inexact_constructions_kernel.h>
#include <CGAL/Surface_mesh.h>
#include <CGAL/Polygon_mesh_processing/self_intersections.h>
#include <CGAL/boost/graph/IO/STL.h>
#include <iostream>
using K=CGAL::Exact_predicates_inexact_constructions_kernel;
using Mesh=CGAL::Surface_mesh<K::Point_3>;
#include <CGAL/Polygon_mesh_processing/remesh.h>
#include <CGAL/Polygon_mesh_processing/detect_features.h>
namespace P=CGAL::Polygon_mesh_processing;
namespace params=CGAL::parameters;
int main(int argc,char**argv){
 Mesh m;
 if(!CGAL::IO::read_STL(argv[1],m))return 1;
 auto sharp=m.add_property_map<Mesh::Edge_index,bool>("e:sharp",false).first;
 P::detect_sharp_edges(m,30,sharp);
 double target=atof(argv[3]);
 std::vector<Mesh::Edge_index> es;
 for(auto e:m.edges())if(sharp[e])es.push_back(e);
 P::split_long_edges(es,target,m,params::edge_is_constrained_map(sharp));
 P::isotropic_remeshing(faces(m),target,m,params::edge_is_constrained_map(sharp).number_of_iterations(atoi(argv[4])).do_project(true));
 m.collect_garbage();
 std::cout<<m.number_of_faces()<<" closed "<<CGAL::is_closed(m)<<std::endl;
 return !CGAL::IO::write_STL(argv[2],m,params::use_binary_mode(true));
}
