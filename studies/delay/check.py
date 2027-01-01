# /// script
# requires-python = ">=3.12"
# dependencies = ["mpmath==1.4.1"]
# ///
"""Reproduce the five-image and perturbation experiments. No network I/O."""

from math import comb
import mpmath as mp

mp.mp.dps = 40
D = mp.mpf
a, d = D(1) / 20, D(1) / 1000
C3 = mp.beta(D(1) / 2, D(1) / 4)
C5 = D(4) / 3
Cb = mp.beta(D(1) / 2, 6) / 2


def U(x, y, z):
    r = x * x + y * y + z * z
    return (
        (1 + r) ** D("-.5")
        - (1 + r) ** D("-.75") / C3
        - a * (x * x - y * y) * (1 + r) ** D("-2.5") / C5
        - d * x * y * max(0, 1 - 4 * r) ** 5 / Cb
    )


def psi(x, y):
    s = x * x + y * y
    return (
        mp.log1p(s)
        + (1 + s) ** D("-.25")
        + a * (x * x - y * y) / (1 + s) ** 2
        + d * x * y * max(0, 1 - 4 * s) ** D("5.5")
    )


def axis(s, sign):
    return (
        2 / (1 + s)
        - D(".5") / (1 + s) ** D("1.25")
        + sign * 2 * a * (1 - s) / (1 + s) ** 3
        - 1
    )


def bisect_positive(f, x, y):
    assert f(x) > 0 and f(y) < 0
    for i in range(127):
        z = (x + y) / 2
        if f(z) > 0:
            x = z
        else:
            y = z
    return (x + y) / 2


def analyze_images():
    sx, sy = [
        mp.findroot(lambda s: axis(s, sign), (D(".25"), D(1))) for sign in (1, -1)
    ]
    x, y = mp.sqrt(sx), mp.sqrt(sy)
    images = [(D(0), D(0)), (x, D(0)), (-x, D(0)), (D(0), y), (D(0), -y)]
    taus = []
    matrices = []
    for X, Y in images:
        tau = lambda w, v: (w * w + v * v) / 2 - psi(w, v)
        assert abs(mp.diff(tau, (X, Y), (1, 0))) + abs(
            mp.diff(tau, (X, Y), (0, 1))
        ) < D("1e-30")
        A, B, C = [mp.diff(tau, (X, Y), i) for i in ((2, 0), (1, 1), (0, 2))]
        assert abs(A * C - B**2) > D("1e-3")
        matrices.append([A, B, C])
        taus.append(tau(X, Y))
        assert U(X, Y, 0) > D(".52")
    span = mp.det(mp.matrix([matrices[j] for j in (0, 1, 3)]))
    print("five images, x, y, determinant", mp.nstr([x, y, span], 12))
    print("delays vs center", mp.nstr([t - taus[0] for t in taus], 12))
    assert abs(span) > D("1e-4") and taus[1] < taus[3] < taus[0]
    return x, y, taus


def profile(x, y, t):
    # Direct z column integration in z=sinh(w) with moving outer boundary.
    zmax = bisect_positive(lambda z: U(x, y, z) - t, D(0), D(2) / t)
    zb = mp.sqrt(max(0, D(".25") - x * x - y * y))
    breaks = sorted(set((D(0), mp.asinh(zb), mp.asinh(zmax))))
    return 2 * mp.quadgl(lambda w: (U(x, y, mp.sinh(w)) - t) ** 3 * mp.cosh(w), breaks)


