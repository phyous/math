"""Endpoint search, integer sign certificates, and free event-driven impacts. Python 3.12."""

import math
from decimal import Decimal as D
from decimal import getcontext
from fractions import Fraction as Q
from itertools import pairwise


def bounds(n):
    def evaluate(alpha):
        t = math.pi / (2 * n + alpha)
        c = -math.cos(alpha * t)
        s = math.sin(alpha * t) / math.sin(t)
        a = math.cos(t)
        x = 1 / (2 * a + math.sqrt(4 * a * a - 1))
        z = x ** (2 * n)
        d = (1 / x - x) * s
        return x * x, (1 + z * (2 * c - d)) * (2 * c + d + z) - 9 * z

    left, right = 0.0, 1.0
    assert evaluate(left)[1] < 0 < evaluate(right)[1]
    for _ in range(56):
        middle = (left + right) / 2
        if evaluate(middle)[1] < 0:
            left = middle
        else:
            right = middle
    return evaluate(middle)[0], evaluate(0.0)[0]


def times(A, B):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def matrices(n, r):
    # 2 denominator units per impact. All inputs and outputs here are integers.
    k, m = r.numerator, r.denominator
    A = [[-2 * k, 0, 0], [m + k, 2 * m, 0], [0, 0, 2 * m]]
    B = [[2 * m, m + k, 0], [0, -2 * k, 0], [0, m + k, 2 * m]]
    step = times(B, A)
    M = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    i = n
    while i:
        if i % 2:
            M = times(step, M)
        i //= 2
        if i:
            step = times(step, step)
    U = M[::-1]
    scale = (2 * m) ** (2 * n)
    (a, b, c), (d, e, f), (g, h, i) = U
    trace = a + e + i
    second = a * e + a * i + e * i - b * d - c * g - f * h
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    assert det == -((2 * m) ** (4 * n)) * (2 * k) ** (2 * n)
    return U, scale, trace, second, det


def certificates():
    # Castorrini and Dolmaire, arXiv:2512.24812v2, Table B.1.
    table = {
        2: (0.127544097592, 0.171572875254),
        3: (0.094519407247, 0.101020514434),
        4: (0.084187027764, 0.086427233726),
        50: (0.071877720764, 0.071878659328),
        100: (0.071817111936, 0.071817229586),
    }
    prev = 1.0
    for n in range(2, 126):
        lower, upper = bounds(n)
        assert lower < upper < prev
        prev = lower
        if n in table:
            assert max(abs(a - b) for a, b in zip(table[n], (lower, upper))) < 1.1e-12
            print(f"n={n:3d} lower {lower:.14f} upper {upper:.14f}")
        # Bracket the two algebraic signs directly on J(BA)^n.
        for sign in (-1, 1):

            def rational(x, sign=sign):
                return Q(round(x * 10**14) + sign * 2, 10**14)

            _, _, trace, second, det = matrices(n, rational(lower))
            assert sign * (trace * second - det) > 0
            U, *_ = matrices(n, rational(upper))
            assert sign * U[1][0] > 0
    print("exact matrix brackets passed for n=2..125")
    limit = (7 - 4 * math.sqrt(3)) * math.pi**2 / 6
    lo, hi = bounds(1000)
    approx = 1000**3 * (hi - lo)
    print(f"n=1000 scaled width {approx:.8f}, predicted limit {limit:.8f}")
    assert abs(approx / limit - 1) < 0.002


def initialize(n, r):
    U, scale, t, b, d = matrices(n, Q(r))
    # Decimal conversion of a single scaled integer in each coefficient.
    t, b, d = D(t) / D(scale), D(b) / D(scale**2), D(d) / D(scale**3)

    def chi(x):
        return ((x - t) * x + b) * x - d

    def root(L, H):
        start = chi(L) > 0
        assert (chi(H) > 0) != start
        for _ in range(500):
            m = (L + H) / 2
            if m == L or m == H:
                break
            if (chi(m) > 0) == start:
                L = m
            else:
                H = m
        return m

    w = (r**n).sqrt()
    lam = root(w, D(1))
    mu = root(D(0), w)
    nu = d / (lam * mu)
    U = [[D(x) / D(scale) for x in row] for row in U]
    q2 = -U[1][0] / (lam - U[1][1])
    q3 = (-U[2][0] + U[2][1] * q2) / lam
    q = [D(-1), q2, q3]
    p = [D(1), D(0), -nu]
    return p, q, lam, mu, nu


def simulate(n, number, steps, perturbation, neutral=False):
    # Direct event selection in the original four velocities, no prescribed schedule.
    r = D(number)
    p, q, lam, mu, nu = initialize(n, r)
    if neutral:
        assert abs(mu + nu) < D("1e-90")
    else:
        assert (mu > -nu) == (bounds(n)[0] < float(r))
    p[2] *= 1 + perturbation
    if not neutral:
        q[1] *= 1 + perturbation / 7
    v = [D(0), q[0], sum(q[:2]), sum(q)]
    errors = []
    elapsed = []
    signs = []
    for half in range(steps):
        duration = D(0)
        for j in range(2 * n):
            velocity = [v[i + 1] - v[i] for i in range(3)]
            possible = sorted((-p[i] / z, i) for i, z in enumerate(velocity) if z < 0)
            if not possible:
                return half
            dt, i = possible[0]
            assert dt > 0 and (len(possible) == 1 or possible[1][0] > dt)
            if i != (j % 2 if half % 2 == 0 else 2 - j % 2):
                return half
            duration += dt
            p = [g + dt * w for g, w in zip(p, velocity)]
            p[i] = D(0)
            assert min(p) >= 0
            change = (1 + r) * velocity[i] / 2
            v[i] += change
            v[i + 1] -= change
        a, c = (0, 2) if half % 2 == 0 else (2, 0)
        signs.append(p[a] / p[c] / (-nu) - 1)
        errors.append(abs(signs[-1]))
        elapsed.append(duration)
    if perturbation == 0:
        assert max(errors) < D("1e-70")
        assert all(abs(b / a - mu / lam) < D("1e-70") for a, b in pairwise(elapsed))
    elif neutral:
        assert all(a * b < 0 for a, b in pairwise(signs))
        assert max(abs(z - signs[i % 2]) for i, z in enumerate(signs)) < D("1e-80")
        print("near lower edge, relative gap-ratio deviations alternate", *map(float, signs[:4]))
    else:
        assert errors[-1] < errors[0] / 100
    return steps


if __name__ == "__main__":
    assert __debug__
    certificates()
    getcontext().prec = 160
    for n in (2, 3, 4, 10, 20):
        lo, hi = bounds(n)
        r = str((lo + hi) / 2)
        exact = simulate(n, r, 8, D(0))
        perturbed = simulate(n, r, 32, D("1e-7"))
        assert (exact, perturbed) == (8, 32)
        print(f"n={n:2d}, r={r}, {2 * n * perturbed} freely selected perturbed impacts agree")
    low, high = D("0.12"), D("0.14")
    for _ in range(330):
        mid = (low + high) / 2
        _, _, trace, second, det = matrices(2, Q(mid))
        if trace * second < det:
            low = mid
        else:
            high = mid
    assert simulate(2, mid, 48, D("1e-3"), neutral=True) == 48
    escaped = simulate(2, "0.12", 100, D("1e-5"))
    print("below lower edge, perturbed orbit broke pattern after", escaped, "half periods")
    assert 0 < escaped < 100
