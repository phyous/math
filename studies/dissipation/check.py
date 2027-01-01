"""Exact flux checks and independent path elimination. Standard library only."""

from fractions import Fraction as F
from math import fsum, log
from random import Random


def solve(a, b):
    rows = [row + [v] for row, v in zip(a, b)]
    for i in range(len(rows)):
        pivot = rows[i][i]
        assert pivot
        rows[i] = [v / pivot for v in rows[i]]
        for j, r in enumerate(rows):
            if i != j:
                rows[j] = [x - r[i] * y for x, y in zip(r, rows[i])]
    return [r[-1] for r in rows]


def energy(weights, rev):
    return fsum(float(x) * log(float(x / y)) for x, y in zip(weights, rev) if x)


def eliminate(d, h, states):
    """Keep path mass and its path-resolved logarithmic sum as vertices vanish."""
    n = len(d)
    w = [row[:] for row in h]
    a = [
        [float(x) * log(float(x / h[j][i])) if x else 0.0 for j, x in enumerate(r)]
        for i, r in enumerate(h)
    ]
    stay = set(range(n))
    for k in sorted(stay - states, reverse=True):
        stay.remove(k)
        c = d[k] - w[k][k]
        assert c > 0
        for i in stay:
            for j in stay:
                flow = w[i][k] * w[k][j] / c
                # All possible repetitions of loops at k are summed as
                # a geometric series, keeping the log score additive.
                a[i][j] += (
                    float(w[k][j] / c) * a[i][k]
                    + float(w[i][k] / c) * a[k][j]
                    + float(flow / c) * a[k][k]
                )
                w[i][j] += flow
    path = fsum(a[i][j] for i in states for j in states)
    pair = energy(
        [w[i][j] for i in states for j in states], [w[j][i] for i in states for j in states]
    )
    return path, pair


def test(f, states, visible):
    n = len(f)
    d = list(map(sum, f))
    assert d == list(map(sum, zip(*f)))
    h = [
        [F(0) if tuple(sorted((i, j))) in visible else v for j, v in enumerate(row)]
        for i, row in enumerate(f)
    ]

    def committor(h):
        matrix = [
            (
                [F(i == j) for j in range(n)]
                if i in states
                else [(d[i] if i == j else 0) - v for j, v in enumerate(row)]
            )
            for i, row in enumerate(h)
        ]
        return solve(matrix, [F(i in states) for i in range(n)])

    b = committor(h)
    a = committor(list(zip(*h)))
    assert all(0 <= v <= 1 for v in a + b)
    w = [x - y for x, y in zip(a, b)]
    edges = [(i, j) for i in range(n) for j in range(n) if h[i][j]]

    def bil(x, y):
        return sum(d[i] * x[i] * y[i] for i in range(n)) - sum(
            x[i] * h[i][j] * y[j] for i, j in edges
        )

    # Signed logarithm-free remainder, exact.
    z = sum((1 - a[i] * b[j]) * (h[i][j] - h[j][i]) for i, j in edges)
    assert z == bil(w, w) >= 0, 'committor quadratic remainder'
    vis = [d[i] * 2 - sum(h[i]) - sum(row[i] for row in h) for i in range(n)]
    assert 2 * z == sum(h[i][j] * (w[i] - w[j]) ** 2 for i, j in edges) + sum(
        x * y * y for x, y in zip(vis, w)
    )
    entropy = energy([h[i][j] for i, j in edges], [h[j][i] for i, j in edges])
    score = fsum(float(a[i] * b[j] * h[i][j]) * log(float(h[i][j] / h[j][i])) for i, j in edges)
    extra = fsum(
        float(h[i][j] * (1 - a[i] * b[j]))
        * (log(float(h[i][j] / h[j][i])) - 1 + float(h[j][i] / h[i][j]))
        for i, j in edges
    )
    assert extra >= -1.0e-10
    assert abs(entropy - score - float(z) - extra) < 1.0e-9
    alt, pair = eliminate(d, h, states)
    assert abs(score - alt) < 1.0e-9
    assert pair >= -1.0e-9 and pair <= score + 1.0e-9 and score <= entropy + 1.0e-9
    return entropy, score, pair, float(z), extra


