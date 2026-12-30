// c++ -std=c++17 -O3 verify.cpp -o verify && ./verify >checked.csv
// Each transit start has a number (cycle), tracked separately. Use the
// published decimal strings directly. Units are 10^(-11) hours.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <iomanip>
#include <sstream>
#include <vector>
using namespace std;
using I=int64_t;
constexpr I H=100000000000LL,day=24*H;
I exact(string s){
 size_t dot=s.find('.');
 assert(dot!=string::npos&&s.size()-dot-1<=11);
 I v=stoll(s.substr(0,dot))*H;
 string b=s.substr(dot+1);
 b+=string(11-b.size(),'0');
 return v+stoll(b);
}
struct Endpoint{
 I u;int id,step;
 bool operator<(const Endpoint& v) const{return u<v.u;}
};
array<I,2> check(int n,I P,I D,array<int,3> hours){
 vector<Endpoint> e;
 vector<int> refs(n+3,0);
 for(int i=0;i<n;i++)for(int h:hours){
  I t=i*day+h*H, high=t%P;
  int k=1+t/P;
  e.push_back({high,k,-1});
  if(high>=D)e.push_back({high-D,k,1});
  else{
   e.push_back({0,k,1});
   e.push_back({P+high-D,k-1,1});
   e.push_back({P,k-1,-1});
  }
 }
 sort(e.begin(),e.end());
 I prev=0,x=0,y=0;
 int active=0;
 for(auto z:e){
  assert(0<=z.u&&z.u<=P);
  if(z.u!=prev){if(active==0)x+=z.u-prev;if(active<3)y+=z.u-prev;}
  prev=z.u;
  active-=(refs[z.id]!=0);refs[z.id]+=z.step;active+=(refs[z.id]!=0);
 }
 assert(active==0);
 return {x+(P-prev),y+(P-prev)};
}
int main(){
 ifstream f("ps.csv");string s;getline(f,s);int row=0;
 I use=0;
 cout<<"line,days,period_units,even_1,even_3,shift_1,shift_3,close_1,close_3\n";
 while(getline(f,s)){
  row++;auto j=s.rfind('"');
  assert(j!=string::npos);
  stringstream a(s.substr(j+2));vector<string> v;
  string z;while(getline(a,z,','))v.push_back(z);
  if(v[1]!="0"||v[3]!="0")continue;
  // Discard huge periods before scaling to the working unit.
  if(stod(v[0])>51)continue;
  I p=exact(v[0])*24,d=exact(v[2]);
  if(p<day||p>50*day||d<=0||d>=day)continue;
  for(int n:{365,1095}){
   if(n>365&&p>20*day)continue;
   cout<<row<<','<<n<<','<<p;
   for(auto h:vector<array<int,3>>{{0,8,16},{0,4,12},{0,1,12}}){
    auto ans=check(n,p,d,h);
    cout<<','<<ans[0]<<','<<ans[1];use+=2;
   }
   cout<<'\n';
  }
 }
 cerr<<row<<" systems, "<<use<<" targets checked\n";
}
