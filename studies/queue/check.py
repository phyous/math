"""Exact queue comparisons with an independent ordered-subqueue oracle. No dependencies."""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations, product
from random import Random


def indexed(stream):
    return tuple(tuple((v, (i, j)) for j, v in enumerate(batch)) for i, batch in enumerate(stream))


def value(plan):
    return sum(packet[0] for packet in plan)


@lru_cache(maxsize=160000)
def optimum(capacity, packets, prior=()):
    """All ordered retained subqueues, including empty. End at the indicated horizon."""
    if not packets:
        return 0, ()
    candidates = prior + packets[0]
    best = optimum(capacity, packets[1:])
    for k in range(1, min(capacity, len(candidates)) + 1):
        for keep in combinations(candidates, k):
            reward, rest = optimum(capacity, packets[1:], keep[1:])
            best = max(best, (keep[0][0] + reward, (keep[0],) + rest))
    return best


def virtual(cap, stream):
    """Return G and actual marginal values, and an optimal set of credited identities."""
    buf, gain, laws, chosen = (), 0, [], []
    for batch in stream:
        merged = sorted(buf + batch, reverse=True)
        if merged:
            gain += merged[0][0]
            chosen.append(merged[0])
        buf = tuple(merged[1:cap])
        laws.append((gain, tuple(p[0] for p in buf) + (0,) * (cap-1-len(buf))))
    return laws, tuple(chosen)


def possible(cap, h, summary, b, score, unseen):
    """h=None for arbitrarily many future slots."""
    if h is not None and b + len(unseen) > h:
        return False
    c, m = (cap,cap-1) if h is None else (min(cap,h), min(cap-1,h))
    k = min(len(unseen), c-b)
    assert k >= 0
    p = min(m, c-k)
    g, u = summary
    if g + sum(u[:p]) != score:
        return False
    return p == m or u[p] <= sorted(unseen, reverse=True)[k-1][0]


@lru_cache(maxsize=90000)
def phase(c, buf, batch, marks):
    """Incremental admission, without seeing the rest of a batch."""
    for packet in batch:
        buf += (packet,)
        if len(buf) > c:
            j = min(range(len(buf)), key=lambda j: (buf[j][0], buf[j] in marks, j))
            buf = buf[:j] + buf[j+1:]
    return buf


def run(cap, packets, forecast_plan, flush, laws=None):
    if laws is None:
        laws, _ = virtual(cap, packets)
    unseen = set(forecast_plan)
    wanted = {packet[1]: packet[0] for packet in forecast_plan}
    buf, gain, score = (), 0, 0
    switch_backlog = None
    for t, arrivals in enumerate(packets):
        c = cap if flush else min(cap, len(packets)-t)
        work = phase(c, buf, arrivals, forecast_plan)
        if switch_backlog is None:
            passed = True
            b = len(buf)
            for p in arrivals:
                if wanted.get(p[1],p[0]) != p[0]:
                    passed = False
                if p in unseen:
                    score += p[0]
                    b += 1
                    unseen.remove(p)
            h = None if flush else len(packets)-t-1
            if passed and b <= c and possible(cap,h,laws[t], max(0,b-1),score,unseen):
                work = tuple(p for p in work if p in forecast_plan)
                assert len(work) == b and gain + value(work) == score
            else:
                switch_backlog = len(buf)
        gain += work[0][0] if work else 0
        buf = work[1:]
    assert not buf
    return gain, switch_backlog


def verify_pair(B, flush, packets, laws, o, s, plan, V):
    a, b = run(B, packets, plan, flush, laws)
    assert a <= o
    if all(p in s for p in plan) and len(plan)==len(s):
        assert a==o
    assert o <= B*a
    r = 2*B-1 if flush else 2*B
    missed = sum(v for v, identity in s if (v, identity) not in plan)
    assert B * (o-missed) <= r*a
    if b is None:
        assert a == o
    else:
        assert B*o <= r*a + max(B*(B-b)-r,0)*V
    return a


def sweep(B, flush):
    alphabet = ((), (1,), (3,), (1,3), (3,1), (1,1,3), (3,3,3), (3,1,3))
    cases = []
    for core in product(alphabet, repeat=3):
        packets = indexed(core + ((),)*B if flush else core)
        o,s = optimum(B,packets)
        laws, chosen = virtual(B,packets)
        assert value(chosen)==o
        cases.append((packets,laws,o,s))
    worst = (0,1)
    tests = 0
    for packets,laws,o,s in cases:
        for _,_,_,plan in cases:
            a = verify_pair(B, flush, packets, laws, o, s, plan, 3)
            if o*worst[1] > a*worst[0]:
                worst = o,a
            tests += 1
    print('capacity',B,'drained' if flush else 'hard stop',tests,'pairs, worst',worst)
    phase.cache_clear()
    optimum.cache_clear()


