# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0", "numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Validated climate orbits and two-trajectory estimator.

Run uv run --python 3.12 check.py. This is part of the proof.
The optional --bdf switch instead runs the floating-point comparison.
"""

import math
import sys
import time

import numpy as np
from flint import arb as B
from flint import arb_mat as Mat
from flint import arb_series as Series
from flint import ctx

ctx.prec = 150
ctx.cap = 42
I = Mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
if not __debug__:
    raise RuntimeError("Enable assertions for the proof.")


def norm(M):
    return max(float(x.abs_upper()) for x in M.entries())


def fmt(M, n=12):
    return ",".join(x.str(n) for x in M.entries())


class Model:
    def __init__(self, mix=0, tf=275, seconds=31557600):
        self.tf = (B(tf) - 273) / 5
        self.s = B(seconds) / 10**9
        self.h = B(1) / 1000
        self.pi = 1 / B.pi()
        u = B(1) / 2 + B(3).atan() * self.pi
        a = B(241) / 1000 + mix * (B(3) / 5 - B(2) * u / 5 - B(241) / 1000)
        self.c = B(273) / 2 + 33 - 1365 * (1 - a) / 4
        self.v = (B(62831) / 1000 + mix * (70 * u - B(62831) / 1000)) / 300000
        self.k = B(70) / 300000

    def field(self, v):
        x, y, z = v.entries()
        w = B(0.5) + self.pi * x.atan()
        return Mat(
            3,
            1,
            [
                self.s * (self.c + B(136.5) * w + 8 * y - 50 * z - 11 * x),
                self.v * (-y).exp() - self.k * w * ((x - 3 - y) / 2).exp(),
                self.h * (((x - self.tf) / 2).tanh() - z),
            ],
        )

    def jet(self, vec, n, var=True):
        """Taylor coefficients and optionally the initial-state derivatives."""
        assert 0 < n < ctx.cap
        x, y, z = ([v] for v in vec.entries())
        for j in range(n):
            m = j + 1
            u = Series(x, m)
            v = Series(y, m)
            w = Series(z, m)
            a = self.pi * u.atan() + 0.5
            t = 1 - 2 / (1 + (u - self.tf).exp())
            g = self.k * ((u - 3 - v) * 0.5).exp()
            r = self.v * (-v).exp()
            x.append(self.s * (self.c + 136.5 * a + 8 * v - 50 * w - 11 * u)[j] / m)
            y.append((r - a * g)[j] / m)
            z.append(self.h * (t - w)[j] / m)
        vals = [Mat(3, 1, row) for row in zip(x, y, z)]
        if not var:
            return vals
        # Nonconstant entries of the Jacobian along the series.
        da = self.pi / (1 + u * u)
        f = [
            self.s * (136.5 * da - 11),
            -g * (da + a * 0.5),
            a * g * 0.5 - r,
            self.h * 0.5 * (1 - t * t),
        ]
        J = [
            Mat([[f[0][i], 0, 0], [f[1][i], f[2][i], 0], [f[3][i], 0, 0]])
            for i in range(n)
        ]
        J[0][0, 1] = 8 * self.s
        J[0][0, 2] = -50 * self.s
        J[0][2, 2] = -self.h
        M = [I]
        for i in range(n):
            p = J[i]
            for j in range(i):
                p += J[j] * M[i - j]
            M.append(p / (i + 1))
        return vals, M


def ev(P, h):
    v = P[-1]
    for a in reversed(P[:-1]):
        v = a + h * v
    return v


def predict(P, D, n, eps=1.0e-30):
    # Floating-point suggestion only
    b = []
    for j in range(n - 1, n + 1):
        s = max(norm(P[j]), norm(D[j]))
        b.append((eps / max(s, 1e-300)) ** (1 / j))
    return min(30.0, *b)


def section(mdl, x):
    f = mdl.field(x)
    return I - f * Mat([[1, 0, 0]]) / f[0, 0]


nominal_radii = [B(2) ** k for k in (-33, -42, -42)]
wide = Mat(3, 1, [B(0, r) for r in nominal_radii])


def phases(offset=11977):
    p = B("15202.880051952109482225092")
    out = []
    for n in range(26):
        t = offset + 500000 * n
        m = math.floor(t / float(p))
        out.append((n, m, B((t - p * m).mid(), B(2) ** -26)))
    return sorted(out, key=lambda v: float(v[2]))


def bounds(A):
    assert all(v.is_finite() for v in A.entries())
    return Mat(3, 3, [v.abs_upper() for v in A.entries()])


class Track:
    """Compress fixed-time step maps between consecutive sampling phases.

    A cut within a step uses the inverse of the partial derivative
    matrix to transfer back to the beginning of that step. No section
    projection is used for these fixed-time comparisons.
    """

    def __init__(self, off=11977):
        self.offset = off
        self.origin = None
        self.times = phases(off)
        self.cur = 0
        self.cuts = []
        self.data = []
        self.extrema_seen = [False] * 4
        self.log_p0 = (B(3) / 10000).log()
        self.ln10 = B(10).log()

    def ranges(self, start, tube):
        # Bound every point in the accepted interval. At the left endpoint
        # the true orbit is still before the section return, even for the
        # last accepted step. Such points give witnesses in the opposite
        # direction for the four extrema.
        pressure = (self.log_p0 + tube[1, 0]) / self.ln10
        feedback = tube[2, 0]
        assert B("-3.225") < pressure < B("-3.055"), "pressure tube leaves its range"
        assert B("-0.815") < feedback < B("0.235"), "feedback tube leaves its range"
        p = (self.log_p0 + start[1, 0]) / self.ln10
        f = start[2, 0]
        hits = p < B("-3.215"), p > B("-3.065"), f < B("-0.805"), f > B("0.225")
        self.extrema_seen = [old or new for old, new in zip(self.extrema_seen, hits)]

    def step(self, t, h, G, U, Gp, Up, K, jac, point):
        if self.cur < len(self.times):
            n, _m, tau = self.times[self.cur]
            if tau < t + h:
                assert tau > t
                self.cur += 1
                s = tau - t
                vals = point(s)
                J = jac(s)
                self.cuts.append((n, len(self.data), vals, J, J.inv()))
        self.data.append((G, U, Gp, Up * K * G))

    def segments(self, period):
        last = B(0)
        for n, m, tau in self.times:
            assert self.origin is not None
            v = self.origin + 500000 * n - period * m
            assert last < tau < period
            last = tau
            assert tau.contains(v), (n, m, tau, v)
        assert self.cur == 26
        blocks = []
        for i, (n, a, state, J, inv) in enumerate(self.cuts):
            m, b, _target, L, _ = self.cuts[(i + 1) % len(self.cuts)]
            assert a != b
            bound_entries = bounds(inv).entries()
            M = inv
            previous = None
            for j in range(a, b + (len(self.data) if a > b else 0)):
                G, U, Gp, D = self.data[j % len(self.data)]
                if previous is None:
                    M = U * M
                elif previous is not G:
                    M = U * previous * M
                M = D * M
                previous = Gp
                Bn = Gp * M
                assert all(v.is_finite() for v in Bn.entries())
                bound_entries = [
                    max(x, v.abs_upper()) for x, v in zip(bound_entries, Bn.entries())
                ]
            V = L * Bn
            blocks.append((n, m, state, V, Mat(3, 3, bound_entries)))
        return blocks


def rate(Y, R, d):
    # Squared speed in T, log P, f coordinates. Real Taylor remainder for first derivative.
    n = len(Y) - 1
    u, v, w = (
        ev([j * Y[j] for j in range(1, n + 1)], d) + (n + 1) * R * d**n
    ).entries()
    return B(25) * u * u + v * v + w * w


def fraction(hist, P, mix):
    """Strict comparisons over step intervals, counting undecided time neither way."""
    assert all(a < b and z.is_finite() for a, b, z in hist)
    twice = hist + [(a + P, b + P, s) for a, b, s in hist]
    for n in (5, 25):
        tau = B(500000 * n)
        dt = tau - P * int(float(tau / P))
        assert 0 < dt < P
        pos = neg = strong = B(0)
        at = 0
        cutoff = (B(n) / 10).exp()
        for a, b, s in hist:
            while twice[at][1] < a + dt:
                at += 1
            j = at
            up = down = big = True
            while j < len(twice) and not twice[j][0] > b + dt:
                h = twice[j][2]
                up &= h > s
                down &= h < s
                big &= h > s * cutoff
                j += 1
            assert j > at
            if up:
                pos += b - a
            if down:
                neg += b - a
            if big:
                strong += b - a
        lo, hi, large = pos / P, 1 - neg / P, strong / P
        u, v, w = {
            (0, 5): (343, 347, 338),
            (0, 25): (624, 627, 478),
            (1, 5): (214, 222, 169),
            (1, 25): (252, 257, 178),
        }[mix, n]
        assert 1000 * lo > u and 1000 * hi < v and 1000 * large > w
        print(
            "Tangent sign, steps",
            n,
            "between",
            lo.str(7),
            hi.str(7),
            "above 0.1/Myr at least",
            large.str(7),
            flush=True,
        )


SEED = [
    [
        (
            "0.850387855472068907302778453617993594",
            "-0.782446544143741000699935212803207605",
        ),
        (
            "0.859601974223369167599291168107631401",
            "-0.782590027590638656026594088077798646",
        ),
        (
            "0.862745509136567603384990890334625776",
            "-0.783062956980126475952490479695519056",
        ),
    ],
    [
        (
            "0.860466255606387938810727454716317470",
            "-0.782269448772436367646626812935199472",
        ),
        (
            "0.863602752007057027299691577368896834",
            "-0.783044012405036778902342867710241205",
        ),
        (
            "0.866510172973072625100254337746570526",
            "-0.782989912919962777419902959951290104",
        ),
        (
            "0.849002793029631981426072436021823185",
            "-0.783793464130013756713028114643928069",
        ),
    ],
]
E = Mat([[0, 0], [1, 0], [0, 1]])


def chart(p, z):
    return Mat(3, 1, [0, (B(p) * 10 / 3).log(), B(z)]).mid()


def basis(mdl, c, carry):
    def unit(v):
        scale = math.sqrt(sum(t * t for t in v))
        return [t / scale for t in v]

    a = unit([float(t) for t in mdl.field(c).entries()])
    b = [float(carry[i, 1]) for i in range(3)]
    product = sum(t * u for t, u in zip(a, b))
    b = unit([t - product * u for t, u in zip(b, a)])
    d = [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]
    G = Mat([list(row) for row in zip(a, b, d)])
    return G, G.inv()


def pad(m, n, r):
    return Mat(m, n, [B(0, r)] * (m * n))


def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ValueError(x)


def maximum(m):
    assert all(x.is_finite() for x in m.entries())
    return max(x.abs_upper() for x in m.entries())


def flight(mdl, c, target, r, elapsed, track, n=23):
    """One upward return, including all intermediate signs and event time."""
    t = B(0)
    count = 0
    G, U = basis(mdl, c, I)
    q = Mat(3, 1)
    D = U * E
    delta = pad(2, 1, r)
    tol = B(2) ** -91
    tolM = B(2) ** -77
    s = 0
    history = []
    assert mdl.field(c + E * delta)[0, 0] > 0
    while t < 7000:
        err = G * (q + D * delta)
        X = c + Mat(3, 1, [v.union(0) for v in err.entries()])
        if track:
            X += wide
        P = mdl.jet(c, n, False)
        Y, M = mdl.jet(X, n)
        h = B(predict(P, M, n, 1.0e-34))
        # Taylor remainder proof on a proposed tube. The largest-step
        # heuristic above and any retries are independent of acceptance.
        for _ in range(30):
            segment = B(0).union(h)
            tube = ev(Y, segment) + pad(3, 1, tol)
            mtube = ev(M, segment) + pad(3, 3, tolM)
            RP, RM = mdl.jet(tube, n + 1)
            R = RP[-1]
            S = RM[-1] * mtube
            xr = maximum(R * h ** (n + 1))
            mr = maximum(S * h ** (n + 1))
            if xr < tol and mr < tolM:
                break
            ratio = max(float(xr / tol), float(mr / tolM))
            h *= B(
                max(0.2, min(0.9, ratio ** (-1.0 / (n + 1)) * 0.95))
                if math.isfinite(ratio)
                else 0.25
            )
        else:
            raise ValueError("step failed", t, h, tube)
        assert h > B(1) / 10**8 and t + h < 7100
        if track:
            track.ranges(X, tube)
        x, y, z = tube.entries()
        assert x > -14 and x < 25 and y > -5 and y < 12 and z > -1 and z < 1
        count += 1

        def flow(u, P=P, R=R):
            return ev(P, u) + R * u ** (n + 1)

        def jac(u, M=M, S=S):
            return ev(M, u) + S * u ** (n + 1)

        if track and elapsed > 10000:
            # An exactly specified elapsed time in the third flight.
            anchor = B("1672.29835421088353092")
            if t < anchor < t + h:
                u = anchor - t
                J0 = jac(u)
                state = flow(u) + J0 * G * (q + D * pad(2, 1, B(2) ** -61))
                check_anchor(state)
                track.origin = B(track.offset).union(elapsed + anchor)

        # Mean value update in a moving frame.
        C = flow(h)
        K = jac(h)
        cp = C.mid()
        Gp, Up = basis(mdl, cp, K * G)
        A = Up * K * G
        qp = Up * (C - cp) + A * q
        Dp = A * D
        Xp = cp + Gp * (qp + Dp * delta)
        sp = sign(Xp[0, 0])
        if 0 in x:
            direction = sign(mdl.field(Mat(3, 1, [0, y, z]))[0, 0])
            if sp != s:
                assert direction == sp
        else:
            assert sp == s
        if s < 0 and sp > 0:
            guess = h / 2
            for _ in range(7):
                u = ev(P, guess)
                guess = (guess - u[0, 0] / mdl.field(u)[0, 0]).mid()

            def catch(deviation, guess=guess, h=h):
                def pt(dt):
                    return flow(dt) + jac(dt) * deviation

                a = B(2) ** -110
                for _ in range(50):
                    assert 0 < guess - a and guess + a < h
                    if pt(guess - a)[0, 0] < 0 and pt(guess + a)[0, 0] > 0:
                        u = B(guess, a)
                        assert u > 0 and u < h
                        return u, pt(u)
                    a *= 4
                raise ValueError("failed isolating")

            _, output = catch(G * q)
            dfull, allout = catch(err)
            assert mdl.field(allout)[0, 0] > 0
            B1 = E.transpose() * section(mdl, allout) * jac(dfull) * G * D
            e1 = E.transpose() * (output - target)
            print(
                "Return time",
                (t + dfull).str(13),
                "steps",
                count,
                "residual",
                fmt(e1, 3),
                flush=True,
            )
            history.append((t, t + dfull, rate(Y, R, segment)))
            if track:
                track.step(
                    t + elapsed,
                    dfull,
                    G,
                    U,
                    Gp,
                    Up,
                    jac(dfull),
                    jac,
                    lambda u, err=err: flow(u) + jac(u) * err,
                )
            return e1, B1, t + dfull, history
        if track:
            track.step(
                t + elapsed,
                h,
                G,
                U,
                Gp,
                Up,
                K,
                jac,
                lambda u, err=err: flow(u) + jac(u) * err,
            )
        history.append((t, t + h, rate(Y, R, segment)))
        G, U, c, q, D = Gp, Up, cp, qp, Dp
        s = sp
        t += h
    raise RuntimeError("time out")


def dimensional_test(mdl, mix):
    """Independent unscaled comparison to the stated physical equations.

    Langbert et al., 2607.12972v1, (1)-(3) and Table 1.
    Langbert and Apai, 2602.10369v1, (A1)-(A2).
    Each convention uses a Julian year and a natural log of pressure.
    """
    def warm(T):
        return B(1)/2 + ((T-273)/5).atan()/B.pi()

    def albedo(T):
        return B("0.6") - (B("0.6")-B("0.2"))*warm(T)

    alpha0 = albedo(B(288)) if mix else B("0.241")
    V = 70*warm(B(288)) if mix else B("62.831")
    for T,P,f in ((241, "0.0001", "-0.7"), (273, "0.033", "0.1"),
                  (288, "0.0003", "0"), (334, "0.0009", "0.8")):
        T,P,f = B(T),B(P),B(f)
        ratio = P/B("0.0003")
        heat = (1365*(1-albedo(T))/4 - 1365*(1-alpha0)/4
                - B("2.2")*(T-288) + 8*ratio.log() - 50*f)
        bar = V-70*warm(T)*((T-288)/10).exp()*ratio.sqrt()
        feedback = -B("0.001")*(f-((T-275)/10).tanh())
        raw = (heat/B("2e8")*(24*3600)*B("365.25"), bar/10**9, feedback)
        state = Mat(3,1,[(T-273)/5,ratio.log(),f])
        x,y,z = mdl.field(state).entries()
        for rate, direct in zip((5*x,P*y,z), raw):
            assert abs(rate-direct) < B("1e-35"), "dimensional source rates disagree"


def certify(mix):
    mdl = Model(mix)
    dimensional_test(mdl, mix)
    seeds = [chart(*v) for v in SEED[mix]]
    assert len(seeds) == (3, 4)[mix], "primitive return crossing count changed"
    limit = (B(58) / 100, B(19) / 100)[mix]
    assert 0 < limit < 1, "advertised derivative threshold does not force contraction"
    r = B(2) ** -60
    err = pad(2, 1, r)
    residual = Mat(2, 1)
    track = None if mix else Track()
    A = Mat([[1, 0], [0, 1]])
    elapsed = B(0)
    history = []
    # The distinct section boxes force primitive crossing count 3 or 4.
    for i, a in enumerate(seeds):
        assert all(abs(a[1, 0] - b[1, 0]) > 32 * r for b in seeds[:i])
    print("Normalization", ("table", "reference")[mix], flush=True)
    for j in range(len(seeds)):
        c = seeds[j]
        target = seeds[(j + 1) % len(seeds)]
        radius = r if j == 0 else 16 * r
        if j:
            assert maximum(err) < radius
        if track and j == 2:
            assert maximum(err) < B(2) ** -61
        e, K, t, hist = flight(mdl, c, target, radius, elapsed, track)
        history.extend((elapsed + t0, elapsed + t1, x) for t0, t1, x in hist)
        residual = e + K * residual
        A = K * A
        err = residual + A * pad(2, 1, r)
        elapsed += t
    for i in range(2):
        bound = sum(A[i, j].abs_upper() for j in range(2))
        assert bound < 1, "return derivative fails the contraction test"
        assert bound < limit, "return derivative exceeds the reported row bound"
    assert maximum(err) < r
    trace = A[0, 0] + A[1, 1]
    assert abs(trace - B(("-0.4169", "0.08344")[mix])) < B(1) / 1000
    assert abs(elapsed - B(("15202.880052", "20324.244188")[mix])) < B(1) / 10**6
    print(
        "Period",
        elapsed.str(16),
        "image fraction",
        (maximum(err) / r).str(6),
        "return derivative",
        fmt(A, 5),
        "trace",
        trace.str(6),
        flush=True,
    )
    fraction(history, elapsed, mix)
    if track:
        assert all(track.extrema_seen), "no witness for one of the four extrema"
        print("Table extrema, rounded: log10(P/bar) -3.22 -3.06, f -0.81 0.23", flush=True)
        blocks = track.segments(elapsed)
        full(blocks, mdl, track.times)


def abscol(v):
    return Mat(3, 1, [t.abs_upper() for t in v.entries()])


def unitlen(v):
    x, y, z = v.entries()
    return (25 * x * x + y * y + z * z).sqrt()


def convert(F):
    x, y, z = F.entries()
    return Mat([[x, 0, 0], [y, 1, 0], [z, 0, 1]]), Mat(
        [[1 / x, 0, 0], [-y / x, 1, 0], [-z / x, 0, 1]]
    )


def guard(M, eps):
    assert all(v.is_finite() and v.abs_upper() < eps for v in M.entries()), (M, eps)


def short(mdl, x, dt):
    # bounds for both time directions and for shifts of points within 1e-8.
    w = B(2) ** -20
    r = B(2) ** -12
    tube = x + Mat(3, 1, [B(0, w)] * 3)
    v = mdl.field(tube)
    assert -14 < tube[0, 0] < 25 and -5 < tube[1, 0] < 12 and -1 < tube[2, 0] < 1
    guard(dt * v, w / 2)
    J = mdl.jet(tube, 1)[1][1]
    spread = Mat(3, 3, [B(0, r)] * 9)
    small = dt * J * (I + spread)
    guard(small, r)
    return J * v, I + small


def adapted(blocks, mdl, x):

    B1 = {n: M for n, m, _, M, _ in blocks}
    jump = {n: m for n, m, *_ in blocks}
    C = {}
    for n in jump:
        M = I
        at = n
        for _ in range(len(jump)):
            M = B1[at].mid() * M
            at = jump[at]
        a = np.array([float(y) for y in M.entries()]).reshape(3, 3)
        e, v = np.linalg.eig(a)
        assert np.isreal(v).all(), (n, e, v)
        G = Mat(v.real.tolist())
        # Only the exact field direction is required. Float eigenvectors are trial frames.
        c = min(range(3), key=lambda i: abs(e[i] - 1))
        tube = x[n] + Mat(3, 1, [B(0, B(2) ** -26)] * 3)
        flow = mdl.field(tube)
        for i in range(3):
            G[i, c] = G[i, 0]
            G[i, 0] = flow[i, 0]
        C[n] = G, G.inv()
    return C


# Sampling of a whole neighborhood of the cycle. Include the decimal
# and binary starts used to set up the subsequent BDF experiment.
basebox = Mat(3, 1, [B(2) ** k for k in (-43, -54, -54)])
initial_strings = (
    "-4.9369833165999277011",
    "0.77576914747510811470",
    "-0.40829385614910341754",
)


def check_anchor(X):
    for trial in (
        Mat(3, 1, [B(s) for s in initial_strings]),
        Mat(
            3,
            1,
            [
                (B(273 + 5 * float(initial_strings[0])) - 273) / 5,
                B(float(initial_strings[1])),
                B(float(initial_strings[2])),
            ],
        ),
    ):
        print("Initial discrepancy", fmt(X - trial, 5), flush=True)
        for a, r in zip((X - trial).entries(), basebox.entries()):
            assert a.abs_upper() < r, (a, r)


def uniform(C, jump, B1, L):
    """All future periods, for an entire neighborhood of the selected phase."""
    D = I
    at = 0
    for _ in range(26):
        D = B1[at] * D
        at = jump[at]
    assert at == 0
    # The one-cycle transfer in local frames is block triangular. Its
    # lower block contracts the two indicated transverse weights by 1/2.
    p, u, v = (bounds(C[0][1]) * basebox).entries()
    q, d, e = (bounds(D) * Mat(3, 1, [0, u, v])).entries()
    assert p > 0 and u > 0 and v > 0 and 2 * d < u and 2 * e < v
    envelope = Mat(3, 1, [p + 2 * q, u, v])
    assert envelope[0, 0] < B(1) / 10**10
    D = I
    for _ in range(26):
        cut_error = bounds(C[at][0] * D) * envelope
        guard(cut_error, B(2) ** -36)
        step_error = L[at] * cut_error
        for t, r in zip(step_error.entries(), nominal_radii):
            assert 5 * t.abs_upper() < 3 * r
        D = B1[at] * D
        at = jump[at]
    print("Uniform transverse contraction factor below one half", flush=True)


def full(blocks, mdl, t0):
    """Certify the actual finite displacements after every renormalization.

    Bound the derivative on each straight-line segment of starting offsets
    by following a continuous family of trajectories. The final checks of
    grid and cut bounds give strict first-exit margins for this family.
    """
    x = {n: v for n, _, v, _, _ in blocks}
    jump = {n: m for n, m, *_ in blocks}
    C = adapted(blocks, mdl, x)
    B1 = {n: C[m][1] * M * C[n][0] for n, m, _, M, _ in blocks}
    # In frames with the actual field as first column,
    # the autonomous flow derivative has first column (1,0,0).
    for R in B1.values():
        for i in range(3):
            assert R[i, 0].contains(int(i == 0)), "neutral tangent direction lost"
            R[i, 0] = int(i == 0)
    L = {n: D for n, _, _, _, D in blocks}
    uniform(C, jump, B1, L)
    # Every reference trajectory in the starting box has these bounds
    # at the sampling phases. The orbit is included.
    x = {n: v + pad(3, 1, B(2) ** -36) for n, v in x.items()}
    F = {n: mdl.field(v) for n, v in x.items()}
    d0 = B(1) / 10**8
    Q = Mat(2, 1, [B(0, B(2) ** -37)] * 2)
    eta = unitlen(F[0] + E * Q)
    prod = B(1)
    for n in range(25):
        nxt = n + 1

        k = {i: j for i, j, t in t0}
        remaining = k[nxt] - k[n]
        assert remaining in (32, 33)
        at = n
        D = C[at][1]
        bounds1 = [B(0)] * 9
        cutbounds = [B(0)] * 9
        # Compose adjacent fixed-time blocks until exactly 500,000 years.
        while at != nxt or remaining:
            physical = C[at][0] * D
            cutbounds = [
                max(x, y.abs_upper()) for x, y in zip(cutbounds, physical.entries())
            ]
            bound = L[at] * bounds(physical)
            bounds1 = [max(x, y.abs_upper()) for x, y in zip(bounds1, bound.entries())]
            D = B1[at] * D
            if jump[at] == t0[0][0]:
                remaining -= 1
            assert remaining >= 0
            at = jump[at]
        Bound = Mat(3, 3, bounds1)
        M = C[at][0] * D
        # Undo the longitudinal shift, integrate the small remainder,
        # then apply the longitudinal shift at the other end.
        l = d0 / unitlen(F[n] + E * Q)
        assert l > 0
        a, L0 = short(mdl, x[n], -l)
        b, L1 = short(mdl, x[nxt], l)
        rem = L0 * (E * Q - l / 2 * a)
        start = abscol(l * rem)
        maxerr = Bound * start
        guard(Mat(3, 3, cutbounds) * start, B(2) ** -27)
        guard(bounds(M) * start, B(2) ** -27)
        pressure = max(
            t.abs_upper() / a for t, a in zip(maxerr.entries(), nominal_radii)
        )
        assert pressure < B(1) / 3, (n, pressure)

        Y = (
            convert(F[nxt])[1] * (l / 2 * b)
            + (convert(F[nxt])[1] * L1 * C[nxt][0]) * D * rem
        )
        beta = 1 + Y[0, 0]
        assert beta > 0, (n, beta, Y)
        Q = E.transpose() * Y / beta
        prod *= beta
        outcome = prod * unitlen(F[nxt] + E * Q) / eta
        if nxt in (5, 25):
            rate_est = outcome.log() * 2 / nxt
            target = B("-0.72566" if nxt == 5 else "0.380013")
            assert abs(rate_est - target) < B(1) / 10000
            print(
                "Finite displacements, steps",
                nxt,
                "product",
                outcome.str(7),
                "estimate per Myr",
                rate_est.str(7),
                flush=True,
            )


def rhs(t, v):
    T, p, f = v
    w = 0.5 + math.atan((T - 273) / 5) / math.pi
    return np.array(
        [
            0.157788
            * (
                136.5 * (1 + w)
                - 1365 * 0.759 / 4
                - 2.2 * (T - 288)
                + 8 * math.log(p / 0.0003)
                - 50 * f
            ),
            1e-9
            * (62.831 - 70 * w * math.exp(0.1 * (T - 288)) * math.sqrt(p / 0.0003)),
            0.001 * (math.tanh(0.1 * (T - 275)) - f),
        ]
    )


def restore(v):
    return np.array([v[0], 0.0003 * math.exp(v[1]), v[2]])


def metric(v):
    return np.array([v[0], math.log(v[1] / 0.0003), v[2]])


def calc(tol, joint, count=5):
    """Unvalidated numerical comparison in kelvin and bar."""
    from scipy.integrate import solve_ivp

    t = time.monotonic()
    x = np.array(
        [
            273 - 5 * 4.9369833165999277011,
            0.77576914747510811470,
            -0.40829385614910341754,
        ]
    )
    u = rhs(0, restore(x))
    u[1] /= restore(x)[1]
    u /= np.linalg.norm(u)
    d0 = 1e-8
    estimates = []

    def one(initial):
        s = solve_ivp(
            rhs,
            (0, 500000),
            restore(initial),
            method="BDF",
            rtol=tol,
            atol=tol * np.array([0.01, 1e-6, 1e-4]),
        )
        assert (
            s.success
            and s.y[0].min() > 200
            and s.y[0].max() < 400
            and s.y[1].min() > 1e-6
            and s.y[1].max() < 1000
        )
        return metric(s.y[:, -1]), s.nfev

    for i in range(1, count + 1):
        if not joint:
            z, n = one(x)
            y, m = one(x + d0 * u)
        else:
            sol = solve_ivp(
                lambda t, v: np.concatenate([rhs(t, v[:3]), rhs(t, v[3:])]),
                (0, 500000),
                np.concatenate([restore(x), restore(x + d0 * u)]),
                method="BDF",
                rtol=tol,
                atol=tol * np.tile([0.01, 1e-6, 1e-4], 2),
            )
            assert sol.success
            for m0 in (0, 3):
                assert sol.y[m0].min() > 200 and sol.y[m0].max() < 400
                assert sol.y[m0 + 1].min() > 1e-6 and sol.y[m0 + 1].max() < 1000
            z = metric(sol.y[:3, -1])
            y = metric(sol.y[3:, -1])
            n = m = sol.nfev
        d1 = np.linalg.norm(y - z)
        assert 0 < d1 < 202
        estimates.append(2 * math.log(d1 / d0))
        x = z
        u = (y - z) / d1
        print(
            i,
            n,
            m,
            d1,
            z,
            estimates[-1],
            sum(estimates) / i,
            round(time.monotonic() - t, 1),
            flush=True,
        )


if __name__ == "__main__":
    if sys.argv[1:] == ["--bdf"]:
        for tol in [1e-6, 1e-10]:
            for joint in (False, True):
                print(
                    "Floating-point comparison",
                    tol,
                    "common steps" if joint else "separate steps",
                    flush=True,
                )
                calc(tol, joint)
    elif len(sys.argv) == 1:
        certify(0)
        certify(1)
    else:
        raise SystemExit("The only option is --bdf for the separate numerical test.")
