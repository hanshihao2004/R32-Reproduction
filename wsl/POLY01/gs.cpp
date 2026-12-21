extern "C" void sweep(int n,const int*r,const int*c,const double*w,const double*d,const double*b,double*x){
 for(int i=0;i<n;i++){
  double a=b[i];
  for(int j=r[i];j<r[i+1];j++)a+=w[j]*x[c[j]];
  x[i]=a/d[i];
 }
}