def backlog(cap, stream, selected):
    q = 0
    for batch in stream:
        q += sum(p in selected for p in batch)
        if q > cap:
            return None
        q = max(q-1,0)
    return q


def continuations():
    """Check every placement by release slot. FIFO feasibility of a set depends on counts."""
    tests = placements = 0
    alphabet = ((),(1,),(3,),(1,3),(2,1),(1,2,3))
    suffix_values = ((),(1,),(2,),(4,),(1,3),(4,2),(1,2,4))
    for cap in [2,3]:
        for core in product(alphabet, repeat=2):
            stream = indexed(core)
            laws,_ = virtual(cap,stream)
            all_packets = sum(stream,())
            subsets = []
            for n in range(len(all_packets)+1):
                for plan in combinations(all_packets,n):
                    b = backlog(cap,stream,plan)
                    if b is not None:
                        subsets.append((b,value(plan)))
            g,u = laws[-1]
            for p in range(cap):
                assert g+sum(u[:p]) == max(s for b,s in subsets if b<=p)
            for h in range(4):
                for vs in suffix_values:
                    unseen = tuple((v, (2,j)) for j,v in enumerate(vs))
                    outcomes = []
                    for times in product(range(h),repeat=len(unseen)):
                        future = tuple(tuple(p for i,p in enumerate(unseen) if times[i]==t)
                                       for t in range(h))
                        best,_ = optimum(cap,stream+future)
                        outcomes.append((tuple(map(len,future)),best))
                        placements+=1
                    for b,score in subsets:
                        ok = False
                        for counts,best in outcomes:
                            q = b
                            for j in counts:
                                if q+j>cap:
                                    break
                                q = max(0,q+j-1)
                            else:
                                if not q and best == score+value(unseen):
                                    ok = True
                        assert ok == possible(cap,h,laws[-1],b,score,unseen)
                        tests+=1
    print('continuation decisions',tests,'placements',placements)
    optimum.cache_clear()


def moving():
    gen = Random(781234)
    matches = 0
    total = 0
    for i in range(2500):
        B = gen.choice([2,3,4])
        slots = gen.randrange(1,7)
        flush = gen.choice([False,True])
        pool = [(gen.randint(1,6), j) for j in range(gen.randrange(1,10))]
        def place(items):
            batches = [[] for _ in range(slots)]
            tmp = list(items)
            gen.shuffle(tmp)
            for p in tmp:
                batches[gen.randrange(slots)].append(p)
            if flush:
                batches.extend([] for _ in range(B))
            return tuple(map(tuple,batches))
        predicted = place(pool)
        _,plan = optimum(B,predicted)
        actual_pool = [p for p in pool if gen.random()<.92]
        if i%2:
            actual_pool = [(v if gen.random()<.7 else gen.randint(1,6),j) for v,j in actual_pool]
        actual = place(actual_pool)
        o,s = optimum(B,actual)
        laws,chosen = virtual(B,actual)
        assert value(chosen) == o
        a = verify_pair(B,flush,actual,laws,o,s,plan,6)
        if set(plan)<=set(actual_pool) and value(plan)==o and backlog(B,actual,plan)==0:
            assert a == o
            matches += 1
        total += 1
    print('movable-identity pairs',total,'retained perfect sets',matches)
    phase.cache_clear()
    optimum.cache_clear()


def witness(B, M):
    head = (M-2,)*(B-1)+(M-1,)
    forecast = indexed((head,(M,)*B)+((),)*(B-1))
    actual = indexed((head,(1,)*B)+((),)*(B-1))
    _,plan = virtual(B,forecast)
    assert value(plan)==M-1+B*M
    _,truth = virtual(B,actual)
    assert value(truth)==B*M-(2*B-1)+1
    a,b = run(B,actual,plan,False)
    assert b==0 and M-1<=a<=M-1+B
    assert value(truth) <= B*a, "forced prefix robustness"
    assert B*a-value(truth)<=B*B+B-1
    print('forced start, B',B,'OPT / earned',value(truth),'/',a)
    phase.cache_clear()


