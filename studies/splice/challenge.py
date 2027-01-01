"""Graph-based reconnection tests, using no orbit or spectral code."""
from collections import Counter

ROTATE = 0
CUTOFF = 2


def trial(a,b,m):
    rings = [list(range(a)),list(range(a,a+b))]
    vertices = list(range(a+b))
    base = {}
    for ring in rings:
        for u,v in zip(ring,ring[1:]+ring[:1]):
            base[u] = v

    def joined(t):
        s = base.copy()
        u,v = (ring[t-1] for ring in rings)
        s[u],s[v] = s[v],s[u]
        return s
    first,second = joined(0),joined(m)
    swap = {i:i for i in vertices}
    for k in range(m):
        u,v = rings[0][k],rings[1][(k+ROTATE)%m]
        swap[u],swap[v] = v,u
    assert all(swap[first[swap[u]]] == second[u] for u in vertices), "one seam"
    double = {u:swap[base[swap[u]]] for u in vertices}

    def words(succ, span, retained):
        out = Counter()
        for x in vertices:
            if not retained(x):
                continue
            st=[x]
            for _ in range(span):
                st.append(succ[st[-1]])
            out[tuple(st)] += 1
        return out
    small=0
    for r in range((a+b+1)//2):
        keep = lambda u: 2*r < (a if u<a else b)
        all_kept = lambda u: CUTOFF*r < a+b
        h = words(base,r,keep)
        x,y = words(first,r,all_kept),words(second,r,all_kept)
        d = words(double,r,lambda u:keep(swap[u]))
        assert sum(x.values())==a+b, "joined circumference"

# A path of r edges records every possible ordered subpattern
        # of sites. Additivity for paths implies it for all subpatterns.
        if r<m:
            assert d+h==x+y, "double seam"
            small+=1
        for source in (x,y,d):
            changed = (source-h)+(h-source)
            assert sum(changed.values())<=8*r, "long span incidence"
    return small


if __name__=='__main__':
    cases=low=0
    for a in range(8,20):
        for b in (a,a+1,a+9,4*a+1):
            for m in range(2,a//4+1):
                low+=trial(a,b,m)
                cases+=1
    print("cycle pairs with specified cuts",cases,"short-span equalities",low)