def check_sources(points, x, y):
    # Trace all selected rays to the source. Recover five roots from
    # the five central branches, and check spanning for each such source.
    def tau(q, r):
        return (q * q + r * r) / 2 - psi(q, r)

    def source(q, r):
        return (mp.diff(tau, (q, r), (1, 0)), mp.diff(tau, (q, r), (0, 1)))

    starts = [(D(0), D(0)), (x, D(0)), (-x, D(0)), (D(0), y), (D(0), -y)]
    spans = []
    for index, (u, v) in enumerate(points):
        s, t = source(u, v)

        def residual(q, r):
            a1, a2 = source(q, r)
            return a1 - s, a2 - t

        roots = [mp.findroot(residual, init) for init in starts]
        blocks = []
        for (w, z), (w0, z0) in zip(roots, starts):
            assert abs(w - w0) + abs(z - z0) < D(".09")
            A, B, C = [mp.diff(tau, (w, z), i) for i in ((2, 0), (1, 1), (0, 2))]
            assert abs(A * C - B * B) > D("1e-3")
            blocks.append([A, B, C])
        assert mp.norm(roots[int(index >= 4)] - mp.matrix([u, v])) < D("1e-26")
        minors = [
            abs(mp.det(mp.matrix([blocks[i] for i in rows])))
            for rows in [(0, 1, 3), (0, 2, 3), (1, 2, 4)]
        ]
        spans.append(max(minors))
    print("minimum sampled max of three span minors", mp.nstr(min(spans), 10))
    assert min(spans) > D("1e-5")


def recover(x, y, taus):
    # A distorted reference with mass-sheet factor 4/5 and a local potential step.
    lam = D(".8")
    step = D(".013")
    C = D("1.7")
    delay = taus[0] - taus[1]
    delay_ref = lam * delay - step
    points = []
    matrix = []
    for j, (u, v) in enumerate(
        [(0, 0), (2, 0), (0, 2), (-1, -1), (0, 0), (2, 1), (-1, 2), (-1, -2)]
    ):
        X = (0 if j < 4 else x) + D(u) / 500
        Y = D(v) / 500
        flag = int(j < 4)
        q = (X * X + Y * Y) / 2
        ref = lam * psi(X, Y) + (1 - lam) * q + step * flag
        matrix.append([1, X, Y, X * X - Y * Y, X * Y, ref, q, flag])
        points.append((X, Y))
    check_sources(points, x, y)
    A = mp.matrix(matrix)
    W = A**-1
    print(
        "evaluation matrix infinity condition",
        mp.nstr(mp.mnorm(A, "inf") * mp.mnorm(W, "inf"), 9),
    )

    def estimate(derived):
        vals = W * mp.matrix(derived)
        c = vals[5] + vals[6]
        factor = (vals[5] * delay_ref - vals[7]) / (c * delay)
        return c, factor

    print("s, fitted C, H/H0, abs error, abs error with plain D1")
    errors, simple = [], []
    stencil = [11, -27, 21, -5]
    # Constants and affine terms disappear in a second difference.
    # The quadratic fixes the normalization. The quartic is the unknown
    # second moment of the effective truncation level in equation (9).
    moments = [sum(c*j**r for j,c in enumerate(stencil,1)) for r in (0,1,2,4)]
    assert moments == [0, 0, 12, 0], "stencil loses trace cancellation or normalization"
    cache = {}
    for s in [D(1) / 2**j for j in range(5, 12)]:
        Z = []
        base = []
        for j, (X, Y) in enumerate(points):
            G = []
            for k in range(1, 5):
                t = k * s
                if (j, t) not in cache:
                    cache[j, t] = C * profile(X, Y, t)
                G.append(cache[j, t])
            Z.append(-mp.fdot(G, stencil) / (36 * s * s))
            base.append(-mp.fdot(G, [1, -2, 1, 0]) / (6 * s * s))
        c, v = estimate(Z)
        _, v0 = estimate(base)
        err = abs(v - 1)
        print(*(mp.nstr(z, 13) for z in (s, c, v, err, abs(v0 - 1))), flush=True)
        errors.append(err)
        simple.append(abs(v0 - 1))
    assert errors[-1] < D("3e-9") and errors[-1] < errors[0] / 10000, (
        "failed recovery on the eight calibrated rays"
    )
    assert errors[-1] < simple[-1] / 300, "no gain from trace cancellation"


