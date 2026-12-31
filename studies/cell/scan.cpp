// All HNF sublattices of each prime index in a 12.5 percent band.
// Compile with a standard C++17 compiler and no fast-math.
#include <algorithm>
#include <atomic>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <thread>
#include <vector>
using namespace std;
constexpr double tri_height=0.8660254037844386467637;
struct Shape{double x,y;};
struct Best{double cost=1e100, x=0,y=0;int p=0,b=0;
 void visit(double s, double t, int n, int j){
 // b=p is the extra p*z branch. The score is 4*tri_height*sinh^2(d/2).
  for(int i=0;i<40;i++){
   s-=nearbyint(s);
   double r=s*s+t*t;
   if(r>=1.0-1e-14){
    double u=0.5-abs(s),v=t-tri_height;
    if((u*u+v*v)<cost*t){
     cost=(u*u+v*v)/t; x=s;y=t;p=n;b=j;
    }
    return;
   }
   s=-s/r;t/=r;
  }
  abort();
 }
};
struct Row{Best one,band;};
bool prime(int p){for(int i=2;i*i<=p;i++)if(p%i==0)return false;return p>1;}
int main(int argc,char**argv){
 assert(argc==3);
 int n=atoi(argv[1]),threads=atoi(argv[2]);assert(n>0&&threads>0&&threads<=32);
 mt19937_64 rng(80017304);
 auto unif=[&](){return (rng()>>11)*0x1p-53;};
 vector<Shape> origins{{0.,1.},{0.5,tri_height},{0.,1.6180339887498948482},{0.2,1.3}};
 // Conditional Haar samples in the standard fundamental domain y<=3
 while((int)origins.size()<n+4){
  double x=unif()-.5, u=1./3+unif()*(1./tri_height-1./3);
  if(u*u*(1-x*x)<=1) origins.push_back({x,1/u});
 }
 printf("budget,prime_count,cells,id,x,y,one_p,one_b,one_x,one_y,band_p,band_b,band_x,band_y\n");
 for(int P=100;P<=6400;P*=2){
  vector<int> ps;long cells=0;
  for(int p=P;p<=P*9/8;p++)if(prime(p)){ps.push_back(p);cells+=p+1;}
  assert(!ps.empty());
  vector<Row> out(origins.size());atomic<int> head{0};
  auto f=[&](){
   for(;;){
    int i=head++;
    if(i>=(int)origins.size())return;
    auto z=origins[i];
    for(int p:ps){
     Best best;best.visit(p*z.x,p*z.y,p,p);
     double ip=1./p,b=z.y*ip;
     for(int j=0;j<p;++j) best.visit((j+z.x)*ip,b,p,j);
     if(p==ps.back())out[i].one=best;
     if(out[i].band.cost>best.cost)out[i].band=best;
    }
   }
  };
  vector<thread> pool;
  for(int j=0;j<threads;j++)pool.emplace_back(f);
  for(auto& t:pool)t.join();
  for(int i=0;i<(int)origins.size();i++){
   auto a=origins[i];auto b=out[i].one;auto c=out[i].band;
   printf("%d,%d,%ld,%d,%.17g,%.17g,%d,%d,%.17g,%.17g,%d,%d,%.17g,%.17g\n",
    P,int(ps.size()),cells,i-4,a.x,a.y,b.p,b.b,b.x,b.y,c.p,c.b,c.x,c.y);
  }
  fflush(stdout);fprintf(stderr,"finished %d, %lu candidate cells\n",P,(unsigned long)cells*origins.size());
 }
}
