// Integer vertical-slab area bounds. Reads dyadic center/radius floors from centers.py.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using I=long long;
constexpr I S=I(1)<<30,A=S*S;
struct Circle{I x,y,r;};
struct Segment{I l,h;};
I rt(I n){
 assert(n>=0&&n<=A);
 I z=(I)sqrt((double)n);
 while(z*z>n)--z;
 while((z+1)*(z+1)<=n)++z;
 return z;
}
I len(vector<Segment>&a,I left,I right){
 sort(a.begin(),a.end(),[](Segment x,Segment y){return x.l<y.l;});
 I cur=left,s=0;
 for(auto z:a){
  s+=max(I(0),min(right,z.h)-max(z.l,cur));
  cur=max(cur,z.h);
  if(cur>=right) break;
 }
 return s;
}
int main(){
 string tag;
 int bits,n,H;
 cout<<"case,slabs,centers,all_cells,lo_ticks,hi_ticks\n";
 while(cin>>tag>>bits>>n>>H){
  assert(bits>=8&&bits<=22);
  vector<Circle> c(n);
  for(auto&d:c){
   cin>>d.x>>d.y>>d.r;
   assert(d.x>=-S&&d.x<=S&&d.y>S/2&&d.y<4*S&&d.r>0&&d.r<S/8);
  }
  // Sort on left endpoints. Retain circles until after their right endpoints.
  sort(c.begin(),c.end(),[](Circle a,Circle b){return a.x-a.r<b.x-b.r;});
  I N=I(1)<<bits,dx=S/N,lo=0,hi=0;
  vector<Circle> active;int k=0;
  vector<Segment> inner,outer;
  for(I u=-S/2;u<S/2;u+=dx){
   I v=u+dx;
   while(k<n&&c[k].x-c[k].r-1<=v)active.push_back(c[k++]);
   I far=max(abs(u),abs(v)),near=max(I(0),max(u,-v));
   I clipIn=rt(A-near*near)+1,clipOut=rt(A-far*far);
   inner.clear();outer.clear();
   size_t keep=0;
   for(auto d:active){
    if(d.x+d.r+2<u)continue;
    active[keep++]=d;
    // Center x is in [d.x,d.x+1] and similarly for height and radius.
    I dn=max(I(0),max(d.x-v,u-d.x-1)),df=max(abs(d.x+1-u),abs(v-d.x));
    assert(dn<=d.r+1);
    I R=rt((d.r+1)*(d.r+1)-dn*dn)+1;
    // Union in t=1/y, where hyperbolic area is ordinary area.
    outer.push_back({A/(d.y+1+R),A/(d.y-R)+1});
    if(df<=d.r){
      I r=rt(d.r*d.r-df*df);
      if(r>0)inner.push_back({A/(d.y+r)+1,A/(d.y+1-r)});
    }
   }
   active.resize(keep);
   lo+=len(inner,S/3+1,A/clipIn);
   hi+=len(outer,S/3,A/clipOut+1);
  }
  assert(lo>=0&&lo<=hi&&hi<=2*S*N);
  cout<<tag<<","<<N<<","<<n<<","<<H<<","<<lo<<","<<hi<<endl;
 }
}
