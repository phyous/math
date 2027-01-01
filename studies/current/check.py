# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Run with uv run check.py. No external data required.

Solve the full stationary and current-corrector equations with real balls.
Stationary probabilities and the energies are on the seven physical sites.
"""

from fractions import Fraction as R
from itertools import combinations, product
from flint import arb, arb_mat, ctx

STATES = list(product((0, 1), repeat=7))
PAIRS = list(combinations(range(7), 2))
TRAP = tuple(map(int, "1001001"))
FLAT = (R(0),) * 6
SLOPE = tuple(R(7 - i, 20) for i in range(1, 7))
SHAPE = tuple(R(7 - i, 1000) for i in range(1, 7))


def real(x):
    if isinstance(x, arb):
        return x
    q = R(x)
    return arb(q.numerator) / q.denominator


def height(x):
    return 6 - 2 * sum(x) + sum(x[i] * x[j] for i, j in PAIRS if j - i <= 2)


def remainder(x, r):
    return sum(x[i] * x[j] * r[j - i - 1] for i, j in PAIRS)


def outgoing(x):
    # The mark is twice the net transfer on the two contacts.
    yield (1 - x[0],) + x[1:], 1 - 2 * x[0]
    yield x[:-1] + (1 - x[-1],), 2 * x[-1] - 1
    for i in range(6):
        if x[i] != x[i + 1]:
            yield x[:i] + (x[i + 1], x[i]) + x[i + 2 :], 0


ACTIVE = [x for x in STATES if height(x) == 0 and x != TRAP]


def geometry():
    assert len(ACTIVE) == 14 and min(map(height, STATES)) == 0
    levels = [sum(height(x) == i for x in STATES) for i in range(7)]
    assert levels == [15, 46, 33, 26, 7, 0, 1]
    reached = {x for x in STATES if height(x) == 0}
    for _ in range(6):

        def can_reach(x):
            low = min([height(x)] + [height(y) for y, d in outgoing(x)])
            down = any(height(y) < height(x) for y, d in outgoing(x))
            return any(
                y in reached and (height(y) < height(x) if down else height(y) == low)
                for y, d in outgoing(x)
            )

        reached = reached | {x for x in STATES if can_reach(x)}
    assert len(reached) == 128
    assert max(remainder(x, SHAPE) for x in STATES) < R(1, 6)


def solve(T, A, r, states=STATES):
    N = len(states)
    ix = {x: i for i, x in enumerate(states)}
    G = arb_mat(N, N)
    mark = arb_mat(N, 1)
    energy = {x: T * height(x) + remainder(x, r) for x in states}
    edges = []
    for x in states:
        i = ix[x]
        for y, m in outgoing(x):
            if y not in ix:
                continue
            j = ix[y]
            d = arb(m) / 2
            delta = real(energy[y] - energy[x]) - A * d
            if delta.is_zero():
                k = arb(1)
            else:
                assert 0 not in delta
                k = delta / delta.expm1()
            assert k > 0
            G[i, j] = k
            G[i, i] -= k
            mark[i, 0] += k * d
            edges.append((i, j, k, d))
    M = G.transpose()
    rhs = arb_mat(N, 1)
    anchor = ix[ACTIVE[0]]
    for j in range(N):
        M[anchor, j] = 1
    rhs[anchor, 0] = 1
    pi = M.solve(rhs)
    assert all(pi[i, 0] > 0 for i in range(N))
    assert all(0 in t for t in (pi.transpose() * G).entries())
    J = (pi.transpose() * mark)[0, 0]
    for j in range(N):
        G[anchor, j] = int(j == anchor)
        rhs[j, 0] = 0 if j == anchor else J - mark[j, 0]
    u = G.solve(rhs)
    V = sum(pi[i, 0] * k * (d + u[j, 0] - u[i, 0]) ** 2 for i, j, k, d in edges)
    assert J > 0 and V > 0
    return (
        J,
        V,
        V / J,
        (V / J) * (A / 2).tanh(),
        {x: pi[i, 0] for i, x in enumerate(states)},
    )


def predicted(A, r):
    j, _, _, _, nu = solve(0, A, r, ACTIVE)
    a = b = arb(0)
    for v, d in outgoing(TRAP):
        if height(v) != 1:
            continue
        openstates = [(u, m) for u, m in outgoing(v) if u in ACTIVE]
        if not openstates:
            continue
        assert len(openstates) == 1 and d == 0
        u, m = openstates[0]
        a += real(remainder(TRAP, r) - remainder(v, r)).exp() / 2
        b += nu[u] * (real(remainder(u, r) - remainder(v, r)) - A * m / 2).exp() / 2
    return a * j / (a + b), 2 * b * j / (a + b) ** 2


def main():
    ctx.prec = 480
    geometry()
    A = arb(2)
    Jstar, Fstar = predicted(A, SLOPE)
    lo = lambda x: real(R(str(x)))
    assert lo("0.01206961") < Jstar < lo("0.01206963")
    assert lo("0.00505613") < Fstar < lo("0.00505614")
    print("limiting J and scaled F", Jstar.str(11), Fstar.str(11))
    for T in [10, 12, 16, 20, 24, 32, 64, 96]:
        eps = T * arb(-T).exp()
        J, V, F, gap, pi = solve(T, A, SLOPE)
        assert gap > 6 and J > lo(".012") and F > 8
        if T == 20:
            assert 75113 < gap < 75114 and 98626 < F < 98627
        if T == 96:
            assert abs(eps * F / Fstar - 1) < lo(".055")
        print(
            "T, J, F, F/coth, scaled F, trap fraction",
            T,
            *(q.str(10) for q in [J, F, gap, eps * F, pi[TRAP]]),
            flush=True,
        )
    for T in [16, 24, 32, 64, 96]:
        eps = T * arb(-T).exp()
        q = 40 * eps.sqrt()
        J, V, F, gap, pi = solve(T, q, FLAT)
        assert lo("1.69") < gap < real(R(17, 9))
        if T == 96:
            assert gap > lo("1.84")
        print("crossover", T, q.str(8), gap.str(10))
    for T in [16, 24, 40, 64]:
        J, V, F, gap, pi = solve(T, A, tuple(T * r for r in SHAPE))
        assert gap > 1000 and J > lo(".01")
        print("fixed shape", T, J.str(10), F.str(10), gap.str(10))
    r_high = tuple(R(7 - i, 5) for i in range(1, 7))
    Jhigh, Fhigh = predicted(A, r_high)
    assert Jhigh < lo(".0011") < lo(".01") < Jstar
    print("steeper residual limiting J and scaled F", Jhigh.str(10), Fhigh.str(10))
    for T in [20, 64]:
        J = solve(T, A, r_high)[0]
        assert J < lo(".0012")
        print("steeper residual", T, J.str(10))
    for T in [10, 16, 24, 40]:
        J, V, F, gap, pi = solve(T, lo(".001"), SLOPE)
        assert gap > 1
        if T == 24:
            assert lo("2.0020") < gap < lo("2.0021")
        print("small affinity", T, J.str(10), gap.str(16))


if __name__ == "__main__":
    main()
