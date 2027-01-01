"""Verify the D=12 exposure certificate, with integer costs scaled by 2880."""

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path

D, W = 12, 240
# The 13-point table from OpenAI, A counterexample to Sidorenko's conjecture,
# Table 1. A, B and C stand for point numbers 10, 11 and 12.
FACES = [
    tuple(int(i, 16) for i in s)
    for s in [
        "013",
        "019",
        "023",
        "029",
        "13A",
        "17A",
        "17C",
        "19C",
        "234",
        "249",
        "34B",
        "3AB",
        "489",
        "48B",
        "567",
        "56B",
        "57A",
        "5AB",
        "67C",
        "68B",
        "68C",
        "89C",
    ]
]
PAIRS = [list(combinations(f, 2)) for f in FACES]
EDGE = {
    e: tuple(j for j, p in enumerate(PAIRS) if e in p) for pairs in PAIRS for e in pairs
}
JOIN = sorted(EDGE.values())


def b(i):
    return i * (i + 1) // 2


def gains():
    """Generate all sorted profiles, then maximize with (7.8) by minimizing v."""
    best = {}
    for c in range(D + 1):
        d = D - c
        for s in combinations_with_replacement(range(d + 1), 3):
            if sum(s) <= d:
                h = tuple(c + u for u in s)
                cost = (D + 1) * c + sum(b(v) for v in s)
                best[c, h] = cost, b(max(h) // 2)
        for delta in range(-c, c + 1, 2):
            entries = sorted(
                (p + t, p, t)
                for p in range(max(-delta, 0), d + 1)
                for t in range(min(p + delta, d - p) + 1)
            )
            for trip in combinations_with_replacement(entries, 3):
                if sum(x[0] for x in trip) > d:
                    continue
                h = tuple(c + x[0] for x in trip)
                w0 = (d - 3 * delta) // 2 - sum(p for _, p, _ in trip)
                v = max(0, -w0)
                if any(v > p + delta for _, p, _ in trip):
                    continue
                slack = 3 * (c * (d + delta - 1) - delta * (d + 2) + 2 * delta**2)
                slack += sum(
                    2 * (2 * p - t) * (2 * p - t - 1) + 12 * delta * p - 2 * c * s
                    for s, p, t in trip
                )
                slack += 12 * (v * (v + w0) - b(v))
                cost, prev = best[c, h]
                g, rem = divmod(6 * cost - 2 * sum(map(b, h)) - slack, 12)
                assert not rem, "integral gain"
                best[c, h] = cost, max(prev, g)
    for (c, h), (cost, g) in best.items():
        for dims in sorted(set(permutations(h))):
            yield c, dims, cost, g


def traversal(triangles):
    """Find a parent-first order with the five link faces first."""
    boundary = Counter(x for t in triangles for x in t)
    assert len(boundary) == 6 and set(boundary.values()) == {2}, (
        "marked link is a cycle"
    )
    start = min(boundary)
    around = [start]
    for _ in range(5):
        unused = [z for e in triangles if around[-1] in e for z in e if z not in around]
        assert unused, "disconnected link"
        around.append(min(unused))
    return around


def sides(rows):
    face, edge, mark, omit = Counter(), Counter(), Counter(), Counter()
    assert len(EDGE) == len(set(JOIN)) == 33 and all(len(t) == 2 for t in JOIN)
    assert len(rows) == 44 and sum(w for w, _, _ in rows) == W, "exposure weights"
    for w, idx, v in rows:
        assert type(w) is int and w > 0
        side = set(idx)
        assert len(idx) == len(side) == 11 and side <= set(range(22))
        link = {tuple(i for i in f if i != v): j for j, f in enumerate(FACES) if v in f}
        cyc = traversal(link)
        (missing,) = set(link.values()) - side
        spoke = [
            link[tuple(sorted((u, z)))]
            for u, z in zip(cyc, cyc[1:] + cyc[:1], strict=True)
        ]
        i = spoke.index(missing)
        todo = spoke[i + 1 :] + spoke[:i]
        assert len(todo) == 5
        order = []
        seen = set()
        while len(order) < 11:
            if not todo:
                todo = [
                    min(
                        j
                        for j in side - set(order)
                        if any(set(e) <= seen for e in PAIRS[j])
                    )
                ]
            j = todo.pop(0)
            used = [k for k in order if len(set(FACES[j]) & set(FACES[k])) == 2]
            assert len(used) == int(bool(order)) and len(set(FACES[j]) - seen) == (
                1 if order else 3
            ), "tree attachment"
            if used:
                edge[tuple(sorted([used[0], j]))] += w
            face[j] += w
            seen.update(FACES[j])
            order.append(j)
        assert len(seen) == 13
        mark[v] += w
        omit[missing, v] += w
    assert sum(face.values()) == 11 * W and sum(edge.values()) == 10 * W
    assert mark == {1: 41, 3: 48, 9: 55, 11: 96}, "marked weights"
    return face, edge, mark, omit


def main():
    if not __debug__:
        raise RuntimeError("Python assertions must be enabled")
    data = json.loads(Path(__file__).with_name("certificate.json").read_text())
    assert data["d"] == W and data["scale"] == 1
    face, edge, mark, omit = sides(data["exposures"])
    pay = data["payments"]
    assert len(pay) == 33 and all(
        len(row) == D and all(type(x) is int for x in row) for row in pay
    )
    rates = {e: [0] + row for e, row in zip(JOIN, pay, strict=True)}
    exceptional = 0
    margins = []
    diag = 0
    no_closure = []
    for c, h, C, g in gains():
        small = c == 0 and set(h) <= {0, 2}
        common = c == 1 and h == (1, 1, 1)
        for j, f in enumerate(FACES):
            s = 12 * (face[j] * C - W * g)
            for e, x in zip(PAIRS[j], h, strict=True):
                k = EDGE[e]
                price = rates[k][x]
                s -= price if k[0] == j else 12 * edge[k] * b(x) - price
            no_closure.append(s)
            for v in f:
                if not mark[v]:
                    continue
                x, y = [a for e, a in zip(PAIRS[j], h, strict=True) if v in e]
                loss = max(
                    2 * t * (D - t) - 6 * t * (x + y - 2 * c)
                    for t in range(min(c, D - x, D - y) + 1)
                )
                s += 12 * omit[j, v] * c * (D - x - y + c) - mark[v] * loss
            assert s >= 0, "nonnegative local margin"
            if common:
                diag += s
                assert C == 13 and g == 6
            if small:
                assert g == h.count(2), "pair case"
            if small or common:
                exceptional += 1
            else:
                margins.append(s)
    assert len(margins) == 39842 and exceptional == 198
    assert min(margins) == 29 and margins.count(29) == 108, "strict margin"
    assert min(no_closure) < 0, "test wheel deletion"
    print(
        "Local tests",
        len(margins) + exceptional,
        "minimum outside exceptions",
        Fraction(min(margins), 12 * W),
    )
    print("Deleting closure produces minimum", Fraction(min(no_closure), 12 * W))
    assert diag == 12 * W, "common-line saving"
    reached = {0}
    for _ in range(22):
        reached.update({k for pair in JOIN if reached.intersection(pair) for k in pair})
    assert len(reached) == 22, "connected dual"
    tight = []
    for e, (a, d) in EDGE.items():
        value = 3 * (face[a] + face[d] - edge[a, d]) - 2 * W
        assert value >= 0, "pair coverage"
        if value == 0:
            tight.append(e)
    assert len(tight) == 11
    print("Pairs at equality", sorted(tight))
    while tight:
        deg = Counter(i for e in tight for i in e)
        leaf = next((x for x in deg if deg[x] == 1), None)
        assert leaf is not None, "forest test"
        tight = [e for e in tight if leaf not in e]
    powers = [44 * b(r) - 12 * b(2 * r) for r in range(1, 7)]
    assert powers == [8, 12, 12, 8, 0, -12], "diagonal powers"
    assert sum(len(f) for f in FACES) == 66
    assert 2 ** (2 * len(FACES) - len(EDGE)) == 2048, "signed endpoint discrepancy"
    print("Even dimensions 2 through 12, diagonal powers", powers)
    print(
        "Endpoint signed contribution divided by proposed limit >=",
        2048,
        "in the limit inferior",
    )


if __name__ == "__main__":
    main()
