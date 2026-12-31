"""Exact checks for fixed-dimension catalytic heat engines. Standard library only."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import prod


def test_transfers():
    # Deliberately create ties, zeros and only weak majorization.
    # Mix each permutation of a tied input with every other permutation.
    for r in ((6, 4, 4, 0, 0), (5, 5, 3, 3, 1), (2, 1, 1, 1, 0)):
        for x, y in product(set(permutations(r)), repeat=2):
            delta = [a + b - 2 * v for v, a, b in zip(r, x, y)]
            left = [max(0, -t) for t in delta]
            for i in sorted(range(5), key=lambda k: -r[k]):
                demand = max(delta[i], 0)
                for j in reversed(range(5)):
                    if r[j] > r[i]:
                        f = min(demand, left[j])
                        demand -= f
                        left[j] -= f
                assert demand == 0
            assert not any(left)


def qubit(d, c):
    # beta_h=ln(2)/2, beta_c=ln(c), qubit gaps 2 and 1.
    return min(F(n, 2 * m) for m in range(1, d + 1) for n in range(1, d + 1) if c**n > 2**m)


def exhaust(c):
    # Exhaust all permutations of two qubits and a two-level catalyst.
    # Labels 0..3 use catalyst 0 and labels 4..7 use catalyst 1.
    # Input body probabilities proportional to (2c,2,c,1).
    w = [2 * c, 2, c, 1] * 2
    s = len(w) // 2
    hot = [0, 0, 2, 2] * 2
    cold = [0, 1, 0, 1] * 2
    opt = F(1)
    for image in permutations(range(2 * s)):
        a = sum(w[i] for i in range(s) if image[i] >= s)
        b = sum(w[i] for i in range(s, 2 * s) if image[i] < s)
        # q_0 a = q_1 b. If unconstrained, check both endpoints.
        for q in [(b, a)] if a + b else [(0, 1), (1, 0)]:
            H = sum(w[i] * q[i // s] * (hot[i] - hot[j]) for i, j in enumerate(image))
            C = sum(w[i] * q[i // s] * (cold[j] - cold[i]) for i, j in enumerate(image))
            if H > 0:
                opt = min(opt, F(C, H))
            else:
                assert C >= H
    assert opt == qubit(2, c)
    return opt


def bodies(h, c, k=3):
    # Integral even hot energies with beta_h=ln(2)/2, beta_c=ln(k).
    es = list(product(h, c))
    w = [F(1, 2 ** (a // 2) * k**b) for a, b in es]
    return es, [p / sum(w) for p in w]


def direction(es, p, d):
    # An independent check directly sorts the d-copy population table.
    copies = [
        (prod(p[t] for t in u), sum(es[t][0] for t in u), sum(es[t][1] for t in u), u)
        for u in product(range(len(p)), repeat=d)
    ]
    r = F(1)
    witness = None
    for x, h, c, u in copies:
        for y, h2, c2, v in copies:
            if x > y and h > h2 and (c2 - c) < r * (h - h2):
                r = F(c2 - c, h - h2)
                witness = list(zip(u, v))
    return r, witness


def compress(edges):
    edges = [e for e in edges if e[0] != e[1]]
    while True:
        for i in range(len(edges)):
            if edges[i][1] == edges[(i + 1) % len(edges)][0]:
                edges = edges[i:] + edges[:i]
                pair = edges[0][0], edges[1][1]
                edges = edges[2:] + ([pair] if pair[0] != pair[1] else [])
                break
        else:
            assert edges
            return edges


def swap(es, p, edges, closed):
    # Solve the affine recurrence then apply the actual disjoint swaps
    # to the full joint probability table and remeasure both marginals.
    if closed:
        a, b = F(0), F(1)
        for i, j in reversed(edges):
            a = (1 + p[j] * a) / p[i]
            b = b * p[j] / p[i]
        assert b < 1
        terminal = a / (1 - b)
    else:
        terminal = F(1)
    u = [terminal]
    for i, j in reversed(edges):
        u.append((1 + p[j] * u[-1]) / p[i])
    u.reverse()
    if closed:
        assert u.pop() == u[0]
    delta = 1 / sum(u)
    q = [x * delta for x in u]
    m = len(q)
    F_in = {(t, i): z * p[i] for t, z in enumerate(q) for i in range(len(p))}
    F_out = F_in.copy()
    used = set()
    for t, (i, j) in enumerate(edges):
        a, b = (t, i), ((t + 1) % m, j)
        assert a != b and a not in used and b not in used
        used.update((a, b))
        F_out[a], F_out[b] = F_out[b], F_out[a]
    H = C = F(0)
    out = defaultdict(F)
    for label, v in F_out.items():
        t, i = label
        out[t] += v
        h, c = es[i]
        H += (F_in[label] - v) * h
        C += (v - F_in[label]) * c
    eps = sum(abs(q[t] - out[t]) for t in range(m)) / 2
    assert eps == (F(0) if closed else delta)
    return H, C, eps


def run():
    test_transfers()
    for c in (3, 4, 5):
        print(f"all 8! permutations, exp(beta_c)={c}, efficiency {1 - exhaust(c)}")
    es, p = bodies((0, 2), (0, 1))
    assert compress([(2, 0), (0, 1), (1, 3), (3, 2), (2, 1)]) == [(2, 1)]
    # For n<=m use n joint hot falls & cold rises, and m-n hot falls.
    for d in (1, 2, 3, 10, 11, 18, 19, 41):
        r = qubit(d, 3)
        f = 2 * r
        n, m = f.numerator, f.denominator
        edges = [(2, 1)] * n + [(2, 0)] * (m - n)
        H, C, eps = swap(es, p, edges, True)
        assert m <= d and H > C > 0 and C == H * r and eps == 0
        if d >= 2:
            H, C, eps = swap(es, p, [(3, 0)] * (d - 1), False)
            assert eps > 0 and r * H - C == (d - 1) * (1 + 2 * r) * eps
        print(f"d={d:2d}, maximum efficiency {1 - r}")
    es, p = bodies((0, 4, 10), (0, 1, 4))
    for d in (1, 2, 3):
        r, witness = direction(es, p, d)
        H, C, eps = swap(es, p, compress(witness), True)
        assert H > C > 0 and C == H * r and eps == 0
        print(f"two qutrits, d={d}, maximum efficiency {1 - r}")
    # Cold gap too large for positive work with one or two copies.
    es, p = bodies((0, 2), (0, 5))
    for d in (1, 2, 3):
        r, witness = direction(es, p, d)
        assert (r == 1 and witness is None) if d < 3 else (r == F(5, 6))
    print("strict transfers, unproductive regimes and return-error equality checked")


if __name__ == "__main__":
    run()
