// Exact counts of convex increasing-slope routes with direction-dependent caps.
// Each direction is allowed, either once or at arbitrary positive multiplicity.
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <string>
#include <numeric>
#include <cassert>
#include <cmath>
using std::vector;
void one(int n,int q,int r) {
 // q=1 is unrestricted. The extra r=0,q=4 selects BOTH even residues.
 auto once=[&](int m) {return q>1&&(r==0 ? (q==4&&m%2==0) : (m%q==r));};
 vector<vector<mpz_class>> low(n+1);
 for(int i=0;i<=n;i++)low[i].resize(i+1);
 low[0][0]=1;
 // Half of the direction set. Reflect it to obtain the other half.
 for(int a=1;a<=n;a++)for(int b=0;b<a;b++)if(std::gcd(a,b)==1){
  bool down=once(a+b);
  for(int k=a;k<=n;k++){
   int i=down?n+a-k:k;
   auto *src=low[i-a].data();
   auto *dest=low[i].data()+b;
   for(int j=0;j<=i-a;j++)dest[j]+=src[j];
  }
 }
 vector<mpz_class> cut(n+1),answer(n+1);
 for(int m=0;m<=n;m++){
  for(int i=0;i<=m;i++)for(int j=0;j<=i;j++){
   mpz_addmul(cut[m].get_mpz_t(),low[i][j].get_mpz_t(),low[m-j][m-i].get_mpz_t());
  }
  // The diagonal primitive direction (1,1) is its own reflection.
  answer[m]=cut[m];
  if(m)answer[m]+=once(2)?cut[m-1]:answer[m-1];
  std::cout<<q<<","<<r<<","<<m<<","<<answer[m]<<"\n";
 }
 if(q==1&&n>=100)assert(answer[100]==mpz_class("26878385993387721255010"));
}
int main(int argc,char**argv){
 assert(argc==4);int n=std::stoi(argv[1]),q=std::stoi(argv[2]),r=std::stoi(argv[3]);
 assert(n>=1&&n<=2000&&q>=1&&0<=r&&r<q);
 assert(q==1||(q==4&&r==0)||std::gcd(q,r)==1);
 std::cout<<"modulus,class,n,count\n";one(n,q,r);
}
