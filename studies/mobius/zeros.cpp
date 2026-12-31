// Exact reflected link-state traces. Called from zeros.py.
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <array>
#include <cassert>
#include <algorithm>
#include <vector>
#include <map>
#include <iostream>
#include <string>
using namespace std;
using word=array<int,16>;
using u128=unsigned __int128;
string dec(u128 x){
    string s;
    do{s+=static_cast<char>('0'+x%10); x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
struct localstep{
    vector<int> twice;
    vector<pair<int,int>> adds;
    void run(vector<u128>& col)const{
        // e_i links i and i+1 at the exit. Thus all destinations are
        // fixed by e_i, and no other point receives an update.
        for(int i:twice)col[i]*=2;
        for(auto [i,j]:adds)col[j]+=col[i];
    }
};
void compute(int w){
    int n=2*w;
    array<map<word,int>,9> groups;
    // A ballot word encoded by a bit mask. Opens left over at the end
    // represent defects. A close always takes the top of the stack.
    for(unsigned m=0;m<(1u<<n);m++){
        vector<int>s;
        word a{};a.fill(-1);
        bool ok=true;
        for(int i=0;i<n;i++){
            if((m>>i)&1)s.push_back(i);
            else if(s.empty()){ok=false;break;}
            else{int j=s.back();s.pop_back();a[i]=j;a[j]=i;}
        }
        if(ok){
            auto &M=groups[s.size()/2]; int x=int(M.size());
            assert(M.emplace(a,x).second);
        }
    }
    for(int j=0;j<=w;j++){
        auto &M=groups[j];int d=int(M.size());
        vector<int>R(d);
        vector<localstep> step(n-1);
        for(auto &[a,k]:M){
            word r=a;
            for(int i=0;i<n;i++)r[n-i-1]=(a[i]<0?-1:n-1-a[i]);
            R[k]=M.at(r);
            int h=0;
            for(int z=0;z<2;z++)for(int i=z;i+1<n;i+=2){
                auto &L=step[h++];int l=a[i],m=a[i+1];
                if(l==i+1){L.twice.push_back(k);continue;}
                if(l<0&&m<0)continue;
                word b=a;
                b[i]=i+1;b[i+1]=i;
                if(l>=0)b[l]=m;
                if(m>=0)b[m]=l;
                L.adds.emplace_back(k,M.at(b));
            }
        }
        // Both layers commute with reflection. Each substituted column
        // has total mass <=2^((2w-1)length). The traces are <=70*2^120.
        vector<u128> tr(w);
        for(int i=0;i<d;i++)if(i<=R[i]){
            assert(R[R[i]]==i);
            vector<u128> col(d);col[i]=1;
            for(int l=0;l<w;l++){
                for(auto &L:step)L.run(col);
                tr[l]+=(i==R[i]?1:2)*col[R[i]];
            }
        }
        cout<<w<<' '<<j;
        for(auto x:tr)cout<<' '<<dec(x);
        cout<<endl;
    }
}
int main(){
    for(int w=1;w<=8;w++)compute(w);
}
