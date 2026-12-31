// c++ -std=c++17 -O3 extrema.cpp -o extrema && ./extrema >extrema.csv
// Exact optimization on rational triples with reduced common denominator m.
// Three gaps have no distinguished start or handedness, so sort them.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I=int64_t;
I cube(I x){return x*x*x;}
int main(){
 cout<<"m,triples,lo_num,lo_den,lo_h,lo_j,lo_ties,hi_num,hi_den,hi_h,hi_j,hi_ties\n";
 I all=0,whole=0,full=0;
 for(int m=3;m<=543;m++){
  vector<int> weight(m);
  I sum=0;
  for(int a=0;a<m;a++){
   int d=gcd(a,m);
   for(int q=0;q<m;q++)if(gcd(q,d)==1)weight[a]++;
   sum+=weight[a];
  }
  I den=sum*cube(m),lo=den,hi=0,nt=0,lc=0,hc=0;int u=0,v=0,w=0,z=0;
  for(int x=1;3*x<=m;x++)for(int y=x;x+2*y<=m;y++){
   if(gcd(gcd(x,y),m)!=1)continue;
   int h=x,j=x+y;
   nt++;
   int ways=6;
   if(x==y&&y==m-x-y)ways=1;
   else if(x==y||y==m-x-y)ways=3;
   full+=ways;
   I score=0;
   int a1=0,a2=0;
   for(int a=0;a<m;a++){
    int l=min(a1,a2),r=max(a1,a2);
    score+=weight[a]*(cube(l)+cube(r-l)+cube(m-r));
    a1+=h;if(a1>=m)a1-=m;
    a2+=j;if(a2>=m)a2-=m;
   }
   assert(24*score>=7*den&&3*score<=den);
   bool half=(2*x==m||2*y==m||2*(m-x-y)==m);
   assert((24*score==7*den)==(half&&((m&(m-1))!=0)));
   assert((3*score==den)==(m==3));
   if(score<lo)lo=score,u=h,v=j,lc=0;
   if(score>hi)hi=score,w=h,z=j,hc=0;
   lc+=(score==lo);hc+=(score==hi);
   if(m==24)whole++;
  }
  all+=nt;
  I g=gcd(lo,den),f=gcd(hi,den);
  cout<<m<<','<<nt<<','<<lo/g<<','<<den/g<<','<<u<<','<<v<<','<<lc<<','<<hi/f<<','<<den/f<<','<<w<<','<<z<<','<<hc<<'\n';
 }
 cerr<<all<<" sorted gap triples. "<<full<<" anchored pairs with h < j. "<<whole<<" sorted triples of reduced denominator 24.\n";
}
