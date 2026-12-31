"""Finite tests of dispatch, tail balancing and two independent join arguments.

Standard library only. All assertions use integers or fractions. Small parameters
exercise the local identities without trying to run the existence algorithm at
the very large sufficient constants in the proof.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations_with_replacement
from math import ceil, floor
from random import Random


@lru_cache(None)
def cycle(weights):
    """Earliest deadline construction. A period has sum(weights) positions."""
    den = sum(weights)
    state = [0]*len(weights)
    rows = [tuple(state)]
    for pos in range(1, den+1):
        _, i = min((ceil(Q((state[i]+1)*den, w)), i)
                   for i, w in enumerate(weights) if state[i]*den//w < pos)
        state[i] += 1
        assert all(abs(n*den-pos*w) < den for n,w in zip(state, weights))
        rows.append(tuple(state))
    assert rows[-1] == weights
    return rows


def seats(weights, n):
    k, r = divmod(n, sum(weights))
    return tuple(k*w+extra for w,extra in zip(weights, cycle(weights)[r]))


def distance(a, b, ps):
    return sum(p*abs(x-y) for p,x,y in zip(ps, a, b))


def tail(speed, base, ps, count, rounds):
    """The final discrete assignment and every refusal table, gamma = 1/8."""
    weights = tuple(7*s for s in speed) + (sum(speed),)
    zero = (0,)*len(ps)
    trace = [zero]
    for stage in range(rounds):
        offers = [seats(weights, n+r) for n,r in zip(count, trace[-1])]
        remaining = list(base)
        accepting = [False]*len(speed)
        accepted = []
        refused = []
        for p, allocations in zip(ps, offers):
            take = []
            reject = 0
            for i, n in enumerate(allocations[:-1]):
                k = 0 if accepting[i] else min(n, remaining[i]//p)
                if k < n:
                    accepting[i] = True
                remaining[i] -= k*p
                reject += k
                take.append(n-k)
                assert remaining[i] >= 0
            accepted.append(take)
            refused.append(reject)
        trace.append(tuple(refused))
        assert sum(p*r for p,r in zip(ps, refused)) <= sum(base)

    missing = []
    for row, demand in zip(accepted, count):
        excess = max(0, sum(row)-demand)
        for i in range(len(speed)):
            cut = min(row[i], excess)
            row[i] -= cut
            excess -= cut
        missing.append(demand-sum(row))
        extra = seats(speed, missing[-1])
        for i, value in enumerate(extra):
            row[i] += value
        assert sum(row) == demand
    short = sum(x*p for x,p in zip(missing, ps))
    dummy = sum(p*row[-1] for p,row in zip(ps, offers))
    assert short <= dummy + distance(trace[-1], trace[-2], ps)
    load = [Q(a+sum(p*row[i] for p,row in zip(ps, accepted)), speed[i])
            for i,a in enumerate(base)]
    volume = sum(p*x for p,x in zip(ps, count))
    center = Q(sum(base)+volume, sum(speed))
    lower = max([center] + [Q(a,s) for a,s in zip(base, speed)])
    packet = Q(sum(ps)+max(ps), min(speed))
    assert max(load) <= lower + Q(short, sum(speed)) + 2*packet
    return trace, accepted, max(load)/lower


def curve(speed, base, ps, count, rounds):
    """Divisible calculation by scalar iteration at each prefix."""
    xs = [0]
    for p,n in zip(ps, count):
        xs.append(xs[-1]+p*n)
    hist = []
    shares = [Q(7*s, 8*sum(speed)) for s in speed]
    f = [Q(0)]*len(xs)
    for stage in range(rounds):
        old = f
        f = [sum(min(a, share*(t+v)) for a,share in zip(base, shares))
             for t,v in zip(xs, old)]
        slopes = [(f[j+1]-f[j])/(xs[j+1]-xs[j]) for j in range(len(ps))
                  if xs[j+1] != xs[j]]
        assert slopes == sorted(slopes, reverse=True)
        assert all(0 <= u <= 8 for u in slopes)
        assert max(abs(u-v) for u,v in zip(f,old)) <= Q(7,8)**stage * sum(base)
        hist.append(tuple((u-v)/p for u,v,p in zip(f[1:], f, ps)))
    variation = distance(hist[-1], hist[-2], ps)
    for n in [1, 3, 8, 16, 32, 64, 128, 256]:
        bound = 2*n*Q(7,8)**(rounds-1)*sum(base) + Q(32*xs[-1],n)
        assert variation <= bound
    return hist


def check_tail():
    for k in range(2,5):
        for speed in product(range(1,6),repeat=k):
            cycle(speed)
    ps = (8,6,4,3,2,1)
    rng = Random(1594)
    tests = 0
    changes = 0
    for trial in range(96):
        speed = rng.choice([(1,1),(1,2,7),(1,6,6,9),(300,1,2)])
        base = tuple(8*rng.randrange(0,250) for _ in speed)
        count = tuple(rng.randrange(0,100) for _ in ps)
        trace, board, _ = tail(speed,base,ps,count,16)
        divisible = curve(speed,base,ps,count,16)
        error = 0
        for actual,ideal in zip(trace[1:],divisible):
            error = 2*error + len(speed)*(2*sum(ps)+max(ps))
            assert distance(actual,ideal,ps) <= error
        for j,p in enumerate(ps):
            other = tuple(n+int(i==j) for i,n in enumerate(count))
            alt, altboard, _ = tail(speed,base,ps,other,16)
            for prev,new in zip(trace,alt):
                assert prev[:j] == new[:j]
            for i in range(j):
                assert board[i] == altboard[i]
            for r in range(1,len(trace)):
                offers = distance(trace[r-1],alt[r-1],ps) + p
                assert distance(trace[r],alt[r],ps) <= 3*offers
            tests += 1
            changes += board[j+1:] != altboard[j+1:]
    assert changes > 0
    print("Tail insertions with all refusal rounds checked",tests,
          "affecting smaller assignments",changes)
    # An explicit fixed-ratio scale test, including genuinely tiny extra jobs.
    ratios = []
    for t in (1,4,16,64,256,1024):
        speed = (2,5,9,19)
        base = tuple(t*n for n in (192,0,520,1600))
        count = tuple(t*n for n in (24,83,75,11,107,129))
        trace, board, ratio = tail(speed, base, ps, count, 100)
        curve(speed,base,ps,count,100)
        ratios.append(round(float(ratio),6))
    print("Load / max(average, prescribed peak) at six scales",ratios)


def capacity_key(times, placement):
    return tuple(sorted(times,reverse=True)),placement


def pairtest(speed, baseline, jobs):
    """Small pair model with D=4, C0=4, J=16, K=2, tau=1/8.

    Enumerate placements and the exact optimum independently. Last machine
    is the pool. Ratios here test the miniature example, not the theorem.
    """
    m = len(speed)
    band = {p:next(w for w in (4,16,64,256) if p < w) for p in jobs}
    def work(rows):
        return [sum(p for p,i in rows if i==j) for j in range(m)]
    def counts(rows):
        return tuple(sum(t==i and p==q for p,t in rows)
                     for q in sorted(set(jobs)) for i in range(m))
    @lru_cache(None)
    def solve(t):
        loc = [p for p in jobs if t <= 16*p and p < 4*t]
        fixed = [(p,m-1) for p in jobs if p >= 4*t]
        h = Q(t,32)
        a = baseline+sum(p for p,i in fixed)
        reduced = min(16*t*speed[-1], max(0,a-Q(speed[-1]*t,8)))//h * h
        best = None
        for order in product(range(m),repeat=len(loc)):
            rows = list(zip(loc,order))
            val = work(rows)
            if any(v>16*t*s for v,s in zip(val[:-1],speed[:-1])):
                continue
            if not all(all(x<=2*w*s for x,s in zip(work([(p,i) for p,i in rows
                                                       if band[p]==w]),speed))
                       for w in [t,t//4]):
                continue
            val[-1] += reduced
            key = capacity_key([Q(v,s) for v,s in zip(val,speed)], order)
            if best is None or key<best[0]:
                best=(key, rows+fixed)
        assert best is not None
        return best[1]

    assignment = []
    conflicts = 0
    repaired = 0
    for t in sorted(set(band.values()),reverse=True):
        upper, lower = solve(4*t), solve(t)
        x,y = [[(p,i) for p,i in rows if band[p]==t] for rows in (upper,lower)]
        old,new = [work([(p,i) for p,i in rows if p>=t]) for rows in (upper,lower)]
        caps = [min(2*t*s,max(a+u,b+v)-a)
                for s,a,b,u,v in zip(speed, old,new,work(x),work(y))]
        assert all(z<=c for z,c in zip(work(x),caps))
        conflicts += old!=new
        sizes = [p for p in jobs if band[p]==t]
        best = None
        target = counts(y)
        for order in product(range(m),repeat=len(sizes)):
            rows = list(zip(sizes,order))
            if any(z>c for z,c in zip(work(rows),caps)):
                continue
            key = (sum(abs(a-b) for a,b in zip(counts(rows),target)),order)
            if best is None or key<best[0]:
                best=(key,rows)
        assert best is not None
        if old==new:
            assert best[0][0]==0
        repaired += best[0][0]>0
        assignment.extend(best[1])
    def time(rows):
        val=work(rows)
        val[-1]+=baseline
        return max(Q(a,s) for a,s in zip(val,speed))
    opt=min(time(list(zip(jobs,o))) for o in product(range(m),repeat=len(jobs)))
    assert sorted(p for p,i in assignment)==list(jobs)
    ratio=time(assignment)/opt
    assert ratio >= 1
    return conflicts,repaired,ratio


def check_pairs():
    number = conflicts = repairs = 0
    worst = Q(1)
    for speed in [(1,1,1),(1,3,4),(1,2,13),(1,4,31)]:
        for jobs in combinations_with_replacement((1,3,4,8,16,32),5):
            for a in (0,32):
                c,r,w = pairtest(speed,a,jobs)
                number+=1
                conflicts+=c
                repairs+=r
                worst=max(worst,w)
    print("Small pair instances",number,"preceding conflicts",conflicts,
          "forced changes to target",repairs,"largest observed ratio",worst)
    assert conflicts and repairs


def nullvector(columns):
    """Exact column elimination. None means a vertex of the support face."""
    pivots={}
    for j,column in enumerate(columns):
        vec=list(map(Q,column))
        coeff=[Q(j==l) for l in range(len(columns))]
        for i in range(len(vec)):
            if not vec[i]:
                continue
            if i in pivots:
                v,c=pivots[i]
                a=vec[i]
                vec=[x-a*y for x,y in zip(vec,v)]
                coeff=[x-a*y for x,y in zip(coeff,c)]
            else:
                pivots[i]=([x/vec[i] for x in vec],[x/vec[i] for x in coeff])
                break
        else:
            return coeff
    return None


def gradual(rng):
    m=rng.randint(4,9)
    labels=[6,4,3]
    k=len(labels)+1
    left=[[rng.randrange(7) for p in labels] for _ in range(m)]
    right=[[0]*len(labels) for _ in range(m)]
    for j,p in enumerate(labels):
        for _ in range(sum(row[j] for row in left)):
            right[rng.randrange(m)][j]+=1
    prev=[8*rng.randrange(5) for i in range(m)]
    def load(row):
        return sum(p*n for p,n in zip(labels,row))
    cap=[max(a+load(x),load(y)) for a,x,y in zip(prev,left,right)]
    z=[sum(prev)+sum(load(x[:r]) for x in left) for r in range(k)]
    hull=[]
    for i,(a,x,y) in enumerate(zip(prev,left,right)):
        for r in range(k):
            budget=cap[i]-a-load(x[:r])
            row=x[:r]
            failed=False
            for j in range(r,len(labels)):
                n=0 if failed else min(y[j],budget//labels[j])
                if n<y[j]:
                    failed=True
                row.append(n)
                budget-=n*labels[j]
            assert a+load(row)<=cap[i]
            excess=max(0,a+load(row)-load(y))
            hull.append([Q(1,k), [int(i==l) for l in range(m)]+row+[excess]])
    def sums():
        return tuple(sum(weight*col[j] for weight,col in hull)
                     for j in range(m+k))
    original=sums()
    while True:
        move=nullvector([c for w,c in hull])
        if move is None:
            break
        scale=min(w/v for (w,c),v in zip(hull,move) if v>0)
        hull=[[w-v*scale,c] for (w,c),v in zip(hull,move) if w-v*scale]
    assert sums()==original
    chosen=[]
    mixing=0
    for i in range(m):
        parts=[(w,c) for w,c in hull if c[i]]
        mixing += len(parts)>1
        row=[floor(sum(w*c[m+j] for w,c in parts)) for j in range(k-1)]
        assert prev[i]+load(row)<=cap[i]
        chosen.append(row)
    assert mixing<=k
    excess=sum(max(0,a+load(c)-load(y)) for a,c,y in zip(prev,chosen,right))
    assert k*excess <= k*original[-1] <= sum(z)
    loss=0
    for j,p in enumerate(labels):
        got=sum(c[j] for c in chosen)
        cnt=sum(x[j] for x in left)
        assert got<=original[m+j]<=cnt
        assert (cnt-original[m+j])*p*k<=2*sum(z[:j+1])
        loss+=(original[m+j]-got)*p
    assert loss<=k*(k-1)*max(labels)
    return mixing,loss


def check_gradual():
    rng=Random(387)
    runs=[gradual(rng) for _ in range(48)]
    print("Gradual joins",len(runs),"machines rounded",
          sum(m for m,w in runs),"positive work losses",
          sum(w>0 for m,w in runs))
    assert any(w>0 for m,w in runs)
    assert any(m>1 for m,w in runs)


def example():
    speed=(1,3,8,32)
    base=(0,8,0,64000)
    ps=(8,6,4,3,2,1)
    count=(800,1100,750,780,513,102)
    for k in (1,2,3,4,5,6,7,8,10,12,16,24):
        trace,board,ratio=tail(speed,base,ps,count,k)
        print("Refusal round, change in work, percent above baseline",
              k,distance(trace[-1],trace[-2],ps),float(100*(ratio-1)))


if __name__ == '__main__':
    check_tail()
    check_pairs()
    check_gradual()
    example()
