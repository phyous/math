"""Adversarial continuation test against a direct four-point calculation."""

from collections import deque
from itertools import combinations, product
from math import log
from check import damage


def machine(m):
    # Each state is reached by an explicit input trace. The transition cost
    # is computed by direct four-point counting from that trace.
    phi = [k * k for k in range(m + 1)]
    empty = (0,) * m
    trace = {empty: (0,)}
    queue = deque([empty])
    edges = {}
    while queue:
        b = queue.popleft()
        row = []
        for y in range(m + 1):
            w = list(b)
            total = 0
            up = y > sum(b)
            for _ in range(abs(y - sum(b))):
                d = w.index(int(not up))
                w[d] = int(up)
                total += 2 * d + 1
            z = tuple(w)
            t = trace[b] + (y,)
            observed = damage(t, phi) - damage(trace[b], phi)
            assert observed == total
            row.append((z, observed))
            if z not in trace:
                trace[z] = t
                queue.append(z)
        edges[b] = row
    assert len(trace) == 2**m
    return edges


def forced_pairs(edges, lo, hi):
    # Start with every pair. Remove if some input separates now or leads
    # to a pair that has already been separated by an earlier pass.
    pairs = set(combinations(sorted(edges), 2))
    alive = pairs.copy()
    while True:
        dead = set()
        for a, b in alive:
            for (u, j), (v, k) in zip(edges[a], edges[b]):
                if lo * max(j, k) > hi * min(j, k) or (
                    u != v and (min(u, v), max(u, v)) not in alive
                ):
                    dead.add((a, b))
                    break
        if not dead:
            return pairs - alive
        alive -= dead


def criterion(a, b, lo, hi):
    if sum(a) != sum(b):
        return True
    for c in range(2):
        x, y = [[2 * j + 1 for j, bit in enumerate(z) if bit == c] for z in (a, b)]
        if any(lo * max(i, j) > hi * min(i, j) for i, j in zip(x, y)):
            return True
    return False


def selected(w, lo, hi):
    u = 0
    for v in range(1, len(w)):
        if w[v] != w[v - 1]:
            if lo * (2 * v + 1) <= hi * (2 * u + 1):
                return False
            u = v
    return True


def count(m, lo, hi):
    # Independent last-change recursion. Sum allowable earlier endings
    # with a monotone pointer, using a strict integer inequality.
    ways = [1]
    p = value = 0
    for v in range(1, m):
        while p < v and lo * (2 * v + 1) > hi * (2 * p + 1):
            value += ways[p]
            p += 1
        ways.append(value)
    return 2 * sum(ways)


def count_from_left(m, lo, hi):
    # Count choices of first switch in a remaining suffix, in reverse index order.
    def jump(i):
        return min(m, (hi*(2*i+1)+lo)//(2*lo))
    suffix = [1]*(m+1)
    for i in reversed(range(1,m)):
        suffix[i] = suffix[i+1]+suffix[jump(i)]
    return 2*suffix[jump(0)]


def long_increment_bounds(lo, hi):
    """Count a valid subpacking and exhibit a valid slope partition at huge M."""
    M = 2**1024
    low = log(2)
    a = 10**5
    prev = 0
    # Take any single switch in every interval, and either initial symbol.
    while True:
        b = a+(hi-lo)*a//(200*lo)
        if b >= M:
            break
        assert b >= a and lo*(2*a+1) > hi*(2*prev+1)
        low += log(b-a+1)
        prev = b
        a = (a*(hi*100+hi-lo)+100*lo-1)//(100*lo)
    a = 0
    high = 0.
    while a < M:
        b = min(M, (hi*(2*a+1)+lo)//(2*lo))
        assert b > a and lo*(2*b-1) <= hi*(2*a+1)
        high += log(1+b-a)
        a = b
    lead = log(M)**2/(2*log(hi/lo))
    assert .94*lead < low <= high < 1.06*lead, "per-increment log state coefficient"
    print("Increment bounds / leading term at M=2^1024", lo, hi, low/lead, high/lead)


def check():
    for lo in (100,99):
        long_increment_bounds(lo,101)
    cases = checked = packed = 0
    for m in range(1, 9):
        edges = machine(m)
        for lo, hi in ((100, 101), (3, 4), (5, 7), (1, 2), (1, 3), (1, 5), (1, 8)):
            words = [w for w in product(range(2), repeat=m) if selected(w, lo, hi)]
            assert count(m, lo, hi) == len(words)
            forced = forced_pairs(edges, lo, hi)
            assert all(
                criterion(a, b, lo, hi) == ((a, b) in forced)
                for a, b in combinations(sorted(edges), 2)
            )
            assert all(pair in forced for pair in combinations(words, 2))
            packed += len(words) * (len(words) - 1) // 2
            checked += len(edges) * (len(edges) - 1) // 2
            cases += 1
    print(cases, "continuation tests,", checked, "pairs,", packed, "packed pairs")
    for m, *expected in ((255, 201, 158), (1023, 472, 335), (4095, 920, 608)):
        for lo, bits in zip((100, 99), expected):
            n = count(m, lo, 101)
            assert n == count_from_left(m,lo,101), "distinct packing recurrences disagree"
            assert (n - 1).bit_length() == bits, "reported forced-state bit count"
            print(m + 1, "levels,", lo, "to 101 percent:", bits, "bits minimum")


if __name__ == "__main__":
    check()
