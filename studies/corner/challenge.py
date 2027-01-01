"""Reconstruct and project rules with power sums. Share only the listed nodes."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb, prod

from check import LOWER


def basis(n, k, first=1):
    if k == 0:
        yield ()
    elif n:
        for i in range(first, k + 1):
            for tail in basis(n - 1, k - i, i):
                yield (i,) + tail


def groups(parts, blocks=()):
    # Partition labelled factors by the coordinate they use. Blocks appear
    # in order of first occurrence, so no permutations of blocks are needed.
    if not parts:
        yield blocks
    else:
        x, *xs = parts
        for i, a in enumerate(blocks):
            yield from groups(xs, blocks[:i] + (a + x,) + blocks[i + 1 :])
        yield from groups(xs, blocks + (x,))


def radial(n, k):
    return prod(n + 2 * i for i in range(k))


@cache
def target(n, powers):
    total = 0
    for blocks in groups(powers):
        ways = prod(n - i for i in range(len(blocks)))
        total += ways * prod(radial(1, b) for b in blocks)
    return Q(total, radial(n, sum(powers)))


@cache
def evaluate(node, powers):
    s, x = node
    return Q(prod(s + x**i for i in powers), (s + x) ** sum(powers))


def interpolate(n, k, nodes):
    rows = [[evaluate(p, q) for p in nodes] + [target(n, q)] for q in basis(n, k)]
    assert len(rows) == len(nodes)
    for i, row in enumerate(rows):
        at = max(range(i, len(rows)), key=lambda j: abs(rows[j][i]))
        rows[i], rows[at] = rows[at], row
        pivot = rows[i]
        assert pivot[i]
        for j in range(i + 1, len(rows)):
            r = rows[j]
            scale = r[i] / pivot[i]
            for a in range(i, len(r)):
                r[a] -= scale * pivot[a]
    answer = {}
    for i in reversed(range(len(rows))):
        row = rows[i]
        answer[nodes[i]] = (
            row[-1] - sum(row[j] * answer[nodes[j]] for j in range(i + 1, len(nodes)))
        ) / row[i]
    return answer


def project(rule, big, n, k):
    out = defaultdict(Q)
    for (s, x), mass in rule.items():
        for e in (0, 1):
            for r in range(max(0, n - e - (big - s - 1)), min(s, n - e) + 1):
                if not (e or r):
                    continue
                chances = Q(comb(s, r) * comb(big - s - 1, n - e - r), comb(big, n))
                length2 = Q(r + e * x, s + x)
                out[(r, x) if e else (r - 1, 1)] += chances * mass * length2**k
    assert sum(out.values()) == Q(radial(n, k), radial(big, k))
    return {p: w / sum(out.values()) for p, w in out.items()}


def audit(rule, n, k):
    assert sum(rule.values()) == 1
    assert all(0 <= s < n and x > 0 and t > 0 for (s, x), t in rule.items())
    for j in range(1, k + 1):
        for q in basis(n, j):
            assert sum(w * evaluate(p, q) for p, w in rule.items()) == target(n, q)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    cases = 0
    for (big, k), nodes in LOWER.items():
        rule = interpolate(big, k, nodes)
        audit(rule, big, k)
        for n in range(3, big):
            audit(project(rule, big, n, k), n, k)
            cases += 1
        print(
            f"Reconstructed {len(nodes)} orbit masses at dimension {big}. Checked {big - 3} projections."
        )
    assert cases == 74
    # Wrong tilt still gives total mass one. Test that the degree-k
    # moment distinguishes it, using a projected nontrivial rule.
    bad = project(interpolate(4, 6, LOWER[4, 6]), 4, 3, 5)
    audit(bad, 3, 5)
    assert any(
        sum(w * evaluate(p, q) for p, w in bad.items()) != target(3, q)
        for q in basis(3, 6)
    )
    print("74 projected rules passed. A normalized wrong tilt failed at degree twelve.")
