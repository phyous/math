# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Check finite brackets for the asymmetric example independently.
Uses sparse bivariate Fourier maps. A second polynomial approximates H.
Only the generation of the trial polynomials uses a spectral cutoff.
"""

from flint import acb, arb, ctx

ctx.prec = 226
zero = (0, 0)
unit = {zero: acb(1)}
ii = acb(0, 1)
p = (arb(2).sqrt(), arb(3).sqrt())
h = arb(6).sqrt()
delta = arb("1e-7")


def add(*args):
    q = {}
    for a in args:
        for k, x in a.items():
            q[k] = q.get(k, 0) + x
    return q


def times(a, b):
    return {k: x * b for k, x in a.items()}


def conv(a, b, cut=None):
    out = {}
    for (i, j), v in a.items():
        for (s, t), w in b.items():
            k = (i + s, j + t)
            if cut is None or abs(k[0]) + abs(k[1]) <= cut:
                out[k] = out.get(k, 0) + v * w
    return out


def norm(a):
    return sum(abs(x) for x in a.values())


def deriv(a, i):
    return {k: v * ii * k[i] for k, v in a.items() if k[i] != 0}


def trial(ratio):
    d = ratio * delta
    radius = 12
    f = {}
    for k in [(1, 0), (0, 1), (1, 1)]:
        f[k] = ii * (p[0] * k[0] + p[1] * k[1]) / (2 * h)
        f[(-k[0], -k[1])] = f[k].conjugate()

    def residual(v, c, s, cut):
        q = [add(deriv(v, j), times(unit, p[j])) for j in range(2)]
        # q^T D²v q = q · DW / 2
        w = add(unit, *(conv(u, u, cut) for u in q))
        lap = add(*(deriv(q[j], j) for j in range(2)))
        t = add(*(conv(q[j], deriv(w, j), cut) for j in range(2)))
        first = add(w, times(conv(s, s, cut), -1))
        eq = add(s, times(f, delta), times(lap, -d), times(unit, -c))
        second = add(conv(w, eq, cut), times(t, d / 2))
        return first, second

    # Small coupled corrections, starting at v=0, s=h and c=h.
    v, c, s = {}, h, times(unit, h)
    for _ in range(11):
        a, b = residual(v, c, s, radius)
        e = add(times(a, 1 / (2 * h)), times(b, 1 / (h * h)))
        c = (c + e[zero].real).mid()
        update = {}
        for k, z in e.items():
            if k <= zero:
                continue
            beta = (p[0] * k[0] + p[1] * k[1]) / h
            alpha = k[0] ** 2 + k[1] ** 2 - beta**2
            x = -z / (ii * beta + d * alpha)
            update[k] = x.mid()
            update[(-k[0], -k[1])] = x.mid().conjugate()
        v = {k: x.mid() for k, x in add(v, update).items()}
        ds = add(
            times(a, 1 / (2 * h)),
            *(times(deriv(update, j), p[j] / h) for j in range(2)),
        )
        tmp = add(s, ds)
        s = {zero: acb(tmp[zero].real.mid())}
        for k, x in tmp.items():
            if k > zero:
                s[k] = x.mid()
                s[(-k[0], -k[1])] = s[k].conjugate()
    assert s[zero].real > 2 + sum(abs(v) for k, v in s.items() if k != zero)
    a, b = residual(v, c, s, None)
    # W>=1 and H+s>=3, so the original speed lies in this interval
    err = (norm(a) / 3 + norm(b)).upper()
    print("residual bound", err)
    assert err < arb("1e-37")
    return c + arb(0, err)


def audit():
    num = [0, 1388, 2775, 2777, 4000]
    d = (17 - 5 * h) / 144
    b = (2095 * h - 5106) / 216
    assert arb("0.27759") < d / b < arb("0.27760")
    speeds = [trial(arb(k) / 10000) for k in num]
    assert speeds[1] > speeds[2] > speeds[0] > speeds[3] > speeds[4]
    for k, c in zip(num[1:], speeds[1:], strict=True):
        u = arb(k) / 10000
        gain = (c - speeds[0]) / delta**4
        print(k, "/ 10000 normalized gain", gain)
        assert abs(gain - u * (d - b * u)) < arb("1e-6")


if __name__ == "__main__":
    audit()
