// c++ -std=c++17 -O3 -pthread vertices.cpp -o vertices
// ./vertices >extreme-boxes.csv
// Exact at all vertices, using a phase sweep independent of ranges.cpp.
// Integer units 10^-11 hour, scaled by denominators of at most 732.
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <sstream>
#include <thread>
#include <vector>
using namespace std;
using I=int64_t;
using Z=__int128;
constexpr I U=100000000000LL,L=4*U;
struct Rect{I id,pl,p,ph,dl,d,dh,mask;};
struct Best{
    I numerator=0,period=0,duration=0,den=0;
};
struct Span{
    Best low,high;
    void record(I v,I p,I d,I h){
        if(!low.period||Z(v)*low.period<Z(low.numerator)*p)low={v,p,d,h};
        if(!high.period||Z(v)*high.period>Z(high.numerator)*p)high={v,p,d,h};
    }
    void show(ostringstream &out){
        assert(low.period>0&&high.period>0);
        for(auto b:{low,high})out<<','<<b.numerator<<','<<b.period<<','<<b.duration<<','<<b.den;
    }
};
struct Hit{
    I t,k;
    bool operator<(const Hit &b) const{return t<b.t;}
};
struct Bend{
    I x;
    int change;
    bool operator<(const Bend &b) const{return x<b.x;}
};
// On each gap between folded visit times, the third distinct cycle
// encountered to the right gives the entire miss function for D<P.
void summarize(I p,I h,int sched,I dl,I dh,vector<Bend>&bend,I &base,I &slope){
    array<Hit,2190> hits;
    const I times[2][3]={{0,8,16},{0,4,12}};
    int n=0;int sign=(sched?-1:1);
    for(int day=0;day<365;day++)for(auto hr:times[sched]){
        I t=(day*24+hr)*U*h;
        hits[n++]={t%p,t/p};
    }
    sort(hits.begin(),hits.begin()+n);
    for(int i=0;i<n;i++)hits[i+n]={hits[i].t+p,hits[i].k-1};
    auto term=[&](I x,int w){
        if(x<=dl)return;
        base+=(x-dl)*w;
        slope-=w;
        if(x<=dh)bend.push_back({x,w});
    };
    for(int i=0;i<n;i++){
        I x=hits[i].t;
        I y=hits[i+1].t;
        if(x==y)continue;
        int j=i+1;
        I first=hits[j].k;
        while(hits[j].k==first)j++;
        I second=hits[j].k;
        while(hits[j].k==first||hits[j].k==second)j++;
        assert(j<=i+n&&hits[j].t>=y&&hits[j].t<=x+p);
        term(hits[j].t-x,sign);
        term(hits[j].t-y,-sign);
    }
}
string run(Rect r,I& total){
    I id=r.id,pl=r.pl,p=r.p,ph=r.ph,dl=r.dl,d=r.d,dh=r.dh,mask=r.mask;
    set<pair<I,I>> periods{{pl,1},{p,1},{ph,1}};
    // All crossing lines have either nP=kL or D=kL-nP.
    // At an intersection, |n| <= 2*366 and |k|<= 2*2190.
    if(pl<ph)for(I n=1;n<=732;n++){
        if(n*pl>4380*L)break;
        for(I delta:{I(0),dl,-dl,dh,-dh,d,-d}){
            if(delta!=0&&n>366)continue;
            I left=(n*pl+delta+L-1)/L,right=(n*ph+delta)/L;
            for(I k=left;k<=right;k++){
                I a=k*L-delta;
                assert(pl*n<=a&&a<=ph*n);
                I g=gcd(a,n);periods.insert({a/g,n/g});
            }
        }
    }
    Span all,onlyD,onlyP;
    I nominal=INT64_MIN,sites=0;
    vector<Bend> bends;bends.reserve(4384);
    for(auto pp:periods){
        I a=pp.first,h=pp.second;
        assert(a<=480*U*732&&a>=24*U&&dh*h<a);
        I v=0,slope=0,u=dl*h;
        bends.clear();
        for(int t=0;t<2;t++)summarize(a,h,t,u,dh*h,bends,v,slope);
        bends.push_back({dh*h,0});
        bends.push_back({d*h,0});
        sort(bends.begin(),bends.end());
        auto keep=[&](){
            assert(-a<=v&&v<=a);
            all.record(v,a,u,h);
            if(a==p*h)onlyD.record(v,a,u,h);
            if(u==d*h)onlyP.record(v,a,u,h);
            if(a==p*h&&u==d*h){assert(h==1);nominal=v;}
            sites++;
        };
        keep();
        for(auto [z,w]:bends){
            assert(u<=z);
            if(u<z){
                v+=(z-u)*slope;u=z;keep();
            }
            slope+=w;
        }
    }
    assert(nominal!=INT64_MIN);
    total=periods.size();
    ostringstream s;s<<id<<','<<(mask==3)<<','<<periods.size()<<','<<sites<<','<<nominal<<','<<p;
    onlyP.show(s);onlyD.show(s);all.show(s);s<<'\n';
    return s.str();
}
int main(){
    ifstream in("rectangles.dat");
    vector<Rect> q;
    Rect r;
    while(in>>r.id>>r.pl>>r.p>>r.ph>>r.dl>>r.d>>r.dh>>r.mask)q.push_back(r);
    assert(q.size()==3477);
    vector<string> rows(q.size());
    vector<I> periods(q.size());
    atomic<int> head(0);
    vector<thread> a;
    for(int b=0;b<4;b++)a.emplace_back([&](){
        int i;
        while((i=head++)<int(q.size())){
            rows[i]=run(q[i],periods[i]);
        }
    });
    for(auto &t:a)t.join();
    cout<<"line,complete,periods,sites,nominal_n,nominal_p";
    for(string st:{"period","duration","joint"})for(string kind:{"min","max"})for(string fld:{"n","p","d","scale"})cout<<','<<st<<'_'<<kind<<'_'<<fld;
    cout<<"\n";
    for(auto &s:rows)cout<<s;
    cerr<<accumulate(periods.begin(),periods.end(),I(0))<<" rational periods evaluated\n";
}
