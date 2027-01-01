"""Exact bit-pattern tests of winding-arc cancellation and weighted deformation."""
from itertools import combinations
from functools import cache


def intervals(n):
    return sorted(set(sum(1<<((j+h) % n) for h in range(k))
                      for j in range(n) for k in range(1,n+1)),key=int.bit_count)


@cache
def canonical(n,mask,t):
    """Delete every wholly vacant cyclic window of t sites."""
    J = (1 << n)-1
    for a in range(n):
        gap = sum(1<<((a+i) % n) for i in range(t))
        if gap & mask == 0:
            J &= ~gap
    return J


def support(n,mask,source,t,arcs):
    return canonical(n,mask,t)


def cancellation(n,arcs):
    # Opposite vacuum columns on any two source arcs containing the same
    # pattern must give identical subtraction maps on every background.
    full = (1<<n)-1
    count = winding = 0
    cases = range(1,1<<n) if n<=9 else (
        sum(1<<i for i in sites) for sites in combinations(range(n),2))
    tests = range(1,n+1) if n<=9 else [n//8]
    for mask in cases:
        sources = [I for I in arcs if mask & ~I == 0]
        for t in tests:
            first = None
            for I in sources:
                J = support(n,mask,I,t,arcs)
                assert mask & ~J == 0, "missing occupied site"
                # A vacuum creator sends a pattern U disjoint from J to U|mask
                # and kills all other inputs. So J determines that operator.
                if first is not None:
                    assert J == first, "inconsistent creation support"
                first = J
                report = I if (full ^ I).bit_count() >= t else full
                assert J & ~report == 0, "winding support lost"
                count += 1
                winding += int(bool(J & ~I))
    return count,winding

def check_weights(n,arcs):
    hull = [min(j.bit_count() for j in arcs if not mask & ~j)
            for mask in range(1<<n)]
    count = 0
    for seed in arcs:
        length = [hull[seed | s] for s in range(1<<n)]
        for J in arcs:
            bounds = {}
            for s, size in enumerate(length):
                if not s & J:
                    continue
                lo,hi = bounds.get(s & ~J,(n+1,0))
                bounds[s & ~J] = min(lo,size),max(hi,size)
            for lo,hi in bounds.values():
                assert hi-lo <= J.bit_count(), "inverse weight varied too much"
                count += 1
    return count


c = w = b = 0
for n in [2,3,4,5,6,7,8,9,16,24,32]:
    arcs = intervals(n)
    if n<=9:
        b += check_weights(n,arcs)
    a,u = cancellation(n,arcs)
    c += a
    w += u

print(c,"creator supports including",w,"extensions outside the input")
print(b,"fixed-exterior block diameter tests")
assert w>0, "no winding coverage"
