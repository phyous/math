"""Witness constructor and an independent exhaustive cut-minimization audit."""

from itertools import pairwise, product


def construct(kinds, m):
    # kinds = a zero-one word (0 means cheap), m=ceil(high price).
    n = len(kinds)
    pos = [j for j, h in enumerate(kinds) if h]
    a = len(pos)
    b = n - a
    if m == 1 or not a or not b:
        return [int(i < n // 2) for i in range(n)]
    d = (a + 1) // 2
    t = max(0, (b - m + 1) // 2) if a % 2 else b // 2
    pos += [i + n for i in pos]
    inside = [pos[j + d - 1] - pos[j] - d + 1 for j in range(a)]
    extended = [pos[j + d] - pos[j] - d for j in range(a)]
    exact = next((j for j in range(a) if inside[j] <= t <= extended[j]), None)
    assigned = [0] * n
    if exact is not None:
        for i in range(pos[exact], pos[exact] + d + t):
            assigned[i % n] = 1
    else:
        s = min(inside)
        assert a % 2 and s > t
        j = inside.index(s)
        if 2 + 2 * (s - t) > m:
            # Preserve one boundary at the line seam.
            if pos[0] == 0 and inside[0] == s:
                j = 0
            else:
                j = a - d
                assert pos[a - 1] == n - 1 and inside[j] == s
        leave = s - t
        for i in range(pos[j], pos[j + d - 1] + 1):
            if not kinds[i % n] and leave:
                leave -= 1
            else:
                assigned[i % n] = 1
        assert leave == 0
    assert sum(a * h for a, h in zip(assigned, kinds)) == d and sum(assigned) == d + t
    return assigned


def cuts(assigned):
    line = sum(x != y for x, y in pairwise(assigned))
    return line, line + int(assigned[0] != assigned[-1])


def efx(values, assignment):
    # Direct definition, every removal of one item from the larger bundle.
    for who in [0, 1]:
        own = sum(x for x, a in zip(values, assignment) if a == who)
        other = [x for x, a in zip(values, assignment) if a != who]
        if any(own < sum(other) - x for x in other):
            return False
    return True


def audit():
    checks = 0
    for price in range(2, 11):
        m = (price + 1) // 2
        observed = [0, 0]
        for n in range(1, 11):
            assignments = [a for a in product([0, 1], repeat=n) if a[0] == 0]
            costs = [cuts(a) for a in assignments]
            for kinds in product([0, 1], repeat=n):
                answer = construct(kinds, m)
                u, v = cuts(answer)
                assert u <= m and v <= 2 * ((m + 1) // 2)
                values = [price if h else 2 for h in kinds]
                assert efx(values, answer)
                checks += 1
            # Exhaustively minimize on the lower examples, without using the formula.
            if n == (2 * m if m % 2 else 2 * m - 1):
                ordered = [price if j % 2 else 2 for j in range(n)]
                feasible = [c for a, c in zip(assignments, costs) if efx(ordered, a)]
                observed = [min(vals) for vals in zip(*feasible)]
        print("High value", price / 2, "line and circle minima on alternating instance", observed)
        assert observed == [m, 2 * ((m + 1) // 2)]
    print("Constructive divisions checked", checks)


def full():
    # Hash each bundle by counts of low and high items only. Tabulate all
    # possible line and circle costs independently from the construction.
    count = 0
    for n in range(1, 10):
        bits = (1 << n) - 1
        partitions = [
            ((bits ^ j), j, cuts([(j >> k) & 1 for k in range(n)])) for j in range(0, 1 << n, 2)
        ]
        for high in range(1 << n):
            low = bits ^ high
            for price in (2, 3, 4, 5, 6, 7, 8):
                left = right = n + 1
                for i, j, (l, c) in partitions:
                    x = price * (high & i).bit_count() + 2 * (low & i).bit_count()
                    y = price * (high & j).bit_count() + 2 * (low & j).bit_count()
                    if x - y <= (2 if i & low else price) and y - x <= (2 if j & low else price):
                        left = min(left, l)
                        right = min(right, c)
                m = (price + 1) // 2
                assert left <= m and right <= 2 * ((m + 1) // 2)
                count += 1
    print("Independent full minima over ordered instances", count)


if __name__ == "__main__":
    audit()
    full()
