"""Exact finite tests. Use Python 3.10 or later. No network or packages."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, prod

CAP = 32
SIZES = (1, 5, 8, 9, 15, 17)


def band(x):
    return 1 << ((x-1).bit_length())


def forecast(sample, a, b):
    counts = {}
    result = []
    for x in sorted(sample, reverse=True):
        c = band(x)
        j = counts.get(c, 0)
        result.extend([x]*(((j+1)*a)//b-(j*a)//b))
        counts[c] = j+1
    return tuple(result)


@lru_cache(None)
def optimal(items):
    # Enumerate insertions into every existing or new bin.
    if not items:
        return ()
    head, *rest = items
    candidates = []

    def pack(xs, bins):
        if not xs:
            candidates.append(tuple(tuple(b) for b in bins))
            return
        value, *tail = xs
        for i in range(len(bins)):
            if sum(bins[i])+value <= CAP:
                pack(tail, bins[:i]+[bins[i]+[value]]+bins[i+1:])
        pack(tail, bins+[[value]])

    pack(rest, [[head]])
    return min(candidates, key=len)


def run_sample(sample, true):
    f = forecast(sample, len(true), len(sample))
    actual = tuple(sorted(sample+true))
    predicted = tuple(sorted(sample+f))
    target_bins = optimal(predicted)
    slots = sorted(f)
    overflow = []
    replaced = {}
    for x in true:
        slot = next((v for v in slots if v >= x and band(v)==band(x)), None)
        if slot is None:
            overflow.append(x)
        else:
            slots.remove(slot)
            replaced.setdefault(slot, []).append(x)
    locked = list(sample)
    replay = []
    for b in target_bins:
        used = []
        for slot in b:
            if slot in locked:
                locked.remove(slot)
                used.append(slot)
            elif replaced.get(slot):
                used.append(replaced[slot].pop())
        assert sum(used) <= CAP
        replay.extend(used)
    assert tuple(sorted(replay+overflow)) == actual
    assert not locked
    spill_bins = []
    for x in overflow:
        if not spill_bins or spill_bins[-1]+x > CAP:
            spill_bins.append(0)
        spill_bins[-1] += x
    delta = 0
    for w in {band(s) for s in SIZES}:
        diff = [0]
        for x in SIZES:
            if band(x)==w:
                diff.append(sum(x<=u<=w for u in true)-sum(x<=v<=w for v in f))
        assert sum(band(u)==w for u in overflow) == max(diff)
        delta += w*max(map(abs, diff))
    assert sum(overflow) <= delta
    regret = len(target_bins)+len(spill_bins)-len(optimal(actual))
    assert 0 <= CAP*regret <= 4*delta+2*CAP
    return regret


def all_samples():
    cases = worst = 0
    for n in range(2, 7):
        for k in range(1, n):
            for sample in combinations_with_replacement(SIZES, k):
                for true in product(SIZES, repeat=n-k):
                    worst = max(worst, run_sample(sample, true))
                    cases += 1
    print("Sample/stream instances:", cases, "maximum charged excess:", worst)

@lru_cache(None)
def time_error(order):
    # Supremum in (16), multiplied by len(order). One-sided limits below
    # each grid point add 1 to the empirical threshold in the indicator.
    ell = len(order)
    ranks = sorted(range(1, ell+1), key=lambda i: order[i-1])
    worst = 0
    for heights in combinations_with_replacement(range(ell+1), ell):
        high = sum(i <= h for i,h in zip(ranks, heights))
        low = sum(i < h for i,h in zip(ranks, heights))
        worst = max(worst, ell*high-sum(heights), sum(heights)-ell*low)
    return worst


def released(sample, order, r):
    m, ell = len(sample), len(order)
    # All three sizes are in one class. Test a possible early stop ell.
    one = forecast(sample, 1, r)
    slots = [(k*m//r+1, v) for k in range(r) for v in one]
    greedy = sorted(slots, key=lambda p:p[1])
    lost = 0
    for i,x in enumerate(order, 1):
        chosen = next((p for p in greedy if p[0]<=i and p[1]>=x), None)
        if chosen is None:
            lost += 1
        else:
            greedy.remove(chosen)

    # Independently exhaust Hall deficiencies using actual release times.
    deficit = 0
    for mask in range(1, 1<<ell):
        chosen = [(i,x) for i,x in enumerate(order, 1) if mask>>(i-1)&1]
        def tick(v):
            return max((i for i,x in chosen if x<=v), default=0)
        nbh = sum(any(t<=i and v>=x for i,x in chosen) for t,v in slots)
        assert nbh==sum(t<=tick(v) for t,v in slots)
        assert sum(tick(v) for v in sample)<=m*(nbh+r-1)
        deficit = max(deficit, len(chosen)-nbh)
    assert deficit == lost
    spatial = max(abs(m*sum(u>=x for u in order)-ell*sum(v>=x for v in sample))
                  for x in (9, 11, 14))
    assert lost*m*ell <= spatial*ell + (r-1)*m*ell + time_error(order)*m
    return lost


def all_releases():
    sizes = (9, 11, 14)
    tests = losses = 0
    for m in range(1,6):
        for sample in combinations_with_replacement(sizes,m):
            for ell in range(1,m+1):
                for order in product(sizes,repeat=ell):
                    for r in range(1,m+1):
                        losses += released(sample, order, r)>0
                        tests += 1
    print("Released-slot instances:", tests, "with spills:", losses)

def key_check():
    count = 0
    for n1, n2 in product(range(2,13),repeat=2):
        T = 11*(n1+n2+4)
        a, b = n1//2, n2//2
        vals = (T**3+1,T**3,T**2-1,T**2,T,T+1)
        goal = n1*T**3+a+T+1
        for t in (0, 1):
            counts = (a+t,n1-a-t,b+t,n2-b-t,1,1)
            # All type-count patterns for the first bin. Its complement
            # occupies the second bin automatically when the total fits.
            assert sum(x*y for x,y in zip(counts,vals)) == goal+n2*T**2-b+T
            hits = [p for p in product(*(range(c+1) for c in counts))
                    if sum(x*y for x,y in zip(p,vals)) == goal]
            assert hits == [(a+t,n1-a-t,0,0,t,1-t)]
            count += 1
    print("Exact anchor fills checked:", count)


def compositions(n,k):
    if k==1:
        yield (n,)
        return
    for i in range(n+1):
        for rest in compositions(n-i,k-1):
            yield (i,)+rest


def observations(N,t):
    # M=2, n=2N+4, all but four items drawn without replacement.
    # First coordinate merges the two anchors and two keys since these
    # four labels have identical roles in both observation laws.
    counts = (4,N//2+t,N//2-t,N//2+t,N//2-t)
    mass = {}
    for absent in compositions(4,5):
        if any(x>y for x,y in zip(absent,counts)):
            continue
        key = tuple(y-x for x,y in zip(absent,counts))
        mass[key] = prod(comb(y,x) for x,y in zip(absent,counts))
    assert sum(mass.values()) == comb(2*N+4,4)
    return mass


def ambiguity():
    print("n, sample fraction, expected excess lower bound")
    for power in range(2,10):
        N = 2**power
        n = 2*N+4
        left, right = observations(N,0), observations(N,1)
        common = sum(min(x,right.get(k,0)) for k,x in left.items())
        bound = Fraction(common,2*comb(n,4))
        assert 0 < bound < Fraction(1,2)
        print(n, str(Fraction(n-4,n)), str(bound), round(float(bound),6))


if __name__=="__main__":
    all_samples()
    all_releases()
    key_check()
    ambiguity()
