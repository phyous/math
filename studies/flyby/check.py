"""Exact evaluation of gravity and its second derivative along sampled Kepler arcs.
All ranks are lower bounds by reduction modulo 1,000,003. The paper gives upper bounds.
"""
from fractions import Fraction as F
from math import comb,isqrt

P=1_000_003
assert all(P%j for j in range(2,isqrt(P)+1))


def frac(x,y=1):
    return (x*pow(y,-1,P))%P


def spin(k):
    # Complex (3+4i)^k/5^k by squaring.
    x,y=frac(3,5),frac(4,5)
    a,b=1,0
    while k:
        if k%2:
            a,b=(a*x-b*y)%P,(a*y+b*x)%P
        x,y=(x*x-y*y)%P,(2*x*y)%P
        k//=2
    return a,b


def components(i,j,B,x,y):
    def d(a,b):
        if i<a or j<b:
            return 0
        return ((i if a else 1)*(i-1 if a==2 else 1)*(j if b else 1)*(j-1 if b==2 else 1)*
                pow(x,i-a,P)*pow(y,j-b,P))%P
    h,dx,dy=d(0,0),d(1,0),d(0,1)
    if B:
        return 0,[0,0,h],[[0,0,dx],[0,0,dy],[dx,dy,0]]
    xx,xy,yy=d(2,0),d(1,1),d(0,2)
    return h,[dx,dy,0],[[xx,xy,0],[xy,yy,0],[0,0,-xx-yy]]


def data(i,j,B,g,n,k):
    a,v,K=components(i,j,B,g*n[0]%P,g*n[1]%P)
    nv=sum(n[h]*v[h] for h in range(3))%P
    w=[(v[h]-2*n[h]*nv)%P for h in range(3)]
    if k==1:
        return [(-n[h]*a+g*w[h])%P for h in range(3)]
    Q=[[((r==s)-2*n[r]*n[s])%P for s in range(3)] for r in range(3)]
    def H(r,s):
        p=n[r]*n[s]%P
        b=sum(Q[r][h]*K[h][i]*Q[i][s] for h in range(3) for i in range(3))%P
        return ((3*p-(r==s))*a-g*(n[r]*w[s]+n[s]*w[r])+g*g*b
                -2*g*(v[r]*n[s]+v[s]*n[r]+(r==s)*nv-4*nv*p))%P
    assert (H(0,0)+H(1,1)+H(2,2))%P==0
    return [H(r,s) for r,s in ((0,0),(0,1),(0,2),(1,1),(1,2))]


def rank(L,k,arcs,rotates=False):
    pivots={}
    N=65
    cols=[(i,j,b) for b in (0,1) for i in range(L-b+1) for j in range(L-b+1-i)]
    assert len(cols)==(L+1)**2
    for e,p in arcs:
        for j in range(N+1):
            c=frac(N*N-j*j,N*N+j*j)
            s=frac(2*N*j,N*N+j*j)
            assert (c*c+s*s)%P==1
            g=frac(1+e*c,p)
            if rotates:
                assert e==1
                # Parabola. Time in units p²/(2 angular momentum) is u+u³/3.
                a,b=spin(3*N*N*j+j**3)
                c,s=(a*c+b*s)%P,(a*s-b*c)%P
            matrix=zip(*(data(*col,g,[c,s,0],k) for col in cols))
            for row in matrix:
                vals=list(row)
                for i in range(len(vals)):
                    v=vals[i]
                    if not v:
                        continue
                    if i not in pivots:
                        u=frac(1,v)
                        pivots[i]=[(t*u)%P for t in vals[i:]]
                        break
                    vals[i:]=[(x-v*y)%P for x,y in zip(vals[i:],pivots[i])]
            if len(pivots)==len(cols):
                break
    return len(pivots)


def main():
    for L,k,a,rotation in [(4,1,1,False),(5,1,1,False),(10,1,1,False),
                           (10,2,1,False),(10,1,2,False),
                           (10,1,1,True),(10,2,1,True)]:
        arcs=[(1,1),(frac(3,2),2)][:a]
        got=rank(L,k,arcs,rotation)
        null=0 if rotation else sum(comb(r+2,2) for r in (L-4*a*(k+1),L-1-4*a*k) if r>=0)
        assert got+null==(L+1)**2
        print(f"L={L:2d} order={k} arcs={a} spin={rotation}  rank≥{got}  predicted nullity {null}")
    e=F(3,2)
    beta=F(1,100)
    bound=(beta*(2+e*beta)/(2+e))**5
    assert bound<F(64,10**13)
    print("degree 21, relative uniform arc bound",float(bound))


if __name__=="__main__":
    main()
