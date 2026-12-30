// Centered counts via direct finite-field sums over all primes <= 1,000,000.
// No walk recursion or extension fields here. Console emits integer counts.
#include <algorithm>
#include <array>
#include <cassert>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>
using namespace std;
using I=long long;
constexpr int disc[3]={870199,836043,830455};
int main(int argc,char**argv) {
 int limit=argc>1?atoi(argv[1]):1000000;
 int nt=argc>2?atoi(argv[2]):6;
 assert(149<=limit && limit<=1000000 && nt>0 && nt<=16);
 vector<bool> prime(limit+1,true);vector<int> p;
 for(int j=2;j<=limit;j++)if(prime[j]){
  for(int i=2*j;i<=limit;i+=j)prime[i]=false;
  if(j>144&&disc[0]%j&&disc[1]%j&&disc[2]%j)p.push_back(j);
 }
 vector<array<int,6>> traces(p.size());atomic<int> next{int(p.size())-1};
 auto run=[&](){
  vector<signed char> chi(limit+1,-1);
  for(;;){
   int i=next--;
   if(i<0)break;
   int q=p[i];auto& a=traces[i];a.fill(-1);
   fill(chi.begin(),chi.begin()+q,-1);
   chi[0]=0;
   int s=0;
   for(int k=0;k<q/2;++k){
    s+=2*k+1;s-=q*(s>=q);
    chi[s]=1;
   }
   // For x != 0 the polynomial for 7-j is x^7 times the reciprocal
   // of that for j. The substitution x -> 1/x gives three paired sums.
   double inv=1.0/q;
   auto red=[&](I v){I u=v-I(v*inv)*q;return int(u-q*(u>=q)+q*(u<0));};
   for(int x=1;x<q;++x){
    int v=red(I(x)*x),w=red(I(x)*v);
    int t=red(I(w)*w),u=red(I(t)*x)+1;
    int b=u+x,c=u+v,d=u+w;
    int i1=chi[b-(b>=q)*q],i2=chi[c-(c>=q)*q],i3=chi[d-(d>=q)*q],sgn=chi[x];
    a[0]-=i1;a[1]-=i2;a[2]-=i3;
    a[5]-=sgn*i1;a[4]-=sgn*i2;a[3]-=sgn*i3;
   }
   for(int j=0;j<6;++j){
    assert(a[j]*a[j]<=36*q);
    assert((a[j]-a[5-j])%2==0);
   }
   if(i%5000==0)fprintf(stderr,"index %d of %lu\n",i,(unsigned long)p.size());
  }
 };
 vector<thread> threads;for(int k=0;k<nt;k++)threads.emplace_back(run);
 for(auto&t:threads)t.join();
 printf("p,one_home,two_home,three_home,three_opposite,two_opposite,one_opposite\n");
 for(size_t j=0;j<p.size();j++){
  printf("%d",p[j]);
  for(int u:traces[j])printf(",%d",u);
  printf("\n");
 }
}
