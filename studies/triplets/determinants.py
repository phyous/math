"""Rational second check of two-particle prefix variational inequalities.
Uses stored 112-site enclosure endpoints as input. Does not regenerate them.
"""

import json, sys
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
from multiplet import levels


def mul(a, b):
    x, y = a
    z, w = b
    return x * z - y * w, x * w + y * z


def det(m):
    t = u = 0
    n = len(m)
    for p in permutations(range(n)):
        sign = (-1) ** sum(i > j for a, i in enumerate(p) for j in p[a + 1 :])
        z = (sign, 0)
        for r, k in enumerate(p):
            z = mul(z, m[r][k])
        t += z[0]
        u += z[1]
    assert not u
    return t


def run():
    data = json.loads((ROOT / "pairdata.json").read_text())
    levels_expected = iter(levels())
    total = rank = 0
    used = set()
    for s in (2, 1, 0):
        for momentum in range(7):
            if not s + momentum:
                continue
            count = 3 if s == 2 and momentum < 4 else 2
            modes = [i for i in range(1, 112) if (momentum + i + s) % 2][:count]
            g = [[(0, 0)] * count for _ in modes]
            h = [[(0, 0)] * count for _ in modes]
            for a, x in enumerate(modes):
                for b, y in enumerate(modes):
                    z = [0] * 4
                    r, t = sorted((x, y))
                    for k in range(3 - s):
                        key = (
                            f"m_112_{momentum}_{r}_{t}"
                            if s == 2
                            else f"p_112_{momentum}_{r}_{t}_{s}_{k}"
                        )
                        used.add(key)
                        row = data[key]
                        assert len(row) == 4 or (
                            s == 2 and (momentum == 0 or r == t) and len(row) == 2
                        )
                        for i, v in enumerate(row):
                            z[i] += (-1) ** k * v

                    if x == y or momentum == 0:
                        assert max(map(abs, z[2:])) <= 3 - s
                        z[2] = z[3] = 0
                    g[a][b] = z[0], z[2] if x >= y else -z[2]
                    h[a][b] = z[1], z[3] if x >= y else -z[3]

            def bound(k, f, b, eps=1):
                # Symmetric uncertainty disk on every Gram / bond entry.
                e = 2 * k * (3 - s) * (abs(f) + abs(b)) * eps
                x = [
                    [
                        tuple(
                            w * f - y * b - e * int(i == j and u == 0)
                            for u, (w, y) in enumerate(zip(g[i][j], h[i][j]))
                        )
                        for j in range(k)
                    ]
                    for i in range(k)
                ]
                return all(det([r[:m] for r in x[:m]]) > 0 for m in range(1, k + 1))

            assert bound(count, 1, 0, 10**5)
            for m in range(1, 1 + count):
                upper, r = next(levels_expected)
                assert r == (2 * s + 1) * (2 if momentum else 1)
                rank += r
                total += 1
                assert bound(m, upper - 112 * 1401482, 112 * 10**6, 10**5)
                assert not bound(m, upper - 1 - 112 * 1401482, 112 * 10**6)
    assert next(levels_expected, None) is None
    print(total, "mode upper bounds with 100000x larger error allowance")
    print(
        rank,
        "physical slots and",
        len(used),
        "records used, ignored",
        len(set(data) - used),
    )


if __name__ == "__main__":
    run()
