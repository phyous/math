# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1", "numpy==2.6.0"]
# ///
"""Direct subextremal horizon shooting, no MST or copied projection code.

Usage uv run --python 3.12 shooting.py
Checks the odd-spin, first-frequency variation of the modulus of the
incident-normalized physical radial kernel at fixed radii, retaining
the horizon response. This finite-difference test is not a proof.
"""

import numpy as np
from scipy.integrate import solve_ivp


def angular(a, m, w, high):
    c = a * w
    l = np.arange(2, high + 1, dtype=float)
    x = np.diag(2 * m / l / (l + 1))
    for n in range(3, high + 1):
        x[n - 3, n - 2] = x[n - 2, n - 3] = (
            np.sqrt((n * n - 4) * (n * n - m * m) / (4 * n * n - 1)) / n
        )
    A = np.diag(l * (l + 1) - 2) - 4 * c * x - c * c * x @ x
    return np.linalg.eigvalsh(A)[0] - 2 * m * c + c * c


def shooting(a, m, w, r0=3.0, U=100.0, rtol=1e-12, orders=17):
    # Delta^2 exp(-i int K/Delta) H. At the horizon H is regular.
    h = np.sqrt(1 - a * a)
    rp = 1 + h
    l = angular(a, m, w, 26 if orders > 17 else 18)

    def co(r):
        return 6 * (r - 1) - 2j * (w * (r * r + a * a) - m * a), 4 - l - 10j * w * r

    beta, g = co(rp)
    t = (0.16 if orders > 17 else 0.11) * h
    d = [1.0 + 0j]
    for n in range(1, 42):
        d.append(
            -(
                ((n - 1) * (n - 2 + 6 - 4j * w * rp) + g) * d[-1]
                + ((-2j * w * (n - 2) - 10j * w) * d[-2] if n >= 2 else 0)
            )
            / (n * (2 * h * (n - 1) + beta))
        )
    r1 = rp + t
    H = sum(x * t**i for i, x in enumerate(d))
    V = r1 * sum(i * x * t ** (i - 1) for i, x in enumerate(d) if i)

    def path(state, rf, L):
        def f(s, y):
            z, u = y
            r, dr = rf(s)
            b, g = co(r)
            return u * dr / r, dr * (
                u / r - (b * u + r * g * z) / (r * r - 2 * r + a * a)
            )

        out = solve_ivp(
            f, [0, L], state, method="DOP853", rtol=rtol, atol=rtol * 1.0e-13
        )
        assert out.success
        return out.y[:, -1]

    state = path([H, V], lambda s: (r1 + s, 1.0), r0 - r1)
    # On the upper ray, the outgoing wave dies relative to the incoming one.
    end = path(
        state,
        lambda s: (r0 * (1 + 1j * np.expm1(s)), 1j * r0 * np.exp(s)),
        np.log1p(U / (w * r0)),
    )
    x = r0 * w + 1j * U
    # Incoming asymptote H~constant * r^-5 sum(C_n/(wr)^n)
    c = [1.0 + 0j]
    for n in range(1, orders + 1):
        res = ((n + 4) * (n - 1) + 4 - l) * c[-1]
        if n >= 2:
            res += (
                w * (n + 3) * (-2 * (n + 4) + 6 + 2j * w * a * a - 2j * m * a) * c[-2]
            )
        if n >= 3:
            res += w * w * a * a * (n + 2) * (n + 3) * c[-3]
        c.append(-res / (2j * n))
    B = sum(v / x**i for i, v in enumerate(c))
    K = x**5 * end[0] / B
    # F(r0) = |R/W| / (w^4 Delta(r0)^2)
    return abs(state[0] / K) / 2


def boundary(a, m, r0):
    h = np.sqrt(1 - a * a)
    rp = 1 + h
    t = 0.08 * h
    z = 6 * h + 2j * m * a
    g = [1 / z]
    for n in range(1, 36):
        g.append(-(n + 5) * g[-1] / (z + 2 * h * n))
    G = sum(x * t**n for n, x in enumerate(g))

    def path(r1, r2, G):
        def f(s, y):
            r = r1 * np.exp(s)
            return r * (1 - (6 * (r - 1) + 2j * m * a) * y[0]) / (
                r * r - 2 * r + a * a
            ), 10 * r * y[0].imag

        out = solve_ivp(
            f, [0, np.log(r2 / r1)], [G, 0j], method="DOP853", rtol=5e-13, atol=5e-17
        )
        assert out.success
        return out.y[:, -1]

    g0 = path(rp + t, r0, G)[0]
    R = 1.0e7
    return path(r0, R, g0)[1].real - m * a / R


def run(a, m, r, U=100, rtol=1e-12, orders=17):
    response = boundary(a, m, r)
    pred = 5 * m * a / 9 + response
    estimates = []
    for w in np.exp2(-np.arange(8.0, 13.0)):
        plus, minus = [
            shooting(x, m, w, r, U=U, rtol=rtol, orders=orders) for x in (a, -a)
        ]
        estimates.append(np.log(plus / minus) / (2 * w))

    ratio = abs(estimates[-1] - pred)
    assert abs(response) > 0.03 and abs(plus - 2 / 15) < 0.0003
    assert ratio < 1e-6 and all(
        abs(y - pred) < abs(x - pred) for x, y in zip(estimates, estimates[1:])
    )
    return np.array(estimates), pred, response


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("spin m r0    target         obs(first)      obs(last)     horizon term")
    largest = 0.0
    for a in [0.3, 0.9]:
        for m in [1, 2]:
            for r in [2.2, 7.0]:
                e, p, f = run(a, m, r)
                e2, _, _ = run(a, m, r, 147.0, 2.0e-13, 24)
                print(
                    f"{a:.1f}  {m}  {r:.1f} {p: .10f}   {e[0]: .10f}  {e[-1]: .10f}  {f: .10f}"
                )
                if r == 2.2:
                    assert e[-1] < 0 < p - f
                largest = max(largest, np.max(abs(e - e2)))
    print(
        "Max change under shifted start, larger angular and radial cutoffs, farther ray and tighter tolerance",
        largest,
    )
    assert largest < 8e-8
