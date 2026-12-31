// c++ -O3 -std=c++17 -pthread center.cpp -o center && ./center >center.csv
// Direct evolution of a real Bloch vector. No complex propagator needed.
#include <array>
#include <cassert>
#include <vector>
#include <atomic>
#include <thread>
#include <iostream>
#include <cstdint>
using namespace std;
using I=int64_t;
using V=array<I,3>;
struct Entry {int p;bool parallel;V dp;I w0,w2,det;};
bool prime(int n){for(int d=2;d*d<=n;d++)if(n%d==0)return false;return n>1;}
I rem(I x,I p){return (x%p+p)%p;}
I inv(I a,I p){I r=1;for(I n=p-2;n;n>>=1,a=a*a%p)if(n&1)r=r*a%p;return r;}
V rotation(V t,I x,I z){return {2*z*t[2],-2*x*t[2],2*(x*t[1]-z*t[0])};}
void run(Entry &e){
 int p=e.p;
 // q = 112 + 119 t^2 + 7 t^4. Real axes (iX,iZ,iY) are right handed
 // under the Lie bracket. With both fields along X, z=0.
 I qinv=inv(112,p),half=inv(2,p);
 array<V,4> T{}; T[0]={0,0,1};
 for(I j=0;j<=p+1;j++){
  V a=rotation(T[j%4],e.parallel?48:16,e.parallel?0:32);
  V b=rotation(T[(j+2)%4],e.parallel?18:16,e.parallel?0:2);
  I n2=rem(j*(j-1),p),n4=rem(n2*(j-2)*(j-3),p);
  for(int s=0;s<3;s++){
   I v=a[s]+n2*(b[s]-119*T[(j+3)%4][s])-7*n4*T[(j+1)%4][s];
   T[(j+1)%4][s]=rem(v,p)*qinv%p;
   if((s==2)!=(j%2==1))assert(T[(j+1)%4][s]==0);
  }
  if(j==p-1){
   e.dp=T[p%4];e.w0=e.dp[1]*half%p;
   e.det=((e.dp[0]*e.dp[0]+e.dp[1]*e.dp[1])%p)*half%p*half%p;
  }
  if(j==p+1)e.w2=T[(p+2)%4][1]*half%p;
 }
 assert((e.dp==V{})==(!e.w0&&!e.w2));
 if(e.parallel)assert(e.dp==V{});
}
int main(){
 vector<Entry> v;
 for(int p=11;p<=100000;p++)if(prime(p)){
  v.push_back({p,false});v.push_back({p,true});
 }
 atomic<size_t> h{0};vector<thread>a;
 for(int i=0;i<5;i++)a.emplace_back([&]{for(;;){auto k=h++;if(k>=v.size())break;run(v[k]);}});
 for(auto &t:a)t.join();
 cout<<"p,parallel,Tx,Tz,Ty,prob_p,prob_p_plus_2,det,status,first\n";
 for(auto &e:v){
  cout<<e.p<<','<<e.parallel;
  for(auto k:e.dp)cout<<','<<k;
  cout<<','<<e.w0<<','<<e.w2<<','<<e.det<<','<<(e.det?"full":(e.dp==V{}?"zero":"nil"))<<','<<(e.w0?0:(e.w2?2:-1))<<'\n';
 }
}
