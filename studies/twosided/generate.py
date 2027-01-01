"""Optional floating search for paths-new.csv, using Python 3.12, NumPy and SciPy.
See §7 of paper.md. Verify a generated witness separately via
python3 check.py --paths paths-new.csv. Search results can vary by platform.
"""

import itertools
from pathlib import Path

import numpy as np
from scipy.optimize import root

z = np.array([0.97085, 1.338959, 0.98936])
base = np.array(
    [
        1.247710520929772,
        1.679439562313645,
        0.624576675660854,
        0.363886273214607,
        0.12915563380131,
    ]
)


def pack(yy, C, cap=0.0315, t=0.8035, W=base, info=False):
    ra, rb, rc, q, mu = C[:5]
    x, y, l, h, _ = W
    a = x - (l + h) / 2
    b = y - h / 2
    c = x - l / 2
    cos0 = (b * b + c * c - a * a) / (2 * b * c)
    V = c / b * (cos0 + 1j * np.sqrt(1 - cos0**2))
    H = 1 - yy * rb + q * yy * (1 - cap) / (t * (1 - yy) - cap)
    ad = (ra + rc) / H
    aw = (mu - yy * rb) / H
    da = np.arccos(2 * ad - 1)
    wa = np.arccos(2 * aw - 1)
    la = np.pi - da - wa
    length = H * np.cos(la / 2) ** 2
    prev = np.r_[rc, length[:-1]]
    dif = rb * (np.r_[1, yy[:-1]] - yy)
    angle = 2 * np.arcsin(
        np.sqrt((dif**2 - (length - prev) ** 2) / (4 * length * prev))
    )
    e = np.exp(-1j * np.cumsum(angle))
    u = (e * length - np.r_[rc, (e * length)[:-1]]) / dif
    inc = np.angle(u[1:] / u[:-1])
    delta = np.angle(e / u)
    dx = np.ones_like(yy)
    dx[1:] = np.cumprod(np.sin(delta[:-1]) / np.sin(delta[:-1] - inc))
    steps = dx * np.sin(np.r_[inc, 0]) / np.sin(delta - np.r_[inc, 0])
    last = (V - 1) * e[-1]
    steps[-1] = -((V - 1) * u[-1] * dx[-1] + u[0]).imag / last.imag
    U = steps[-1] * e[-1] + dx[-1] * u[-1]
    ratio = b / abs(U)
    steps *= ratio
    dx *= ratio
    L0 = ((V - 1) * U + u[0]).real * ratio
    R = U / abs(U)
    d = steps * np.sin(la) / np.sin(da)
    w = steps * np.sin(la) / np.sin(wa)
    G = (steps * d + d * w + w * steps) ** 2 / (4 * steps * d * w)
    pos = np.cumsum((e * steps)[::-1])[::-1] / R
    if info:
        print(
            "L0,theta",
            L0,
            min(la),
            max(la),
            "steps",
            steps[:4],
            steps[-2:],
            "D",
            d.min(),
            d.max(),
            d.sum(),
            "W",
            w.sum(),
        )
        print(
            "decomp errors",
            np.max(abs(abs(pos - b) - dx)),
            abs(abs(pos[0] - b * V) - L0),
            "cost",
            G.sum(),
        )
    return pos, d, w, G, L0, dx


