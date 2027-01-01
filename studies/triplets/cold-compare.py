"""Independent numerical replay of thermal pressure steps. Not interval certified.
Usage: uv run --python 3.12 --with mpmath python cold-compare.py <dir>
Input is ladder.json plus sweep.json from study files.
"""

from pathlib import Path
from functools import lru_cache
import json, sys
from itertools import product
from math import exp, log
import mpmath as m

R = Path(sys.argv[1])
data = json.loads((R / "ladder.json").read_text())
extra = [
    (5, [831723, 914005, 1060573]),
    (10, [873482, 987591, 1155292]),
    (10, [875671, 947958, 1082693]),
    (10, [951207, 1043668, 1191010]),
    (10, [996572, 1047662]),
    (10, [1093694, 1156968]),
    (10, [1171340, 1203472]),
    (3, [861536, 974094]),
    (6, [842449, 918635]),
    (6, [901600, 1002643]),
    (6, [927560, 987102]),
    (6, [1014564, 1089152]),
    (6, [1078492, 1117711]),
    (6, [1182503, 1230849]),
    (2, [879630, 1008157]),
    (2, [877064, 959425]),
    (2, [955582, 1060186]),
    (2, [997404, 1055330]),
    (2, [1096201, 1167900]),
    (2, [1171787, 1207912]),
]
ma = [
    410299402,
    432983170,
    494657440,
    582615028,
    686179679,
    798529220,
    915573739,
    1034802705,
    1154584696,
    1273787417,
    1391573687,
]
st = [(3 if i == 0 else 6, exp(-12.5 * y / 1e9)) for i, y in enumerate(ma)]
st.extend([(c, exp(-12.5 * y / 1e6)) for c, a in extra for y in a])


def base():
    q = data["base"] / 12500
    z = sum(
        k * a**112
        for k, a in [
            (1, 1.00060246),
            (1, 0.738),
            (4, 0.544),
            (5, 0.714),
            (3, 0.855),
            (3, 0.812),
        ]
    )
    g = exp(12.5 * 112 * 0.000002037)
    w = z - g - sum(c * x for c, x in st)
    print("budget", w)
    caps = [0.00055, 0.00066, 0.00058]
    var = [0.000282356, 0.000287229, 0.000309182]
    lines = []
    for i, c in enumerate(caps):
        k, x = st[i]
        mu = ma[i] / 1e9
        points = []
        for j in range(129):
            y = c * j / 128
            l1 = -log(x + y / k) / 12.5
            a = mu - 1e-9 - l1
            x2 = exp(-12.5 * (mu + var[i] / a)) if a > 0 else 0
            points.append((y, k * ((x + y / k) ** q - x**q), x2))
        lines.append(points)
    fees = {1: 0}
    for c, z0 in st[3:]:
        fees[c] = max(fees.get(c, 0), z0)
    bound = -1.0
    active = 0
    for i, j, k in product(range(128), repeat=3):
        block = [u[a : a + 2] for u, a in zip(lines, (i, j, k))]
        pairs = [(c, pp[0][2]) for (c, x), pp in zip(st, block)]
        free = w - sum(c * x for c, x in pairs)
        if free < sum(p[0][0] for p in block):
            continue
        active += 1
        floor = sum(c * x**q for c, x in pairs)
        f = fees.copy()
        for c, x in pairs:
            f[c] = max(f[c], x)
        for v in product(*block):
            r = max(0.0, free - sum(t[0] for t in v))
            cost = (
                floor
                + sum(t[1] for t in v)
                + max(c * ((x + r / c) ** q - x**q) for c, x in f.items())
            )
            if cost > bound:
                bound = cost
                seat = (i, j, k)
    print("valid small boxes, peak", active, bound, seat)
    return 2 * (bound + sum(c * x**q for c, x in st)) / g**q


m.mp.dps = 55
M = m.mpf
raw = {}
for f in ["sweep"]:
    raw.update(json.loads((R / (f + ".json")).read_text()))


@lru_cache(None)
def marks(n):
    row = raw[str(n)]
    cs = [m.cospi(2 * M(i) / n) for i in range(n)]
    out = []
    for i in range(22):
        k = n // 2 - i
        co = [cs[j * k % n] for j in range(n)]

        def val(field):
            t = row[field]
            return sum((M(t[min(j, n - j)]) + 11) * c for j, c in enumerate(co))

        assert val("G") > 0
        u = m.ceil((val("H") / val("G") + n * M("1.401482")) * 10**6) / 10**6
        if u * 10.5 <= 16:
            out.extend([u + n * M(".00000213")] * (1 + int(i > 0)))
    return sorted(out)


envelope = []


def spatial(b, n):
    if b <= 200:
        t = []
        for a, c, j in [
            (-78483121727706, 367601, "0.085988761"),
            (-78483100919518, 364832, "0.086207521"),
        ]:
            eps = (M(a) - M(c) / M(".22")) / 10**12 + 56 * M("1.401484037")
            t.append(m.exp(-b * eps) + M(j) ** (b / M("10.5")))
        u, v = t
        y = M(".99999999999")
        return max(
            (z / y) ** (M(n) / 56) + 3 * ((u - y - z) / (3 * y)) ** (M(n) / 56)
            for z in [M(0), (u + 3 * v) / 4 - y]
        )
    for top, j, s in envelope:
        if b <= top:
            assert n >= j
            return m.exp(s * n)
    raise ValueError((b, n))


rates = {}
b = M(data["base"]) / 1000
p = (M(base()) + spatial(2 * b, 112)) / 112
print("starting density", p)
for tt, n in data["plan"]:
    a = M(tt) / 1000
    x = n * p + 2 * spatial(b, n)
    s = x / 2 / (1 - x) ** 2
    w = [m.exp(-b * t) for t in marks(n)] if a <= 300 else []
    assert 3 * sum(w) <= s
    trials = w[1:]
    trials.append(s / 3 - sum(trials))
    p = (6 * sum(t ** (a / b) for t in trials) + spatial(2 * a, n)) / n
    rates[a] = p
    b = a
    k = len(envelope)
    if b == 100 * 2**k:
        print("pressure", int(b), m.nstr(p, 12))
    if b == 100 * 2**k and b < 12800:
        cap = m.exp(-M(37) * b / 100) / 10
        assert p < cap
        j = 276 * 2**k
        s = spatial(2 * b, j)
        u = m.expm1(j * cap + 2 * m.log1p(s))
        v = (
            M([-113854, -112597, -111969, -111655, -111498, -111419, -111379][k])
            / 10**6
        )
        assert m.log(u) / j < v
        envelope.append((4 * b, j, v))
scores = []
last = 2303
for l, h, t in data["windows"]:
    assert l == last + 1
    c = M(t) / 1000
    a = spatial(2 * c, l)
    x = h * rates[c] + 2 * spatial(c, l) + a / (1 - a)
    scores.append((m.exp(c * M(".392")) * x / 2 / (1 - x) ** 2, l, h))
    last = h
x = max((last + 1) * p, 8 * spatial(b, last + 1))
tail = 16 * x * m.exp(M(".392") * b)
print("worst window", max(scores), "tail", last + 1, m.nstr(tail, 14))
assert max(scores)[0] < 1 and tail < 1
