"""Direct cyclotomic elimination, exhaustive coverage and readout checks."""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, cos, exp, factorial, gcd, pi, prod, sin


@cache
def cyclo(n):
    # Integer polynomial division, ascending coefficients.
    a = [-1] + [0] * (n - 1) + [1]
    for k in range(1, n):
        if n % k:
            continue
        b = cyclo(k)
        out = [0] * (len(a) - len(b) + 1)
        for j in reversed(range(len(out))):
            out[j] = v = a[j + len(b) - 1]
            if v:
                for l, f in enumerate(b):
                    a[j + l] -= v * f
        assert not any(a)
        a = out
    return a


def unit(v):
    if not v:
        return ()
    d = gcd(*v.values())
    if v[min(v)] < 0:
        d = -d
    return tuple(sorted((j, a // d) for j, a in v.items()))


def remove(row, basis):
    # Fraction-free elimination over Q, used independently of the box lemma.
    a = dict(row)
    for j, vec in basis.items():
        x = a.get(j)
        if not x:
            continue
        h = vec[0][1]
        if h != 1:
            a = {k: v * h for k, v in a.items()}
        for k, v in vec:
            if b := a.get(k, 0) - v * x:
                a[k] = b
            else:
                a.pop(k, None)
    return unit(a)


def cosines(q):
    # x=2cos(pi*j/q), using x_{j+1}=x_1*x_j-x_{j-1}.
    # In the cyclotomic quotient, z^{-1}= -Phi(z)[1:] because Phi(0)=1.
    poly = cyclo(2 * q)
    assert poly[0] == poly[-1] == 1
    pos = {i: c for i, c in enumerate(poly[:-1]) if c}
    neg = {i: c for i, c in enumerate(poly[1:]) if c}
    degree = len(poly) - 1
    rows = [{0: 2}, {i: -a for i, a in neg.items()}]
    rows[-1][1] = rows[-1].get(1, 0) + 1
    rows[-1] = {k: v for k, v in rows[-1].items() if v}
    for _ in range(2, (q + 1) // 2):
        a = {i: -v for i, v in rows[-2].items()}
        r = rows[-1]
        for k, v in r.items():
            if k:
                a[k - 1] = a.get(k - 1, 0) + v
            if k + 1 < degree:
                a[k + 1] = a.get(k + 1, 0) + v
        for x, table in [(r.get(degree - 1, 0), pos), (r.get(0, 0), neg)]:
            if x:
                for k, v in table.items():
                    a[k] = a.get(k, 0) - x * v
        rows.append({i: v for i, v in a.items() if v})
    return rows


def labels(L, M):
    q = L * M
    labels = {}
    for h in range(L // 2 + 1):
        end = h == 0 or 2 * h == L
        for b in range(1, (M + 1) // 2) if end else range(M):
            j = (h * M + b * 2 * L) % q
            j = min(j, q - j)
            assert j not in labels
            labels[j] = b
    assert set(labels) == set(range(1, (q + 1) // 2))
    return labels


def digit(x, p, e):
    lower = p ** (e - 1)
    return ((x + lower // 2) // lower) % p


def kept(x, powers, a):
    return all(digit(x, p, e) not in ban for (p, e), ban in zip(powers, a))


def ranktest(L, powers, r=2, seed=0):
    M = prod(p**e for p, e in powers)
    q = L * M
    A = [{s * (k + 1 + seed) % p for s in (1, -1) for k in range(r)} for p, e in powers]
    label = labels(L, M)
    S = [j for j, b in label.items() if kept(b, powers, A)]
    F = cosines(q)
    basis = {}
    for j in S:
        v = remove(F[j], basis)
        assert v
        basis[v[0][0]] = v
    left = [remove(F[j], basis) for j in label if j not in S]
    bad = len(left) - len(set(left) - {()})
    print(
        f"q={q} omitted pairs per prime={r} selected={len(S)} additional={len(left)} "
        f"defects={bad}"
    )
    if r == 2:
        assert bad == 0
    else:
        assert bad > 0


def coverage():
    powers = [(17, 1), (19, 1)]
    pools = [
        [
            {s * x % p for s in (1, -1) for x in pair}
            for pair in combinations(range(1, (p + 1) // 2), 2)
        ]
        for p, e in powers
    ]
    mask = [0] * 323
    for i, choice in enumerate(product(*pools)):
        for j in range(323):
            if kept(j, powers, choice):
                mask[j] |= 1 << i
    total = i + 1
    T = Q(min(x.bit_count() for x in mask), total)
    B = Q(min((x & y).bit_count() for x, y in combinations(mask, 2)), total)
    assert (total, T, B) == (1008, Q(7, 12), Q(5, 16))
    print(f"{total} exclusions, minimum single and pair chances {T}, {B}")
    # A full sign list, one entry per path eigenvalue. For the finite criterion
    # each proposal in a retained parity must cover its jitter-adjusted demand.
    for L in (1, 2, 4):
        q = L * 323
        n = q - 1
        data = labels(L, 323)
        if L > 1:
            data[q // 2] = 0
        data.update({q - j: b for j, b in list(data.items())})
        assert len(data) == n
        groups = [[j for j in data if j % 2 == par] for par in range(2)]
        edges = 0
        sigma = 0.06
        worst = 0
        for group in groups:
            sizes = {sum((mask[data[j]] >> i) & 1 for j in group) for i in range(total)}
            assert len(sizes) == 1
            size = sizes.pop()
            den = size if size % 2 else size - 1
            for j, k in combinations(group, 2):
                joint = (mask[data[j]] & mask[data[k]]).bit_count()
                proposed = Q(joint, total * den)
                gap = 2 * cos(pi * j / q) - 2 * cos(pi * k / q)
                demand = 1.002 * exp(0.5 * sigma * sigma * gap * gap) / n
                assert proposed >= B / ((195 * L) // 2)
                assert demand < proposed
                worst = max(worst, demand / float(proposed))
                edges += 1
        print(
            f"q={q} tested {edges} edge probabilities at sigma={sigma}, "
            f"maximum conditional magnitude {worst:.6f}"
        )


def readout(q):
    # Expand the site transition probability using all ordered spectral pairs.
    n = q - 1
    for u, v in [(1, 1), (1, n), (8, n - 9), (13, 42), (n // 2, n // 2), (n, 37)]:
        coeff = [2 / q * sin(pi * u * j / q) * sin(pi * v * j / q) for j in range(1, q)]
        # Programmed pair moment times Gaussian suppression.
        theta = [2 * cos(pi * i / q) for i in range(1, q)]
        value = sum(x * x for x in coeff)
        for j in range(n):
            for k in range(j + 2, n, 2):
                w = 0.5 * 0.06**2 * (theta[j] - theta[k]) ** 2
                value -= 2 * coeff[j] * coeff[k] * exp(w) * exp(-w) / n
        assert abs(value - 1 / n) < 2e-13
    print(f"q={q} spectral readout matches 1/{n} on six input-output pairs")


def polynomial(v, lower, U=10**9, d=18):
    a, b = v * v, 2 * U * U
    fact = factorial(d)
    den = b**d * fact
    r = [a**k * b ** (d - k) * (fact // factorial(k)) for k in range(d + 1)]
    H = [
        [
            sum(
                r[k] * comb(2 * k, 2 * i) * comb(2 * (k - i + j), k - i + j)
                for k in range(i, d + 1)
            )
            for j in range(d + 1)
        ]
        for i in range(d + 1)
    ]
    p = [1] + [0] * d
    for _ in range(16):
        p = [sum(z * x for z, x in zip(row, p)) for row in H]
    # Two integer tests, before and after rounding the witness.
    for f in [p, [x * 10**58 // p[0] for x in p]]:
        assert min(f) > 0 and 16 * a < b * (d + 2)
        diff = [
            sum(z * x for z, x in zip(row, f)) - 2 * den * u for row, u in zip(H, f)
        ]
        remnum = (16 * a) ** (d + 1) * (d + 2)
        remden = (d + 1) * (b * (d + 2) - 16 * a)
        h = sum(comb(2 * j, j) * u for j, u in enumerate(f))
        if lower:
            assert max(diff) < 0 and diff[0] * remden + remnum * h < 0
        else:
            assert min(diff) > 0
    print(
        f"jitter {v}/{U}, 19 coefficients",
        "all below after tail" if lower else "all above",
    )
    return f


if __name__ == "__main__":
    polynomial(484846237, True)
    polynomial(484846238, False)
    for L in [1, 2, 4]:
        ranktest(L, [(17, 1), (19, 1)])
        readout(323 * L)
    ranktest(1, [(17, 1), (19, 1)], r=1)
    ranktest(1, [(17, 1), (19, 1)], seed=4)
    ranktest(1, [(17, 2)])
    ranktest(2, [(17, 2)])
    ranktest(1, [(5, 1), (7, 1), (11, 1)])
    coverage()
