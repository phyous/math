"""Exact integer-weight model of the reflected grading, plus negative controls.

We work in the polynomial basis. Conjugating by sqrt(|p|) would turn
these rational matrices into symmetric real matrices. In this basis
the adjoint costs the ratio of the integer weights, so no floating
orthogonalization or choice of a square root is needed.
"""
from fractions import Fraction as Q
from math import comb, gcd
import random
from check import TARGET, JOINT

DENOMINATOR_SHARE = 1
SENSITIVE_FACTOR = Q(1,3)
COMM = Q(1, 2)
LOSS = Q(1, 3)
GAIN_WEIGHT = Q(2, 3)


def audit(n, d, weights):
    N = 1 << n
    V = range(N)
    def mat(f):
        return tuple(tuple(f(x,y) for y in V) for x in V)
    def minus(a,b):
        return mat(lambda x,y: a[x][y]-b[x][y])
    def mul(a,b):
        return tuple(tuple(sum(x*y for x,y in zip(row,col) if x and y)
                           for col in zip(*b)) for row in a)
    def trace(a):
        return sum(a[x][x] for x in V)/Q(N)
    def energy(a):
        return sum(a[x][y]**2 * Q(w[x],w[y]) for x in V for y in V)/N
    def comm(a,b):
        return minus(mul(a,b),mul(b,a))
    def crossed(a,i):
        return mat(lambda x,y: a[x][y] if (x^y)&(1<<i) else 0)
    def sign(x):
        return -1 if x<0 else 1
    def basis(x,S):
        return (-1)**((x&S).bit_count())

    p = [sum(c*basis(x,S) for S,c in weights.items()) for x in V]
    assert all(p) and all(S.bit_count()<=d for S in weights)
    w = [abs(y) for y in p]
    H = [sign(y)*basis(x,N-1) for x,y in enumerate(p)]
    I = mat(lambda x,y: int(x==y))
    sd = [sum(sign(p[x])!=sign(p[x^(1<<i)]) for i in range(n)) for x in V]
    a = sum(sd)/Q(N)
    assert a*a<=TARGET**2*d*d*n, "claimed sensitivity bound fails on a polynomial"
    cut = (n-d)//2
    assert 2*cut==n-d

    # Build the low projectors by direct weighted interpolation.
    vectors = []
    grades = []
    for b in range(cut):
        group = []
        for S in V:
            if S.bit_count()!=b:
                continue
            v = [basis(x,S) for x in V]
            for u,z in vectors:
                c = sum(v[x]*u[x]*w[x] for x in V)
                v = [v[x]*z-c*u[x] for x in V]
                m = gcd(*v)
                v = [q//m for q in v]
            z = sum(v[x]**2*w[x] for x in V)
            assert z>0
            vectors.append((v,z))
            group.append((v,z))
        M=mat(lambda x,y: sum(Q(v[x]*v[y]*w[y],z) for v,z in group))
        grades.append((2*(cut-b), M))
        grades.append((-2*(cut-b), mat(lambda x,y: H[x]*H[y]*M[x][y])))
    grades.append((0,mat(lambda x,y: I[x][y]-sum(M[x][y] for _,M in grades))))
    def function(u):
        return mat(lambda x,y: sum(u(k)*M[x][y] for k,M in grades))
    K=function(lambda k:k)
    assert all(K[x][y]==0 for x in V for y in V if H[x]==H[y])
    gram=mul(K,K)
    assert gram==function(lambda k:k*k), "weighted spectral resolution"

    # Odd primitive of a non-affine, even profile, tested on every grade.
    profile=lambda k:max(0, 1-Q(abs(k),8))
    def integral(k):
        return sign(k)*sum(profile(j)+profile(j+2) for j in range(0,abs(k),2))
    h=function(profile)
    F=function(integral)
    S=n*sum(comb(n-1,j) for j in range(n) if abs(n-1-2*j)<d)/Q(2**(n-1))
    KF=mul(K,F)
    assert n*trace(h)-trace(KF)==S*profile(0)+d*trace(function(lambda k:integral(abs(k)))), "scalar Stein identity"
    lam=Q(3,2)*(n-trace(gram))-S/2-a
    assert lam>=0
    err=loc=variation=deficit=inactive=Q(0)
    test=[0]*N
    z=[Q(v,n) for v in sd]
    g=[v/(1-GAIN_WEIGHT*v) for v in z]
    m1=J=jump=dual=feedback=multiplier=Q(0)
    normal=local=ordered=local_ordered=expansion=local_expansion=Q(0)
    correction=commutator=delta=Q(0)
    for i in range(n):
        flip=lambda x:x^(1<<i)
        L=[int(H[x]==H[flip(x)]) for x in V]
        R=crossed(K,i)
        E=minus(I,mul(R,R))
        assert mul(K,E)==mul(E,K), "coordinate deficit commutes with grading"
        deficit+=trace(E)
        inactive+=sum((1-L[x])*E[x][x] for x in V)/Q(N)
        variation+=energy(comm(K,R))
        T=mat(lambda x,y: R[x][y]*Q(DENOMINATOR_SHARE,max(1,(x^y).bit_count())))
        X=mat(lambda x,y:T[x][y]-(SENSITIVE_FACTOR if L[x] else 1)*R[x][y])
        err+=energy(X)
        loc+=energy(mat(lambda x,y:L[x]*X[x][y]))
        # The local formula is checked for all point masses at once.
        Rh=mul(R,h)
        hR=mul(h,R)
        for x in V:
            test[x]+=sum(T[x][y]*(Rh[y][x]+hR[y][x]) for y in V)/Q(2)
        # Keep the measured weights on the actual edges.
        P=mat(lambda x,y:K[x][y] if flip(x)==y else 0)
        XP=mul(X,P)
        RP=mul(R,P)
        for x in V:
            if not L[x]:
                for y in V:
                    r=(x^y).bit_count()
                    assert XP[x][y]==(Q(1,1+r)-1)*RP[x][y], "Schur identity needs the shifted distance"
        # Compare row and column prices in the nonsymmetric basis.
        Ph=mul(P,h)
        Eh=mul(E,h)
        jump+=energy(minus(hR,Rh))
        for x in V:
            bi=1-Q(2,3)*L[x]
            J+=(3-g[x])*E[x][x]/N
            delta+=(1+Q(2,3)*g[x])*Eh[x][x]/N
            m1+=RP[x][x]/N
            xr=sum(X[x][y]*Rh[y][x] for y in V)
            edge=(1-L[x])*sum(X[x][y]*Ph[y][x] for y in V)
            c=COMM*sum(T[x][y]*(hR[y][x]-Rh[y][x]) for y in V)
            rest=xr-Q(2,3)*(1-L[x])*Eh[x][x]
            correction+=edge/N
            ordered+=(xr-edge)/N
            local_ordered+=g[x]*xr/N
            commutator+=g[x]*c/N
            expansion+=(rest+c)/N
            local_expansion+=g[x]*(rest+c)/N
            main=bi*h[x][x]-LOSS*Eh[x][x]
            normal+=main/N
            local+=g[x]*main/N
            for y in V:
                # Column x, row y, energy uses w[y]/w[x].
                weight=Q(w[y],N*w[x])
                dual+=weight*(Rh[y][x]**2/3 if L[x] else (Rh[y][x]-Ph[y][x])**2)
                feedback+=weight*Rh[y][x]**2*bi*g[x]**2
                multiplier+=weight*g[y]**2*T[y][x]**2
    assert all(test[x]==KF[x][x] for x in V), "localized Stein identity with reciprocal distances"
    assert variation<=4*(deficit-S), "grade variation charge"
    assert jump<=(deficit-S)/16, "adjacent jump charge"
    M=n-a-m1
    phi=lam-(deficit-S)/2
    joint=err+2*loc
    assert 0<=M and M+inactive<=2*phi, "shared budget for two losses"
    assert joint<=JOINT*phi, "joint discrepancy"
    assert dual<=Q(4,3)*(a-deficit)+M+inactive/3, "unweighted dual expense"
    assert feedback<=3*(a-deficit)+2*J, "feedback expense using sensitivity"
    assert multiplier<=3*a, "sensitive commutator multiplier"
    assert delta<=3*deficit-Q(2,3)*J, "joint reflected deficit"
    assert abs(correction)<=2*M, "uncancelled edge contribution"
    assert trace(KF)-normal==expansion, "unweighted trace expansion"
    assert sum(g[x]*KF[x][x] for x in V)/N-local==local_expansion, "weighted trace expansion"
    assert ordered**2<=joint*dual and local_ordered**2<=joint*feedback, "dual Cauchy costs"
    assert commutator**2<=multiplier*jump/4, "commutator cost"
    assert all(g[x]*(1-Q(2,3)*z[x])==z[x] for x in V), "sensitivity cancellation"
    # Reconstruct the exact nonnegative slack directly from the unordered cube.
    dist = Q(0)
    for x in V:
        for y in V:
            j=(x^y).bit_count()
            if j>=2:
                c=sum(H[x]!=H[x^(1<<i)] for i in range(n) if ((x^y)>>i)&1)
                cost=Q(1,2) if j==2 else Q(j-3,2)+c
                dist+=cost*K[x][y]*K[y][x]/N
    assert lam==(deficit-S)/2+inactive+dist, "distance-two count or total loss"
    return lam,joint,feedback,abs(correction),abs(commutator),variation


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    rng=random.Random(20270101)
    data=[]
    for n,d,copies in [(1,1,1),(2,2,1),(3,1,5),(4,2,7),(5,1,3),(5,3,2)]:
        for k in range(copies):
            w={S:2*rng.randint(-3,3) for S in range(1<<n) if S.bit_count()<=d}
            w[0]+=1
            data.append(audit(n,d,w))
    assert all(any(x>0 for x in col) for col in zip(*data)), "some tests were degenerate"
    print("exact weighted models",len(data),"noncommuting",sum(x[-1]>0 for x in data))
    print("nonzero correction and weighted commutator",sum(x[-3]>0 for x in data),sum(x[-2]>0 for x in data))
