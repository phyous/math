// Count with the full square of directions. The unsigned wrap is deliberate,
// giving a residue comparison independent of big integers and half-plane reflection.
#include <cstdint>
#include <cassert>
#include <numeric>
#include <iostream>
#include <vector>
#include <string>
int main(int argc,char**argv){
 assert(argc==3);
 int N=std::stoi(argv[1]),r=std::stoi(argv[2]),width=N+1;
 assert(r==0||r==1||r==3);
 std::vector<std::uint32_t> F(width*width);
 F[0]=1;
 // direction (a, b) in reverse lexicographic order, axes included
 for(int b=N;b>=0;--b)for(int a=N;a>=0;--a){
  if(std::gcd(a,b)!=1) continue;
  int u=(a+b)%4;
  bool capped=(r==0 ? u==0||u==2 : u==r);
  if(a==0){
   for(int x=0;x<=N;x++)for(int row=1;row<=N;row++){
    int y=capped?N+1-row:row;F[x*width+y]+=F[x*width+y-1];
   }
  }else{
   for(int row=a;row<=N;row++){
    int x=capped?N+a-row:row;
    std::uint32_t* __restrict__ dst=F.data()+x*width+b;
    std::uint32_t const* __restrict__ src=F.data()+(x-a)*width;
    for(int i=0;i<=N-b;i++) dst[i]+=src[i];
   }
  }
 }
 std::cout<<"class,n,remainder\n";
 for(int i=0;i<=N;i++)std::cout<<r<<","<<i<<","<<F[width*i+i]<<"\n";
}
