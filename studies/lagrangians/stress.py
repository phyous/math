"""Theorem-level challenges for Lagrangian intersections. Python 3.11+.

Run beside check.py. Integer arithmetic throughout. Tests include all relation
spaces for the smaller fixtures and all low-dimensional kernels on the two
six-slot fixtures. The bounded examples do not prove uniform asymptotics.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache,lru_cache
from importlib.util import module_from_spec,spec_from_file_location
from itertools import combinations,product
from math import prod,comb
from pathlib import Path

spec=spec_from_file_location("published",Path(__file__).with_name("check.py"))
check=module_from_spec(spec)
spec.loader.exec_module(check)


def star_degree(D,s):
    # One edge shares precisely a plane. Both numerator and denominator
    # are monic, and their degree difference gives the first term.
    v=(D-2)+(D-2)+comb(D-1,2)-comb(D+1,2)
    # Count independent ordered pairs in D dimensions before and after
    # conditioning on the previous s-1 planes. Expand the difference of
    # the two polynomials instead of predicting its leading exponent.
    def factors(exponents):
        p={0:1}
        for e in exponents:
            w=Counter()
            for i,a in p.items():
                w[i+D]+=a
                w[i+e]-=a
            p=w
        return p
    allpairs=factors([0,1]*(s-1))
    independent=factors(range(2,2*s))
    bad=Counter(allpairs)
    bad.subtract(independent)
    j=max(i for i in bad if bad[i])
    assert bad[j]>0
    return s*(v+2)+j-max(allpairs),bad[j]


@cache
def sub(n,r,q):
    # Hyperplane partition, independent of the product formula for
    # Gaussian coefficients.
    if r<0 or n<r: return 0
    if not r: return 1
    return sub(n-1,r,q)+q**(n-r)*sub(n-1,r-1,q)


@cache
def size(d,q):
    return prod(1+q**i for i in range(1,d+1))


def independent_star_value(D,q):
    # Invert containment moments for the exact overlap. Count extensions
    # of the accumulated span by intersection dimension 0, 1 or 2.
    mass={}
    for r in range(D,-1,-1):
        mass[r]=sub(D,r,q)*size(D-r,q)-sum(sub(j,r,q)*count for j,count in mass.items())
        assert mass[r]>=0
    assert sum(mass.values())==size(D,q)
    planes=sub(D,2,q)
    ranks={0:1}
    for _ in range(6):
        nxt=Counter()
        for r,n in ranks.items():
            two=sub(r,2,q)
            one=sub(r,1,q)*sub(D-1,1,q)-(q+1)*two
            zero=planes-one-two
            assert min(two,one,zero)>=0
            for j,a in enumerate((two,one,zero)):
                if a: nxt[r+j]+=n*a
        ranks=nxt
    assert sum(ranks.values())==planes**6
    numerator=sum(c for r,c in ranks.items() if r<12)
    return F(q**2*mass[2],size(D,q))**6*F(numerator,planes**6)


def stars():
    for D in (12,20,34,39,50):
        e,c=star_degree(D,6)
        assert e+D==check.ADDITIVE, "exact star polynomial disagrees with the claimed sharp exponent"
        for q in (3,5,11,31,101,1009):
            x=independent_star_value(D,q)
            assert x==check.star_weighted(D,q), "weighted star value disagrees with moment inversion"
    for host in check.ORDERS:
        centers={v:tuple(e for e in host if v in e) for v in range(13)}
        supports={e for e in centers.values() if len(e)==6}
        assert len(supports)*c==check.STAR_COUNT, "leading coefficient disagrees with the labeled star contributions"
    print("star polynomial and exact rank transitions agree at 30 parameter pairs")


def equilateral(D,q,h):
    # Probability of three pairwise overlaps of dimension h. Apply
    # distance polynomials to a sphere in the dual polar graph,
    # without enumerating common lines.
    level=D-h
    c=[sub(i,1,q) for i in range(D+1)]
    a=[(q-1)*j for j in c]
    b=[q**(i+1)*c[D-i] for i in range(D+1)]
    prev=[0]*(D+1)
    row=[int(i==level) for i in range(D+1)]
    count=1
    for j in range(level):
        nxt=[]
        count=count*b[j]//c[j+1]
        for i in range(D+1):
            adj=a[i]*row[i]
            if i>0: adj+=c[i]*row[i-1]
            if i<D: adj+=b[i]*row[i+1]
            num=adj-a[j]*row[i]-(b[j-1]*prev[i] if j else 0)
            n,r=divmod(num,c[j+1])
            assert n>=0 and not r, "distance polynomial recurrence failed"
            nxt.append(n)
        prev,row=row,nxt
    return F(count*row[level],size(D,q)**2)


def triangle_probability(D,q):
    # Nondirectness on three edges is equivalent to positive common
    # intersection. Count common lines then subtract the overcount on
    # common planes. Quotients reduce the required pair dimensions.
    lines=sub(2*D,1,q)
    planes=lines*sub(2*D-2,1,q)//(1+q)
    one=lines*F(size(D-1,q),size(D,q))**3*equilateral(D-1,q,1)
    two=planes*F(size(D-2,q),size(D,q))**3*equilateral(D-2,q,0)
    assert one>q*two>0
    return one-q*two


def triangles():
    for D in (10,15,24,39):
        values=[triangle_probability(D,q)*q**(D+4) for q in (3,17,101,1009)]
        assert abs(values[-1]-1)<F(1,100), "common-line triangle leading term failed"
        print("scaled triangle",D,"at 1009",round(float(values[-1]),8))


def prediction(E,Z):
    # Theorem 3 as a function of the undirected labels. We keep the
    # order in -D, the residual intercept, and the leading coefficient.
    V=sorted(set().union(*E))
    rho=sum(comb(t+1,2) for t in E.values())
    candidates=[]
    for v in V:
        edges=[e for e in E if v in e]
        leaves=frozenset().union(*edges)-{v}
        if len(edges)>=3 or (len(edges)==2 and leaves not in E and leaves not in Z):
            candidates.append(sum(E[e] for e in edges))
    for S in combinations(V,3):
        triangle=[frozenset(e) for e in combinations(S,2)]
        if all(e in E for e in triangle):
            candidates.append(sum(E[e] for e in triangle))
    if candidates:
        W=max(candidates)
        return 1,W-1-rho,candidates.count(W)
    if any(all(e&pair for e in E) for pair in E.keys()|Z):
        return None
    return 2,sum(E.values())-1-rho,1


# Small-field quotient enumeration, with arithmetic modulo three.
def quotients(n,maxr):
    for r in range(1,maxr+1):
        for piv in combinations(range(n),r):
            cols=[i for i in range(n) if i not in piv]
            places=[(i,j) for i in piv for j,c in enumerate(cols) if i<c]
            for values in product(range(3),repeat=len(places)):
                A=[[int(j==i) for j in cols] for i in range(n)]
                support=set(piv)
                for (i,j),z in zip(places,values):
                    if z: support.add(cols[j])
                    A[i][j]=z
                # Each pivot unit vector is identified with its row.
                # The marked coordinates are the support of the kernel.
                yield r,tuple(map(tuple,A)),support


@lru_cache(40000)
def rank(rows):
    basis={}
    for v in rows:
        for i,a in enumerate(v):
            z=v[i]
            if not z: continue
            if i not in basis:
                basis[i]=tuple((x*z)%3 for x in v)
                break
            v=tuple((x-z*y)%3 for x,y in zip(v,basis[i]))
    return len(basis)


@lru_cache(30000)
def wedge(u,v):
    return tuple((u[i]*v[j]-u[j]*v[i])%3 for i,j in combinations(range(len(u)),2))


def census(E):
    slots=[e for e,h in E.items() for _ in range(h)]
    V=sorted(set().union(*E))
    totals=Counter()
    T=len(slots)
    neighbors={v:tuple(i for i,e in enumerate(slots) if v in e) for v in V}
    pairs=[frozenset(x) for x in combinations(V,2)]
    incidence={p:tuple(i for i,e in enumerate(slots) if e&p) for p in pairs}
    same={e:tuple(i for i,f in enumerate(slots) if f==e) for e in E}
    local=[(i,j) for i,j in combinations(range(T),2) if slots[i]&slots[j]]
    tests=0
    for r,A,support in quotients(T,T if T<=5 else 2):
        tests+=1
        def rk(J):
            return rank(tuple(A[i] for i in J))
        if any(rk(same[e])!=h for e,h in E.items()):
            continue
        k={v:rk(J) for v,J in neighbors.items()}
        def meet(p):
            u,v=p
            return k[u]+k[v]-rk(incidence[p])
        if any(meet(e)!=h for e,h in E.items()):
            continue
        forced=frozenset(p for p in pairs if p not in E and meet(p))
        d=sum(k.values())-2*(T-r)
        assert d>=1
        b=rank(tuple(wedge(A[i],A[j]) for i,j in local))
        diff=sum(comb(x,2) for x in k.values())-b-sum(comb(x,2) for x in E.values())
        totals[d,r,frozenset(slots[i] for i in support),forced,diff]+=1
    return totals,tests



def boundary_exception(E,Z):
    degrees=Counter(v for e in E for v in e)
    if max(E.values())!=1 or len(degrees)!=4:
        return 0
    if len(E)==6:
        return 1
    if set(degrees.values())=={2} and not Z:
        return 1
    return 0


def test_boundary(E,Z,rows,estimate,rho):
    D=sum(E.values())-1
    powers=Counter()
    for (i,r,S,forced,diff),n in rows.items():
        if i!=1 and r!=1:
            continue
        if i==1:
            assert diff==0
        else:
            unseen=set(S)
            components=0
            while unseen:
                components+=1
                todo=[unseen.pop()]
                while todo:
                    e=todo.pop()
                    adjacent={f for f in unseen if not f&e}
                    unseen-=adjacent
                    todo.extend(adjacent)
            assert diff==components-1, "wrong wedge surplus for a nonlocal line"
        assert n*2==prod(3**E[e]-1 for e in S), "incorrect number of kernels for a fixed support"
        powers[sum(E[e] for e in S)-1-rho+diff-i*D]+=1
    hi=max(powers)
    assert hi==estimate[1]-estimate[0]*D, "wrong boundary power"
    assert powers[hi]==estimate[2]+boundary_exception(E,Z), "wrong number of terms at the boundary"



def fixture(word):
    E={frozenset(token[:2]):int(token[2:] or '1') for token in word.split()}
    allpairs={frozenset(p) for p in combinations(set().union(*E),2)}
    other=allpairs-E.keys()
    cases={frozenset(),frozenset(other)}
    for pair in other:
        cases.update((frozenset([pair]),frozenset(other-{pair})))
    counts,tests=census(E)
    rho=sum(comb(h+1,2) for h in E.values())
    seen=0
    for Z in cases:
        rows={key:n for key,n in counts.items() if not Z&key[3]}
        estimate=prediction(E,Z)
        if not rows:
            assert estimate is None, "predicted relations in an empty quotient census"
            continue
        d=min(key[0] for key in rows)
        assert estimate is not None, "admissible dependence classified as impossible"
        assert estimate[0]==d, "leading defect disagrees with the quotient census"
        best=-10**9
        coeff=0
        for (i,r,S,forced,diff),n in rows.items():
            if i!=d: continue
            assert diff==0, "incident wedge redundancy has the wrong dimension"
            assert n*2==prod(3**E[e]-1 for e in S), "kernel count or scalar normalization failed"
            power=sum(E[e] for e in S)-1-rho
            if power>best:
                best,coeff=power,1
            elif power==best:
                coeff+=1
            seen+=1
        assert estimate[1]==best, "wrong residual power for leading kernels"
        assert estimate[2]==coeff, "wrong multiplicity of maximum supports"
        test_boundary(E,Z,rows,estimate,rho)
    return tests,len(cases),seen


def kernels():
    # Includes every simple graph with 2 to 4 edges up to isomorphism
    # without isolated vertices, plus longer paths, cycles and labels.
    words=[
        "01 02","01 23",
        "01 02 12","01 12 23","01 02 03","01 02 34","01 23 45",
        "01 12 23 30","01 12 20 23","01 12 20 34",
        "01 02 03 04","01 02 03 34","01 12 23 34",
        "01 02 03 45","01 12 23 45","01 12 34 45",
        "01 02 34 56","01 23 45 67",
        "01 12 23 34 45","01 12 23 34 40","01 12 23 30 45",
        "01 02 03 04 05","01 02 343","012 02 03 12",
        "012 022 12","01 122 232","012 232 45",
        "01 02 03 12 13 23","012 022 122"
    ]
    t,c,n=map(sum,zip(*(fixture(word) for word in words)))
    print(len(words),"graphs",t,"relation spaces",c,"constraint patterns",n,"leading groups")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    stars()
    triangles()
    kernels()