def solve(
    cap=0.0315,
    t=0.8035,
    W=base,
    test=None,
    center=z,
    Y=(0.425, 0.35),
    m=24,
    initial=None,
    pr=False,
):
    x, y, l, h, _ = W
    a = x - (l + h) / 2
    b = y - h / 2
    x - l / 2

    ortho = (2 * center**2 - center @ center) / (
        2 * np.roll(center, 1) * np.roll(center, -1)
    )
    if initial is None:
        initial = np.array(
            [0.10255, 0.8503, 0.1048, 0.0024, 0.94676, 1.631]
            + ([0.015] if test else [])
        )
    initial = np.r_[initial, Y]

    def equations(C, verbose=False):
        yy = np.linspace(*C[-2:], m)
        theta = (1 - cap) / (t * (1 - yy) - cap)
        C = C[:-2]
        _B, d, w, G, L, dx = pack(yy, C, cap, t, W, info=verbose and pr)
        rho = C[:4]
        A = a + l / 2 - d.sum()
        D = L + l / 2 - d.sum()
        B1 = ((w - G) * yy).sum() + dx @ (np.r_[1, yy[:-1]] - yy) + yy[-1] * b
        E = G @ (yy * theta)
        terms = np.array([A, B1, D, E])
        C0 = G.sum() + W[-1]
        objective = C0 + terms @ rho

        def fee(test):
            cost, v, cd, T = test
            X = rho[:3] * T
            a = np.roll(X, 1)
            b = np.roll(X, -1)
            length = np.sqrt(a * a + b * b - 2 * ortho * a * b)
            grad = np.roll((a - ortho * b) / length, -1) + np.roll(
                (b - ortho * a) / length, 1
            )
            return np.r_[0.5 * T * grad - v, -cd], cost

        tests = [(t, np.array([0, 1 - t, 0]), -(1 - t), np.array([t, 1, t]))] + (
            [test] if test else []
        )
        grad, cost = zip(*(fee(T) for T in tests))
        res = terms - C[5:] @ np.array(grad)
        slack = np.array(cost) - np.array(grad) @ rho
        if verbose:
            return objective, terms, C0, res, slack, min(d)
        return np.r_[w.sum() - h * 0.5, res, 1e2 * slack, w[0] - w[1], w[-1] - w[-2]]

    sol = root(equations, initial, options={"xtol": 2e-12})
    if pr:
        print("res", np.linalg.norm(sol.fun), sol.success, sol.x)
        print(equations(sol.x, True))
    yy = np.linspace(*sol.x[-2:], m)
    return sol.x, sol.fun, pack(yy, sol.x, cap, t, W), equations(sol.x, True)[0]


rootpath = Path(__file__).parent


