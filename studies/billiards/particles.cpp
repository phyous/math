// c++ -std=c++17 -O3 -pthread particles.cpp -o particles && ./particles >particles.csv
// Direct trajectories. No orbit weights from the analytic long-time formula.
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <thread>
#include <vector>
using namespace std;
using I=int64_t;
constexpr double pi=3.14159265358979323846;
constexpr double width=1./64,opp=.5,shift=.5-3./8*width;
constexpr int workers=4;
constexpr I n=1LL<<22;
constexpr int K=8;
const array<int,K> lim{4,16,64,256,1024,3200,6400,12800};
struct Row{double a=0,b=0,d2=0;};
using Table=array<array<Row,K>,4>;
void run(Table &tr,int seed){
 mt19937_64 rng(81504101ULL+seed);
 auto u=[&](){return ((rng()>>12)+.5)*0x1p-52;};
 for(I q=0;q<n;q++){
  double f=acos(1-2*u())/pi,x=u(),phase=u(),length=2*sin(pi*f);
  double weight=2*length/pi;
  I a=0,b=0;
  const I stop=max<I>(lim.back()+1,I(ceil(lim.back()/length))+1);
  for(I i=1;i<=stop;i++){
   x+=f;if(x>=1)x--;
   if(x<width){
    if(!a)a=i;
    if(!b)b=i;
   }else{
    if(!a&&x>=opp&&x<opp+width)a=i;
    if(!b&&x>=shift&&x<shift+width)b=i;
   }
   if(a&&b)break;
  }
  if(!a)a=stop+1;
  if(!b)b=stop+1;
  for(int j=0;j<4;j++){
   const double ww=(j>=2?weight:1.);
   const double factor=(j==1||j==3?length:1.);
   const double lag=(j==3?phase:0.);
   const double A=(a-lag)*factor,B=(b-lag)*factor;
   for(int k=0;k<K;k++){
    bool v=A>lim[k],z=B>lim[k];
    if(!v&&!z)break;
    auto &r=tr[j][k];r.a+=ww*v;r.b+=ww*z;
    if(v!=z)r.d2+=ww*ww;
   }
  }
 }
}
int main(){
 array<Table,workers> parts{};
 vector<thread> pool;
 for(int i=0;i<workers;i++)pool.emplace_back(run,ref(parts[i]),i);
 for(auto &th:pool)th.join();
 const double N=workers*n;
 cout<<"j,T,draws,opposite,offset,paired_difference,paired_se,relative_cut\n"<<setprecision(14);
 for(int j=0;j<4;j++)for(int k=0;k<K;k++){
  Row t;for(auto &p:parts){auto &r=p[j][k];t.a+=r.a;t.b+=r.b;t.d2+=r.d2;}
  double diff=(t.a-t.b)/N,se=sqrt((t.d2/N-diff*diff)/(N-1));
  cout<<j+1<<','<<lim[k]<<','<<(I)N<<','<<t.a/N<<','<<t.b/N<<','<<diff<<','<<se<<','<<1-t.b/t.a<<'\n';
 }
}
