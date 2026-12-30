// Evaluate real K_(it)(x) up to a common t-dependent normalization.
// Backward analytic continuation from the evanescent region by Taylor series.
// For validation only, compare normalized ratios to direct special functions.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <vector>
constexpr int D=23;
using Row=std::array<double,D+1>;
struct Profile {
 double hi,scale;
 std::vector<Row> a;
 std::vector<double> x;
 explicit Profile(double t){
  assert(t>5 && t<410);
  hi=t+150.;scale=hi*1.8;
  int m=int(std::ceil(std::log(hi/.3)*scale))+2;
  a.resize(m);x.resize(m+1);
  for(int i=0;i<=m;i++)x[i]=hi*std::exp(-i/scale);
  long double f=1,fp=-hi;
  for(int i=0;i<m;i++){
   long double c[D+1],z=x[i],s=z*z,t2=(long double)t*t;
   c[0]=f;c[1]=fp;
   for(int n=0;n<=D-2;n++){
    c[n+2]=((s-t2-n*n)*c[n]-(n+1)*(2*n+1)*c[n+1]+s*((n>0?2*c[n-1]:0)+(n>1?c[n-2]:0)))/((n+1)*(n+2));
   }
   auto &row=a[i];
   for(int j=0;j<=D;j++)row[j]=double(c[j]);
   long double v=(x[i+1]-z)/z,der=0,y=c[D];
   for(int k=D-1;k>=0;k--){der=v*der+y;y=y*v+c[k];}
   f=y;fp=der*(1+v);
  }
  double norm=0;
  for(auto& r:a)norm=std::max(norm,std::abs(r[0]));
  assert(norm>0&&std::isfinite(norm));
  for(auto& r:a)for(double& z:r)z/=norm;
 }
 inline double get(double z)const{
  assert(z>=.3);
  if(z>=hi)return 0;
  int k=std::min(int(a.size())-1,std::max(0,int(scale*std::log(hi/z))));
  double v=(z-x[k])/x[k];
  double s=a[k][D];
  for(int i=D-1;i>=0;--i)s=s*v+a[k][i];
  return s;
 }
};
extern "C" Profile* make_profile(double t){return new Profile(t);}
extern "C" void del_profile(Profile* p){delete p;}
extern "C" void evaluate(Profile* p,long long n,double* x,double* out){
 for(long long i=0;i<n;i++)out[i]=p->get(x[i]);
}
extern "C" void eig(Profile* p,long long n,double* X,double* Y,int m,double* A,int odd,double* out){
 for(long long j=0;j<n;j++){
  double x=6.2831853071795864769*X[j],y=6.2831853071795864769*Y[j];
  double c=std::cos(x),s=std::sin(x),cur=odd?s:c,prev=odd?0:1,ans=0;
  for(int i=1;i<=m && i*y<p->hi;i++){
   ans+=A[i-1]*p->get(i*y)*cur;
   double q=2*c*cur-prev;prev=cur;cur=q;
  }
  out[j]=ans*std::sqrt(Y[j]);
 }
}
