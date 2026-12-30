// Exhaustive grid cover, through size five. Each hit set is contained in marked boxes.
// Coordinates are x and 1/y, so every box has equal area in the hyperbolic metric.
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <string>
#include <thread>
#include <vector>
using namespace std;
using Word=unsigned long long;
using I=long long;
constexpr I S=I(1)<<30,A=S*S;
constexpr int N=2048;
constexpr int L=N*N/64;
constexpr I step=S/N;
I root_floor(I n){
 assert(0<=n&&n<=A);
 I z=(I)sqrt(double(n));
 while(z*z>n)--z;
 while((z+1)*(z+1)<=n)++z;
 return z;
}
vector<Word> cover[51];
int main(){
 int bits,n,H,tag;
 for(int set=0;set<51;set++){
  assert(bool(cin));cin>>tag>>bits>>n>>H;
  assert(tag==set+400&&cin.good());
  auto& C=cover[set];C.assign(L,0);
  for(int k=0;k<n;k++){
   I x,y,r;cin>>x>>y>>r;
   assert(x>=-S&&x<=S&&y>S/2&&y<4*S&&r>0&&r<S/8&&cin.good());
   I left=max(I(0),(S/2+x-r-1)/step-1),right=min(I(N-1),(S/2+x+r+2)/step+1);
   for(int m=left;m<=right;m++){
    I a=m*step-S/2,b=a+step;
    I dist=max(I(0),max(x-b,a-x-1));
    if(dist>r+1)continue;
    I rad=root_floor((r+1)*(r+1)-dist*dist)+1;
    I far=max(abs(a),abs(b));
    I yl=max(root_floor(A-far*far),y-rad);
    I yh=min(3*S,y+1+rad);
    if(yl>yh)continue;
    I j0=A/yh/step-N/4,j1=A/yl/step-N/4;
    assert(j0>=0&&j1<N);
    for(int j=j0;j<=j1;j++){
     int q=m*N+j;
     C[q/64]|=Word(1)<<(q%64);
    }
   }
  }
 }
 // The first guesses only set cutoffs. check.py compares every rejected upper
 // bound with the lower bound for a particular witness in the retained set.
 constexpr I floorBox[6]={0,1205000,1955000,2368000,2612000,2752000};
 struct Prospect {array<int,5> ids; long score;int size;};
 struct Batch{long tested[6]={},maxKilled[6]={};vector<Prospect> kept;};
 vector<Batch> jobs(51);
 atomic<int> head{0};
 auto search=[&](){
  vector<Word> pool[5];for(auto& x:pool)x.resize(L);
  array<int,5> path={};
  for(;;){
   int a=head++;if(a>=51)return;
   Batch& batch=jobs[a];
   auto rec=[&](auto& self,int b,int k)->void{
    for(int d=b;d<(k==1?b+1:51);d++){
     long score=0;
     auto const *p=cover[d].data();
     auto const *q=pool[k-1].data();
     if(k<5){
      auto *r=pool[k].data();
      for(int i=0;i<L;i++){r[i]=p[i]|q[i];score+=__builtin_popcountll(r[i]);}
     }else{
      for(int i=0;i<L;i++)score+=__builtin_popcountll(p[i]|q[i]);
     }
     path[k-1]=d+400;
     batch.tested[k]++;
     if(score>=floorBox[k])batch.kept.push_back({path,score,k});
     else batch.maxKilled[k]=max(batch.maxKilled[k],score);
     if(k<5) self(self,d+1,k+1);
    }
   };
   rec(rec,a,1);
  }
 };
 vector<thread> threads;for(int i=0;i<6;i++)threads.emplace_back(search);
 for(auto& t:threads)t.join();
 cout<<"size,choices,upper_boxes,grid\n";
 for(int k=1;k<=5;k++){
  long nTest=0,nKept=0,worst=0;
  for(auto& j:jobs){
   nTest+=j.tested[k];worst=max(worst,j.maxKilled[k]);
   for(auto& p:j.kept)if(p.size==k){
    ++nKept;cout<<k<<",";
    for(int i=0;i<k;i++)cout<<(i?"-":"")<<p.ids[i];
    cout<<","<<p.score<<","<<N<<"\n";
   }
  }
  cout<<k<<",discarded,"<<worst<<","<<N<<"\n";
  cerr<<k<<" "<<nTest<<" "<<nKept<<" "<<worst<<"\n";
  cout<<k<<",tested,"<<nTest<<","<<N<<"\n";
 }
}
