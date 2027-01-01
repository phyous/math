"""Independent finite checks for the population matching problem. No downloads."""
from collections import defaultdict
from itertools import product
from math import exp, fsum, log
from random import Random


def logistic(x):
    y = exp(-abs(x))
    return (1 if x >= 0 else y) / (1 + y)


# An arbitrary finite mixture of correlated logit differences. A component
# has the same random outside option in all its difference coordinates.
def evaluate(law, u):
    d = len(u)
    p, h, value = [0.] * d, [[0.] * d for _ in u], 0.
    for a, scale, shift in law:
        x = [(v + b) / scale for v, b in zip(u, shift)]
        high = max([0.] + x)
        z = [exp(t - high) for t in x]
        total = exp(-high) + sum(z)
        value += a * scale * (high + log(total))
        q = [t / total for t in z]
        for i in range(d):
            p[i] += a * q[i]
            for j in range(d):
                h[i][j] += a * q[i] * ((i == j) - q[j]) / scale
    return value, p, h


def cdf(law, j, x):
    return fsum(a * logistic((x - mu[j]) / s) for a, s, mu in law)


def quantile(law, j, t):
    lo, hi = -100., 100.
    for _ in range(65):
        mid = (lo + hi) / 2
        if cdf(law, j, mid) < t:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


edges = [(0, 4), (0, 5), (1, 4), (1, 5), (1, 6), (2, 5), (3, 6)]
verts = range(7)
inc = [[i for i, pair in enumerate(edges) if v in pair] for v in verts]
split = [1 if v < 4 else -1 for v in verts]
rng = Random(3117)
surplus = [rng.uniform(-.5, .5) for _ in edges]


def make_vertex(v):
    raw = [(p, s, [rng.uniform(-1.6, 1.6) for _ in inc[v]])
           for p, s in zip((.23, .3, .47), (.73, 1.42, 1.01))]
    med = [quantile(raw, i, .5) for i in range(len(inc[v]))]
    return [(p, s, [a - b for a, b in zip(mu, med)]) for p, s, mu in raw]


laws = [make_vertex(v) for v in verts]
width = quantile(laws[4], 0, .75) - quantile(laws[4], 0, .25)
laws = [[(p, s / width, [x / width for x in mu]) for p, s, mu in law]
        for law in laws]
surplus = [s / width for s in surplus]


def solve(a, b):
    """Elimination on a positive definite system."""
    a = [row[:] + [x] for row, x in zip(a, b)]
    n = len(a)
    for i in range(n):
        row = a[i]
        assert row[i] > 0
        v = row[i]
        for j in range(i, n + 1):
            row[j] /= v
        for k in range(n):
            if k != i:
                v = a[k][i]
                for j in range(i, n + 1):
                    a[k][j] -= v * row[j]
    return [row[n] for row in a]


def equilibrium(mass, ls=laws, phi=surplus):
    n = len(phi)

    def jet(x):
        cost, grad = 0., [0.] * n
        hess, mu = [[0.] * n for _ in x], [0.] * n
        for v in verts:
            u = [x[i] if v < 4 else phi[i] - x[i] for i in inc[v]]
            f, p, h = evaluate(ls[v], u)
            cost += mass[v] * f
            for i, e in enumerate(inc[v]):
                grad[e] += split[v] * mass[v] * p[i]
                if v < 4:
                    mu[e] = mass[v] * p[i]
                for j, k in enumerate(inc[v]):
                    hess[e][k] += mass[v] * h[i][j]
        return cost, grad, hess, mu

    x = [s / 2 for s in phi]
    for _ in range(80):
        f, g, h, mu = jet(x)
        if max(map(abs, g)) < 2e-13 * max(mass):
            return x, mu + [mass[v] - sum(mu[i] for i in inc[v]) for v in verts]
        dx = solve(h, g)
        descent = sum(p * q for p, q in zip(dx, g))
        a = 1.
        while True:
            y = [u - a * du for u, du in zip(x, dx)]
            if jet(y)[0] <= f - .001 * a * descent + 1e-14 * max(1., abs(f)):
                x = y
                break
            a /= 2
            assert a > 1e-12
    raise AssertionError("iteration did not converge")


