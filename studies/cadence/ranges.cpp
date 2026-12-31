// Exact phase bounds for every period and duration in a closed rectangle.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using I=long long;
using Z=__int128;
constexpr I U=100000000000LL;
constexpr I Q=1000000000LL;
struct Box{I p0,p1,d0,d1;};
struct Atom{Z x;int delta;bool operator<(const Atom&b)const{return x<b.x;}};
I down(Z x,Z y){return (x*Q-(x<0?y-1:0))/y;}
I up(Z x,Z y){return -down(-x,y);}
Z mod(Z x,Z y){auto v=x%y;return v<0?v+y:v;}
// Given intervals in absolute transit phase k+theta, unite overlaps,
// fold to theta mod 1, then count distinct k, retaining multiplicity.
Z residual(Box b,int sched,bool inner){
    auto [pl,ph,dl,dh]=b;
    assert(24*U<=pl&&pl<=ph&&ph<=480*U&&0<=dl&&dl<=dh&&dh<=24*U);
    const Z D=Z(pl)*ph;
    const int grid[2][3]={{0,8,16},{0,4,12}};
    int whole=0;
    vector<Atom> a;a.reserve(2190);
    Z last=-D;
    for(int n=0;n<365;n++)for(int h:grid[sched]){
        I t=(n*24+h)*U;
        Z x=t-(inner?dl:dh);
        // D/Pmin = Pmax. Negative lower endpoint reverses the ordering.
        x*= (inner==(x>=0))?ph:pl;
        Z y=Z(t)*(inner?pl:ph);
        x=max(x,last);
        if(x>=y)continue;
        last=y;
        whole+=(y-x)/D;
        Z l=mod(x,D),r=mod(y,D);
        if(l==r)continue;
        if(l>r)whole++;
        a.push_back({l,1});a.push_back({r,-1});
        // 'whole' includes wrapped partial intervals. They can end
        // before a gap, so early exit on this variable is unsound.
    }
    sort(a.begin(),a.end());
    int count=whole;
    Z prev=0,res=0;
    for(auto t:a){
        if(count<3)res+=t.x-prev;
        prev=t.x;count+=t.delta;
    }
    assert(count==whole);
    if(count<3)res+=D-prev;
    assert(res>=0&&res<=D);
    return res;
}
int main(){
    ifstream f("rectangles.dat");
    I i,pl,p,ph,dl,d,dh,mask;
    cout<<"line,mode,complete,lo,min_witness,nominal,max_witness,hi,argmin,argmax";
    for(int k=0;k<9;k++)cout<<",v"<<k;
    cout<<"\n";int count=0;
    while(f>>i>>pl>>p>>ph>>dl>>d>>dh>>mask){
        ++count;
        map<pair<I,I>,I> cache;
        for(int t=0;t<3;t++){
            I a=t==1?p:pl,b=t==1?p:ph,c=t==0?d:dl,e=t==0?d:dh;
            Box bounds{a,b,c,e};
            Z D=Z(a)*b;
            I lo=down(residual(bounds,0,false)-residual(bounds,1,true),D);
            I hi=up(residual(bounds,0,true)-residual(bounds,1,false),D);
            array<I,9> v;int k=0;
            for(I A:{a,p,b})for(I H:{c,d,e}){
                Box test{A,A,H,H};
                auto key=make_pair(A,H);
                if(!cache.count(key)){
                    cache[key]=down(residual(test,0,true)-residual(test,1,true),Z(A)*A);
                }
                v[k]=cache.at(key);assert(lo<=v[k]&&v[k]<=hi);
                ++k;
            }
            auto mn=min_element(v.begin(),v.end()),mx=max_element(v.begin(),v.end());
            cout<<i<<','<<(t==0?"period":(t==1?"duration":"joint"))<<','<<(mask==3)<<','<<lo<<','<<*mn<<','<<v[4]<<','<<*mx<<','<<hi<<','<<(mn-v.begin())<<','<<(mx-v.begin());
            for(auto x:v)cout<<','<<x;
            cout<<"\n";
        }
    }
    assert(count==3477);
}
