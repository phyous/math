// Independent two-hop-ball Monte Carlo illustration. c++ -O3 -std=c++17.
// Seeded, no external systems. C++ library random distributions can vary.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <random>
#include <vector>
using namespace std;
constexpr int q=31, n=q*q+q+1, W=(n+63)/64;
using V=array<int,3>;
using Ball=array<uint64_t,W>;
inline void mark(Ball& b, int i){b[i/64]|=1ULL<<(i%64);}
struct Edge{int a,b;};
int main(int argc,char** argv){
 int rounds=argc>1?atoi(argv[1]):20000;
 vector<V> pt={{1,0,0}};
 for(int u=0;u<q;++u){
  pt.push_back({u,1,0});
  for(int v=0;v<q;++v)pt.push_back({u,v,1});
 }
 assert(pt.size()==n);
 vector<Edge> edges;
 for(int i=0;i<n;++i) for(int j=0;j<i;++j){
  auto a=pt[i],b=pt[j];
  if((a[0]*b[0]+a[1]*b[1]+a[2]*b[2])%q==0) edges.push_back({i,j});
 }
 assert(edges.size()==15872);
 mt19937_64 rng(18820650);
 static Ball one[n],two[n];
 static int nbr[n][q+1],deg[n];
 for(int law=0;law<2;++law){
  int bad=0,low=0,lowbad=0;
  for(int sample=0;sample<rounds;++sample){
   for(int i=0;i<n;++i){one[i].fill(0);mark(one[i],i);deg[i]=0;}
   int k=law?7142:binomial_distribution<int>(15872,0.45)(rng);
   for(int i=0;i<k;++i){
    int j=uniform_int_distribution<int>(i,15871)(rng);
    swap(edges[i],edges[j]);
    int a=edges[i].a,b=edges[i].b;
    mark(one[a],b);mark(one[b],a);
    nbr[a][deg[a]++]=b;nbr[b][deg[b]++]=a;
   }
   bool small=*min_element(deg,deg+n)<3;
   low+=small;
   bool fail=false;
   for(int i=0;i<n&&!fail;i++){
    two[i]=one[i];
    for(int a=0;a<deg[i];a++)
     for(int h=0;h<W;h++)two[i][h]|=one[nbr[i][a]][h];
    for(int j=0;j<i;++j){
     int h=0;
     while(h<W&&!(two[i][h]&two[j][h]))h++;
     if(h==W){fail=true;break;}
    }
   }
   if(fail){bad++;lowbad+=small;}
  }
  printf("law %s trials %d success %d failed %d lowDegree %d failedAndLow %d\n",
         law?"fixed7142":"independent45",rounds,rounds-bad,bad,low,lowbad);fflush(stdout);
 }
}
