"""Test the change of the leading spin coefficient via full fixed-q modes."""

from fractions import Fraction
from hashlib import sha256
from functools import lru_cache
from pathlib import Path
import json
import sys
import check, reference

here = Path(__file__).resolve().parent


def read(stem):
    d = json.loads((here / "results" / (stem + ".json")).read_text())
    for f, digest in d["hashes"].items():
        assert (
            sha256(
                (here / ("energy" if d["probe"] >= 12 else "frontier") / f).read_bytes()
            ).hexdigest()
            == digest
        ), (
            stem,
            f,
        )
    return d


def residue(val, p):
    f = Fraction(val)
    return f.numerator * pow(f.denominator, -1, p) % p


@lru_cache(None)
def weights(xs, p, n):
    # Leading coefficient, and the Lagrange values at every unused abscissa.
    w = []
    for i, x in enumerate(xs[:n]):
        c = 1
        for j, y in enumerate(xs[:n]):
            if i != j:
                c = c * (x - y) % p
        w.append(pow(c, -1, p))
    checks = []
    for z in xs[n:]:
        fac = 1
        for x in xs[:n]:
            fac = fac * (z - x) % p
        checks.append([fac * b * pow(z - x, -1, p) % p for x, b in zip(xs, w)])
    return w, checks


def extract(d, rows, j, k, pad=10):
    p = d["prime"]
    ts = sorted(int(t) for t in rows if int(t) > 0)
    xs = tuple((t * t - 1) * pow(t * t + 1, -1, p) % p for t in ts)
    # In the selected parity, clear kappa denominators and divide out q if odd.
    n = k - k % 2 + pad + 1
    assert n < len(xs) and len(set(xs)) == len(xs)
    w, checks = weights(xs, p, n)
    samples = []
    for t, x in zip(ts, xs):
        q = 2 * t * pow(t * t + 1, -1, p) % p
        f = pow(x, pad, p) * pow(2 * (q if k % 2 else 1), -1, p) % p
        samples.append(
            [
                f * (a + (-1) ** k * b) % p
                for a, b in zip(rows[str(t)][j], rows[str(-t)][j])
            ]
        )
    out = []
    for h, values in enumerate(zip(*samples)):
        for row, val in zip(checks, values[n:]):
            assert sum(a * b for a, b in zip(row, values)) % p == val, (
                "degree",
                d["probe"],
                j,
                k,
                h,
                pad,
            )
        out.append((-1) ** (k // 2) * sum(a * b for a, b in zip(w, values)) % p)
    return out


def main(stems):
    if not __debug__:
        raise RuntimeError("Assertions required")
    from family.sequence import package, compute

    saved = json.loads((here.parent / "family" / "leading.json").read_text())
    projected = package(compute(22))
    nref = 0
    for stem in stems:
        d = read(stem)
        p = d["prime"]
        probe = d["probe"]
        channel = "L" if probe < 12 else "E"
        extra = 0 if channel == "L" else 2
        family = saved[channel]
        local = projected[channel]
        size = 5 if probe in (9, 12) else 4
        assert len(d["rows"]) == {9: 80, 10: 76, 11: 76, 12: 84, 13: 84, 14: 80}[probe]
        for t, a in d["rows"].items():
            assert len(a) == 42 + 2 * extra and all(len(row) == size for row in a)
            ref = reference.expected(p, int(t), probe)
            for j in range(21):
                assert a[j] == ref[j][:size], (stem, t, j, a[j], ref[j][:size])
                nref += size
        print(stem, "reference PASS", flush=True)
        for k in range(22 + extra):
            j = family[k]["j"]
            target = [residue(v, p) for v in check.series(family[k], size).values()]
            got = extract(d, d["rows"], j, k)
            assert got == target, (stem, j, k, got, target)
            assert got == extract(d, d["rows"], j, k, 12)
            if k >= 19 + extra:
                if k <= 20 + extra:
                    ordinary = [
                        residue(v, p) for v in check.series(local[k], size).values()
                    ]
                else:
                    ordinary = [0] * size
                delta = [(x - y) % p for x, y in zip(got, ordinary)]
                slow = extract(d, d["slow"], j, k)
                if k == 21 + extra:
                    assert slow == got
                if probe in (9, 12):
                    muted = read("nolog" if probe == 9 else "nologE")
                    diff = [
                        (a - b) % p
                        for a, b in zip(slow, extract(muted, muted["rows"], j, k))
                    ]
                    assert delta == diff, (k, diff, delta)
                    assert any(delta)
                print(
                    "q", k, "orders", j, "total", got, "slow", slow, "correction", delta
                )
        for j in range(42 + 2 * extra):
            cap = max(j // 2, j - 20 - extra)
            for parity in range(2):
                k = cap - ((cap - parity) % 2)
                if k >= 0:
                    actual = extract(d, d["rows"], j, k)
                    if family[k]["j"] > j:
                        assert not any(actual)
        print("PASS", stem, f"q^0..q^{21 + extra} through e^" + str(2 * (size - 1)))
    print("Published comparisons:", nref)


if __name__ == "__main__":
    main(
        sys.argv[1:]
        or ["front9", "front10", "front11", "energy12", "energy13", "energy14"]
    )
