// Fixed travel speed on H^2. Direct law of cosines, including the final unfinished run.
// No renewal or spectral formulas are used in the sampler. Standard C++17.
#include <algorithm>
#include <array>
#include <cmath>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <random>
#include <vector>
#include <utility>
#include <cstdlib>
struct Point { double time,limit,offset; int hits=0; };
static std::mt19937_64 g;
double uniform(){return ((g() >> 12)+.5)*0x1p-52;}
double advance(double a,double b,double u){
 if(a==0||b==0)return a+b;
 // cosh d = u cosh(a+b)+(1-u)cosh(a-b), u=cos^2(theta/2)
 const double h=a+b,w=std::abs(a-b);
 const double term=(u*(h>24 ? 1 : 1+std::exp(-2*h))
             +(1-u)*std::exp(-2*std::min(a,b))*(w>24 ? 1 : 1+std::exp(-2*w)));
 double l=h+std::log(term);
 if(l>24)return l;
 double x=std::max(0.,l-std::log(2.));
 return x+std::log1p(std::sqrt(-std::expm1(-2*x)));
}
void run(double alpha,int n,int power,double scale){
 std::vector<Point> table;
 for(int j=8;j<=power;j+=4){
  double T=std::ldexp(1.,j);
  for(double s:{0.,.25,.5,.75,1.,1.25,1.5,2.,2.5,3.,4.}){
   // s is the scaled window offset in units of kappa.
   table.push_back({T+s*scale*std::pow(T,alpha),T,s});
  }
 }
 std::sort(table.begin(),table.end(),[](auto a,auto b){return a.time<b.time;});
 for(int i=0;i<n;i++){
  size_t k=0;
  double r=0,t=0;
  while(k<table.size()){
   const double L=std::pow(uniform(),-1./alpha);
   const double c=std::cos(3.14159265358979323846*uniform()), u=c*c;
   while(k<table.size()&&table[k].time<=t+L){
    auto &Q=table[k++];
    double rad=advance(r,Q.time-t,u);
    assert(rad>=0&&rad<=Q.time+2e-7);
    // Count a radius equal to the threshold as inside (the no-turn atom).
    if(rad<=Q.limit+1e-9)Q.hits++;
   }
   if(k==table.size())break;
   r=advance(r,L,u);t+=L;
  }
 }
 for(auto p:table)printf("%.15g,%d,%.1f,%.3f,%.12f,%d,%.12f\n",alpha,n,p.limit,p.offset,p.time,p.hits,double(p.hits)/n);
}
int main(int argc,char**argv){
 if(argc==2){
  g.seed(81917);for(int j=0;j<300;j++){
    double a=std::pow(10.,9*uniform()-2),b=std::pow(10.,9*uniform()-2);
    double u=std::pow(10.,16*uniform()-16);
    if(j%2==0)b=a;
    printf("%.17g,%.17g,%.17g,%.17g\n",a,b,u,advance(a,b,u));
  }return 0;
 }
 assert(argc==6);
 g.seed(std::strtoull(argv[5],nullptr,10));
 run(std::atof(argv[1]),std::atoi(argv[2]),std::atoi(argv[3]),std::atof(argv[4]));
 return 0;
}
