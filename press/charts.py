"""Draw the figures directly from the archived tables, in PDF points."""

import math

from diagrams import (
    C,
    ball,
    billiards,
    cadence,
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
    if k == "flight":
        label(c, "Fraction inside the radial threshold")
        x, y = frame(
            c,
            labels(range(5)),
            [(s / 4, str(s * 25) + "%") for s in range(5)],
            0,
            4,
            0,
            1,
            "Scaled delay",
        )
        chain(c, [(x(i / 50), y(math.erfc(i / 100))) for i in range(201)])
        for row in data("flight/radial.csv"):
            if float(row["alpha"]) == 0.5 and float(row["T"]) == 1048576:
                ball(c, x(float(row["s_in_kappa_units"])), y(float(row["observed"])), 2.6, rust)
        line(c, 282, 147.5, 297, 147.5, green, 1.8)
        text(c, 302, 145, "Limit", 8.3)
        ball(c, 354, 147.5, 2.6, rust)
        text(c, 361, 145, "Simulation", 8.3)
    if k == "cavity":
        label(c, "Fraction of centers with a mixture below half the reference energy")
        a = data("cavity/holdout-summary.csv")
        rad = sorted({float(t["r"]) for t in a})
        x, y = frame(
            c,
            labels(rad),
            [(j / 4, str(j * 25) + "%") for j in range(5)],
            min(rad),
            max(rad),
            0,
            1,
            "Disk radius",
        )
        for i, g in enumerate(["close", "spread"]):
            pts = sorted(
                [
                    (x(float(t["r"])), y(int(t["under_half"]) / int(t["n"])))
                    for t in a
                    if t["group"] == g
                ]
            )
            color = [rust, green][i]
            chain(c, pts, color)
            for a1, b1 in pts:
                ball(c, a1, b1, 2.4, color)
            text(c, 320 + 64 * i, 145, ["Close", "Wide"][i], 8.6, color, 0, True)
    if k == "waves":
        label(c, "Smallest usable shell index")
        a = data("waves/optima.csv")
        x, y = frame(
            c,
            labels([1, 4, 8, 12, 16, 20]),
            [(j * 5000, str(j * 5000)) for j in range(5)],
            1,
            20,
            0,
            22000,
            "Harmonic cutoff L",
            385,
            47,
        )
        for t in a:
            p = x(int(t["L"]))
            q = y(int(t["n"]))
            line(c, p, y(0), p, q, light, 4)
            ball(c, p, q, 2.7, rust if int(t["L"]) == 4 else green)
        text(c, x(4), y(0) + 12, "81", 8.8, rust, 1, True)
    if k == "ring":
        label(c, "Sign-pattern frequency among primes with all six entries nonzero")
        a = data("ring/signs.csv")
        x, y = frame(
            c,
            labels([1, 8, 16, 24, 32, 40, 48, 56, 64]),
            [(j / 10, f"{j / 10:.1f}%") for j in range(14, 18)],
            1,
            64,
            1.4,
            1.7,
            "Sign pattern in lexicographic order (+ first)",
        )
        line(c, x(1), y(1.5625), x(64), y(1.5625), rust, 1.2)
        text(c, 440, 145, "Target   1/64", 8.3, rust, 2, True)
        for j, t in enumerate(a, 1):
            ball(c, x(j), y(100 * float(t["fraction_of_no_zeros"])), 2.1, green)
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
    if k == "cell":
        label(c, "Share of the model population within the strain tolerance")
        vals = [float(t["percent_lo"]) for t in data("cell/optimal.csv")[:5]]
        bars(
            c,
            [str(j) + " size" + ("s" if j > 1 else "") for j in range(1, 6)],
            vals,
            100,
            lambda v: f"{v:.2f}%",
            4,
        )
        c.setDash([2, 2])
        line(c, 341.5, 8, 341.5, 125, muted, 0.9)
        c.setDash()
        text(c, 341.5, 129, "90%", 8, muted, 1, True)
    if k == "roman":
        label(c, "Tracks in the original motion review")
        a = data("roman/data/motion.csv")
        b = [t for t in a if not t["identifier"]]
        vals = [
            len(a),
            len(b),
            sum(int(t["passes"]) > 0 for t in b),
            sum(int(t["passes"]) == 3 for t in b),
            sum(t["strict"] == "True" for t in b),
        ]
        bars(
            c,
            ["Reviewed", "Unmatched", "At least one test", "All three tests", "Two extra checks"],
            vals,
            max(vals),
            str,
            4,
        )
    if k == "echo":
        a = data("echo/steer.csv")
        for i, angle in enumerate(["center", "0", "45"]):
            r = next(t for t in a if t["angle"] == angle)
            x = 25 + 151 * i
            text(c, x + 49, 143, ["Centers", "Vertical", "Diagonal"][i], 9.4, ink, 1, True)
            vals = [float(v) for v in r["corner_16x16_row_major"].split(";")]
            if len(vals) == 1 and None in r:
                vals += list(map(float, r[None]))
            assert len(vals) == 256
            peak = max(map(abs, vals))
            for j, val in enumerate(vals):
                f = abs(val) / peak
                t = C(green if val > 0 else rust)
                c.setFillColorRGB(*[1 - f * (1 - d) for d in t.rgb()])
                c.rect(x + 6.5 * (j % 16), 24 + 6.5 * (15 - j // 16), 6.4, 6.4, fill=1, stroke=0)
            text(c, x + 49, 7, f"Rank {int(r['rank']):,}", 8.8, ink, 1)
    if k == "sky":
        label(c, "Optimal accuracy in the single-shell experiment")
        a = data("sky/accuracy.csv")[0]
        for j, (key, title, cap) in enumerate(
            [("aligned", "Known orientation", 8), ("blind_lo", "Hidden orientation", 0.04)]
        ):
            left = 26 + j * 224
            v = 100 * float(a[key]) - 50
            text(c, left, 111, title, 9, ink, 0, True)
            text(c, left, 79, f"{50 + v:.4f}%", 17, green if j == 0 else rust, 0, True)
            line(c, left, 55, left + 172, 55, light, 2)
            ball(c, left + 172 * v / cap, 55, 4.1, green if j == 0 else rust)
            text(c, left, 38, "50% (chance)", 8, muted)
            text(c, left + 172, 38, str(50 + cap) + "%", 8, muted, 2)
        line(c, 224, 23, 224, 132)
        text(c, 224, 5, "Horizontal scales differ between panels", 8.5, muted, 1)
    if k == "spin":
        label(c, "First denominator hit in the centered model")
        a = [t for t in data("spin/center.csv") if t["parallel"] == "0"]
        n = len(a)
        assert n == 9588
        vals = [sum(int(t["first"]) == j for t in a) for j in [0, 2, -1]]
        assert vals == [9585, 2, 1], vals
        for i, (key, m, title) in enumerate(
            zip(
                ["p", "p + 2", "No hit"],
                vals,
                ["First possible term", "Delayed by two terms", "Through order 2p - 1"],
            )
        ):
            if i:
                line(c, 150 * i, 18, 150 * i, 128)
            center = 75 + i * 150
            text(c, center, 108, key, 11, muted, 1, True)
            text(c, center, 65, f"{m:,}", 23, [green, rust, ink][i], 1, True)
            text(c, center, 43, title, 8.9, ink, 1)
            text(
                c, center, 23, ["Includes 17 and 53", "1,009 and 36,269", "5,351"][i], 8.2, muted, 1
            )
    c.save()


def all_figures():
    from photon_figure import photon
    from sign_figure import signplot

    tmp.mkdir(exist_ok=True, parents=True)
    cadence()
    billiards()
    photon()
    signplot()
    for k in ["flight", "cavity", "waves", "ring", "paths", "cell", "roman", "echo", "sky", "spin"]:
        plot(k)


if __name__ == "__main__":
    all_figures()
