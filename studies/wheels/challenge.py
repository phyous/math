"""Exact independent audit of the dimension-twelve integer certificate.

Python 3.10+, standard library. Usage: python3 challenge.py [certificate.json].
Reads only that JSON. Face table transcribed from OpenAI, A counterexample
to Sidorenko's conjecture, September 23, 2026, Table 1.
"""

import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path

F = (
    (0, 1, 3),
    (0, 1, 9),
    (0, 2, 3),
    (0, 2, 9),
    (1, 3, 10),
    (1, 7, 10),
    (1, 7, 12),
    (1, 9, 12),
    (2, 3, 4),
    (2, 4, 9),
    (3, 4, 11),
    (3, 10, 11),
    (4, 8, 9),
    (4, 8, 11),
    (5, 6, 7),
    (5, 6, 11),
    (5, 7, 10),
    (5, 10, 11),
    (6, 7, 12),
    (6, 8, 11),
    (6, 8, 12),
    (8, 9, 12),
)
D, denom = 12, 240
scale = 12 * denom


def require(flag, *args):
    if not flag:
        raise ValueError(args)


def b(n):
    return n * (n + 1) // 2


def local_profiles():
    # Opposite-pair convention of (7.7). Include all profiles even if
    # there are no feasible three-active tuples.
    for c in range(D + 1):
        d = D - c
        for s in product(range(d + 1), repeat=3):
            if sum(s) > d:
                continue
            h = tuple(c + y for y in s)
            C = (D + 1) * c + sum(map(b, s))
            # Zero, singleton, and each of the three choices of active pair.
            gains = [0] * 4 + [b(i // 2) for i in h]
            count = 0
            for u in range(c + 1):
                delta = 2 * u - c
                for p in product(*(range(y + 1) for y in s)):
                    t = tuple(y - x for y, x in zip(s, p))
                    if any(y > x + delta for x, y in zip(p, t)):
                        continue
                    P = sum(p)
                    for v in range(min(p) + delta + 1):
                        w = (d - 3 * delta) // 2 - P + v
                        if w < 0:
                            continue
                        require(u <= D // 2 and 0 <= D // 2 - u <= d, c, u, d)
                        # Gain as in (6.17). Recompute its slack by (7.8).
                        g = (D // 2 + c + 1) * u - 2 * u * u + sum(map(b, s))
                        g -= delta * P + sum(x * x for x in p) + v * w
                        g += b(v) - sum(map(b, t))
                        slack12 = 3 * (
                            c * (d + delta - 1) - delta * (d + 2) + 2 * delta**2
                        )
                        for x, y in zip(p, t):
                            z = 2 * x - y
                            slack12 += (
                                2 * z * (z - 1) + 12 * delta * x - 2 * c * (x + y)
                            )
                        slack12 += 12 * (v * w - b(v))
                        require(
                            6 * C - 2 * sum(map(b, h)) - 12 * g == slack12,
                            "two gain formulas",
                            c,
                            h,
                            u,
                            p,
                            v,
                        )
                        gains.append(g)
                        count += 1
            yield c, h, C, max(gains), count


def connected(vertices, edges):
    unseen = set(vertices)
    unseen.remove(min(unseen))
    changed = True
    while changed:
        changed = False
        for i, j in edges:
            if (i in unseen) != (j in unseen):
                unseen.discard(i)
                unseen.discard(j)
                changed = True
    return not unseen


def main(path):
    cert = json.loads(path.read_text())
    require(cert["d"] == denom and cert["scale"] == 1, "scale")
    rows = cert["exposures"]
    require(sum(w for w, _, _ in rows) == denom, "weight sum")
    pairs = defaultdict(list)
    at = defaultdict(list)
    for j, f in enumerate(F):
        for v in f:
            at[v].append(j)
        for e in combinations(f, 2):
            pairs[e].append(j)
    require(len(pairs) == 33 and all(len(x) == 2 for x in pairs.values()), "faces")
    adjacent = sorted(tuple(J) for J in pairs.values())
    require(len(set(adjacent)) == 33, "repeated adjacency")
    numbers = {e: adjacent.index(tuple(J)) for e, J in pairs.items()}
    payments = cert["payments"]
    require(len(payments) == 33 and all(len(p) == D for p in payments), "payments")
    require(all(type(x) == int for p in payments for x in p), "noninteger")
    in_face = Counter()
    in_edge = Counter()
    chosen = Counter()
    omitted = Counter()
    for rownum, (w, faces, v) in enumerate(rows):
        require(type(w) == int and w > 0, "weight", rownum)
        side = set(faces)
        require(
            len(faces) == len(side) == 11 and side <= set(range(22)), "size", rownum
        )
        require({x for j in side for x in F[j]} == set(range(13)), "coverage", rownum)
        tree = [e for e in adjacent if set(e) <= side]
        require(len(tree) == 10 and connected(side, tree), "tree", rownum)
        star = set(at[v])
        lost = star - side
        require(len(lost) == 1, "omitted", rownum)
        wheel = [e for e in adjacent if set(e) <= star]
        require(
            connected(star, wheel)
            and Counter(x for e in wheel for x in e) == {j: 2 for j in star},
            "wheel",
            rownum,
        )
        require(12 % len(star) == 0, "degree", rownum)
        chosen[v] += w
        omitted[(v, lost.pop())] += w
        for j in side:
            in_face[j] += w
        for e in tree:
            in_edge[e] += w
    require(sum(in_edge.values()) == 10 * denom, "internal count")
    print("trees", len(rows), "wheel weights", dict(sorted(chosen.items())))

    # Face charges per unit of 1/(12*240). Negative individual payments are
    # signed redistributions and need not represent separate probabilities.
    charges = {}
    for e in adjacent:
        small, large = e
        for h in range(D + 1):
            a = payments[adjacent.index(e)][h - 1] if h else 0
            charges[small, e, h] = a
            charges[large, e, h] = 12 * in_edge[e] * b(h) - a
    profiles = tuples = local = exceptional = zero = 0
    diagonal1 = 0
    smallest = None
    attaining = []
    lower_by_c = {}
    for c, h, C, g, n in local_profiles():
        profiles += 1
        tuples += n
        for j, f in enumerate(F):
            cost = 12 * in_face[j] * C
            for i, v in enumerate(f):
                e = tuple(x for x in f if x != v)
                edge = adjacent[numbers[e]]
                cost -= charges[j, edge, h[i]]
                if chosen[v]:
                    x, y = [h[k] for k in range(3) if k != i]
                    k = c * (D - x - y + c)
                    require(k >= 0, "k", j, f, c, h)
                    psi12 = max(
                        12 * i * (D - i) // len(at[v]) - 6 * i * (x + y - 2 * c)
                        for i in range(1 + min(c, D - x, D - y))
                    )
                    cost += 12 * omitted[v, j] * k - chosen[v] * psi12
            slack = cost - scale * g
            local += 1
            special = (c == 0 and set(h) <= {0, 2}) or (c == 1 and h == (1, 1, 1))
            require(
                slack >= 0 if special else slack > 0,
                "local",
                j,
                f,
                c,
                h,
                C,
                g,
                cost,
                slack,
            )
            if special:
                exceptional += 1
                if c:
                    require(g == D // 2, "unit gains", c, h, g)
                    diagonal1 += slack
                else:
                    require(g == h.count(2), "even gains", c, h, g)
                if slack == 0:
                    zero += 1
            else:
                if smallest is None or slack < smallest:
                    smallest = slack
                    attaining = []
                if slack == smallest:
                    attaining.append((j, c, h))
                lower_by_c[c] = min(slack, lower_by_c.get(c, slack))
    require(profiles == comb(D + 4, 4), "profile count", profiles)
    print(
        "profiles",
        profiles,
        "three-active tuples",
        tuples,
        "local checks",
        local,
        "activity-gains",
        len(F) * (tuples + profiles * 7),
    )
    print(
        "exceptional",
        exceptional,
        "zero",
        zero,
        "strict lower",
        Q(smallest, scale),
        "attainments",
        len(attaining),
        "first",
        attaining[:3],
    )
    print(f"strict minima by c, units 1/{scale}", lower_by_c)
    require(diagonal1 == scale, "unit diagonal slack")
    require(connected(range(len(F)), adjacent), "face graph")
    # With c=0 and h=0 or 2, the wheel terms vanish; only the
    # exposure mass meeting each active edge enters the total slack.
    components = list(range(13))
    forest = []
    for edge, (j, k) in pairs.items():
        mass = sum(w for w, S, v in rows if j in S or k in S)
        require(mass == in_face[j] + in_face[k] - in_edge[j, k], "edge mass", edge)
        require(3 * mass >= 2 * denom, "edge coverage", edge)
        if 3 * mass == 2 * denom:
            a, b0 = (components[x] for x in edge)
            require(a != b0, "cycle", edge)
            components = [a if label == b0 else label for label in components]
            forest.append(edge)
    print("unit diagonal slack", Q(diagonal1, scale), "tight forest", sorted(forest))
    # D=10 all-equal event with all incidences active.
    exponent = -(len(at) - 1) * b(10) + 2 * len(F) * b(5)
    require(exponent == 0, "diagonal exponent")
    print("D=10 all equal, full activity exponent", exponent)


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("certificate.json"))
