// Independent full grid of candidate vertices. Track the transit number
// explicitly and count that transit once even if two observations hit it.
// ./cross_vertices >cross-boxes.csv
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <thread>
#include <vector>
using namespace std;
using I=int64_t;
using Z=__int128;
constexpr I U=100000000000LL,L=4*U;
struct Mark{I point;int transit,change;bool operator<(const Mark&x)const{return point<x.point;}};
struct Object{I i,pl,p,ph,dl,d,dh,mask;bool skip;};
struct Ratio{I a=0,b=0;};
struct Ends{
 Ratio lo,hi;
 void add(I a,I b){
  if(!lo.b || Z(a)*lo.b<Z(lo.a)*b)lo={a,b};
  if(!hi.b || Z(a)*hi.b>Z(hi.a)*b)hi={a,b};
 }
};
I invisible(I p,I d,I scale,array<int,3> hrs){
    array<Mark,4380> w;
    int n=0;
    // Reference phase 0 <= y < P for the beginning of each event.
    // Event integer j can run from -1 through 364.
    for(int a=0;a<365;a++)for(int b:hrs){
        I t=(24*a+b)*U*scale;
        int q=int(t/p);
        for(int k=q-1;k<=q;k++){
            I lo=max<I>(t-k*p-d,0),hi=min<I>(t-k*p,p);
            if(lo<hi){
                w[n++]={lo,k+1,1};
                w[n++]={hi,k+1,-1};
            }
        }
    }
    sort(w.begin(),w.begin()+n);
    int count=0;I prev=0,miss=0;
    array<int,366> active{};
    for(int j=0;j<n;j++){
        auto t=w[j];
        if(count<3)miss+=t.point-prev;
        prev=t.point;
        count-=(active[t.transit]!=0);
        active[t.transit]+=t.change;
        count+=(active[t.transit]!=0);
    }
    assert(count==0);
    return miss+p-prev;
}
string run(const Object&t){
    set<pair<I,I>> base{{t.pl,1},{t.p,1},{t.ph,1}};
    set<array<I,3>> candidates;
    auto include=[&](I a,I b,I d){if(t.pl*b<=a&&a<=t.ph*b&&t.dl*b<=d&&d<=t.dh*b)candidates.insert({a,b,d});};
    // Instead of scanning the number of orbits, scan the 4-hour time
    // differences. The rational numbers generated this way can include
    // extras, which do not invalidate the bounds.
    if(!t.skip){
        for(I i=1;i<=4380;i++){
            I dt=i*L;
            for(I n=(dt+t.ph-1)/t.ph;n*t.pl<=dt;n++){
                I g=gcd(dt,n);
                base.insert({dt/g,n/g});
            }
            if(i<=2190)for(I d:{t.dl,t.d,t.dh})for(I x:{dt-d,dt+d}){
                for(I n=(x+t.ph-1)/t.ph;n*t.pl<=x;n++){
                    I g=gcd(x,n);include(x/g,n/g,d*(n/g));
                }
            }
        }
        for(auto [a,b]:base){
            for(I d:{t.dl,t.d,t.dh})include(a,b,d*b);
            // Any two endpoint slopes meet at the residue of a time
            // difference. Include both orientations.
            for(I i=-2190;i<=2190;i++){
                I d=((b*L*i)%a+a)%a;
                include(a,b,d);
            }
        }
    }else include(t.p,1,t.d);
    Ends all,period,duration;
    I nominal=0;
    for(auto& v:candidates){
        auto [a,b,w]=v;
        const I delta=invisible(a,w,b,{0,8,16})-invisible(a,w,b,{0,4,12});
        all.add(delta,a);
        if(w==t.d*b)period.add(delta,a);
        if(a==t.p*b)duration.add(delta,a);
        if(w==t.d*b&&a==t.p*b&&b==1)nominal=delta;
    }
    ostringstream o;
    o<<t.i<<','<<t.skip<<','<<candidates.size()<<','<<nominal;
    for(Ends v:{period,duration,all})o<<','<<v.lo.a<<','<<v.lo.b<<','<<v.hi.a<<','<<v.hi.b;
    return o.str()+"\n";
}
int main(){
    // Skip the rest of a rectangle only when the independent inner and
    // outer interval bounds already certify an exact difference of zero.
    ifstream f("ranges.csv");string row;getline(f,row);
    map<int,bool> skip;
    while(getline(f,row)){
        istringstream line(row);
        vector<string> v;string s;
        while(getline(line,s,','))v.push_back(s);
        if(v[1]=="joint")skip[stoi(v[0])]=(v[3]=="0"&&v[7]=="0");
    }
    ifstream input("rectangles.dat"); vector<Object> objects;
    Object r;
    while(input>>r.i>>r.pl>>r.p>>r.ph>>r.dl>>r.d>>r.dh>>r.mask){
        r.skip=skip.at(r.i);objects.push_back(r);
    }
    assert(objects.size()==3477);
    vector<string> out(objects.size());
    vector<thread> pool;atomic<int> i(0);
    for(int j=0;j<4;j++)pool.emplace_back([&](){
        int k;
        while((k=i++)<int(objects.size()))out[k]=run(objects[k]);
    });
    for(auto& t:pool)t.join();
    cout<<"line,zero_certificate,vertices,nominal_n";
    for(string tag:{"period","duration","joint"})for(string e:{"min","max"})cout<<","<<tag<<"_"<<e<<"_n,"<<tag<<"_"<<e<<"_p";
    cout<<"\n";
    for(auto& x:out)cout<<x;
}
