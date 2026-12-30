// c++ -std=c++17 -O3 -pthread column.cpp -o column && ./column >column.csv
// Independent normalized Taylor series for the first column of the complex
// propagator. Invert n through p-1, extract the obstruction at n=p without
// dividing by p. No factorial recurrence or Bloch-vector evolution here.
#include <array>
#include <atomic>
#include <thread>
#include <cassert>
#include <cstdint>
#include <vector>
#include <iostream>
using namespace std;
using I=int64_t;
using V=array<I,4>;
I red(I a,int p){return (a%p+p)%p;}
struct Test{int p;bool center;V val;};
void check(Test &r){
 int p=r.p;
 vector<I>inv(p);
 inv[1]=1;
 for(int j=2;j<p;j++)inv[j]=p-p/j*inv[p%j]%p;
 I qinv=inv[112%p];
 I q1=r.center?0:56,q2=r.center?119:14,q3=r.center?0:-14;
 I x1=r.center?0:16,x2=r.center?16:8,z0=r.center?32:16,z1=r.center?0:-8;
 V a={1,0,0,0},b={},c={},d={};
 for(I n=1;n<=p;n++){
  V g;
  // [Re alpha, Im alpha, Re beta, Im beta]
  I f=n<p?qinv*inv[n]%p:p-qinv;
  for(int j=0;j<4;j++){
   int t=j^1;
   I x=16*a[t^2]+x1*b[t^2]+x2*c[t^2];
   I z=z0*a[t]+z1*b[t]+2*c[t];
   I m=(j%2==0?-1:1)*(x+(j<2?z:-z));
   I l=(n-1)*q1*a[j]+(n-2)*q2*b[j]+(n-3)*q3*c[j]+(n-4)*7*d[j];
   g[j]=red(m-l,p)*f%p;
  }
  d=c;c=b;b=a;a=g;
 }
 assert(!a[0]);
 r.val=a;
}
int main(){
 vector<Test> tests;
 vector<bool> composite(100001,false);
 for(int n=2;n<=100000;n++)if(!composite[n]){
  for(int j=2*n;j<=100000;j+=n)composite[j]=true;
  if(n>7)for(bool centered:{false,true})tests.push_back({n,centered});
 }
 atomic<size_t> pos{0};
 vector<thread> pool;
 for(int i=0;i<5;i++)pool.emplace_back([&]{for(;;){size_t k=pos++;if(k>=tests.size())return;check(tests[k]);}});
 for(auto &t:pool)t.join();
 cout<<"p,center,Re_alpha,Im_alpha,Re_beta,Im_beta\n";
 for(auto &e:tests){
  cout<<e.p<<','<<e.center;
  for(auto k:e.val)cout<<','<<k;
  cout<<'\n';
 }
}
