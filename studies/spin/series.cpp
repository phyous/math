// c++ -std=c++17 -O3 -pthread series.cpp -o series && ./series >scan.csv
// Plain derivatives at several starts, using qY'=P Y and the product rule.
// Components ordered I, iX, iZ, (iX)(iZ). P multiplies on the LEFT.
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <thread>
#include <vector>
using namespace std;
using Num=int64_t;
using V=array<Num,4>;
struct Record{int p,t;bool parallel;V val;array<int,4> hit;Num det;};
Num mod(Num x,int p){return (x%p+p)%p;}
Num inv(Num x,int p){Num r=1;for(int n=p-2;n;n>>=1,x=x*x%p)if(n&1)r=r*x%p;return r;}
bool prime(int p){for(int k=2;k*k<=p;k++)if(p%k==0)return false;return p>1;}
void compute(Record &r){
 const int p=r.p,t=r.t;
 // Shift the numerator and denominator to the point t.
 const Num f=t*t+2*t+2,g=t*t-4*t+8;
 const Num q[]={7*f*g,7*(4*t*t*t-6*t*t+4*t+8),7*(6*t*t-6*t+2),7*(4*t-2),7};
 Num x[]={8*f,8*(2*t+2),8,0},z[]={2*g,2*(2*t-4),2,0};
 if(r.parallel)for(int k=0;k<4;k++){z[k]+=x[k];x[k]=0;}
 Num iq=inv(q[0]%p,p);
 assert(iq*q[0]%p==1);
 array<V,4> y{};
 y[0]={1,0,0,0};
 r.hit.fill(-1);
 for(int j=0;j<p+3;j++){
  V a={0,0,0,0};
  Num falling=1;
  // All intermediate absolute values < 1.5e18 for the fixed launch
  // points {-2,0,1} and p <= 100000. Reduce before multiplying by iq.
  for(int k=0;k<=min(j,3);k++){
   auto [u,v,w,s]=y[(j-k)%4];
   Num h=(j-k)*q[k+1];
   a[0]+=falling*(-u*h-v*x[k]-w*z[k]);
   a[1]+=falling*(-v*h+u*x[k]+s*z[k]);
   a[2]+=falling*(-w*h+u*z[k]-s*x[k]);
   a[3]+=falling*(-s*h+w*x[k]-v*z[k]);
   falling=falling*(j-k)%p;
  }
  for(auto &e:a)e=mod(e,p)*iq%p;
  y[(j+1)%4]=a;
  if(j+1==p){
   r.val=a;
   assert(a[0]==0);
   r.det=(a[1]*a[1]+a[2]*a[2]+a[3]*a[3])%p;
   if(r.parallel)assert(a==V{});
  }
  if(j+1>=p)for(int l=0;l<4;l++)if(a[l]!=0&&r.hit[l]<0)r.hit[l]=j+1-p;
 }
 for(int h:r.hit)assert((h<0)==(r.val==V{}));
}
int main(){
 vector<Record> rows;
 for(int p=11;p<=100000;p++)if(prime(p)){
  for(int t:{0,1,-2})rows.push_back({p,t,false});
  if(p<=10000)rows.push_back({p,0,true});
 }
 atomic<size_t> pos{0};
 vector<thread> threads;
 for(int j=0;j<5;j++)threads.emplace_back([&]{for(;;){auto k=pos++;if(k>=rows.size())return;compute(rows[k]);}});
 for(auto &th:threads)th.join();
 cout<<"p,launch,parallel,a,b,c,d,det,status,first_a,first_b,first_c,first_d\n";
 for(auto r:rows){
  cout<<r.p<<','<<r.t<<','<<r.parallel;
  for(auto x:r.val)cout<<','<<x;
  cout<<','<<r.det<<','<<(r.det?"full":(r.val==V{}?"zero":"nil"));
  for(auto x:r.hit)cout<<','<<x;
  cout<<'\n';
 }
}
