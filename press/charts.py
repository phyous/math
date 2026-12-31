"""Draw the figures directly from the archived tables, in PDF points."""

import math

from diagrams import (
    C,
    cream,
    data,
    figure,
    green,
    ink,
    light,
    line,
    muted,
    rust,
    text,
    tmp,
)


def label(c, s):
    text(c, 3, 145, s, 9, ink, 0, True)


def chain(c, points, col=green, width=1.6):
    p = c.beginPath()
    for i, (x, y) in enumerate(points):
        (p.lineTo if i else p.moveTo)(x, y)
    c.setStrokeColor(C(col))
    c.setLineWidth(width)
    c.drawPath(p)


def bars(c, names, values, cap, fmt, highlight=-1):
    for i, (n, x) in enumerate(zip(names, values)):
        y = 125 - (i + 0.5) * (120 / len(names))
        col = rust if i == highlight else green
        text(c, 4, y - 3, n, 9, ink, 0, True)
        line(c, 130, y, 365, y, cream, 10)
        line(c, 130, y, 130 + 235 * x / cap, y, col, 10)
        text(c, 442, y - 3, fmt(x), 9.2, col, 2, True)


def frame(c, xlabels, ylabels, lo, hi, bottom, top, xlabel, width=398, left=38):
    X = lambda x: left + width * (x - lo) / (hi - lo)
    Y = lambda v: 30 + 94 * (v - bottom) / (top - bottom)
    for t, k in ylabels:
        text(c, left - 6, Y(t) - 2.6, k, 8, muted, 2)
        line(c, left, Y(t), left + width, Y(t), muted if t == 0 else light, 0.6)
    for t, k in xlabels:
        text(c, X(t), 17, k, 8, muted, 1)
    text(c, left + width / 2, 3, xlabel, 8.5, ink, 1)
    return X, Y


def labels(a):
    return [(x, str(x)) for x in a]


def plot(k):
    c = figure(k, 157)
    c.setTitle("Research figure / " + k)
    if k == "paths":
        label(c, "Base-ten logarithm of the ratio of the Rule 1 count to the Rule 3 count")
        a = data("paths/giant.csv")
        vals = [
            (
                len(t["n"]) - 1,
                *[float(t["log10_ratio_" + z].strip("[]").split()[0]) for z in ["lower", "upper"]],
            )
            for t in a
        ]
        vals = [t for t in vals if 33 <= t[0] <= 38]
        low = math.floor(min(t[1] for t in vals) / 200) * 200
        high = math.ceil(max(t[2] for t in vals) / 200) * 200
        step = max(100, math.ceil((high - low) / 600) * 100)
        x, y = frame(
            c,
            labels(t[0] for t in vals),
            labels(range(int(low), int(high + 1), step)),
            vals[0][0] - 0.5,
            vals[-1][0] + 0.5,
            low,
            high,
            "Grid size exponent (powers of ten)",
            380,
            51,
        )
        line(c, x(vals[0][0] - 0.5), y(0), x(vals[-1][0] + 0.5), y(0), muted, 0.8)
        for j, a1, b1 in vals:
            col = green if a1 > 0 else rust if b1 < 0 else muted
            line(c, x(j), y(a1), x(j), y(b1), col, 3)
            for z in [a1, b1]:
                line(c, x(j) - 6, y(z), x(j) + 6, y(z), col, 1.2)
    c.save()


def all_figures():
    tmp.mkdir(exist_ok=True, parents=True)
    plot("paths")


if __name__ == "__main__":
    all_figures()
