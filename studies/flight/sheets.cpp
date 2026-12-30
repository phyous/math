// A separate finite-quotient check. Simulate the actual motion on the upper
// half-plane from z=.19+1.31i. Project to the p+1 sheets above PSL2(Z)\H.
// Three separate samples estimate a lower bound and the plug-in TV.
// The finite partition only sees the sheet, not the position inside the sheet.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <random>
using Real=long double;
struct Q{int p;std::vector<int> inv;
 Q(int p):p(p),inv(p){
  inv[1]=1;
  for(int i=2;i<p;i++)inv[i]=p-(long long)(p/i)*inv[p%i]%p;
  for(int i=1;i<p;i++)assert((long long)i*inv[i]%p==1);
 }
 int label(Real x,Real y)const{
  // row of the accumulated *inverse* reducing matrix, reduced modulo p
  long long c=0,d=1;
  for(int k=0;k<200;k++){
   Real n=std::floor(x+.5L);
   x-=n;d=(d+(long long)std::fmod(n,p)*c)%p;
   if(x*x+y*y>=1) return c==0?p:(d+p)*inv[(c+p)%p]%p;
   Real h=1/(x*x+y*y);
   x*=-h;y*=h;
   std::swap(c,d);c=-c;
  }
  std::abort();
 }
};
std::mt19937_64 gen(8027327);
double U(){return ((gen()>>12)+.5)*0x1p-52;}
int main(){
 printf("p,T,s,time,n_per_set,train_event,test_lower,test_se,uniform_control,plugin,origin_atom\n");
 for(int p:{251,4091,16319}){
  Q M(p);
  double T=log(acos(-1.)/3*(p+1));
  int n=std::max(80000,12*(p+1));
  for(double s:{-1.,0.,1.,2.,4.,7.}){
   double t=T+s*.6918176884044754*sqrt(T);
   std::vector<int> counts(p+1);int m=0,k=0,ctrl=0,atom=0;
   for(int i=0;i<n*2;i++){
    Real x=.19L,y=1.31L;
    double left=t;
    do{
     double u=U(),step=std::min(left,1./(u*u)); left-=step;
     if(t==step)atom++;
     double angle=2*acos(-1.)*U();
     Real h=sin(angle/2), c=cos(angle/2), er=std::exp(-step);
     Real a=h*h+c*c*er*er;
     x+=y*c*h*(1-er*er)/a; y*=er/a;
    }while(left>0);
    int j=M.label(x,y);
    if(i<n)counts[j]++;
    else{
     k+=counts[j]*(p+1LL)>n;
     ctrl+=counts[int((p+1)*U())]*(p+1LL)>n;
    }
   }
   double raw=0;for(int v:counts)if(v*(p+1LL)>n){m++;raw+=double(v)/n-1./(p+1);}
   double mass=double(m)/(p+1),q=double(k)/n;
   printf("%d,%.5f,%.3f,%.5f,%d,%.7f,%.7f,%.7f,%.7f,%.7f,%.7f\n",p,T,s,t,n,mass,q-mass,sqrt(q*(1-q)/n),double(ctrl)/n-mass,raw,double(atom)/(2*n));
   fflush(stdout);
  }
 }
 return 0;
}
