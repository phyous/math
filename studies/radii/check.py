# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Ball certificate for the comparison chart and branch radius bounds.

Run with uv run --python 3.12 check.py. The check is part of the proof.
All interval predicates are strict. Failed predicates trigger subdivision
or an exception. Decimal seeds provide brackets, never proof decisions.
"""

from math import exp, isclose, log, pi, sqrt

from flint import arb as A
from flint import arb_poly as P
from flint import ctx

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def series(N, k):
    """Taylor coefficients in t, polynomials in sigma − 1/2."""
    s = P([A(0.5), 1])
    e = 1 - s
    X = [P([A(1) / 3])]
    Z = [s]
    S = []
    H = []
    I = [P([1])]
    U = []
    V = []
    for n in range(N):
        S.append(X[-1] + Z[-1])
        H.append(2 * Z[-1] + (e if n == 0 else 0))
        U.append(2 * X[-1] + (k if n == 0 else 0))
        a = P([])
        b = P([])
        for j in range(n + 1):
            a += S[n - j] * H[j]
            b += U[n - j] * I[j]
            if j:
                a += U[n - j] * V[j - 1]
        I.append(b)
        V.append(a)
        # U=k+2X, Zdot: (1−tU)(1−kt)(−2Z')=(X+Z)(e+2Z)
        Z.append((2 * n * k * Z[n] - a) * (A(1) / (2 * n + 2)))
        X.append((Z[-1] + 2 * k * n * X[-1]) * (A(1) / (2 * n + 5)))
    return X, Z, I


k = A(1) / 2
order = 146
bands = 32
h = A(1) / bands
Qorder = 18


def upper(s):
    return (
        (4 * s + A(5) / 16)
        .min(A(5) / 8 + A(21) * s / 8)
        .min(A(3) / 2 + A(21) * s / 16)
        .min(A(11) / 4)
    )


def tile(s, T, coeff):
    """Prove a tail estimate on one complex bidisk. Keep the q jets needed later."""
    q = P([s - A(0.5), h])
    n = order

    def lifted(rows):
        return [[a for a in v(q).coeffs()] for v in rows]

    def norm(rows):
        return [
            (sum(a.abs_upper() for a in row)).upper() * T**i
            for i, row in enumerate(rows)
        ]

    def tail(a, b, m):
        """Upper bounds for product terms of total t degree at least m."""
        r = sum(b[m:])
        total = A(0)
        for i in range(len(a)):
            total += a[i] * r
            if i < m:
                r += b[m - i - 1]
        return total

    polys = [lifted(rows) for rows in coeff]
    x, z, i = [norm(rows) for rows in polys]
    U = [2 * a * T for a in x]
    U[0] += k * T
    err = tail(U, i, n)
    assert err < 1
    inv = sum(i) / (1 - err)
    S = [a + b for a, b in zip(x, z)]
    H = [2 * a for a in z]
    H[0] += 1 - s + h
    V = [2 * j * z[j] / T + 2 * (j - 1) * k * z[j - 1] for j in range(1, n + 1)] + [
        2 * n * k * z[n]
    ]
    R = tail(S, H, n) + tail(U, V, n - 1) + 2 * n * k * z[n]
    L = 1 / ((2 * n + 5) * (1 - k * T))
    tol = A("1e-11")
    assert 2 * T * L * tol * inv < 1
    err = (
        T
        * inv
        / (2 * (n + 1) * (1 - k * T) * (1 - 2 * T * L * tol * inv))
        * (
            R
            + tol
            * (2 * sum(S) + sum(H) + (sum(H) + 2 * T * sum(V)) * L + 2 * (1 + L) * tol)
        )
    )
    assert L < 1 and err < tol, (s, err)

    # On real cells |q| <= 1/2. Error constants (1,1,3) maximize falling
    # factorial times (1/2)^(j-b) for the b-th derivative, b=0,1,2.
    def transverse(rows):
        bars = [
            P([row[j] if j < len(row) else A(0) for row in rows])
            for j in range(Qorder + 1)
        ]
        extra = A(0)
        for i, row in enumerate(rows):
            extra += sum(a.abs_upper() for a in row[Qorder + 1 :]) * T**i

        def rem(b):
            return A(
                0,
                (
                    tol * [1, 1, 3][b]
                    + extra * ((A(0.5) ** (Qorder + 1 - b)) * ((Qorder + 1) ** b))
                )
                / h**b,
            )

        return bars, [rem(0), rem(1), rem(2)]

    return [transverse(rows) for rows in polys[:2]]


def evaluate(model, q, t):
    # Simultaneous Horner for value and first two sigma derivatives.
    vals = [p(t) for p in model[0]]
    f = d = b = A(0)
    for a in reversed(vals):
        b = b * q + 2 * d
        d = d * q + f
        f = f * q + a
    err = model[1]
    return f + err[0], d / h + err[1], b / (h * h) + err[2]


def signs(s, u, X, Z, X1, Z1, X2, Z2):
    """Return None if the box certifies every applicable implication."""
    D = 1 - 2 * u * X
    if not (X > 0 and D > 0):
        return "xd"
    if Z < 0:
        return None
    e = 1 - s
    a = u * (X + Z) / D
    t = Z + e - X
    w = 2 * Z + e
    g = 2 * Z - a * w
    pp = 2 * e * X1 + t
    qq = 2 * e * Z1 + g
    N = a * w * pp + t * qq
    E = t * Z1 - g * X1
    J = N + (X + Z) * qq
    if J < 0:
        return None
    if not (u < upper(s) and E > 0 and pp > 0 and N > 0 and w > 0 and X + Z > 0):
        return "init"
    # A loose auxiliary cut for the explicit two-branch example.
    if not (s < A("0.8") or Z > A("0.001")):
        return "cut"
    a1 = u * (X1 * (1 + 2 * a) + Z1) / D
    t1 = Z1 - 1 - X1
    w1 = 2 * Z1 - 1
    g1 = 2 * Z1 - a1 * w - a * w1
    pp1 = 2 * e * X2 - 2 * X1 + t1
    qq1 = 2 * e * Z2 - 2 * Z1 + g1
    N1 = (a1 * w + a * w1) * pp + a * w * pp1 + t1 * qq + t * qq1
    K = qq / N
    K1 = (qq1 - N1 * K) / N
    U = (1 + 2 * u * Z) / (X + Z)
    B = U * K / D - 2 * X / (X + Z) * K * K
    F = -U / D + (1 - 2 * Z / (X + Z)) * K - 2 * X * K * K
    if not ((g + a * t) * (K1 - B * X1) - (Z1 + a * X1) * F > 0):
        return "V"
    if not (J > 0 or Z > 0) and not (K - X * (g * K1 - Z1 * (F + t * B)) / E < 0):
        return "turn"
    return None


def certify(coeff, i):
    s = (i + A(0.5)) * h
    umax = upper(s + h / 2)
    T = umax / (1 + k * umax)
    ctx.prec = 512
    model = tile(s, T, coeff)
    ctx.prec = 72
    counts = {}

    def test(u0, u1, q0, q1, depth=0):
        u = A(u0).union(A(u1))
        q = A(q0).union(A(q1))
        t = (u0 / (1 + k * u0)).union(u1 / (1 + k * u1))
        X, X1, X2 = evaluate(model[0], q, t)
        Z, Z1, Z2 = evaluate(model[1], q, t)
        why = signs(s + h * q, u, X, Z, X1, Z1, X2, Z2)
        counts[why] = counts.get(why, 0) + 1
        if not why:
            return
        if depth >= 30:
            raise ValueError(why, s + h * q, u, X, Z, X1, Z1, X2, Z2)
        if (u1 - u0) >= h * 4 * (q1 - q0):
            mid = (u0 + u1) / 2
            test(u0, mid, q0, q1, depth + 1)
            test(mid, u1, q0, q1, depth + 1)
        else:
            mid = (q0 + q1) / 2
            test(u0, u1, q0, mid, depth + 1)
            test(u0, u1, mid, q1, depth + 1)

    test(A(0), umax, A(-0.5), A(0.5))
    return counts


def surface(model, s0, si):
    # si is an interval in a single band. Bracket every surface by endpoint signs.
    q = (si - s0) / h

    def numbers(u):
        t = u / (1 + k * u)
        X, X1, _ = evaluate(model[0], q, t)
        Z, Z1, _ = evaluate(model[1], q, t)
        return X, Z, X1, Z1

    lo, hi = A(0), upper(si.lower())
    assert numbers(lo)[1] > 0 and numbers(hi)[1] < 0, si
    for _ in range(50):
        mid = (lo + hi) / 2
        z = numbers(mid)[1]
        if z < 0:
            hi = mid
        elif z > 0:
            lo = mid
        else:
            break
        # Only strict endpoint signs validate each change of bracket.
    u = lo.union(hi)
    X, _, X1, Z1 = numbers(u)
    e = 1 - si
    C = u * X
    t = e - X
    a = C / (1 - 2 * C)
    P = 2 * e * X1 + t
    Q = 2 * e * Z1 - a * e
    J = e * (a * P + Q)
    return C, C * (e * u).sqrt(), J


def boundary(coeff):
    ctx.prec = 512
    m_cache = {}

    def prepare(sv):
        center = A(sv)
        i = int(float(center) * bands)
        s = (i + A(0.5)) * h
        assert abs(center - s) < h / 2
        u = upper(s + h / 2)
        if i not in m_cache:
            m_cache[i] = tile(s, u / (1 + k * u), coeff)
        return m_cache[i], s, center

    model, s0, s = prepare("0.669868649")
    b = A("0.000000025")
    assert abs(s - s0) + b < h / 2
    assert surface(model, s0, s - b)[2] > 0 and surface(model, s0, s + b)[2] < 0
    Cm, Mm, _ = surface(model, s0, (s - b).union(s + b))
    print("Maximum compactness", Cm.str(9), "R/M", (1 / Cm).str(9))
    assert Cm > A("0.35404") and Cm < A("0.35405")
    assert abs(1 / Cm - A("2.82452")) < A("0.00001")
    bounds = {
        25: ("7.986", "0.001"),
        50: ("4.9691", "0.0001"),
        70: ("3.9120", "0.0001"),
        90: ("3.21532", "0.00002"),
        95: ("3.05673", "0.00002"),
    }
    # Finite version of (14). First solve the entire low-density star.
    delta = A(1) / 200
    eps = delta**5
    mb, s0, _ = prepare("0.005")
    sigma = delta / (1 + delta)
    assert abs(sigma - s0) < h / 2
    _, Ml, Il = surface(mb, s0, sigma)
    Ml /= (4 * A.pi() * eps).sqrt()
    assert Il > 0 and Ml > 266
    ceiling = 2 * (1 + delta) * delta / (1 - 3 / (32 * A.pi() * Ml**2))
    assert ceiling < A("0.0101")

    # The unit central pressure high-density core has sigma=1/2.
    # Bound x and k where p=p_b by the chart up to that pressure.
    mb, s0, _ = prepare("0.499")
    assert s0 + h / 2 == A(0.5)
    lo = A("1.53501")
    hi = A("1.53503")
    zb = (1 + delta) * delta * eps / 2
    assert evaluate(mb[1], A(0.5), lo / (1 + k * lo))[0] > zb
    assert evaluate(mb[1], A(0.5), hi / (1 + k * hi))[0] < zb
    u = lo.union(hi)
    X, X1, _ = evaluate(mb[0], A(0.5), u / (1 + k * u))
    _, Z1, _ = evaluate(mb[1], A(0.5), u / (1 + k * u))
    a = u * (X + zb) / (1 - 2 * u * X)
    t = zb + A(0.5) - X
    w = 2 * zb + A(0.5)
    P = X1 + t
    H = Z1 + 2 * zb - a * w
    N = a * w * P + t * H
    assert u * X > A("0.328") and u * X < A("0.331")
    assert abs(H / (u * N)) < A("0.2") and u / 2 < A("0.8")
    print("Finite example. Low mass", Ml.str(9), "heavy ceiling", ceiling.str(7))
    points = [
        (10, "0.038804419"),
        (25, "0.082594731"),
        (50, "0.166092877"),
        (70, "0.259213208"),
        (80, "0.324541491"),
        (90, "0.417767725"),
        (95, "0.488726439"),
    ]
    for j, sval in points:
        model, s0, s = prepare(sval)
        b = A("0.000002")
        assert abs(s - s0) + b < h / 2
        x1, y1, J1 = surface(model, s0, s - b)
        x2, y2, J2 = surface(model, s0, s + b)
        assert J1 > 0 and J2 > 0
        assert y1 < Mm * j / 100 and y2 > Mm * j / 100, (j, y1, Mm * j / 100, y2)
        C = x1.union(x2)
        if j in bounds:
            v, tol = bounds[j]
            assert abs(1 / C - A(v)) < A(tol)
        print(f"{j}% of maximum mass", C.str(8), "R/M", (1 / C).str(8))


def rk4(f, t, y, h):
    def shift(k, d):
        return tuple(a + d * b for a, b in zip(y, k))

    a = f(t, y)
    b = f(t + h / 2, shift(a, h / 2))
    c = f(t + h / 2, shift(b, h / 2))
    d = f(t + h, shift(c, h))
    return tuple(
        u + h * (v + 2 * w + 2 * x + z) / 6 for u, v, w, x, z in zip(y, a, b, c, d)
    )


def linear_core(pc, cutoff, n):
    # Linear EOS with unit surface density. Evolve the Eulerian variations
    # in the radial coordinate, independently of the validated chart.
    def slope(r, y):
        m, p, u, v = y
        if r == 0:
            return (0.0,) * 4
        D = 1 - 2 * m / r
        z = 4 * pi * r * r * p
        g = (m / r + z) / (r * D)
        return (
            4 * pi * r * r * (1 + p),
            -(1 + 2 * p) * g,
            4 * pi * r * r * (1 + 2 * p) * v,
            -(1 + 2 * z) * u / (r * D) ** 2 - 4 * pi * r * (1 + 2 * p) * v / D,
        )

    state = (0.0, pc, 0.0, 1.0)
    h = min(0.5, sqrt(pc)) / n
    for i in range(n):
        r = i * h
        proposal = rk4(slope, r, state, h)
        if proposal[1] <= cutoff:
            low, high = 0.0, h
            for _ in range(50):
                mid = (low + high) / 2
                if rk4(slope, r, state, mid)[1] > cutoff:
                    low = mid
                else:
                    high = mid
            m, p, u, v = rk4(slope, r, state, mid)
            r += mid
            x = m / r
            z = 4 * pi * r * r * p
            d = 4 * pi * r * r * (1 + p)
            A = (x + z) / (1 - 2 * x)
            w = v / A
            j = u / r + (d - x) * w
            return r, x, j, w
        state = proposal
    raise RuntimeError("radius bound exceeded")


def shell(delta, n):
    # Smooth rise of rho-p, followed outwards over the transition and coat.
    eps = delta**5
    scale = delta * eps
    r, x, j, w = linear_core(1.0, scale * (1 + delta), n)
    initial = j + (x + 4 * pi * r * r * scale * (1 + delta)) * w
    assert initial > 0 and j > 0

    def slope(v, state):
        l, x, j, w = state
        t = (v - 1) / delta
        f = (
            0.0
            if t <= 0
            else 1.0
            if t >= 1
            else exp(-1 / t) / (exp(-1 / t) + exp(-1 / (1 - t)))
        )
        p = scale * v
        density = p + eps + (1 - eps) * f
        factor = 4 * pi * exp(2 * l)
        d = factor * density
        z = factor * p
        D = 1 - 2 * x
        A = (x + z) / D
        L = -scale / (A * (density + p))
        wd = -(1 + 2 * z) * j / (D * (x + z)) - 2 * z * w / (x + z)
        jd = 2 * d * w - j + (d - x) * wd
        return (L, (d - x) * L, jd * L, wd * L)

    state = (log(r), x, j, w)
    for v0, length in [(1 + delta, delta), (1.0, 1.0)]:
        for i in range(n):
            state = rk4(slope, v0 - length * i / n, state, -length / n)
            l, x, j, w = state
            z = 4 * pi * exp(2 * l) * scale * (v0 - length * (i + 1) / n)
            assert j > 0 and j + (x + z) * w > 0
    return exp(l) * x, x, j, j + x * w


def diagnostic(n):
    # Differentiate the linear mass-radius map by centered finite differences.
    for pc in [0.05, 0.3, 1.0, 2.0, 3.0]:
        r, x, j, w = linear_core(pc, 0, n)
        a = 1e-5
        rp, xp, *_ = linear_core(pc + a, 0, n)
        rm, xm, *_ = linear_core(pc - a, 0, n)
        assert isclose(j, (1 + 2 * pc) * (xp - xm) / (2 * a), abs_tol=4e-5)
        assert isclose(w, (1 + 2 * pc) * log(rp / rm) / (2 * a), abs_tol=4e-5)
        assert (j + x * w > 0) == (pc < 2.03)
        if pc < 2.03:
            assert j > 0 and 1 + x * w / j < 1.5
    rows = []
    for delta in [0.04, 0.02, 0.01, 0.005]:
        r, x, j, w = linear_core(delta, 0, n)
        assert j + x * w > 0
        ml = r * x / sqrt(delta**5)
        mh, ch, _, _ = shell(delta, n)
        heavy_ceiling = (1 + delta) * 2 * delta / (1 - 3 / (32 * pi * ml**2))
        assert x < heavy_ceiling < ch and ml > mh
        rows.append((ml, x, heavy_ceiling, mh, ch))
    return rows


if __name__ == "__main__":
    ctx.prec = 512
    coeff = series(order, k)
    boundary(coeff)
    stats = [certify(coeff, i) for i in range(bands)]
    print(
        "Validated", bands, "bands and", sum(v[None] for v in stats), "terminal boxes"
    )
    print("Numerical diagnostic only. Low mass, C, heavy ceiling, reference mass and C")
    for u0, u1 in zip(diagnostic(1024), diagnostic(2048)):
        assert all(isclose(a, b, rel_tol=2e-6) for a, b in zip(u0, u1))
        print(" ".join(f"{x:.9g}" for x in u1))