def trial(kind, l, h, i=0, m=24):
    t = 0.8035
    T = [t, 1, t]
    test = None
    if kind == "static":
        s = 0.0355 * (1 - t) / (t + (1 - t) * 0.00291 / 0.038)
        T[i] /= 1 - s
        test = t, np.array([0.0, 1 - t, 0.0]), 0, np.array(T)
    if kind in ("near", "far"):
        v, mu = (0.84, 0.0) if kind == "far" else (0.465, 0.8)
        T = [1.0, 1.0, 1.0]
        T[2 - i] = 1 / (1 + v)
        k = v / (1 + v)
        test = 1 - k, np.array([0.0, k, 0.0]), k * (1 / l - mu - 1), np.array(T)
    x, res, (pos, d, w, _G, _L, _dx), V = solve(cap=h, test=test, m=m)
    yy = np.linspace(*x[-2:], m)
    k = ",".join(map(str, [kind, "AC"[i // 2], round(l * 10**6), round(h * 10**6)]))
    print(
        k,
        "%.10f" % (1e6 * (V - 1.81453948)),
        np.round(x[6:], 4),
        np.linalg.norm(res),
        d.sum(),
    )
    assert x[5] > 0 and np.linalg.norm(res) < 1e-6
    assert (kind == "static" or 0.30 <= x[-1] <= x[-2] <= 0.45) and (
        test is None or x[6] >= 0
    )

    def q(v):
        return round(v * 10**15)

    y = base[1]
    c = base[0] - base[2] / 2
    a = base[0] - (base[2] + base[3]) / 2
    b = y - base[3] / 2
    co = (b * b + c * c - a * a) / (2 * b * c)
    r = pos.imag / (c * np.sqrt(1 - co**2))
    p = (pos.real - r * c * co) / b
    assert min(d) > 0 and min(w) > 0
    return (
        k
        + ","
        + ",".join(
            map(
                str,
                [
                    *map(q, x[:3]),
                    q(x[5]),
                    q(x[6]) if test else 0,
                    *[q(v) for row in zip(yy, p, r, d, w) for v in row],
                ],
            )
        )
    )


def generate():
    out = [trial("static", 0.0355, 0.077, i, m=12) for i in (0, 2)] + [
        trial("base", 0, 0.02998),
    ]
    for kind in ("near", "far"):
        L = [
            29980,
            30000,
            30015,
            30035,
            30055,
            30075,
            30095,
            30115,
            30135,
            30155,
            30175,
            30195,
            30220,
            30260,
            30310,
            30390,
            30550,
            30900,
            31175,
            35500,
        ]
        out.extend(trial(kind, a / 1e6, b / 1e6) for a, b in itertools.pairwise(L))
        out.extend(
            trial(kind, a / 1e6, b / 1e6, 2)
            for a, b in itertools.pairwise([29980, 35500])
        )
    for k in "ACU":
        x, (pt, d, _) = one(k)
        Y = base[1]
        c = base[0] - base[2] / 2
        a = base[0] - (base[2] + base[3]) / 2
        b = Y - base[3] / 2
        co = (b * b + c * c - a * a) / (2 * b * c)
        r = pt.imag / (c * np.sqrt(1 - co**2))
        p = (pt.real - r * c * co) / b
        out.append(
            "single,"
            + k
            + ",0,0,"
            + ",".join(str(round(v * 10**15)) for v in [*x[:3], *x[5:], p, r, d])
        )
    rootpath.joinpath("paths-new.csv").write_text("\n".join(out) + "\n")


def one(kind="U"):
    x, y, l, h, suffix = base
    a = x - (l + h) / 2
    b = y - h / 2
    c = x - l / 2
    co = (b * b + c * c - a * a) / (2 * b * c)
    V = c * (co + 1j * np.sqrt(1 - co**2))
    ortho = (2 * z**2 - z @ z) / (2 * np.roll(z, 1) * np.roll(z, -1))

    def func(C, verbose=False):
        ra, rb, rc, pa, angle, K, W = C
        ta = np.arccos(2 * pa - 1)
        td = np.arccos(2 * (ra + rc) - 1)
        tw = np.pi - td - ta
        w = h * 0.5
        d = w * np.sin(tw) / np.sin(td)
        s = w * np.sin(tw) / np.sin(ta)
        G = (s * d + d * w + w * s) ** 2 / (4 * s * d * w)
        q = s * np.exp(1j * angle)
        rho = C[:3]
        force = rb * (q - b) / abs(q - b) + rc * (q - V) / abs(q - V) + pa * q / abs(q)
        coef = np.array([a + 0.5 * l - d, abs(q - b), abs(q - V) + 0.5 * l - d])

        def grad(T):
            R = rho * T
            u = np.roll(R, 1)
            v = np.roll(R, -1)
            d = np.sqrt(u * u + v * v - 2 * ortho * u * v)
            return (
                0.5
                * T
                * (np.roll((u - ortho * v) / d, -1) + np.roll((v - ortho * u) / d, 1))
            )

        grad0 = grad(np.ones(3))
        if kind == "U":
            t = 0.8035
            g = np.array([0, 1, 0]) - grad(np.array([t, 1, t])) / (1 - t)
            w0 = t / (1 - t) - 0.00291
        else:
            g = np.ones(3)
            g[0 if kind == "A" else 2] = 0
            w0 = -0.962
        if verbose:
            return q, d, G + suffix + coef @ rho
        return np.r_[
            force.real,
            force.imag,
            coef - K * grad0 + W * g,
            rho @ grad0 - 1,
            w0 + rho @ g,
        ]

    for C in (
        [0.104, 0.848, 0.107, 0.93, 0.06, 1.33, 0.002],
        [0.10, 0.857, 0.102, 0.92, 0.03, 1.30, 0.001],
        [0.108, 0.84, 0.11, 0.946, 0.02, 1.30, 0.001],
    ):
        sol = root(func, C, tol=1e-12)
        if np.linalg.norm(sol.fun) < 1e-7:
            x = sol.x
            break
    print(kind, x, np.linalg.norm(sol.fun), func(x, True))
    return x, func(x, True)


if __name__ == "__main__":
    generate()
