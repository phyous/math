"""Exact finite checks of the square-shop estimates. No external packages."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

counts = Counter()


def extensions(wait, active):
    """All maximal choices of newly started edges at one decision time."""
    possible = [e for e in wait if not any(e[0] == i or e[1] == j for i, j in active)]
    for n in range(len({i for i, j in possible}) + 1):
        for es in combinations(possible, n):
            rows = {i for i, j in es}
            cols = {j for i, j in es}
            if len(rows) == len(cols) == n and all(i in rows or j in cols for i, j in possible):
                yield es


def dense(wait, active, rng=None):
    if not wait and not active:
        yield []
        return
    if rng is None:
        choices = extensions(wait, active)
    else:
        pool = list(wait)
        rng.shuffle(pool)
        es = list(active)
        for e in pool:
            if not any(e[0] == i or e[1] == j for i, j in es):
                es.append(e)
        choices = [[e for e in es if e not in active]]
    for chosen in choices:
        work = dict(active)
        rest = dict(wait)
        for e in chosen:
            work[e] = rest.pop(e)
        assert all(any(i == k or j == l for k, l in work) for i, j in rest)
        dt = min(work.values())
        carry = {e: t - dt for e, t in work.items() if t > dt}
        for tail in dense(rest, carry, rng):
            yield [(dt, tuple(work))] + tail


def selected(schedule, u, v, scale, S, take_first):
    # Cut each idle set to exactly S. Try either end of each set.
    left = [S, S]
    answer = []
    for length, edges in schedule if take_first else reversed(schedule):
        busy = [{e[side] for e in edges} for side in range(2)]
        assert u in busy[0] or v in busy[1]
        if u in busy[0] and v in busy[1]:
            continue
        k = int(u in busy[0])  # 0 means A, 1 means B
        h = min(left[k], Q(length, scale))
        if h > 0:
            answer.append((h, k, busy))
            left[k] -= h
    assert left == [0, 0]
    return list(reversed(answer)) if take_first else answer


def audit(m, data, beta, specials):
    # Use vertices (side,index) and recompute every busy-time vector.
    S = beta - 1
    V = [(k, i) for k in range(2) for i in range(m)]
    regular = [p for p in V if p[1] != specials[p[0]]]
    total = {p: [Q(0), Q(0)] for p in V}
    for h, k, busy in data:
        for side, i in V:
            if i in busy[side]:
                total[side, i][k] += h
    lam = {p: beta - sum(total[p]) for p in V}
    T = [sum(h * len(b[0]) for h, j, b in data if j == k) for k in (0, 1)]
    delta = m * beta - 1 - sum(T)
    alpha = m - beta
    assert all(sum(lam[p] for p in regular if p[0] == k) == delta for k in (0, 1))
    assert alpha >= delta / beta >= 0
    assert alpha >= Q(1, 160)
    I = N = Q(0)
    for n, (h, k, b) in enumerate(data):
        for l, j, c in data[n + 1:]:
            if j != k:
                I += h * l * len(b[1 - k] & c[1 - k])
                N += h*l*max(0,m-len(b[0])-len(c[0]))
    assert N <= I - S*(m-1-delta) <= alpha*beta**3-S*(m-1)
    assert alpha >= delta / beta + I / beta**3

    old = {p: [Q(0), Q(0)] for p in V}
    elapsed = [Q(0), Q(0)]
    consumed = Q(0)
    prev = Q(1)
    gains = Q(0)
    wb = []
    for n in range(len(data) + 1):
        a, b = (t + 1 for t in elapsed)
        phi = 1 / (a * b)
        charge = Q(0)
        if n < len(data):
            h, k, busy = data[n]
        old_len = len(wb)
        for p in V:
            side, i = p
            K = 1 - side
            X, Y = old[p][K], old[p][side]
            Z = total[p][side] - Y
            D = 1 + elapsed[side]
            U = lam[p] + X + Y + Z
            V0 = D + Z
            phi += X / (U * V0)
            if n < len(data) and p in regular and K == k and i in busy[side]:
                # Integrate the decreasing reciprocal-square factor analytically.
                charge += h * (lam[p] + (1 - Y / D) * Z) / (V0 * U * (U + h))
                if k == 1 and lam[p] <= 1:
                    wb.append((i, h * (1 - Y / D)))
        assert phi >= prev and phi <= Q(m) / beta
        assert beta * (phi - 1) <= alpha
        prev = phi + charge
        gains += charge
        l = max(a, b) - 1
        hshort = min(a, b) - 1
        if l >= 1:
            L = 1 + l
            assert consumed <= (l+hshort)*L*m/beta + (l+hshort+beta)*L*alpha
            strip_deficit = ((a-1)*(m*S-T[1]) + (b-1)*(m*S-T[0])
                             - S*consumed - (a-1)*(b-1)*m)
            assert strip_deficit <= N
            counts['prefix bounds'] += 1
        tau = b - 1
        H = beta - a
        L = b
        E = [old[0, i][0] for i in range(m)]
        e = [max(Q(0), t - L) for t in E]
        assert sum(q * t for q, t in zip(e, E)) <= alpha * L * beta**2
        if max(e) > 0:
            counts['positive excess cuts'] += 1
        W, M, M2, cost = (Q(0) for _ in range(4))
        # wb holds the current B step too. Only retain weights from strictly earlier steps.
        for i, w in wb[:old_len]:
            z = total[0, i][0] - old[0, i][0]
            W += w*z
            M += w*z*e[i]
            M2 += w*z*e[i]**2
            cost += w*z/(2*L + H + e[i])**2
        if W:
            assert cost <= alpha
            assert cost*(2*L + H + M/W)**2 >= W
            assert M**2 <= W*M2 and M2 <= tau*H*alpha*L*beta**2
            counts['weighted tail cuts'] += 1
        term = Q(0)
        q = Q(0)
        for j in range(m):
            if j == specials[1]:
                continue
            d = tau - old[1, j][1]
            z = total[1, j][1] - old[1, j][1]
            q += d*z
            term += (1 - H + d)*z
        assert term - delta*beta <= alpha * L * beta**2
        dsum = (m - 1)*tau - sum(old[0, i][1] for i in range(m))
        assert q >= S*dsum - tau*(T[0] - S - (m-1) + delta)
        counts['all cuts'] += 1
        if n == len(data):
            assert phi == (sum(T) + 1)/beta**2
            assert alpha >= delta/beta + beta*gains
            break
        for p in V:
            if p[1] in busy[p[0]]:
                old[p][k] += h
        elapsed[k] += h
        consumed += h*len(busy[0])


def check(m, schedule, both=False):
    counts['schedules'] += 1
    C = sum(t for t, edges in schedule)
    B = max(sum(t for t, edges in schedule if any(e[k] == i for e in edges))
            for k in range(2) for i in range(m))
    assert Q(C, B) <= 2 - 1/(m - Q(1,160))
    if C == B:
        return
    counts['positive excess schedules'] += 1
    scale = 2*B - C
    assert scale > 0
    beta = Q(B, scale)
    if beta.denominator != 1:
        counts['nonintegral normalized loads'] += 1
    for u, v in schedule[-1][1] if both else schedule[-1][1][:1]:
        last = None
        for first in (True, False):
            data = selected(schedule, u, v, scale, beta-1, first)
            if data == last:
                continue
            audit(m, data, beta, (u, v))
            audit(m, [(h, 1-j, list(reversed(d))) for h, j, d in data], beta, (v, u))
            last = data


def constants():
    z, d, p = Q(1,150), Q(1,160), Q(2,25)
    q = 1+d*z
    ratio = 1/(1-z)
    # Lower C0 by its value at zero. Its difference quotient stays positive.
    assert 1-p*(1+(1+1/p)*d)-d/p == Q(6681,8000)
    assert (1-z)/p > 1+(1+1/p)*d+(p+z)*d + d*ratio/p
    assert (p+z)*(q+d+q*ratio) < Q(18,100)
    assert q - Q(835,1000)*(1-z) < Q(171,1000)
    c, H0 = Q(1,20), Q(9,10)
    assert Q(123,100)-q-Q(171,1000)-d > c
    assert max(4*ratio/H0+(8+H0)*z,4*ratio*z+8*z+1) < Q(214,100)**2
    assert 2*d/(c*H0) < Q(53,100)**2
    assert c > d*Q(267,100)**2
    assert Q(1,10)*(Q(835,1000)*(1-z)-10*q*z) > 12*d
    assert Q(9,1000)>d*Q(12,10)
    assert min(Q((m-1)**2,m**3) for m in range(2,151)) > d


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    constants()
    for m, upper in ((2, 4), (3, 1)):
        edges = list(product(range(m), repeat=2))
        for lengths in product(range(upper+1), repeat=m*m):
            work = {e:t for e, t in zip(edges,lengths) if t}
            if work:
                for schedule in dense(work, {}):
                    check(m, schedule, True)
    rng = Random(2651)
    for m in range(3, 9):
        for _ in range(60):
            work = {(i,j): rng.randrange(1,10) for i in range(m) for j in range(m)
                    if rng.random() < 0.65}
            if work:
                check(m, next(dense(work, {}, rng)))
    for m in range(3, 34):
        schedule = [(1,tuple((i+1,(i+s)%(m-1)+1) for i in range(m-1))) for s in range(1,m-1)]
        schedule.extend((1, ((0,j),(j,0))) for j in range(1,m))
        assert len(schedule) == 2*m-3
        check(m, schedule)
    assert counts['positive excess cuts'] and counts['weighted tail cuts']
    for k,v in counts.items():
        print(k, v)


if __name__ == '__main__':
    main()
