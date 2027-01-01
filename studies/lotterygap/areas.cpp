// Independent alternate verifier for conditional deterministic auction menus.
// Read unpacked little-endian signed 32-bit upper triangle from stdin.
// Uses 2L lines and polarization of area quadratics, not cubic point interpolation.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
using I=std::int64_t;
constexpr int N=24,L=96,M=2*L,D=10000;
constexpr int H=N*N;
int X[H][H];
struct Path { int a[3]; int operator[](int i) const {return a[i];} };
Path chain(int z,int h) {return {2*z,2*z+2*(h==2),2*z+2*(h>=1)};}
struct Area {
    I A[2*M+1][M+1]; // numerator for cells x>=r, x+y>=z, normalized by 2M²
    template<class F> void build(F weight) {
        for(int z=0;z<=2*M;++z) A[z][M]=0;
        for(int r=M-1;r>=0;--r) {
            I suffix[M+1]{};
            for(int j=M-1;j>=0;--j) suffix[j]=suffix[j+1]+weight(r,j);
            for(int z=0;z<=2*M;++z) {
                int y=z-r;
                A[z][r]=A[z][r+1]+suffix[std::clamp(y,0,M)]+suffix[std::clamp(y-1,0,M)];
            }
        }
    }
    I twice(const Path& z,const Path& r,int i,int j) const {
        // Quadratic blossom at two vertices via their midpoint.
        return 4*A[(z[i]+z[j])/2][(r[i]+r[j])/2]-A[z[i]][r[i]]-A[z[j]][r[j]];
    }
} unit,xp,yp,xn,flip_y;
constexpr Path zero{};
struct Result { I upper,lower; };
// Net utility term buying this good at price r/M on one side of diagonal z.
// Units 1/(12 M^3 D). The two summands are above and below the diagonal.
Result hit(const Area& cost,const Path& z,const Path& r) {
    I a=0,total=0;
    for(int v=0;v<3;++v) {
        int i=(v+1)%3,j=(v+2)%3;
        a+=D*r[v]*unit.twice(z,r,i,j)-M*cost.twice(z,r,i,j);
        total+=D*r[v]*unit.twice(zero,r,i,j)-M*cost.twice(zero,r,i,j);
    }
    return {a,total-a};
}
I compute(int c) {
    auto px=[=](int i,int j){return X[c][i*N+j];};
    auto py=[=](int i,int j){return X[c%N*N+c/N][j*N+i];};
    xp.build([&](int i,int j){return px(i*N/M,j*N/M);});
    yp.build([&](int i,int j){return py(j*N/M,i*N/M);});
    xn.build([&](int i,int j){return px(i*N/M,N-1-j*N/M);});
    flip_y.build([&](int i,int j){return py(N-1-j*N/M,i*N/M);});
    I best=0;
    for(int iz=0;iz<=2*L;++iz)for(int bz=0;bz<3;++bz) {
        Path z=chain(iz,bz);
        if(z[2]>2*M)continue;
        I disc=-INT64_C(100000000000000),premium=disc;
        for(int ir=std::max(0,iz-L);ir<=std::min(iz,L);++ir)for(int br=0;br<3;++br) {
            Path r=chain(ir,br),u,v,d; bool ok=r[2]<=M;
            for(int i=0;i<3;++i) {
                u.a[i]=z[i]-r[i]; v.a[i]=M-u[i]; d.a[i]=2*M-z[i];
                ok=ok && u[i]>=0 && u[i]<=M;
            }
            if(!ok)continue;
            auto a=hit(xp,z,r),b=hit(yp,z,u);
            I correction=0;
            for(int k=0;k<3;++k)
                correction+=D*r[k]*unit.twice(z,zero,(k+1)%3,(k+2)%3);
            // Discount utility above the diagonal is
            // (x-k)+ + (y-l)+ - (P-k), so payment includes P-k there.
            disc=std::max(disc,a.upper+b.lower-correction);
            best=std::max(best,disc+a.lower+b.upper+correction);
            auto e=hit(xn,z,r),f=hit(flip_y,d,v);
            premium=std::max(premium,e.upper+f.upper);
            best=std::max(best,premium+e.lower+f.lower);
        }
    }
    return best;
}
int main() {
    I psum=0;
    for(int i=0;i<H;++i)for(int j=i;j<H;++j) {
        unsigned char b[4];
        if(std::fread(b,1,4,stdin)!=4||b[3]||b[2])return 2;
        X[i][j]=X[j][i]=b[0]+256*b[1];
        psum+=(i==j?1:2)*X[i][j];
    }
    if(getchar()!=EOF)return 3;
    auto flip=[](int i){return (i%N)*N+i/N;};
    int bound=0;
    for(int i=0;i<H;++i)for(int j=0;j<H;++j)
        bound=std::max(bound,std::max(D,X[i][j])+std::max(D,X[flip(i)][flip(j)]));
    if(bound!=77208)return 4;
    unit.build([](int,int){return 1;});
    I net=0;
    for(int c=0;c<H;++c) net+=compute(c);
    I ratio=12*M*M*M/H;
    I den=I(12)*M*M*M*D*H, num=2*(psum*ratio+net),q=std::gcd(den,num);
    std::printf("charges %lld, net %lld, certificate %lld/%lld\n",(long long)psum,
        (long long)net,(long long)(num/q),(long long)(den/q));
    return num/q==279416584397LL && den/q==318504960000LL ?0:1;
}
