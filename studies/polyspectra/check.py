"""Exact small experiments on random zero-sum Fourier products.
Only integer row operations and Python's standard library are used.
"""
from itertools import combinations,product
from math import gcd,prod
from random import Random


def entry(n,q,rng):
    u=[rng.randrange(n) for _ in range(q-1)]
    return (*u,-sum(u)%n)


def matrix(n,tuples):
    return [[u.count(i) for i in range(n)] for u in tuples]


def index(n,tuples):
    # Integer elimination using swaps and integer row subtraction.
    return rowindex(n,matrix(n,tuples))


def rowindex(n,a):
    if len(a)<n:
        return 0
    pivots=[]
    for k in range(n):
        for j in range(k+1,len(a)):
            while a[j][k]:
                c=a[k][k]//a[j][k]
                a[k],a[j]=a[j],[x-c*y for x,y in zip(a[k],a[j])]
        if not a[k][k]:
            return 0
        pivots.append(abs(a[k][k]))
    return prod(pivots)


def det(a):
    if len(a)==1:
        return a[0][0]
    return sum(v*(-1)**j*det([r[:j]+r[j+1:] for r in a[1:]])
               for j,v in enumerate(a[0]) if v)


def test_small():
    # Independent verification against gcds of full minors.
    for n,q in ((3,3),(4,3),(5,3),(3,4),(4,4)):
        allrows=sorted(set(tuple(sorted((*v,-sum(v)%n))) for v in product(range(n),repeat=q-1)))
        assert index(n,allrows)==n*q
        k=0
        for rows in combinations(allrows,min(len(allrows),n+1)):
            total=gcd(*(det(matrix(n,U)) for U in combinations(rows,n)))
            assert total==index(n,rows)
            k+=1
        print(n,q,k,"minor-gcd controls")
    rng=Random(7001)
    for _ in range(1000):
        rows=[entry(7,3,rng) for _ in range(7)]
        d=index(7,rows)
        if d>21:
            assert d%21==0 and all(any(i in r for r in rows) for i in range(7))
            assert abs(det(matrix(7,rows)))==d
            print("finite exception, index",d,"vs 21",rows)
            break
    else:
        raise AssertionError("no full-rank exception found")


def coverage(n,q,trials):
    rng=Random(40000+n+q)
    success=0
    for _ in range(trials):
        hit=set()
        tuples=[]
        while len(hit)<n:
            u=entry(n,q,rng)
            hit.update(u)
            tuples.append(u)
        d=index(n,tuples)
        assert d%(q*n)==0
        success+=d==q*n
    print("complex n",n,"order",q,"recoverable at coverage",success,"/",trials)
    return success


def deletion(n,q,trials):
    rng=Random(5208+n+q)
    success=0
    for _ in range(trials):
        counts=[0]*n
        tuples=[]
        while min(counts)<2:
            u=entry(n,q,rng)
            for j in set(u):
                counts[j]+=1
            tuples.append(u)
        success+=all(index(n,tuples[:i]+tuples[i+1:])==q*n for i in range(len(tuples)))
    print("one erasure, n",n,"order",q,"recoverable at double coverage",success,"/",trials)
    return success


def realcoverage(n,q,trials):
    rng=Random(100*n+q)
    d=n//2+1
    success=0
    for _ in range(trials):
        hit=set()
        amp=[]
        angle=[]
        for i in range(d):
            if 2*i%n==0:
                angle.append([2*(j==i) for j in range(d)])
        while len(hit)<d:
            u=entry(n,q,rng)
            a=[0]*d
            b=[0]*d
            for i in u:
                k=min(i,n-i)
                hit.add(k)
                a[k]+=1
                b[k]+=1 if k==i else -1
            amp.append(a)
            angle.append(b)
        p=rowindex(d,angle)
        assert p%(n*gcd(q,2))==0
        success+=p==n*gcd(q,2) and rowindex(d,amp)>0
    print("real n",n,"order",q,"recoverable at conjugate coverage",success,"/",trials)
    return success


if __name__=="__main__":
    test_small()
    for n in (12,24,48,96):
        assert 0<coverage(n,3,40)<=40
    assert 0<coverage(48,4,40)<=40
    assert 0<deletion(18,3,8)<=8
    for n,q in [(47,3),(48,4),(96,3)]:
        assert 0<realcoverage(n,q,40)<=40
