// Compiled automatically by laminate_tolerance.py
// Direct interval moment integrals multiplied by 3 and 5, respectively.
// For each word retain the smallest possible number of opposite interfaces.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <cmath>
#include <cassert>
using namespace std;
using bits=uint64_t;
using ll=int64_t;
struct Group{bits mask;ll d;};
vector<Group> groups;
ll pow3(int j){return (ll)j*j*j;}
ll pow5(int j){return pow3(j)*j*j;}
int n;ll cap;
void generate(int u,int k,bits part,ll r,ll t){
 if(k<0||k>u||r<pow3(k)||r>pow3(u)-pow3(u-k))return;
 // For balanced groups, the deviation of each fourth moment from
 // the mean never exceeds the range. Restrict to a supplied upper bound.
 if(t+pow5(k)>pow5(n)/4+cap||t+pow5(u)-pow5(u-k)<pow5(n)/4-cap)return;
 if(k&&5*r*r>9*k*(pow5(n)/4+cap-t))return;
 if(k&&5LL*u*u*r<3*(pow5(n)/4-cap-t))return;
 if(!k){assert(!r);groups.push_back({part,t-pow5(n)/4});return;}
 generate(u-1,k,part,r,t);
 generate(u-1,k-1,part|(bits(1)<<(u-1)),r-pow3(u)+pow3(u-1),t+pow5(u)-pow5(u-1));
}
int pairs(bits x,bits y){return __builtin_popcountll((x&(y<<1))|(y&(x<<1)));}
void report(bool forbid){
 const bits full=(bits(1)<<n)-1;
 ll best=cap,rank=99;string witness;
 ll count=0;
 for(auto [a,u]:groups){
  if(abs(u)>best)break;
  if(!(a&1))continue;
  vector<Group> left;
  for(auto g:groups){if(abs(g.d)>best)break;if(!(g.mask&a))left.push_back(g);}
  const bits p=(full^a)&-(full^a);
  for(auto [b,v]:left){
   if(abs(v)>best)break;
   if(!(b&p)||abs(u-v)>best)continue;
   int ab=pairs(a,b);
   bits r=full^a^b;
   for(auto [c,w]:left){
    if(abs(w)>best)break;
    if((b&c)||!(c&(r&-r)))continue;
    bits d=r^c;
    ll z=-u-v-w;
    ll spread=max({u,v,w,z})-min({u,v,w,z});
    if(spread>best)continue;
    int f[3]={ab+pairs(c,d),pairs(a,c)+pairs(b,d),pairs(a,d)+pairs(b,c)};
    int j=min_element(f,f+3)-f;
    if(forbid&&f[j])continue;
    if(spread<best){best=spread;rank=99;count=0;}
    count++;
    if(f[j]<rank){
      rank=f[j];witness="";
      bits masks[3][4]={{a,c,b,d},{a,b,c,d},{a,b,d,c}};
      for(int i=0;i<n;i++)for(int p=0;p<4;p++)if((masks[j][p]>>i)&1)witness+='0'+p;
    }
   }
  }
 }
 cout<<2*n<<" "<<(forbid?"no90":"all")<<" "<<groups.size()<<" "<<count;
 if(count)cout<<" "<<best<<" "<<rank*2<<" "<<witness;
 cout<<endl;
}
int main(){
 for(n=8;n<=48;n+=8){
  cap=n==48?36000:(n==40?90000:pow5(n));
  groups.clear();generate(n,n/4,0,pow3(n)/4,0);
  sort(groups.begin(),groups.end(),[](Group a,Group b){return abs(a.d)<abs(b.d);});
  report(false);
  report(true);
 }
}
