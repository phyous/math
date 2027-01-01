# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Independent diagnostics for inequality in a retrospective earthquake catalog.
No prediction or safety advice. Run uv run --python 3.12 challenge.py events.csv.
"""

import csv
import itertools
import sys

import numpy as np


def measure(y):
    """Sorted independent differential-area calculation, single sample."""
    if len(y) < 2:
        return 0.0, 0.5
    a = np.sort(np.power(10.0, np.asarray(y) * 1.5 - 7))
    share = np.r_[0.0, np.cumsum(a)]
    share /= share[-1]
    p = np.arange(len(y) + 1) / len(y)
    return 1.0 - 2 * np.trapezoid(share, p), np.interp(1.0, share + p, p)


def dynamic(m, inc=False):
    """Histogram integrals of the Lorenz gap on the support.
    Interpolate Kolkata by solving for the weight of the crossing atom."""
    v, idx = np.unique(m, return_inverse=True)
    e = 10.0 ** (1.5 * v - 7)
    count = np.zeros(len(v), dtype=int)
    reset = np.where(m >= 7.5)[0]
    start = 0
    out = np.zeros((len(m), 3))
    for i, j in enumerate(idx):
        n = i - start
        if inc:
            count[j] += 1
            n += 1
        if n < 2:
            out[i] = (0.0, 0.5, n)
        else:
            mass = e * count
            cs = np.cumsum(mass)
            cum = np.cumsum(count)
            total = cs[-1]
            g = 1.0 - (2.0 * cs - mass) @ count / (n * total)
            rr = cs * n + cum * total
            k = int(np.searchsorted(rr, n * total))
            p0, c0 = (cum[k - 1], cs[k - 1]) if k else (0.0, 0.0)
            frac = ((n - p0) * total - c0 * n) / (n * e[k] + total)
            out[i] = (g, (p0 + frac) / n, n)
        if not inc:
            count[j] += 1
        if m[i] >= 7.5:
            start = i + 1
            count.fill(0)
    xx = np.unique(np.r_[np.linspace(0, len(m) - 1, min(24, len(m)), dtype=int), reset])
    for i in xx:
        n = int(out[i, 2])
        end = i + int(inc)
        assert np.max(np.abs(measure(m[end - n : end]) - out[i, :2])) < 1e-10
    return out.T


def sliding(m):
    return np.array([measure(m[i - 100 : i]) for i in range(100, len(m))]).T


def hits(s, m):
    t = np.sort(m)[-20]
    tie = m == t
    gt = m > t
    n = 20 - int(np.sum(gt))
    c = int(np.sum(s[gt]))
    a = int(np.sum(s[tie]))
    b = int(np.sum(tie)) - a
    return c + max(0, n - b), c + min(n, a)


def auc(s, m, thresholds):
    _, idx, c = np.unique(s, return_inverse=True, return_counts=True)
    score = (np.cumsum(c) - (c - 1) / 2)[idx]
    y = m[:, None] >= thresholds
    n = y.sum(0)
    return np.divide(
        score @ y - n * (n + 1) / 2.0,
        n * (len(m) - n),
        where=(n > 0) & (n < len(m)),
        out=np.full(len(n), np.nan),
    )


def conditional_p(y, length):
    """P(next mark exceeds threshold | all past marks and block totals)."""
    out = np.zeros(len(y))
    for lo in range(0, len(y), length):
        seg = y[lo : lo + length][::-1]
        out[lo : lo + length] = (np.cumsum(seg) / np.arange(1, len(seg) + 1))[::-1]
    return out


def martingale(s, y, length):
    p = conditional_p(y, length)
    slopes = np.array([0.0625, 0.125, 0.25, 0.5, 1.0, 2.0])
    d = s[:, None] * slopes
    z = np.sum(s * (y - p))
    loglr = np.sum(d * y[:, None] - np.log1p(p[:, None] * np.expm1(d)), axis=0)
    return np.exp(loglr).mean(), z


def check():
    # Unit mean via full enumeration, conditional and joint permutations.
    a = np.array([4.5, 4.7, 5.0, 6.1, 7.5, 7.9])
    tests = []
    b = []
    for m in itertools.permutations(a):
        m = np.array(m)
        g, _, _ = dynamic(m)
        y = m >= 6.0
        tests.append([martingale(2.0 * g - 1, y, i) for i in (6, 3)])
        leak, _, _ = dynamic(m, True)
        b.append(martingale(2.0 * leak - 1, y, 6)[0])
    assert np.allclose(np.mean(tests, axis=0), [[1, 0], [1, 0]], atol=1e-12)
    assert np.allclose(np.mean(tests[:6], axis=0)[1], [1, 0], atol=1e-12)
    # A leakage control does not have the martingale property.
    assert np.mean(b) > 1.1
    print(
        "Enumerated 720 chronological permutations. Same-row negative control mean",
        np.mean(b),
    )


def analyze(m):
    assert np.all((m >= 4.5) & (m < 11))
    grid = np.arange(60, 79) / 10.0
    h = 7.5
    g, k, age = dynamic(m)
    gi, ki, _ = dynamic(m, True)
    gr, kr, _ = dynamic(m[::-1])
    w, v = sliding(m)
    print("n, reset, range", len(m), int(sum(m >= h)), min(m), max(m))
    for key, a, b, y in [
        ("strict", g, k, m),
        ("same", gi, ki, m),
        ("reverse", gr[::-1], kr[::-1], m),
        ("slide", w, v, m[100:]),
        ("source-rect", w - 0.01, v, m[100:]),
    ]:
        masks = [a > 0.865, b > 0.865, (a > 0.865) & (b > 0.865), a > b]
        print(
            key,
            "top20 G,K,joint,G>K",
            [hits(t, y) for t in masks],
            "all fractions",
            np.round([np.mean(t) for t in masks], 4),
        )
        print("G AUC", np.round(auc(np.round(a, 6), y, grid), 4))
        print("K AUC", np.round(auc(np.round(b, 6), y, grid), 4))
    print("age AUC", np.round(auc(age, m, grid), 4))
    for n in [len(m), 500]:
        print("conditional exchange test block length", n)
        for key, s, y in [
            ("strict", np.where(g > 0.865, 1.0, -1.0), m),
            ("age100", np.where(age >= 100, 1.0, -1.0), m),
            ("slide", np.where(np.r_[np.full(100, -np.inf), w] > 0.865, 1.0, -1.0), m),
            ("INVALID same", np.where(gi > 0.865, 1.0, -1.0), m),
        ]:
            if key == "slide":
                s[:100] = 0.0
            out = np.array([martingale(s, y >= b, n) for b in grid]).T[0]
            print(
                key,
                "mixture",
                round(float(out.mean()), 5),
                "max",
                round(float(np.max(out)), 5),
                "at",
                grid[np.argmax(out)],
                "7.5",
                round(float(out[15]), 5),
            )


def separator_test():
    # Test exchangeability separately for every separator order, without picking a score.
    # Targets are 0 and 1. Allow every reset pattern among them.
    from collections import Counter, defaultdict

    n = 7
    patterns = 0
    for r in range(n - 1):
        for mark_i, mark_j in itertools.product(range(2), repeat=2):
            resets = set(range(2, r + 2))
            if mark_i:
                resets.add(0)
            if mark_j:
                resets.add(1)
            sequences = defaultdict(Counter)
            same = 0
            for order in itertools.permutations(range(n)):
                prefix = []
                cycle = 0
                targets = {}
                for j in order:
                    if j < 2:
                        targets[j] = (cycle, tuple(prefix))
                    prefix.append(j)
                    if j in resets:
                        cycle += 1
                        prefix = []
                if targets[0][0] == targets[1][0]:
                    same += 1
                    continue
                sep = tuple(k for k in order if k in resets or k < 2)
                sequences[sep][targets[0][1], targets[1][1]] += 1
            for table in sequences.values():
                for (a, b), count in table.items():
                    assert table[b, a] == count
            expected = [2, 1, 0][mark_i + mark_j]
            assert same * (r + 2) == 5040 * expected
            patterns += 1
    print(
        "Exact ordered-prefix exchange checks on",
        patterns,
        "reset/target patterns of 7 events x 5040 orders.",
    )


if __name__ == "__main__":
    check()
    separator_test()
    rows = {}
    path = sys.argv[1] if len(sys.argv) > 1 else "events.csv"
    with open(path, newline="") as f:
        for v in csv.DictReader(f):
            if v["type"] == "earthquake":
                rows.setdefault(v["region"], []).append(
                    (v["time"], v["id"], float(v["mag"]))
                )
    for group, marks in rows.items():
        print(group)
        assert marks == sorted(marks)
        analyze(np.array([m for _, _, m in marks]))