def gap(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


def feedback_tests():
    flat = []
    scale = 1.74
    shifts = [[rng.uniform(-.7, .7) for _ in inc[v]] for v in verts]
    shifted = [[(p, s * scale, [scale*x - b for x, b in zip(mu, shifts[v])])
                for p, s, mu in laws[v]] for v in verts]
    phi = [surplus[i] * scale + sum(shifts[v][inc[v].index(i)] for v in pair)
           for i, pair in enumerate(edges)]
    for trial in range(100):
        mass = [10 ** rng.uniform(-1.8, .8) for _ in verts]
        mass = [a / sum(mass) for a in mass]
        u, tab = equilibrium(mass)
        us, ts = equilibrium(mass, shifted, phi)
        assert gap(tab, ts) < 2e-10
        expected = [scale * u[i] + shifts[v][inc[v].index(i)]
                    for i, (v, _) in enumerate(edges)]
        assert gap(us, expected) < 1e-6
        delta = 10 ** rng.uniform(-6, -1)
        v = trial % len(verts)
        ls = laws[:]
        ls[v] = [(p + delta * d, s, mu)
                 for (p, s, mu), d in zip(laws[v], (-1, 1, 0))]
        _, changed = equilibrium(mass, ls)
        val = gap(tab[:len(edges)], changed[:len(edges)]) / delta
        flat.append(val)
        assert val < 2 and gap(tab, changed) <= 6 * delta
    assert max(flat) > .001
    print("100 network tests, max matched change / mixture-weight shift",
          round(max(flat), 5))


def star_test():
    errs = []
    for h in (1e-2, 1e-3, 1e-4, 1e-5):
        worst = 0.
        for t in product((.21, .47, .76), repeat=2):
            u = [surplus[i] + quantile(laws[4+i], 0, t[i]) for i in range(2)]
            p = evaluate(laws[0], u)[1]
            c = [p[i] / (1-t[i]) for i in range(2)]
            mass = [1., h/4, h/4, h/4, *c, h/4]
            x, m = equilibrium(mass)
            worst = max(worst, gap(p, m[:2]))
            for i in range(2):
                short = c[i] * (1-cdf(laws[4+i], 0, x[i]-surplus[i])) - m[i]
                assert -1e-10 <= short <= h+1e-10
        errs.append(worst)
    assert all(.06 * a < b < .14 * a for a, b in zip(errs, errs[1:]))
    print("positive-market approach to nine stars",
          [round(x, 9) for x in errs])


def infer_quantiles(p):
    """Discrete integrated responses. Uses only the ideal panel of shares."""
    n = len(p) - 1
    r, s = [], []
    for i in range(n):
        row, col = [], []
        for j in range(n):
            row.append(sum(p[q][j][0] - p[q][j+1][0] for q in (i, i+1)))
            col.append(sum(p[i][q][1] - p[i+1][q][1] for q in (j, j+1)))
        r.append(row)
        s.append(col)
    assert min(min(row) for row in r+s) > 0
    sr = [sum(row) for row in r]
    sc = [sum(row) for row in zip(*s)]
    b = [1/n] * n
    for _ in range(300):
        a = [sum(x*y for x, y in zip(row, b)) / v for row, v in zip(s, sr)]
        new = [sum(x*y for x, y in zip(row, a)) / v
               for row, v in zip(zip(*r), sc)]
        if gap(new, b) < 1e-14:
            break
        b = new
    else:
        raise AssertionError("averaging")
    width = sum(a[n//6:5*n//6])
    out = []
    for steps in (a, b):
        x = [-sum(steps[:n//2]) / width]
        for length in steps:
            x.append(x[-1] + length / width)
        out.append(x)
    return out


def inversion_test():
    errors = []
    for n in (12, 24, 48, 96):
        t = [.125+.75*i/n for i in range(n+1)]
        truth = [[quantile(laws[v], 0, level) for level in t] for v in (4, 5)]
        panel = [[evaluate(laws[0], [surplus[0]+x, surplus[1]+y])[1]
                  for y in truth[1]] for x in truth[0]]
        est = infer_quantiles(panel)
        errors.append(max(gap(a, b) for a, b in zip(est, truth)))
    assert all(.18 < y/x < .33 for x, y in zip(errors, errors[1:]))
    assert errors[-1] < .0007
    print("two mixed-logit quantiles, grid errors",
          [round(x, 8) for x in errors])


def discrete_bump():
    """A finite-difference counterpart to the local smooth perturbation.

    The signed perturbation is the mixed lattice difference of delta_0
    minus delta_1. All masses, utilities and winner tests use integers.
    """
    checked, nonzero = 0, 0
    for d in (2, 3, 4):
        g, bad = defaultdict(int), defaultdict(int)
        for b in product(range(2), repeat=d):
            a = (-1)**sum(b)
            g[b] += a
            g[tuple(1+t for t in b)] -= a
            bad[b] += a
        assert g[(0,) * d] == 1
        for j in range(d):
            marg = defaultdict(int)
            for z, val in g.items():
                marg[z[:j]+z[j+1:]] += val
            assert not any(marg.values())
        controls = 0
        for base in product(range(-4, 3), repeat=d):
            u = [10*x + j + 1 for j, x in enumerate(base)]
            def effect(weights):
                changes = [0] * (d+1)
                for z, val in weights.items():
                    scores = [a + 10*b for a, b in zip(u, z)] + [0]
                    best = max(scores)
                    assert scores.count(best) == 1
                    changes[scores.index(best)] += val
                return any(changes)
            moved = effect(g)
            inside = all(-20 < a < 0 for a in u)
            checked += 1
            nonzero += moved
            if not inside:
                assert not moved
                controls += effect(bad)
        assert controls > 0
    assert nonzero > 0
    print("exact local perturbation", checked, "utility vectors,", nonzero,
          "nonzero responses, all interior")


def lp_test():
    """Optional integration test of the central rectangle program in Section 6.

    uv run --python 3.12 --with numpy==2.6.0 --with scipy==1.18.1 python check.py --lp
    """
    import numpy as np
    from scipy.optimize import linprog

    def estimate(p):
        n = len(p)-1
        norm = np.zeros(2*n+1)
        norm[n//6:5*n//6] = 1.
        x = (p[:-1, :, 0] + p[1:, :, 0])/2
        y = (p[:, :-1, 1] + p[:, 1:, 1])/2
        objective = np.zeros(2*n+1)
        objective[-1] = 1
        est = np.ones(2*n)*1.5/n
        rows = []
        optimum = -1.
        for _ in range(600):
            # Exhaustively separate all grid rectangles in cubic time.
            cell = ((x[:, :-1]-x[:, 1:])*est[:n, None]
                    - (y[:-1, :]-y[1:, :])*est[None, n:])
            acc = np.pad(cell.cumsum(axis=0).cumsum(axis=1), ((1, 0), (1, 0)))
            cut = -1.
            for i in range(n):
                for j in range(i+1, n+1):
                    a = acc[j]-acc[i]
                    lo, hi = np.argmin(a), np.argmax(a)
                    if a[hi]-a[lo] > cut:
                        cut = a[hi]-a[lo]
                        rect = i, j, min(lo, hi), max(lo, hi)
            if cut <= optimum+1e-8:
                break
            i, j, k, l = rect
            vec = np.zeros(2*n+1)
            vec[i:j] = x[i:j, k]-x[i:j, l]
            vec[n+k:n+l] = y[j, k:l]-y[i, k:l]
            rows.extend((vec, -vec))
            mat = np.array(rows)
            mat[:, -1] = -1
            result = linprog(objective, A_ub=mat, b_ub=np.zeros(len(rows)),
                             A_eq=[norm], b_eq=[1.],
                             bounds=[(.005/n, 12/n)]*(2*n)+[(0, None)],
                             options={"primal_feasibility_tolerance": 1e-10,
                                      "dual_feasibility_tolerance": 1e-10})
            assert result.success
            optimum, est = result.fun, result.x[:-1]
        else:
            raise AssertionError("separation limit")
        q = np.pad(est.reshape(2, n).cumsum(axis=1), ((0, 0), (1, 0)))
        return q-q[:, n//2, None]

    errors = []
    for n in (6, 12, 18):
        t = np.linspace(.125, .875, n+1)
        truth = np.array([[quantile(laws[v], 0, level) for level in t]
                          for v in (4, 5)])
        panel = np.array([[evaluate(laws[0], [surplus[0]+x, surplus[1]+y])[1]
                           for y in truth[1]] for x in truth[0]])
        errors.append(float(np.max(abs(estimate(panel)-truth))))
    assert errors[-1] < .005 and errors[-1] < errors[1] < errors[0]
    print("rectangle linear program", [round(x, 7) for x in errors])



if __name__ == "__main__":
    import sys
    feedback_tests()
    star_test()
    inversion_test()
    discrete_bump()
    if "--lp" in sys.argv:
        lp_test()
