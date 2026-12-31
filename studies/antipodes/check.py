"""Deterministic checks for noisy signs. No sampling of the errors."""

from itertools import product
from math import ceil, log2, prod, sqrt
from random import Random


def selected(scores, widths, eps, delta):
    # Return every index possible under the stated noise. Treat zero both ways.
    if not widths:
        assert len(scores) == 1
        return {0}
    b = widths[0]
    h = len(scores) // (b + 1)
    child = [scores[t * h : (t + 1) * h] for t in range(b + 1)]
    flags = []
    for c in child[:-1]:
        v = max(-1, 1 - 2 * (max(scores) - max(c)) / eps)
        flags.append([bit for bit in (-1, 1) if bit * v >= -delta - 1e-14])
    indices = set()
    for bits in product(*flags):
        j = next((i for i, bit in enumerate(bits) if bit > 0), b)
        assert max(scores) - max(child[j]) <= eps + 1e-12
        for i in selected(child[j], widths[1:], eps, delta):
            indices.add(j * h + i)
    return indices


def batch_tests():
    # Zero-sum lists parametrize all the scores of a regular simplex.
    total = 0
    for widths in [(1, 2), (2, 1), (1, 1, 1), (2, 2), (4,)]:
        n = prod(v + 1 for v in widths)
        d = n - 1
        eps = 1 / (2 * len(widths) * d)
        for t in product((-1, 0, 1), repeat=n):
            if sum(t) or not any(t):
                continue
            norm = sqrt(sum(y * y for y in t) * d / n)
            scores = [a / norm for a in t]
            a = selected(scores, widths, eps, 0.999)
            b = selected([-z for z in scores], widths, eps, 0.999)
            assert a and b and not a.intersection(b)
            assert min(scores[j] for j in a) >= 0.5 / d - 1e-12
            total += 1
    return total


def blocks(m):
    n = 1 << m.bit_length()
    k = n - m
    return [m // k + (j < m % k) for j in range(k)]


def scores(m, x):
    # In a summand of dimension d, work in the sum-zero hyperplane in R^(d+1).
    # The regular simplex frame maps x to sqrt((d+1)/d) times x in that plane.
    out = []
    norm = 0.0
    j = 0
    for d in blocks(m):
        segment = x[j : j + d + 1]
        mu = sum(segment) / (d + 1)
        seg = [v - mu for v in segment]
        norm += sum(z * z for z in seg)
        out.extend(v * sqrt((d + 1) / d) for v in seg)
        j += d + 1
    assert j == len(x)
    return sqrt(norm), out


def ps(t):
    return sqrt(sum(max(0, v) ** 2 for v in t))


def tournament(t, delta, j=0):
    # Include all branches consistent with the noise, including both tie signs.
    if len(t) == 1:
        yield j
        return
    h = len(t) // 2
    a, b = t[:h], t[h:]
    q = (ps(a) - ps(b)) / 2
    assert abs(q) <= 1 + 1e-12
    if q >= -delta - 1e-14:
        yield from tournament(a, delta, j)
    if q <= delta + 1e-14:
        yield from tournament(b, delta, j + h)


def noise_scale(m):
    n = 1 << m.bit_length()
    k = n - m
    return (1 - 1 / sqrt(2)) / sqrt(2 * n * ceil(m / k)), sqrt(k) / m


def challenge():
    rng = Random(7296)
    paths = inputs = 0
    for m in [*range(2, 33), 47, 61, 63, 64, 69, 125, 127, 128]:
        n = 1 << m.bit_length()
        k = n - m
        assert sum(blocks(m)) == m
        lo, hi = noise_scale(m)
        assert 0 < lo <= hi
        delta = 0.97 * lo
        a = 1 / sqrt(n * ceil(m / k))
        b = delta * sqrt(2) * (1 - 1 / sqrt(n)) / (1 - 1 / sqrt(2))
        r0 = (1 + b / a) / 2
        step = min(a * r0 - b, (1 - r0) / 2)
        assert 0 < step < 1
        # Bad directions at a facet, duplicates, an exact tie, one-sparse
        # inputs and mixtures of block norms. Include the origin.
        cases = [[0] * n, [-1] + [0] * (n - 1), [1] * n, [(-1) ** j for j in range(n)]]
        for _ in range(80):
            cases.append([rng.choice((-2, 0, 0, 0, 1)) for _ in range(n)])
        for x in cases:
            r, y = scores(m, x)
            rel = rng.choice((1.0, 1.0, r0, r0 / 2, 1e-5))
            t = [v * rel / r if r else 0 for v in y]
            r = rel if r else 0.0
            assert ps(t) + 1e-12 >= r / sqrt(ceil(m / k))
            wins = list(tournament(t, delta))
            if r == 1:
                assert set(wins).isdisjoint(tournament([-z for z in t], delta))
            for j in wins:
                assert max(0, t[j]) >= a * r - b - 1e-12
                error2 = r * r + step * step - 2 * step * t[j]
                assert error2 <= max(1 - step * step, ((1 + r0) / 2) ** 2) + 1e-12
                assert error2 < 1
            assert wins
            paths += len(wins)
            inputs += 1
    return inputs, paths


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    print("paired batch tests", batch_tests())
    print("inputs and paths", challenge())
    for m in [15, 16, 63, 64, 255, 256, 1023, 1024, 4095, 4096]:
        n = ceil(log2(m + 1))
        lo, hi = noise_scale(m)
        print(m, "signs", n, "sufficient below", lo, "impossible from", hi)
    assert noise_scale(4095)[1] < 0.002 < noise_scale(4096)[0]