def shifted_slabs(x):
    # One angular ray on a smooth plateau. The normalized profile change
    # maximizes at t=0 here. Integrate the difference without cancellation.
    Rvals = [64, 256, 1024, 4096, 16384]
    print("R, column shift, profile shift, rescaled profile shift")
    shifts, pairs = [], []

    def h(w):
        return (w - 1) ** 6 * (2 - w) ** 6 / mp.beta(7, 7)

    for R in Rvals:

        def change(w):
            return D(R) ** D("-3.5") * h(w)

        def delta(w):
            u, v = U(x, 0, R * w), change(w)
            return v * (3 * u * u + 3 * u * v + v * v)

        col = R * mp.quadgl(change, [1, 2])
        flux = R * mp.quadgl(delta, [1, 2])
        assert abs(col * R ** D("2.5") - 1) < D("1e-25")
        assert D(1) / R + 4 * R ** D("-3.5") < D(2) / R  # h≤4, cutoff at b=2/R
        scaled = flux * R ** D("4.5")
        shifts.append(scaled)
        pairs.append((col, flux))
        print(R, *(mp.nstr(z, 11) for z in (col, flux, scaled)))
    lim = 3 * mp.quadgl(lambda w: h(w) / w**2, [1, 2])
    assert abs(shifts[-1] - lim) < D(".006") and shifts[-1] > shifts[0]
    print("scaled limit", mp.nstr(lim, 11))
    # For p=2, delta=1/2, compare the claimed exponent against the
    # log slope of actual integrated column and line changes.
    rate = D(5)/9
    col0, flux0 = pairs[-2]
    col1, flux1 = pairs[-1]
    slope = mp.log(col1/col0)/mp.log(flux1/flux0)
    assert abs(slope-rate) < D("0.001"), "far-slab response contradicts stated exponent"
    print("last measured column versus profile log slope",mp.nstr(slope,12))


def exact_shape():
    # Independent polynomial transport problem. L(v)=(1-v)(2-v) for
    # 0<=v<=1 and h an integral-one beta bump on [3/5,4/5]. Then
    # T_{h'''/2} L(u)=h(1-u)+h'(1-u)/2. Integrate EXACT coefficients.
    from fractions import Fraction as Q

    def power(a, b, n):
        return [comb(n, j) * a ** (n - j) * b**j for j in range(n + 1)]

    def product(a, b):
        c = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i + j] += x * y
        return c

    def area(a, lo, hi):
        return sum(x * (hi**j - lo**j) / j for j, x in enumerate(a, 1))

    def h(w, v):
        return [
            60060 * x
            for x in product(power(5 * w - 3, 5 * v, 6), power(4 - 5 * w, -5 * v, 6))
        ]

    def transport(t):
        H = h(1 - t, -1)
        return [x - (j + 1) * y / 2 for j, (x, y) in enumerate(zip(H, H[1:] + [Q(0)]))]

    lo, hi = Q(3, 5), Q(4, 5)
    assert area(h(Q(0), 1), lo, hi) == 1
    assert area(transport(Q(0)), 1 - hi, 1 - lo) == 1
    count = 0
    for j in range(101):
        t = Q(j, 100)
        L = product(power(1 - t, -1, 1), power(2 - t, -1, 1))
        loss = area(product(h(Q(0), 1), L), lo, max(lo, min(hi, 1 - t)))
        gain = area(
            product([0, 0, 1], transport(t)), max(0, 1 - hi - t), max(0, 1 - lo - t)
        )
        # At these t the mixed term is zero by disjoint supports.
        assert 1 - lo - t < lo and loss == gain
        count += int(loss != 0)
    assert count == 40
    print("exact line profiles, 101 integer-grid tests, nonzero exchanges", count)


if __name__ == "__main__":
    x, y, taus = analyze_images()
    recover(x, y, taus)
    shifted_slabs(x)
    exact_shape()