def all_plays(slots, forced_prefix=(), drain=False):
    if drain:
        slots = slots + ((), ())
    value = {(i,j,c): c for i,b in enumerate(slots) for j,c in enumerate(b)}
    @lru_cache(None)
    def optimal(i, pending):
        if i == len(slots):
            return 0, {()}
        candidates = pending + tuple((i,j,c) for j,c in enumerate(slots[i]))
        best, schedules = -1, set()
        for n in range(min(2,len(candidates))+1):
            for q in combinations(candidates, n):
                earned = value[q[0]] if q else 0
                if i < len(forced_prefix) and earned != forced_prefix[i]:
                    continue
                reward, sched = optimal(i+1, q[1:])
                if not sched:
                    continue
                if earned + reward > best:
                    best, schedules = earned + reward, set()
                if earned + reward == best:
                    schedules.update(q[:1]+z for z in sched)
        return best, schedules
    return optimal(0, ())


def bound(k, H, K, drain):
    # Money measured in units of epsilon = 1/k.
    M = 2*k - 3
    d = k - 6
    first, second, third, fourth = (1,k), (k,M), (H-d,H), (K,K)
    prediction = (first, (), third, fourth, ())
    probes = [(first, second, (), (), ()), (first, second, third, (), ())]
    actual = (first, second, third, fourth, ())
    opt, plays = all_plays(prediction, drain=drain)
    assert opt == 1+k+H+2*K and len(plays) == 1
    predicted = next(iter(plays))
    assert predicted[0] == (0,0,1)
    ob, actual_plays = all_plays(actual, drain=drain)
    assert ob == k+M+H+2*K and len(actual_plays) == 1
    truth = next(iter(actual_plays))
    eta = sum(p[-1] for p in set(predicted) ^ set(truth))
    assert eta == M + 1
    for i, stream in enumerate(probes):
        target, _ = all_plays(stream, drain=drain)
        forced = [(1,M)] if i == 0 else [(1,old,H) for old in [0,k]]
        for prefix in forced:
            achievable, _ = all_plays(stream, prefix, drain)
            assert target > 2 * achievable
    upper = max(all_plays(actual, (1,y,z), drain)[0]
                for y in [0,k] for z in [0,k,M,H-d])
    assert upper == 1+k+H-d+2*K
    result = Fr(ob-upper, eta)
    assert result == Fr(3*k-10, 2*k-2)
    return result


def early_batch(B, unit=10**6):
    # Give the cheap packets before the first unit, then one unit per opening slot.
    core = ((1,)*(B-1)+(unit,),) + ((unit,),)*(B-2)
    predicted = indexed(core + ((),)*(B-1) + ((unit,)*B,) + ((),)*(B-1))
    nominal = tuple(sum(predicted,()))
    actual = predicted[:B-1] + (predicted[2*B-2],) + ((),)*(2*B-2)
    assert sum(actual,()) == nominal
    for flush in (True,False):
        z = ((),)*B if flush else ()
        o, plan = optimum(B,predicted+z)
        assert o == value(nominal) and plan == nominal
        o, chosen = optimum(B,actual+z)
        assert o == (2*B-1)*unit and chosen == nominal[B-1:]
        assert value(set(plan)^set(chosen)) == B-1
        gain,b = run(B,actual+z,plan,flush)
        assert b==B-1 and gain == B*unit+B-1
        # Independent oracle after the forced opening, even allowing foresight.
        ceiling, _ = optimum(B,actual[B-1:]+z,nominal[B-1:2*B-2])
        assert ceiling == B*unit
        assert B*o <= (2*B-1)*gain, "shifted batch envelope"
        assert B*o > (2*B-1)*gain - unit, "near-sharp shifted batch"
    optimum.cache_clear()
    phase.cache_clear()
    print('slot shift',B,'OPT / earned',o,'/',gain,'target',Fr(2*B-1,B))


if __name__ == '__main__':
    continuations()
    moving()
    for b in range(2,6):
        early_batch(b)
    for b in [2,3]:
        for end in [True,False]:
            sweep(b,end)
    for b in range(2,8):
        witness(b,10**6)
    for k in (10,30,100,1000,10**6):
        for drain in (False,True):
            a = bound(k,4*k,6*k,drain)
            assert a == bound(k,k**2,2*k**2,drain)
        print('normalized obstruction at epsilon',Fr(1,k),a,float(a))
