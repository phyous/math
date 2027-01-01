"""Finite checks of a path geometry, a lattice optimum and signed shortcuts.

Python 3.10 or later, standard library. All assertions use integers.
"""
from itertools import pairwise, product
from math import isqrt


def add(x, y):
    return tuple(a+b for a,b in zip(x,y))


def sub(x, y):
    return tuple(a-b for a,b in zip(x,y))


def mul(c, x):
    return tuple(c*a for a in x)


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def square(x):
    return dot(x,x)


def snake(d, n):
    if d == 1:
        return [(i,) for i in range(n+1)]
    previous = snake(d-1, n)
    return [x+(i,) for i in range(n+1) for x in
            (previous if i%2 == 0 else reversed(previous))]


def geometry(d, last):
    # Coordinates in units of one eighth of the last grid pitch.
    scale = 8 << (last*last + last)
    start = (0,)*d
    raw = [start]
    for k in range(1, last+1):
        pitch = scale >> (k*k+k)
        raw.extend(add(start, mul(pitch,v)) for v in snake(d, 1 << (k*k))[1:])
        if k < last:
            while pitch >= scale >> ((k+1)**2 + k+1):
                raw.append(add(raw[-1],(pitch,)+(0,)*(d-1)))
                pitch //= 2
            start = raw[-1]
    out = [raw[0]]
    for a,b in pairwise(raw):
        step = tuple(x//8 for x in sub(b,a))
        assert mul(8,step) == sub(b,a)
        if len(out)>1 and dot(step,sub(out[-1],out[-2])) == 0:
            out.pop()
        out.extend(add(a,mul(i,step)) for i in range(1,9))
    return out


def spacing(d,last):
    x = geometry(d,last)
    old = None
    checks = 0
    for n in range(1,len(x)):
        y = x[n]
        step = sub(y,x[n-1])
        h = max(map(abs,step))
        h2 = square(step)
        assert h*h <= h2 <= 2*h*h
        if old is not None:
            p = max(map(abs, old))
            assert h <= p <= 2*h
            assert dot(step,old)>0 and 2*dot(step,old)**2 >= h2*square(old)
        old = step
        # Compare to *all* older segments, including the far boxes.
        limit = h2+h*h
        for j in range(n-2):
            a, b = x[j], x[j+1]
            checks += 1
            # Early rejection by a single coordinate, keeping exact arithmetic.
            if any((y[i]-a[i])*(y[i]-b[i]) > 0 and
                   min(abs(y[i]-a[i]),abs(y[i]-b[i])) >= 2*h for i in range(d)):
                continue
            v, w = sub(b,a), sub(y,a)
            t = dot(v,w)
            length = square(v)
            if t <= 0:
                assert square(w) >= limit
            elif t >= length:
                assert square(sub(y,b)) >= limit
            else:
                assert square(w)*length-t*t >= length*limit
    return len(x)-1, checks


POINTS = [(0,0), (5,0), (9,3), (12,7), (12,12), (9,16), (5,19), (0,19)]
B = 16
N = len(POINTS)-1
TAIL = [B**(2*k) for k in reversed(range(N))]
MASS = [a-b for a,b in pairwise(TAIL + [0])]
Q = 10**5


def signed():
    count = reversed_cases = 0
    for start in range(N):
        for stop in range(start+1,N+1):
            dsq = square(sub(POINTS[start],POINTS[stop]))
            old = TAIL[start:stop]
            for scale, multiplier in product(range(2*N), (1,2,7,13)):
                amount = multiplier*B**scale
                # Round alternative costs DOWN. All original lengths are 5.
                lhs = sum(5*Q*isqrt(z) - 5*isqrt(Q*Q*abs(z-amount)) for z in old)
                assert lhs <= isqrt(Q*Q*amount*dsq)
                count += 1
                reversed_cases += (min(old)<amount<max(old))
    return count, reversed_cases

def lattice():
    # For each subset and each possible incoming vertex p, minimize
    # over the first split vertex q and both subtrees recursively.
    # Rounding every edge cost downward certifies a lower bound.
    grid = list(product(range(13),range(20)))
    size = len(grid)
    dist = [[square(sub(y,x)) for y in grid] for x in grid]
    distances = sorted({s for row in dist for s in row})
    full = (1<<N)-1
    best = {}
    wrong = {}
    inf = 10**40
    options = 0
    for mask in range(1,full+1):
        first = mask & -mask
        mass = sum(m for i,m in enumerate(MASS) if mask & (1<<i))
        weight = {s:isqrt(Q*Q*mass*s) for s in distances}
        if first == mask:
            endpoint = grid.index(POINTS[mask.bit_length()])
            best[mask] = [weight[s] for s in dist[endpoint]]
            continue
        suffix = mask+first==full+1
        good = [inf]*size
        bad = [inf]*size
        t = (mask-1)&mask
        while t:
            if t & first:
                left,right = t,mask^t
                options += size
                for i in range(size):
                    val = best[left][i]+best[right][i]
                    good[i] = min(good[i],val)
                    if suffix and left != first:
                        bad[i] = min(bad[i],val)
                    elif suffix and right in wrong:
                        bad[i] = min(bad[i],best[left][i]+wrong[right][i])
            t = (t-1)&mask
        best[mask] = [min(v+weight[s] for v,s in zip(good,row)) for row in dist]
        if suffix and mask.bit_count() >= 3:
            wrong[mask] = [min(v+weight[s] for v,s in zip(bad,row)) for row in dist]
    root = grid.index(POINTS[0])
    chain = 5*sum(isqrt(m) for m in TAIL)
    assert best[full][root] == Q*chain
    bad_lower = wrong[full][root]
    assert bad_lower > Q*chain
    return options, chain, bad_lower/Q


if __name__ == "__main__":
    for d,k in ((2,2),(3,1),(4,1)):
        print("dimension, boxes, steps, distances", d,k,*spacing(d,k))
    print("lattice splits, optimum, noncomb lower bound", *lattice())
    print("signed shortcuts, partial reversals", *signed())
