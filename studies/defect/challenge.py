"""3D check of the packet transfer with a prescribed complex output.

Use the curl eigenvalue difference on each unordered pair, compare to
the projected divergence separately, then integrate the heat factors
exactly up to floating-point rounding. This tests the first correction,
not the full mild evolution. Standard library only.
"""

from itertools import combinations
from math import exp, expm1, log, sqrt


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def times(c, a):
    return tuple(c * x for x in a)


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def norm(a):
    return sqrt(sum(abs(x) ** 2 for x in a))


def diff(a, b):
    return norm(add(a, times(-1, b)))


def project(k, w):
    return add(w, times(-dot(k, w) / dot(k, k), k))


def plus(k, w):
    return times(0.5, add(project(k, w), times(1j / norm(k), cross(k, w))))


q = (0, 0, 1)
wanted = (1 + 1j, 2 - 3j, 0)
zero = (0, 0, 0)


def packet(N):
    m = N // 5
    data = {}
    for d in (0, 1):
        k = (3 * m, 0, 4 * m) if d == 0 else (0, 3 * m, 4 * m)
        a = (0, 1, 0) if d == 0 else (1, 0, 0)
        w = times(1 / sqrt(2), add(a, times(1j / N, cross(k, a))))
        amp = wanted[d] * 25 / (6j)
        for v, z in [(k, w), (add(k, q), times(amp, w))]:
            z = plus(v, z)
            assert diff(times(1j, cross(v, z)), times(norm(v), z)) < 1e-13 * N
            data[v] = z
            data[times(-1, v)] = tuple(x.conjugate() for x in z)
    return data


def integrate(N):
    data = packet(N)
    assert len(data) == 8 and all(N <= norm(k) < N + 1 for k in data)
    defect = N * sum((norm(k) - N) * norm(w) / dot(k, k) for k, w in data.items())
    end = 4 * log(N)
    out = {}
    fake = zero
    for a, b in combinations(data, 2):
        k = add(a, b)
        if k == zero:
            continue
        v, w = data[a], data[b]
        coeff = times(norm(b) - norm(a), project(k, cross(v, w)))
        div = times(-1j, project(k, add(times(dot(k, w), v), times(dot(k, v), w))))
        assert diff(coeff, div) < 1e-12 * N
        alpha = (dot(a, a) + dot(b, b)) / N**2
        beta = dot(k, k) / N**2
        gap = abs(alpha - beta)
        weight = exp(-end * min(alpha, beta)) * (
            -expm1(-end * gap) / gap if gap else end
        )
        out[k] = add(out.get(k, zero), times(weight, coeff))
        if k == q:
            fake = add(fake, times(weight * (1 - 2 * N / (norm(a) + norm(b))), div))
    realerr = diff(out[q], wanted)
    leak = sum(norm(v) for k, v in out.items() if k not in [q, times(-1, q)])
    assert diff(out[times(-1, q)], tuple(x.conjugate() for x in out[q])) < 1e-12
    assert defect * N < 40 and realerr < 10 / N and norm(fake) < 10 / N
    return defect, realerr, leak, norm(fake)


if __name__ == "__main__":
    print("N   defect proxy   transfer error   high remainder   sum substitution")
    for j in range(12):
        N = 20 * 2**j
        nums = integrate(N)
        print(N, *(f"{x:.8g}" for x in nums))
    assert nums[1] < 2e-4 and nums[2] < 1e-6
