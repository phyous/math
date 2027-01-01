"""Exact component checks. No continuum solution or blowup certificate."""

from collections import defaultdict
from fractions import Fraction as Q
from random import Random

# A scalar polynomial is a map wave vector -> rational coefficient. Fields v,b
# and their time derivatives have a suppressed i, whereas cutoff and pressure
# are real Fourier arrays. A product of two velocity entries incurs -1.
N = range(3)
ZERO = (0, 0, 0)


def add(*fs):
    out = defaultdict(Q)
    for f in fs:
        for k, c in f.items():
            out[k] += c
    return {k: c for k, c in out.items() if c}


def scale(c, f):
    return {k: c * x for k, x in f.items() if c * x}


def prod(f, g):
    out = defaultdict(Q)
    for k, x in f.items():
        for l, y in g.items():
            out[tuple(k[j] + l[j] for j in N)] += x * y
    return {k: x for k, x in out.items() if x}


def d(f, j):
    return {k: k[j] * x for k, x in f.items() if k[j]}


def lap(f):
    return add(*(scale(-1, d(d(f, j), j)) for j in N))


def inv_lap(f):
    return {k: -x / sum(y * y for y in k) for k, x in f.items() if k != ZERO}


def vec(*us):
    return tuple(add(*(u[j] for u in us)) for j in N)


def minus(u):
    return tuple(scale(-1, f) for f in u)


def mult(f, u):
    return tuple(prod(f, x) for x in u)


def grad(f):
    return tuple(d(f, j) for j in N)


def lapv(v):
    return tuple(lap(x) for x in v)


def divv(u):
    return add(*(d(u[j], j) for j in N))


def divT(T):
    return tuple(divv(row) for row in T)


def P(u):
    # grad Delta^{-1} div (i*u) / i = -grad_raw Delta^{-1} div_raw u.
    return vec(u, grad(inv_lap(divv(u))))


def stress(u, b):
    return tuple(
        tuple(
            scale(-1, add(prod(u[i], u[j]), prod(b[i], u[j]), prod(u[i], b[j])))
            for j in N
        )
        for i in N
    )


def mv(T, u):
    return tuple(add(*(prod(T[i][j], u[j]) for j in N)) for i in N)


def random_test(seed):
    rng = Random(seed)

    def poly(even, n=3):
        terms = {}
        for _ in range(n):
            k = tuple(rng.randrange(-2, 3) for _ in N)
            if k == ZERO:
                continue
            a = Q(rng.choice([-3, -2, -1, 1, 2, 3]), rng.randrange(1, 5))
            terms[k] = a
            terms[tuple(-j for j in k)] = a if even else -a
        return terms

    def velocity():
        v = P(tuple(poly(False, 1) for _ in N))
        assert not divv(v)
        return v

    chi = add({ZERO: Q(3, 5)}, poly(True, 2))
    v, b, H = velocity(), velocity(), velocity()
    T = stress(v, b)
    p = inv_lap(divv(divT(T)))
    vt = vec(lapv(v), minus(divT(T)), minus(grad(p)), H)
    assert not divv(vt)
    direct = P(mult(chi, vt))
    X = P(mult(chi, v))
    w = vec(mult(chi, v), minus(X))
    assert any(w) and not any(P(w))
    assert all(not divv(r) for r in (direct, X))
    B = vec(b, w)
    tr = add(chi, scale(-1, prod(chi, chi)))
    wterms = stress(w, b)
    # Suppressed i in v and grad chi accounts for the two minus signs.
    C = tuple(
        tuple(
            add(
                wterms[i][j],
                scale(-1, prod(tr, prod(v[i], v[j]))),
                scale(-2, prod(v[i], d(chi, j))),
            )
            for j in N
        )
        for i in N
    )
    F = vec(mult(lap(chi), v), mv(T, grad(chi)), mult(p, grad(chi)))
    from_cutoff = vec(
        lapv(X), P(vec(minus(divT(stress(X, B))), minus(divT(C)), F, mult(chi, H)))
    )
    assert from_cutoff == direct
    # Would dropping these terms have escaped detection?
    defects = [P(mult(p, grad(chi))), P(divT(C)), P(divT(wterms)), P(mv(T, grad(chi)))]
    assert all(any(u) for u in defects)
    return len(set().union(*(u.keys() for u in direct)))


def adaptive_tree(epochs, width, p):
    """A trial, if enabled, kills at epoch end. Good starts inside the epoch
    all use that one shared Bernoulli draw, with a history-dependent schedule.
    Times, discrete occupation weights, and final survivors are exact.
    """
    lhs = rhs = maximum = total = Q(0)
    tilted = [Q(0)] * width
    survival = invalid = Q(0)

    def visit(level, node, mass, weights, good):
        nonlocal lhs, rhs, maximum, total, survival, invalid
        if level == epochs:
            total += mass
            survival += mass
            invalid += mass / (1 - p) ** epochs
            for offset in range(width):
                tilted[offset] += mass / (1 - p) ** sum(good[offset::width])
            return
        active = (node + level) % 5 not in (1, 3)
        weights = weights + [1 + (node + 2 * t + level) % 7 for t in range(width)]
        flags = [active and (node + t) % 3 != 0 for t in range(width)]
        good = good + flags
        lhs += p * mass * sum(w for w, on in zip(weights[-width:], flags) if on)
        if active:
            total += p * mass
            rhs += p * mass * sum(weights[-width:])
            maximum += p * mass * width * max(weights)
            mass *= 1 - p
        a = Q(1 + (node % 5), 7)
        visit(level + 1, 2 * node + 1, a * mass, weights, good)
        visit(level + 1, 2 * node + 2, (1 - a) * mass, weights, good)

    visit(0, 0, Q(1), [], [])
    assert total == 1 and 0 < survival < 1
    assert 0 < lhs <= rhs <= maximum
    assert all(0 < t <= 1 for t in tilted)
    # Counting even inactive starts as good would violate tilted survival.
    assert invalid > 1
    return len(tilted)


def cycles():
    # 2*nu=R=d=1. A unit of good time, then a possible bad interval.
    for j in range(20):
        S = Q(j, 20)
        p = Q(1, 100)
        B = Q(1001, 1000)
        bad = S / (B - S)
        expected = (1 + (1 - p) * bad) / p
        bound = 1 / ((1 - S) * p)
        assert S + (S - B) * bad == 0 and expected == 1 + (1 - p) * (bad + expected)
        assert expected <= bound
        assert bound - expected == S * (B - 1 + p * (1 - S)) / (p * (1 - S) * (B - S))
        yield S, p * expected, p * bound


if __name__ == "__main__":
    modes = sum(random_test(seed) for seed in range(3))
    print(
        f"Cutoff identity: {modes} output modes over three exact tests, 12 omitted-term controls detected."
    )
    grids = sum(
        adaptive_tree(8, w, p) for w in [2, 3, 5] for p in [Q(1, 7), Q(1, 2), Q(3, 4)]
    )
    print(
        f"Nine adaptive probability trees, {grids} offset products and nine invalid controls checked."
    )
    print("load,p_times_mean,p_times_bound")
    for row in cycles():
        print(",".join(f"{float(x):.12g}" for x in row))
