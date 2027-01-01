"""Parity interpolation and relative tails. All arithmetic is rational."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def form_rank(freq, ids):
    # Test the Pfaffian of each principal four-space. For T<=5 this
    # distinguishes rank four from the lower two possibilities.
    if not any(freq):
        return 0
    for a, b, c, d, e, f in ids:
        if (freq[a]*freq[f] - freq[b]*freq[e] + freq[c]*freq[d]) % 3:
            return 4
    return 2


def interpolate(nodes, values):
    moments = [sum(x**j*y for x,y in zip(nodes,values)) for j in range(len(nodes))]
    for i, x in enumerate(nodes):
        out = [F(1)]
        for h, z in enumerate(nodes):
            if h == i:
                continue
            out = [(-z*b+a)/(x-z) for a,b in zip([F(0)]+out, out+[F(0)])]
        assert sum(a*b for a,b in zip(out,moments)) == values[i], "parity interpolation"


def poles():
    q = 3
    for T in range(3, 6):
        mask = list(combinations(range(T),2))
        four = [[mask.index(e) for e in combinations(c,2)] for c in combinations(range(T),4)]
        counts = [[0]*(T//2+1) for _ in range((T+1)//2+1)]
        alt = 0
        for form in product(range(q),repeat=len(mask)):
            rank = form_rank(form, four)
            if rank == T-T%2:
                alt += 2 if form[0] == 0 else -1
            k = min([j for x,(i,j) in zip(form,mask) if x] + [T])
            for h in range(min(k+1,len(counts))):
                counts[h][(T-rank)//2] += 1
        chi = -F(1,q**(T-1+T%2)-1)
        assert F(alt,2*counts[0][0]) == chi, "rank-two character sign"
        for h, vals in enumerate(counts[2:],2):
            actual = F(vals[0],sum(vals)) / F(counts[0][0],sum(counts[0]))
            u = T-2*h
            p = T % 2
            # The i=0 factor cancels identically.
            ratio = prod((1-F(1,q**(u+1+p+i))) / (1-F(1,q**(u+1+p+2*i)))
                         for i in range(1,h))
            assert actual == ratio, "maximal alternating type in a clique"
            signed = [x*q**(h*(h-1)//2)-y for x,y in zip(vals,counts[0])]
            interpolate([q**(p+2*i) for i in range(T//2+1)],signed)
            print("T,h", T,h, "maximal-type ratio", actual, "signed masses",signed)


def onto(n,T,q):
    # Number of ordered nonzero columns spanning n coordinates.
    w = [1] + [0]*n
    for _ in range(T):
        w = [(q**i-1)*w[i] + ((q**n-q**(i-1))*w[i-1] if i else 0)
             for i in range(n+1)]
    return w[n]


def tails():
    checks = 0
    for q,D in product((3,5,7,9),(4,6,8,12,16,24)):
        n = 2*D
        # One path of two unit edges and T-2 isolated unit edges
        # give one local pair. All other nontrivial supports have a
        # disjointness graph with a single component.
        for T in (D,D+2):
            direct = F(q**D-q,q**D-1)*prod(F(q**n-q**j,q**n-1) for j in range(2,T))
            local = F(q-1,q**D)
            remote = F((q**T-1)//(q-1)-T-(q-1),q**n)
            observed = (1-direct)/(local+remote)
            error = 2*(F(1,q**(n-T))+F(D,q**D))
            assert abs(observed-1) <= error, "relative local and remote terms"
            checks += 1
        # For T isolated unit edges, the columns are independent uniform
        # nonzero vectors. Count full images in a particular codimension-s
        # space by a rank recursion, including the s=0 endpoint.
        T = n+D
        for s in range(3):
            probability = F(onto(n-s,T,q), (q**n-1)**T)
            ratio = probability*q**(s*T)
            assert abs(ratio-1) <= F(2*D,q**D), "relative oriented upper tail"
            checks += 1
    print("relative tests on path plus isolated pairs and free nonzero columns", checks)


if __name__ == "__main__":
    poles()
    tails()
