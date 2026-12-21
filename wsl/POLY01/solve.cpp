#include <algorithm>
#include <cstdio>
#include <cmath>
#include <vector>
#include <numeric>
#include <string>
#include <cassert>
using namespace std;
template<class T> vector<T> read(FILE*f,int n){vector<T> a(n);if(fread(a.data(),sizeof(T),n,f)!=size_t(n))abort();return a;}
int main(int argc,char**argv){
 string name=argv[1],tag=name+argv[2];double dt=atof(argv[2]);
 FILE*f=fopen(("../RTD01/"+name+"/input.bin").c_str(),"rb");auto sz=read<int>(f,2);int n=sz[0],m=sz[1];
 auto order=read<int>(f,n),row=read<int>(f,n+1),col=read<int>(f,m);