def cases():
    rng = Random(811)
    strict = 0
    for m in range(500):
        n = rng.randint(3, 9)
        f = [[F(i != j) for j in range(n)] for i in range(n)]
        for _ in range(n):
            cycle = rng.sample(range(n), rng.randint(2, n))
            count = rng.randint(1, 31)
            for i, j in zip(cycle, cycle[1:] + cycle[:1]):
                f[i][j] += count
        states = set(rng.sample(range(n), rng.randint(1, n - 1)))
        visible = {(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.3}
        h, s, _, _, _ = test(f, states, visible)
        strict += int(h - s > 1.0e-7)
        if not visible:
            assert abs(h - s) < 1.0e-8
    print(f"500 balanced networks checked, {strict} strict hidden bounds")


def example():
    f = [
        list(map(F, row))
        for row in [
            [0, 4, 5, 2, 1],
            [2, 0, 4, 3, 3],
            [4, 3, 0, 4, 2],
            [2, 3, 2, 0, 5],
            [4, 2, 2, 3, 0],
        ]
    ]
    print("example flux", [[int(v) for v in r] for r in f])
    print(
        "hidden, path, endpoint, quadratic, convex",
        *(round(x, 9) for x in test(f, {0, 1}, {(2, 3)})),
    )
    for m in (10, 100, 1000):
        # State 0, visible pair 1--2, clockwise excess one.
        # S->T+ flow = (m+1)*2/(m+2), S->T- = m/(m+2).
        # T+->S and T-->S follow by direct branching.
        u = 2 * (m + 1) / (m + 2)
        v = m / (m + 2)
        mixed = 2 * (u - v) * log(u / v)
        total = log(2) + 2 * log((m + 1) / m)
        print(f"M={m}, mixed / total {mixed / total:.7f}")
        assert mixed < 2 * total and mixed / total > 2 - 7 / m


def observed(f, states, visible, blind=False, merge=False):
    """Assemble observed consecutive pairs from the embedded chain.

    Use stationary law proportional to exit flux so all holding times
    have one rate c=sum_i d_i. Distinguish zero, (0,1/c] and (1/c,infty).
    State visits exclude residence in the visited state. A recorded jump
    appears at both segment boundaries. All fluxes below are rates.
    """
    from collections import defaultdict
    from math import exp

    n = len(f)
    d = list(map(sum, f))
    assert d == list(map(sum, zip(*f)))
    links = {(i,j) for a,b in visible for i,j in ((a,b),(b,a))}
    event = lambda i: ("S", 0 if merge else i)
    jump = lambda i,j: ("T", min(i,j), max(i,j)) if blind else ("T",i,j)
    reverse = lambda a: a if a[0]=="S" or blind else ("T",a[2],a[1])

    def endpoint(i,j):
        if (i,j) in links:
            return jump(i,j)
        if j in states:
            return event(j)
        return None

    labels = set(map(event,states)) | {jump(i,j) for i,j in links}
    hidden = sorted(set(range(n))-states)
    atom = defaultdict(F)
    entry = defaultdict(F)
    flux = defaultdict(F)
    for i in states:
        src = event(i)
        flux[src] += d[i]
        for j in range(n):
            if f[i][j]:
                end = endpoint(i,j)
                if end is None:
                    entry[src,j] += f[i][j]
                else:
                    atom[src,end] += f[i][j]
    for i,j in links:
        src = jump(i,j)
        flux[src] += f[i][j]
        if j in states:
            atom[src,event(j)] += f[i][j]
        else:
            entry[src,j] += f[i][j]

    # Hitting probabilities for the next detection. Contributions to
    # the positive-duration survival tail are E[P^N hit], where N has
    # Poisson mean one. Omitted terms have mass below 3e-28.
    P = [[(f[i][j]/d[i] if (i,j) not in links else F()) for j in hidden]
         for i in hidden]
    A = [[F(i==j)-a for j,a in enumerate(row)] for i,row in enumerate(P)]
    all_rates = dict(atom)
    rates = {}
    for dest in labels:
        absorb = [sum((f[i][j] for j in range(n) if endpoint(i,j)==dest), F())/d[i]
                  for i in hidden]
        hit = solve(A,absorb)
        term = list(map(float,hit))
        survival = [exp(-1)*x for x in term]
        for k in range(1,27):
            term = [fsum(float(v)*x for v,x in zip(row,term))/k for row in P]
            survival = [v+exp(-1)*x for v,x in zip(survival,term)]
        for src in labels:
            q = [entry[src,i] for i in hidden]
            total = sum((w*v for w,v in zip(q,hit)), F())
            late = fsum(float(w)*x for w,x in zip(q,survival))
            early = float(total)-late
            assert early >= 0 and late >= 0
            all_rates[src,dest] = total+atom[src,dest]
            rates[src,dest] = (float(atom[src,dest]), early, late)
    for x in sorted(labels, reverse=True):
        assert sum(all_rates[x,y] for y in labels) == flux[x], "outgoing pair rate lost"
        assert sum(all_rates[y,x] for y in labels) == flux[x], "incoming pair rate lost"

    parts = [[],[],[]]
    coarse = [[],[],[]]
    for (a,b), row in rates.items():
        kind = int(a[0]=="T")+int(b[0]=="T")
        back = (reverse(b),reverse(a))
        for u,v in zip(row,rates[back]):
            assert (u>0)==(v>0)
            if u:
                parts[kind].append(u*log(u/v))
        u,v = all_rates[a,b], all_rates[back]
        if u:
            coarse[kind].append(float(u)*log(float(u/v)))
    ss,mixed,tt = map(fsum,parts)
    sigma = fsum(float(f[i][j])*log(float(f[i][j]/f[j][i]))
                 for i in range(n) for j in range(n) if f[i][j])
    measured = fsum(float(f[i][j])*log(float(f[i][j]/f[j][i])) for i,j in links)
    tol = 1.e-9*(1+sigma)
    assert all(-tol <= fsum(u) <= fsum(v)+tol for u,v in zip(coarse,parts))
    assert ss+mixed+tt <= sigma+measured+tol
    assert ss <= sigma-measured+tol
    bound = 1.0*ss + 0.5*mixed + 0.5*tt
    assert bound <= sigma+tol, "weighted observed-pair sum exceeds entropy production"
    return (ss,mixed,tt),sigma,fsum(coarse[0])


def all_terms():
    # A directed biased triangle with uniform stationary law and rates
    # 5 clockwise and 2 anticlockwise. Use stationary fluxes here.
    tri = [[F(v,3) for v in r] for r in ((0,5,2),(2,0,5),(5,2,0))]
    links = [(0,1),(0,2),(1,2)]
    for states,visi,blind,k in [(set(range(3)),set(),False,0),
                                (set(),set(links),False,2),
                                (set(),set(links),True,2)]:
        parts,sigma,_ = observed(tri,states,visi,blind)
        assert abs(sigma-3*log(5/2)) < 1.e-12
        if k == 2 and blind:
            claimed = 2.0*sigma
            assert abs(parts[k]-claimed)<1.e-10, "wrong direction-blind jump divergence"
        else:
            assert abs(parts[k]-(2 if k==2 else 1)*sigma)<1.e-10, "triangle saturation"
    m = 10**6
    motor = [[F(v) for v in r] for r in ((0,m+1,m),(m,0,2),(m+1,1,0))]
    parts,sigma,_ = observed(motor,{0},{(1,2)})
    assert 2-7/m < parts[1]/sigma < 2, "both orders of mixed events required"
    print("mixed / total from pair measures", parts[1]/sigma)
    # Test all nonempty schemes on the triangle, including direction
    # blurring, state merging and both at once.
    tests = 0
    for mask in range(1,64):
        states = {i for i in range(3) if mask>>i & 1}
        visible = {pair for j,pair in enumerate(links,3) if mask>>j & 1}
        for blind in (False,True):
            for merge in (False,True):
                observed(tri,states,visible,blind,merge)
                tests += 1
    print(tests,"triangle observation sweeps")
    f = [[F(v) for v in r] for r in [
         [0,4,5,2,1],[2,0,4,3,3],[4,3,0,4,2],[2,3,2,0,5],[4,2,2,3,0]]]
    states, visible = {0,1},{(2,3)}
    parts,sigma,simple = observed(f,states,visible)
    _,path,pair,_,_ = test(f,states,visible)
    assert abs(simple-pair)<1.e-11 and simple<parts[0]<path
    assert min(parts)>0, "all three entropy contributions must be active"
    print("five-state binned SS, mixed, TT, sigma",*parts,sigma)


if __name__ == "__main__":
    all_terms()
    example()
    cases()
