"""Data diagrams for the subsequent studies. Drawn in the 720 by 330 cover frame."""

from html import escape
from math import log, log2, log10

white = "#fff7de"
dash = 'stroke-dasharray="6 6"'


def draw(k, p, q, elem, point, glint, path, oval):
    def label(x, y, t, c=white, size=21, anchor="middle", bold=False):
        weight = "bold" if bold else "normal"
        elem(
            f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{c}" font-weight="{weight}" font-family="Helvetica,Arial,sans-serif" text-anchor="{anchor}">{escape(str(t))}</text>'
        )

    def box(x, y, w, h, col, alpha=1, r=0):
        assert w >= 0 and h >= 0
        elem(
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" opacity="{alpha:.3f}" fill="{col}"/>'
        )

    def rule(y, l=80, r=660):
        path([(l, y), (r, y)], white, 1, 0.3)

    def horizontal(rows, title, denom=1):
        label(360, 43, title, white, 23)
        step = 227 / len(rows)
        for i, (name, num, display) in enumerate(rows):
            y = 68 + (i + 0.5) * step
            label(163, y + 7, name, white, 21, "end")
            box(183, y - 12, 386, 24, white, 0.1, 5)
            box(183, y - 12, 386 * num / denom, 24, p if i == 0 else q, 0.87, 5)
            label(677, y + 8, display, white, 23, "end", True)

    if k == "shrink":
        horizontal(
            [(f"Rank {i}", 3 / i, f"{300 / i:.0f}%") for i in (3, 4, 6, 12)],
            "Guaranteed fraction in large tables",
        )
    elif k == "radii":
        samples = [
            (0.25, 7.986),
            (0.5, 4.9691),
            (0.7, 3.91197),
            (0.9, 3.21532),
            (0.95, 3.05673),
            (1, 2.82452),
        ]

        def sx(a):
            return 79 + (a - 0.25) * 778

        def sy(a):
            return 260 - (a - 2) * 35.6

        for a in (2, 4, 6, 8):
            rule(sy(a), 75, 664)
            label(57, sy(a) + 7, a, white, 19, "end")
        for a in (0.25, 0.5, 0.7, 0.9, 1):
            label(sx(a), 284, f"{a:.2f}", white, 18)
        label(369, 315, "Lighter mass / heavier mass", white, 20)
        path([(sx(x), sy(y)) for x, y in samples], p, 3.6)
        path([(sx(0.25), sy(2.82452)), (sx(1), sy(2.82452))], q, 3, 1, dash)
        for x, y in samples:
            glint(sx(x), sy(y), 5, p)
        label(300, 66, "One stable branch", p, 22, "start", True)
        label(96, 221, "Any branch", q, 20, "start", True)
        label(62, 25, "Radius / gravitational length", white, 18, "start")
        label(sx(0.7) - 1, sy(3.912) - 20, "3.912", white, 19)
        label(sx(0.7), sy(2.82452) + 24, "2.825", q, 18)
    elif k == "remainder":
        label(360, 36, "Scaled coefficients of the logarithm", white, 22)
        rule(149, 61, 668)
        label(49, 156, "0")
        for i, (num, t) in enumerate(
            [
                (-0.03108733, "−0.03109"),
                (0.00953212, "+0.00953"),
                (0.02425694, "+0.02426"),
            ]
        ):
            x = 159 + i * 201
            top = 149 - num * 3060
            col = q if num > 0 else p
            box(x - 48, min(top, 149), 96, abs(top - 149), col, 0.31, 3)
            path([(x - 48, top), (x + 48, top)], col, 4)
            label(x, top + (-12 if num > 0 else 26), t, col, 22, "middle", True)
            label(x, 307, f"Order {32 + i}", white, 21)
    elif k == "starts":
        label(70, 29, "Experiment scale for n = 4,096", white, 20, "start")
        x0 = 108

        def xx(u):
            return x0 + 22 * u

        def yy(v):
            return 254 - 16.35 * log2(v)

        for value, name in [(1, "n"), (12, "12 n"), (256, "256 n"), (4096, "4,096 n")]:
            rule(yy(value), x0, 636)
            label(96, yy(value) + 7, name, white, 18, "end")
        path([(xx(12), 60), (xx(12), 254)], white, 1, 0.4, dash)
        for i, name in [(0, "1"), (6, "64"), (12, "n"), (18, "64 n"), (24, "n²")]:
            label(xx(i), 281, name, white, 18)
        label(365, 315, "Maximum starting population", white, 20)
        pts = []
        for j in range(121):
            b = 2 ** (12 - j / 10)
            pts.append((xx(j / 10), yy(12 * b / log2(1 + b))))
        path(pts, p, 4)
        path([(xx(12), yy(12)), (xx(24), yy(12))], q, 3.5, 1, dash)
        path(
            [
                (xx(12 + j / 10), yy(max(1, 12 / log2(1 + 2 ** (j / 10)))))
                for j in range(121)
            ],
            p,
            4,
        )
        glint(xx(12), yy(12), 5, q)
        label(543, 177, "Threshold", q, 21, "middle", True)
        label(253, 217, "Exact totals", p, 20, "middle", True)
        path([(315, 217), (377, 217), (419, 227)], p, 1.4)
    elif k == "tradewelfare":
        label(360, 37, "Guaranteed gains from trade", white, 23)
        y = lambda share: 260 - 795 * (share - 0.75)
        for level in (1, 0.9, 0.8, 0.75):
            rule(y(level), 100, 668)
            label(87, y(level) + 7, f"{100 * level:.0f}%", white, 18, "end")
        x = lambda n: 111 + 269 * log(n) / log(10)
        points = []
        d = 0
        for n in range(1, 101):
            if n > 1:
                d += 1 / n
            points.append((x(n), y(1 - d / (1 + 4 * d))))
        path(points, p, 3.5)
        path([(100, 260), (668, 260)], q, 2, 1, dash)
        for n in (1, 2, 5, 10, 100):
            px, py = points[n - 1]
            glint(px, py, 4.9, p)
            label(px, 285, n, white, 18)
        label(400, 315, "Equally likely buyer types", white, 20)
        label(241, 171, "83.33%", p, 20)
        label(592, 228, "76.41%", p, 20)
        label(519, 91, "Equal seller probabilities", white, 19)
    elif k == "thaw":
        label(360, 44, "Estimated growth per million years", white, 22)
        mid = 355
        path([(mid, 70), (mid, 251)], white, 2, 0.8)
        for i, (end, t) in enumerate([(-0.72566, "−0.726"), (0.380013, "+0.380")]):
            x = mid + end * 295
            c = [p, q][i]
            y = 113 + 99 * i
            rule(y, 115, 596)
            path([(mid, y), (x, y)], c, 6)
            glint(x, y, 7, c)
            label((x + mid) / 2, y - 23, ["5 intervals", "25 intervals"][i], white, 19)
            label(
                x + (-16 if not i else 16),
                y + 8,
                t,
                c,
                22,
                "end" if not i else "start",
                True,
            )
        label(mid, 281, "0", white, 23, "middle", True)
        label(mid, 310, "Long-run exponent", white, 18)
    elif k == "quadratures":
        label(92, 32, "Extra entropy required (nats)", white, 21, "start")
        for a in (0, 0.25, 0.50, 0.75):
            rule(252 - a * 257, 93, 654)
            label(78, 259 - a * 257, f"{a:g}", white, 18, "end")

        def pt(d):
            return 93 + 1110 * (d - 0.125), 252 - 257 * log(
                d + 1 / (4 * d)
            ) if d < 0.5 else 252

        path([pt(0.125 + j / 400) for j in range(201)], p, 3.7)
        for x in (0.125, 0.25, 0.375, 0.5, 0.625):
            u, v = pt(x)
            glint(u, v, 5, q)
            label(u, 280, x, white, 18)
        label(377, 314, "Smaller diagonal variance", white, 20)
        label(431, 154, "0.223 nats at 0.25", q, 20)
        path([(237, 189), (272, 147), (330, 147)], q, 1.4)
    elif k == "tolman":
        label(82, 32, "Equimolar radius minus radius of tension", white, 21, "start")
        for a in (-0.3, 0, 0.3):
            rule(157 - 255 * a, 83, 646)
            label(68, 163 - 255 * a, f"{a:g}", white, 19, "end")
        rows = (
            (
                q,
                (
                    0.36770968,
                    0.34525950,
                    0.33437054,
                    0.32900068,
                    0.32633327,
                    0.32500380,
                ),
                "+0.324",
            ),
            (
                white,
                (
                    -0.00107685,
                    -0.0006339,
                    -0.00032989,
                    -0.00016673,
                    -0.00008363,
                    -0.00004191,
                ),
                "0",
            ),
            (
                p,
                (
                    -0.28354163,
                    -0.30307212,
                    -0.31322884,
                    -0.31841497,
                    -0.32103633,
                    -0.3223543,
                ),
                "−0.324",
            ),
        )
        for c, row, limit in rows:
            data = [(88 + j * 89, 157 - 255 * v) for j, v in enumerate(row)]
            path(data, c, 3.2)
            for u, v in data:
                point(u, v, 4.8, c)
            label(622, data[-1][1] + 7, limit, c, 21, "middle", True)
        for i in range(6):
            label(88 + i * 89, 279, 50 * 2**i, white, 18)
        label(622, 279, "Limit", white, 18)
        label(351, 312, "Radius parameter (model units)", white, 20)
    elif k == "stepwise":
        label(94, 33, "Change in refused work", white, 21, "start")
        rounds = [1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 24]
        changes = [12410, 7898, 5025, 3189, 2039, 1293, 829, 522, 211, 91, 18, 0]
        for a in (0, 4000, 8000, 12000):
            rule(250 - a * 0.016, 102, 667)
            label(90, 257 - a * 0.016, f"{a:,}", white, 18, "end")
        data = [
            (105 + 24 * (i - 1), 250 - a * 0.016)
            for i, a in zip(rounds, changes, strict=True)
        ]
        path(data, p, 3.3)
        for j, (x, y) in enumerate(data):
            point(x, y, 4.7, q if j == 7 else p)
        for v in [1, 4, 8, 12, 16, 20, 24]:
            label(105 + 24 * (v - 1), 278, v, white, 18)
        label(382, 313, "Offer round", white, 20)
        label(470, 94, "522 units after 8 rounds", q, 21)
        path([(273, 228), (298, 115), (335, 88)], q, 1.6)
    elif k == "randombases":
        label(98, 31, "Settings in units of d / ln(d)", white, 21, "start")

        def ordinate(m):
            return 242 - 185 * log(m / 0.15) / log(60 / 0.15)

        for a in (0.2, 1, 5, 25, 50):
            y = ordinate(a)
            rule(y, 97, 663)
            label(81, y + 6, f"{a:g}", white, 18, "end")
        pairs = [
            (1.1, 50.091644),
            (1.25, 15.977233),
            (1.5, 6.578563),
            (2, 2.678347),
            (3, 1.094417),
            (5, 0.456097),
            (10, 0.170201),
        ]

        def abscissa(r):
            return 99 + 560 * log(r / 1.1) / log(10 / 1.1)

        def coord(z):
            cost = z - 1 - log(z)
            return abscissa(z / cost), ordinate(cost)

        path(
            [
                coord(1.702011 + (55.100808 - 1.702011) * ((500 - i) / 500) ** 2)
                for i in range(501)
            ],
            p,
            3.6,
        )
        for r, cost in pairs:
            point(abscissa(r), ordinate(cost), 4.9, q)
            if r != 1.25:
                label(abscissa(r), 274, f"{r:g}", white, 18)
        label(369, 310, "Visibility / projective threshold (log scales)", white, 20)
        label(456, 80, "At twice threshold", white, 19)
        label(456, 107, "2.678 × d / ln(d)", q, 21)
        path([(266, 142), (314, 95), (354, 95)], q, 1.5)
    elif k == "burnin":
        horizontal(
            [
                (f"{dim:,} axes", pct, f"{pct:.1f}%")
                for dim, pct in (
                    (64, 3.2413),
                    (128, 6.5707),
                    (256, 12.3681),
                    (512, 23.7488),
                    (1024, 42.2783),
                )
            ],
            "Distance lower bound after five steps",
            100,
        )
    elif k == "seismic":
        label(360, 42, "Events passing both thresholds, out of 80", white, 23)
        for i, (name, hits) in enumerate(
            (
                ("Earlier only", 66.016667),
                ("Shuffled", 66.61754),
                ("Including target", 78.75),
                ("Shuffled", 79.319712),
            )
        ):
            y = 91 + i * 52 + (10 if i >= 2 else 0)
            c = p if i < 2 else q
            label(195, y + 7, name, white, 20, "end")
            box(214, y - 12, 380, 24, white, 0.1, 3)
            box(214, y - 12, 380 * hits / 80, 24, c, 0.91 if i % 2 == 0 else 0.56, 3)
            label(672, y + 7, f"{hits:.1f}", white, 22, "end", True)
        path([(594, 67), (594, 280)], white, 1.5, 0.85)
        label(214, 305, "0", white, 17)
        label(594, 305, "80", white, 17)
    elif k == "tomo":
        label(360, 40, "Upper bound on the copy exponent", white, 23)
        for x, tag, col in [(174, "Earlier results", p), (405, "New bound", q)]:
            box(x - 12, 61, 16, 16, col, 1, 3)
            label(x + 16, 76, tag, white, 19, "start")
        for j, (name, a, b) in enumerate(
            [
                ("0.25", 1.98145, 1.64287),
                ("0.50", 2.48145, 2.28574),
                ("0.75", 2.95949, 2.92861),
            ]
        ):
            y = 108 + 61 * j
            label(100, y + 17, name, white, 21, "end", True)
            for offset, value, c in [(0, a, p), (25, b, q)]:
                box(130, y - 10 + offset, 442 * value / 3, 18, c, 0.94, 4)
                label(661, y + 6 + offset, f"{value:.3f}", white, 18, "end")
        label(
            360, 305, "Rank scales as dimension to the power shown at left", white, 18
        )
    elif k == "eshelby":
        label(360, 39, "Upper rigidity boundary for an aligned load", white, 23)

        def ax(r):
            return 105 + 181 * log10(r * 10)

        def ay(s):
            return 57 + 510 * (1 - s)

        rows = [
            (0.1, 0.998752),
            (0.2, 0.995025),
            (0.5, 0.969697),
            (1, 0.888889),
            (2, 0.673593),
            (5, 0.756455),
            (10, 0.880738),
            (100, 0.993829),
        ]
        for v in (1, 0.9, 0.8, 0.7):
            rule(ay(v), 90, 666)
            label(76, ay(v) + 6, f"{v:.1f}", white, 17, "end")
        path([(ax(r), ay(u)) for r, u in rows], q, 2.8)
        for r, u in rows:
            point(ax(r), ay(u), 5.4, p if r == 2 else q)
            label(ax(r), 264, f"{r:g}", white, 18)
        label(303, 224, "0.674", p, 20, "end", True)
        label(363, 306, "Axial / transverse spread (log scale)", white, 19)
    elif k == "workload":
        label(360, 43, "Five visits needed, only four fit", white, 24)
        for i in range(4):
            x = 64 + 151 * i
            box(x, 77, 139, 143, white, 0.08, 9)
            for j in range(2):
                cx = x + 36 + 67 * j
                point(cx, 120, 13, p if j == 0 else q)
                label(cx, 173, f"{0.98 * (2 * i + j):.2f}", white, 20)
            path([(x + 37, 198), (x + 103, 198)], q, 2.2)
        label(360, 256, "Possible start times in pairs", white, 20)
        label(
            360, 291, "Each visit lasts 1. Adjacent starts are 0.98 apart.", white, 18
        )
    elif k == "ballots":
        label(360, 39, "Allowed balance in seat prices", white, 23)
        for y in [0, 1, 5, 10]:
            level = 252 - y * 16
            path(
                [(69, level), (680, level)],
                white,
                1.8,
                0.64 if y == 1 else 0.2,
                dash if y == 1 else "",
            )
            label(54, level + 6, y, white, 17, "end")
        for i, (seats, value) in enumerate(
            [(2, 9 / 8), (3, 2), (5, 3), (9, 5), (15, 8), (21, 11)]
        ):
            x = 119 + 102 * i
            y = 252 - 16 * value
            box(x - 26, y, 52, 252 - y, q if i == 0 else p, 0.92, 4)
            label(x, y - 11, str(value), white, 21, "middle", True)
            label(x, 281, seats, white, 20)
        label(373, 312, "Seats on the committee", white, 19)
    elif k == "oracle":
        for i, (text, col) in enumerate([("Signal bound", p), ("Noise bound", q)]):
            x = 148 + 259 * i
            box(x, 26, 26, 14, col, 0.95, 3)
            label(x + 38, 41, text, white, 21, "start")
        for level in (0, 0.25, 0.50):
            y = 252 - 320 * level
            rule(y, 82, 660)
            label(70, y + 7, f"{level:.2f}", white, 19, "end")
        for i, c in enumerate((0.6, 0.75, 0.9)):
            x = 181 + 191 * i
            for j, value in enumerate(
                (min(2 * c - 1, 2 - 2 * c), (2 * c - 1) * (3 - 5**0.5) / 2)
            ):
                u = x + 45 * (2 * j - 1)
                y = 252 - 320 * value
                box(u - 32, y, 64, 252 - y, p if j == 0 else q, 0.91, 3)
                label(
                    u,
                    y - 8,
                    f"{value:.2f}" if j == 0 else f"{value:.3f}",
                    white,
                    19,
                    "middle",
                    True,
                )
            label(x, 278, f"{c:.2f}", white, 21)
        label(371, 310, "Retuning coefficient", white, 20)
    elif k == "forecast":
        label(360, 40, "Chance of a third bin, lower bound", white, 23)
        for a in (0, 5, 10, 15):
            h = 254 - 1200 * a / 100
            rule(h, 77, 666)
            label(63, h + 6, f"{a}%", white, 18, "end")
        for i, v in enumerate(
            (
                68 / 495,
                134 / 969,
                8212 / 58905,
                116104 / 814385,
                134864 / 929445,
                147488 / 1005641,
                143568064 / 973206315,
                6845459584 / 46261908225,
            )
        ):
            x = 113 + 73 * i
            box(x - 23, 254 - 1200 * v, 46, 1200 * v, q if i in [0, 7] else p, 0.85, 4)
            label(x, 280, 2 ** (i + 3) + 4, white, 18)
            if i in (0, 7):
                label(x, 246, f"{100 * v:.2f}", white, 16, "middle", True)
        label(368, 312, "Total items", white, 19)
    elif k == "lotterygap":
        label(360, 39, "Revenue bounds for two goods", white, 24)

        def conv(v):
            return 60 + 600 * (v - 0.8770) / 0.0004

        for i, (labelname, v, sign) in enumerate(
            (
                ("Deterministic example", 0.877036169553, 1),
                ("Any deterministic auction", 0.877275457177, -1),
                ("Randomized example", 0.877345221673, 1),
            )
        ):
            y = 88 + i * 75
            col = q if i == 2 else p
            a = conv(v)
            label(59, y - 5, labelname, white, 19, "start")
            label(
                659,
                y - 5,
                ("≥ " if sign == 1 else "≤ ")
                + ("0.877036169", "0.877275458", "0.877345221")[i],
                white,
                19,
                "end",
                True,
            )
            path([(59, y + 14), (661, y + 14)], white, 2, 0.22)
            end = 659 if sign == 1 else 61
            path([(a, y + 14), (end, y + 14)], col, 6, 0.94)
            path([(a, y + 5), (a, y + 23)], white, 3, 0.98)
            path(
                [(end - sign * 10, y + 7), (end, y + 14), (end - sign * 10, y + 21)],
                col,
                4,
                0.94,
            )
        for v in (0.8770, 0.8771, 0.8772, 0.8773, 0.8774):
            label(conv(v), 300, f"{v:.4f}", white, 18)
    elif k == "delay":
        rows = (
            (0.004273904376586, 9.99765035811e-5),
            (0.001048972266793, 1.344257249935e-5),
            (0.0002596164935784, 2.103528676426e-6),
            (6.44930203725e-5, 3.520307782856e-7),
            (1.605435019521e-5, 6.059389880426e-8),
            (4.001704127463e-6, 1.05579677169e-8),
            (9.983518415648e-7, 1.850353879995e-9),
        )

        def height(err):
            return 66 + (-2 - log10(err)) * 26.5

        for y, name in ((2, "10⁻²"), (4, "10⁻⁴"), (6, "10⁻⁶"), (8, "10⁻⁸")):
            h = height(10 ** (-y))
            rule(h, 92, 648)
            label(75, h + 6, name, white, 19, "end")
        for j, (name, col) in enumerate((("Three readings", q), ("Four readings", p))):
            x = 96 + j * 270
            path([(x, 34), (x + 41, 34)], col, 4, 1)
            label(x + 56, 41, name, white, 21, "start")
            pts = [(96 + 91 * i, height(row[j])) for i, row in enumerate(rows)]
            path(pts, col, 3, 0.97)
            for x, y in pts:
                point(x, y, 5, col)
        for i in range(7):
            label(96 + 91 * i, 277, f"1/{2 ** (5 + i)}", white, 18)
        label(367, 310, "Energy step", white, 20)
    elif k == "thermostat":
        years = [2020, 2040, 2050, 2060, 2066, 2070, 2080, 2090, 2100]
        rows = [
            [0.2752, 1.0362, 1.5489, 2.067, 2.4029, 2.6771, 3.3508, 4.0802, 4.8095],
            [1.156, 1.3202, 1.428, 1.5402, 1.5933, 1.6238, 1.6826, 1.6964, 1.6694],
        ]
        for a in [0, 1, 2, 3, 4, 5]:
            y = 274 - 41.5 * a
            path(
                [(85, y), (658, y)],
                white,
                2 if a == 2 else 1,
                0.78 if a == 2 else 0.21,
                dash if a == 2 else "",
            )
            label(71, y + 6, str(a) + " K", white, 17, "end")
        for i, (col, title) in enumerate(
            [(p, "Minimum, CO₂ varies"), (q, "Maximum, CO₂ fixed")]
        ):
            x = 85 + 295 * i
            path([(x, 31), (x + 32, 31)], col, 4, 1)
            label(x + 40, 38, title, white, 20, "start")
            pts = [
                (87 + 7.1 * (t - 2020), 274 - 41.5 * y)
                for t, y in zip(years, rows[i], strict=True)
            ]
            path(pts, col, 3, 0.95)
            for a, b in pts:
                point(a, b, 5, col)
        for i in range(5):
            label(87 + 142 * i, 304, 2020 + 20 * i, white, 19)
    elif k == "icarotation":
        label(360, 36, "Excess over the asymptotic formula", white, 23)
        for a in [0, 2, 4, 6]:
            rule(252 - a * 31, 83, 665)
            label(67, 258 - a * 31, str(a) + "%", white, 18, "end")
        for i, (count, val) in enumerate(
            [(10, 5.1298), (21, 1.2253), (56, 0.36), (100, 0.1995)]
        ):
            x = 157 + 144 * i
            box(x - 37, 252 - 31 * val, 74, 31 * val, p if i < 3 else q, 0.94, 3)
            label(x, 240 - 31 * val, f"{val:.2f}%", white, 21, "middle", True)
            label(x, 279, count, white, 19)
        label(367, 312, "Number of sources", white, 20)
    elif k == "lessons":
        y0 = 258
        b = 12
        for r in [0, 4, 8, 12, 16]:
            rule(y0 - r * b, 94, 652)
            label(80, y0 - r * b + 6, f"{r}%", white, 18, "end")
        for j, (n, values, col) in enumerate(
            [
                (8, [13.9896076796, 8.1779668208, 7.0363342796, 6.5847372113], p),
                (12, [12.7078719309, 6.8792498297, 5.8376621251, 5.224196792], q),
            ]
        ):
            x = 109 + 264 * j
            path([(x, 31), (x + 38, 31)], col, 4, 1)
            label(x + 52, 38, f"{n} visible votes", white, 21, "start")
            pts = [(110 + 166 * i, y0 - y * b) for i, y in enumerate(values)]
            path(pts, col, 3, 1)
            for x, y in pts:
                point(x, y, 5, col)
            label(
                635,
                pts[-1][1] + (19 if j else -4),
                f"{values[-1]:.2f}%",
                col,
                18,
                "middle",
                True,
            )
        for i in range(4):
            label(110 + 166 * i, 282, i, white, 18)
        label(360, 311, "Rounds of combining judgments", white, 19)
    elif k == "sheargap":
        caps = [14.85, 15, 16, 17, 20, 22, 23, 29, 45, 100]
        vals = [
            42.768,
            37.639,
            28.656,
            25.317,
            20.924,
            19.463,
            18.921,
            16.890,
            14.866,
            13.361,
        ]
        label(358, 34, "Lower limit on angular mass at each radius", white, 22)

        def mg(a):
            return 248 - (a - 10) * 5.4

        for y in [15, 25, 35, 45]:
            rule(mg(y), 75, 678)
            label(60, mg(y) + 6, y, white, 17, "end")
        path([(74, mg(12.3768)), (680, mg(12.3768))], q, 1.5, 0.88, dash)
        label(81, mg(12.3768) - 9, "Limit   12.38", q, 18, "start", True)
        for i, (x, y) in enumerate(zip(caps, vals, strict=True)):
            u = 96 + i * 62
            point(u, mg(y), 6.7, q if x in (15, 29) else p)
            if x in (15, 29):
                label(u + 15, mg(y) - 10, f"{y:.2f}", white, 19, "start", True)
            label(u, 270, x, white, 17)
        label(372, 307, "Inner radius of shear coverage in stellar radii", white, 20)
    elif k == "unlinked":
        label(360, 40, "Squared weights of the same response", white, 24)
        for y, name, a, b in [(117, "Fit A", 256, 17), (203, "Fit B", 1, 272)]:
            label(104, y + 7, name, white, 23, "end", True)
            box(128, y - 14, a * 1.92, 28, p)
            box(128 + a * 1.92, y - 14, b * 1.92, 28, q)
            label(128, y - 26, "1" if a == 256 else "1/256", white, 21, "start")
            label(652, y - 26, "17/256" if b == 17 else "17/16", white, 21, "end")
        for i, word in enumerate(["First predictor", "Second predictor"]):
            x = 140 + 233 * i
            box(x, 270, 23, 21, p if i == 0 else q, 1, 3)
            label(x + 35, 288, word, white, 21, "start")
    elif k == "irrigation":

        def coords(x, y):
            return (54 + x * 0.65, 282 - y * 0.65)

        def snake(x, y, h, count):
            run = [coords(x, y)]
            step = h / 8
            for i in range(count):
                tip = x + (count - 1) * h if i % 2 == 0 else x
                row = y + i * h
                signed = step if i % 2 == 0 else -step
                if i + 1 == count:
                    run.append(coords(tip, row))
                else:
                    run.extend(
                        [
                            coords(tip - signed, row),
                            coords(tip, row + step),
                            coords(tip, row + h - step),
                            coords(tip - signed, row + h),
                        ]
                    )
            return run

        u = snake(0, 0, 128, 3)
        v = snake(504, 256, 8, 17)
        path([u[0], v[-1]], white, 1.8, 0.62, dash)
        path(u + [v[0]], p, 4.2)
        path(v, p, 2.4)
        for x, y in [u[0], v[-1]]:
            point(x, y, 6, q)
        label(52, 312, "Source", white, 19, "start")
        label(56, 55, "Length along the network", white, 22, "start")
        label(56, 91, "6.875", p, 31, "start", True)
        label(456, 221, "Direct distance", white, 21)
        label(456, 263, "1.444", q, 31, "middle", True)
    elif k == "pairing":
        horizontal(
            [
                ("3,963", 0.519602, "0.520"),
                ("15,123", 0.448939, "0.449"),
                ("59,043", 0.296778, "0.297"),
                ("131,763", 0.178182, "0.178"),
            ],
            "Markets and maximum error in percentage points",
            0.55,
        )
    elif k == "curvature":
        d = (17 - 5 * 6**0.5) / 144
        b = (2095 * 6**0.5 - 5106) / 216
        peak = d / (2 * b)

        def sx(u):
            return 113 + 541 * u / 0.32

        def sy(z):
            return 169 - 39200 * z

        def value(u):
            return (d - b * u) * u

        for y in [-0.002, -0.001, 0, 0.001, 0.002]:
            rule(sy(y), 113, 656)
            label(
                98,
                sy(y) + 6,
                (f"{y:.3f}".replace("-", "−") if y else "0"),
                white,
                18,
                "end",
            )
        for u in [0, 0.08, 0.16, 0.24, 0.32]:
            label(sx(u), 277, f"{u:.2f}", white, 18)
        label(71, 33, "Scaled speed gain", white, 20, "start")
        label(390, 311, "Diffusivity / flow strength", white, 20)
        path([(sx(0), sy(0)), (sx(0.32), sy(0))], white, 2, 0.75)
        path([(sx(peak), sy(value(peak))), (sx(peak), sy(0))], p, 2, 0.75, dash)
        path([(sx(i / 1000), sy(value(i / 1000))) for i in range(321)], p, 4)
        for u in [peak, 2 * peak]:
            glint(sx(u), sy(value(u)), 6, q)
        label(sx(peak), sy(value(peak)) - 15, "Peak   0.13880", q, 20, "middle", True)
        label(sx(2 * peak) - 12, sy(0) + 26, "Return   0.27759", q, 20, "end", True)
    elif k == "bridge":
        midpoints = [
            (4, 0.4081),
            (10, 0.5197),
            (40, 0.6499),
            (200, 0.7330),
            (1000, 0.7718),
            (5000, 0.7873),
        ]

        def sx(n):
            return 102 + log(n / 4) / log(1250) * 542

        def sy(u):
            return 249 - (u - 0.4) * 435

        label(49, 35, "Mean midpoint depth / diffusion scale", white, 21, "start")
        for y in (0.4, 0.5, 0.6, 0.7, 0.8):
            rule(sy(y), 90, 667)
            label(75, sy(y) + 6, f"{y:.1f}", white, 18, "end")
        limit = 0.7978845608
        path([(90, sy(limit)), (667, sy(limit))], q, 2.8, 1, dash)
        label(666, sy(limit) - 13, "Limit   0.798", q, 20, "end", True)
        for n, t in midpoints:
            label(sx(n), 278, f"{n:,}", white, 19)
            glint(sx(n), sy(t), 6.4, p)
        label(372, 314, "Flight count at return, log scale", white, 20)
    elif k == "canopy":

        def sx(n):
            return 85 + (n - 2) * 77

        def sy(x):
            return 262 - 13.6 * x

        for v in (2, 6, 10, 14):
            rule(sy(v), 75, 653)
            label(59, sy(v) + 6, v, white, 19, "end")
        path([(sx(2), sy(2)), (sx(9), sy(16))], q, 3.4)
        path([(sx(2), sy(2)), (sx(9), sy(9))], white, 2, 0.85, dash)
        costs = [2, 3, 5, 5, 7, 7, 9, 9]
        path([(sx(n), sy(x)) for n, x in enumerate(costs, 2)], p, 4)
        for n, x in enumerate(costs, 2):
            glint(sx(n), sy(x), 4.4, p)
            label(sx(n), 281, n, white, 19)
        label(69, 32, "Network cost", white, 20, "start")
        label(514, 44, "Direct links", q, 21, "end", True)
        label(650, sy(16) + 7, 16, q, 20, "start")
        label(650, sy(9) + 7, 9, p, 20, "start")
        label(535, 181, "With a hub", p, 21, "start", True)
        label(352, 314, "Sites requested", white, 20)
        path([(413, 237), (487, 237)], white, 2, 0.8, dash)
        label(502, 243, "Optimum", white, 19, "start")
    elif k == "pauligain":
        data = [
            (4, 2.838410, 2.838410, 1.284783),
            (8, 6.227883, 6.204599, 2.109089),
            (16, 12.696289, 10.892033, 3.667707),
            (32, 25.493133, 18.592083, 6.239515),
        ]

        def sx(i):
            return 96 + 115 * i

        def sy(v):
            return 245 - 7.64 * v

        label(54, 32, "Fidelity loss per unit error", white, 20, "start")
        for v in [0, 5, 10, 15, 20, 25]:
            rule(sy(v), 82, 466)
            label(65, sy(v) + 6, v, white, 19, "end")
        for j, color, name in [
            (1, white, "Linear"),
            (2, q, "Cubic upper"),
            (3, p, "Mixture lower"),
        ]:
            path(
                [(sx(i), sy(v[j])) for i, v in enumerate(data)],
                color,
                3.4,
                1,
                dash if j == 1 else "",
            )
            for i, v in enumerate(data):
                point(sx(i), sy(v[j]), 5.5, color)
            label(
                476,
                sy(data[-1][j]) + 6,
                f"{name}   {data[-1][j]:.2f}",
                color,
                20,
                "start",
                True,
            )
        for i, (v, *_) in enumerate(data):
            label(sx(i), 274, v, white, 20)
        label(276, 310, "Gate dimension", white, 20)
    elif k == "current":
        samples = [
            (10, 6.706450408),
            (12, 38.75821073),
            (16, 1651.565694),
            (20, 75113.63584),
            (24, 3520451.437),
            (32, 8.193879474e9),
        ]

        def sx(t):
            return 114 + 23.5 * (t - 10)

        def sy(v):
            return 252 - 19.7 * log10(v)

        label(43, 33, "Noise / proposed ceiling", white, 21, "start")
        for v, name in [(1, "1×"), (1e3, "1,000×"), (1e6, "1M×"), (1e9, "1B×")]:
            rule(sy(v), 107, 667)
            label(94, sy(v) + 6, name, white, 19, "end")
        path([(sx(t), sy(v)) for t, v in samples], p, 3.5)
        for t, v in samples:
            label(sx(t), 280, t, white, 19)
            glint(sx(t), sy(v), 5.4, p)
        label(sx(20) - 10, sy(75113.63584) - 17, "75,114×", q, 21, "end", True)
        label(sx(32) - 14, sy(8.193879474e9) - 11, "8.19 billion×", q, 21, "end", True)
        label(373, 315, "Energy scale", white, 20)
    elif k == "fusion":
        D = [3, 6, 12, 24, 48, 96]

        def sx(i):
            return 111 + 106 * i

        def sy(v):
            return 248 - 343 * v

        label(53, 32, "Three-level success probability", white, 20, "start")
        for v in [0, 0.1, 0.2, 0.3, 0.4, 0.5]:
            rule(sy(v), 94, 666)
            label(80, sy(v) + 6, f"{v:.0%}", white, 19, "end")
        path([(94, sy(0.5)), (666, sy(0.5))], q, 3, 1, dash)
        label(659, sy(0.5) - 12, "Ceiling 50%", q, 20, "end", True)
        data = [(sx(i), sy((d - 1) * (d - 2) / (2 * d * d))) for i, d in enumerate(D)]
        path(data, p, 3.4)
        for i, (x, y) in enumerate(data):
            glint(x, y, 5.2, p)
            label(x, 276, D[i], white, 19)
        label(637, sy(0.484484) + 33, "48.45%", p, 20, "end", True)
        label(373, 313, "Input dimension, log scale", white, 20)
    elif k == "subsidy":

        def sx(x):
            return 105 + 550 * x

        def sy(v):
            return 247 - 1390 * v

        label(54, 33, "Expected shortfall in welfare", white, 20, "start")
        for v in [0, 0.04, 0.08, 0.12]:
            rule(sy(v), 93, 665)
            label(80, sy(v) + 6, f"{v:.2f}", white, 19, "end")
        shape = [
            (sx(z), sy(z * (1 - z) * min(z, 1 - z)))
            for z in [j / 140 for j in range(141)]
        ]
        path(shape, p, 3.6)
        for z in (0, 0.25, 0.5, 0.75, 1):
            glint(sx(z), sy(z * (1 - z) * min(z, 1 - z)), 5.5, p)
            label(sx(z), 275, f"{z:.0%}", white, 19)
        label(400, 61, "Peak 0.125", q, 21, "start", True)
        label(375, 311, "Chance a bidder values service at 3", white, 20)
    elif k == "reciprocal":
        data = [
            (10, 14),
            (21, 25),
            (29, 33),
            (36, 40),
            (40, 44),
            (43, 47),
            (45, 46),
            (43, 47),
            (40, 44),
            (35, 39),
            (28, 32),
            (19, 25),
            (8, 14),
        ]

        def sy(v):
            return 249 - 3.85 * v

        label(49, 32, "Growth rate in millionths per time unit", white, 20, "start")
        for v in range(0, 51, 10):
            rule(sy(v), 85, 665)
            label(73, sy(v) + 6, v, white, 19, "end")
        for j, (lo, hi) in enumerate(data):
            x = 104 + 45.2 * j
            c = q if j == 6 else p
            path([(x, sy(lo)), (x, sy(hi))], c, 4)
            for v in (lo, hi):
                path([(x - 8, sy(v)), (x + 8, sy(v))], c, 3)
            label(x, 277, j + 1, white, 19)
        label(375, 124, "45 to 46", q, 20, "middle", True)
        label(375, 314, "Axial wave number", white, 20)
    elif k == "kasner":
        label(50, 29, "Limiting gain by derivative order", white, 21, "start")
        for v, txt in [
            (-5, "1/32"),
            (0, "1"),
            (5, "32"),
            (10, "1,024"),
            (15, "32,768"),
        ]:
            y = 205 - 10 * v
            rule(y, 103, 555)
            label(93, y + 7, txt, white, 19, "end")
        for order, rate, c in [(6, 3, p), (7, 1, q), (8, -1, white)]:
            pts = [(115 + 85 * i, 205 - 10 * rate * i) for i in range(6)]
            path(pts, c, 4)
            for x, y in pts:
                box(x - 4, y - 4, 8, 8, c, 1, 4)
            label(563, pts[-1][1] + 7, f"Order {order}", c, 22, "start", True)
        for i in range(6):
            label(115 + 85 * i, 283, 14 * i, white, 19)
        label(328, 315, "Halvings of time remaining", white, 20)
    elif k == "clockband":
        label(55, 32, "Maximum probability", white, 21, "start")
        for y in range(0, 101, 25):
            yy = 248 - 1.89 * y
            rule(yy, 107, 665)
            label(94, yy + 6, f"{y}%", white, 18, "end")
        for i, (row, num) in enumerate(
            zip(
                ["0.10", "0.25", "0.50", "0.75", "1.00"],
                [0.099726534, 0.245783041, 0.467791059, 0.649105423, 0.783368789],
            )
        ):
            x = 163 + 111 * i
            box(x - 35, 248 - 189 * num, 70, 189 * num, q if i == 4 else p, 0.9, 4)
            label(x, 238 - 189 * num, f"{num * 100:.1f}%", white, 19)
            label(x, 275, row, white, 20)
        label(390, 314, "Scaled bandwidth   BL / (2π)", white, 20)
    elif k == "rebound":
        label(75, 45, "Power", white, 20)
        for j, s in enumerate(["0.1", "0.01", "0.001", "Limit"]):
            label(210 + 137 * j, 45, s, white, 22)
        for i, (beta, row) in enumerate(
            [
                ("2/3", (1.910376, 1.9991, 1.999991, 2)),
                ("1", (0.78007, 0.07998, 0.008, 0)),
                ("6/5", (1.754362, 1.9975, 1.999975, 2)),
                ("4/3", (1.130943, 0.11993, 0.012, 0)),
            ]
        ):
            y = 91 + 59 * i
            label(75, y + 8, beta, white, 24, "middle", True)
            for j, v in enumerate(row):
                x = 210 + 137 * j
                c = p if i % 2 == 0 else q
                box(x - 61, y - 24, 122, 48, c, 0.1 + v * 0.125, 5)
                box(x - 61, y + 21, 61 * v, 3, c)
                label(
                    x,
                    y + 7,
                    str(v) if j == 3 else f"{v:.3f}",
                    white,
                    23,
                    "middle",
                    j == 3,
                )
    elif k == "orbitphase":
        for j, n in enumerate([32, 64, 128]):
            label(298 + 149 * j, 46, f"{n} modes", white, 20, "middle", True)
        rows = [
            ("Golden angle", (0.864774, 0.855894, 0.859332)),
            ("Tuned grid step", (0.861337, 0.862149, 0.859787)),
            ("Binary reversal", (0.831409, 0.827543, 0.825555)),
            ("Shuffled grid", (0.862945, 0.822079, 0.692199)),
            ("Random angles", (0.354160, 0.188731, 0.041663)),
        ]
        for i, (name, vals) in enumerate(rows):
            y = 83 + 48 * i
            label(205, y + 8, name, white, 21, "end")
            for j, v in enumerate(vals):
                x = 298 + 149 * j
                winner = v == max(row[1][j] for row in rows)
                c = q if winner else p
                box(x - 62, y - 19, 124, 39, c, 0.1 + v * 0.2, 5)
                box(x - 62, y + 17, 124 * v, 3, c)
                label(x, y + 7, f"{v:.3f}", white, 21, "middle", winner)
    elif k == "fibers":
        label(57, 34, "Angle between the fibers", white, 22, "start")
        for v in (0, 2, 4, 6):
            y = 242 - 29 * v
            rule(y, 85, 651)
            label(72, y + 6, f"{v}°", white, 19, "end")
        for values, title, col, dy in [
            ([5.660, 5.551, 5.517, 5.507], "With stretch", q, 34),
            ([0.577, 0.287, 0.143, 0.072], "Direct", p, -25),
        ]:
            pts = [(122 + i * 158, 242 - 29 * v) for i, v in enumerate(values)]
            path(pts, col, 4)
            for x, y in pts:
                box(x - 5, y - 5, 10, 10, col, 1, 5)
            label(354, pts[1][1] + dy, title, col, 22, "middle", True)
        for i, v in enumerate(["13.7%", "6.0%", "2.8%", "1.4%"]):
            label(122 + i * 158, 273, v, white, 20)
        label(357, 314, "Fluid excursion ceiling", white, 21)
    elif k == "multisite":
        for x, c, t in (
            (47, p, "Free"),
            (176, q, "Time + sites fixed"),
            (422, white, "Poses also fixed"),
        ):
            box(x, 22, 17, 17, c, 0.86, 3)
            label(x + 27, 38, t, c, 20, "start")
        for n in range(1, 5):
            x = 117 + 162 * (n - 1)
            for dx, y, c in ((-42, n - 1, p), (0, 4 * n, q), (42, 8 * n, white)):
                if y:
                    box(x + dx - 14, 254 - y * 5.68, 28, y * 5.68, c, 0.83, 3)
                label(x + dx, 244 - y * 5.68, y, c, 20, "middle", True)
            label(x, 289, f"{n} site" + ("s" if n > 1 else ""), white, 21)
        rule(255, 46, 678)
    elif k == "crease":
        data = [
            (128, 5.8992127016612994e-05),
            (1024, 7.498588747497558e-06),
            (8192, 9.453972278481017e-07),
            (65536, 1.1868872079023583e-07),
            (524288, 1.4868522906785426e-08),
        ]

        def xx(n):
            return 117 + log2(n / 128) * 42.7

        def yy(v):
            return 58 - 48 * log10(v * 1e4)

        label(42, 31, "Hidden integrated jump / π", white, 21, "start")
        for i, t in enumerate(["10⁻⁴", "10⁻⁵", "10⁻⁶", "10⁻⁷", "10⁻⁸"]):
            rule(58 + 48 * i, 99, 665)
            label(85, 65 + 48 * i, t, white, 19, "end")
        path([(xx(n), yy(v)) for n, v in data], p, 3)
        for n, v in data:
            glint(xx(n), yy(v), 6.4, q)
            label(xx(n), 282, f"{n:,}", white, 19)
        label(380, 315, "Sampled columns, logarithmic scales", white, 19)
    elif k == "planar":
        from math import cos, hypot, pi, sin

        def ratio(w):
            theta = pi / 2048
            return (
                sum(
                    hypot(w * cos((j + 0.5) * theta), sin((j + 0.5) * theta))
                    for j in range(1024)
                )
                * theta
                - pi * w / 4
            )

        def xx(w):
            return 97 + 223 * w

        def yy(f):
            return 58 + 809 * (1 - f)

        label(56, 30, "Leading excess relative to cylinder", white, 21, "start")
        for y in [0.8, 0.85, 0.9, 0.95, 1.0]:
            rule(yy(y), 88, 668)
            label(76, yy(y) + 5, f"{y:.2f}", white, 18, "end")
        for i in range(6):
            w = i / 2
            label(xx(w), 279, f"{w:g}", white, 19)
        path([(xx(i / 80), yy(ratio(i / 80))) for i in range(201)], p, 3.3)
        glint(xx(1), yy(pi / 4), 6.5, q)
        path([(xx(1), yy(pi / 4) - 10), (xx(1), yy(0.87))], q, 2, 0.8, dash)
        label(xx(1), yy(0.87) - 12, "Semicircle   0.785", q, 20, "middle", True)
        label(375, 312, "Rim width / half the gap", white, 20)
    elif k == "disjoint":

        def xx(t):
            return 92 + 70 * (t - 24)

        def yy(n):
            return 250 - 5.95 * (n - 96)

        label(86, 30, "Pairs available", p, 21, "start", True)
        label(330, 30, "Pairs required", q, 21, "start", True)
        for n in range(96, 129, 8):
            rule(yy(n), 79, 670)
            label(67, yy(n) + 6, n, white, 19, "end")
        path([(xx(28), yy(112)), (xx(28), yy(96))], white, 1.7, 0.65, dash)
        for t in (24, 26, 28, 29, 30, 32):
            label(xx(t), 279, t, white, 20)
        for color, vals in [
            (q, [4 * t for t in (24, 26, 28, 29, 30, 32)]),
            (p, [84 + t for t in (24, 26, 28, 29, 30, 32)]),
        ]:
            points = [(xx(t), yy(m)) for t, m in zip((24, 26, 28, 29, 30, 32), vals)]
            path(points, color, 3.1)
            for x, y in points:
                glint(x, y, 5.2, color)
        glint(xx(28), yy(112), 7, white)
        label(xx(28) - 10, yy(112) - 24, "112 pairs", white, 19, "end", True)
        label(375, 313, "Requested deliveries", white, 20)
    elif k == "belt":

        def xx(i):
            return 92 + 70 * i

        def yy(v):
            return 255 - 229 * (v - 0.7)

        for x, c, t in (
            (72, p, "Four radii"),
            (285, q, "16 bins"),
            (478, white, "Full response"),
        ):
            path([(x, 27), (x + 27, 27)], c, 3, 1, dash if c == white else "")
            label(x + 37, 34, t, c, 20, "start", True)
        for n in (0.75, 1, 1.25, 1.5):
            rule(yy(n), 80, 670)
            label(69, yy(n) + 6, f"{n:.2f}", white, 19, "end")
        path([(82, yy(1)), (670, yy(1))], white, 1.8, 0.75, dash)
        for color, vals in [
            (
                q,
                [
                    0.7372,
                    1.3854,
                    1.3030,
                    1.0608,
                    1.0208,
                    1.0818,
                    1.1743,
                    1.2489,
                    0.7752,
                ],
            ),
            (p, [1, 1.4377, 1.3177, 1.0558, 1.0125, 1.0393, 1.1141, 1.2352, 1]),
        ]:
            points = [(xx(i), yy(v)) for i, v in enumerate(vals)]
            path(points, color, 2.7)
            for x, y in points:
                glint(x, y, 4.5, color)
        for i in range(9):
            label(xx(i), 280, f"{1.5 + 0.25 * i:.2f}", white, 18)
        label(375, 313, "Shell radius (astronomical units)", white, 20)
    elif k == "green":

        def xx(i):
            return 91 + 110 * i

        def yy(n):
            return 251 - 187 * n

        for x, c, t in [
            (59, q, "Sphere (+1)"),
            (267, p, "Flat"),
            (404, white, "Hyperbolic (−0.7)"),
        ]:
            box(x, 18, 16, 16, c, 0.95, 3)
            label(x + 26, 34, t, c, 20, "start")
        for i in range(5):
            rule(yy(i / 4), 79, 665)
            label(68, yy(i / 4) + 6, f"{25 * i}%", white, 18, "end")
        for color, vals in [
            (q, [0.162333, 0.809325, 1, 1, 1, 1]),
            (p, [0.04987, 0.223851, 0.448929, 0.65068, 0.797383, 0.890286]),
            (white, [0.011905, 0.051248, 0.105812, 0.165557, 0.225123, 0.282098]),
        ]:
            pts = [(xx(i), yy(t)) for i, t in enumerate(vals)]
            path(pts, color, 3.2)
            for x, y in pts:
                glint(x, y, 5, color)
        for i in range(6):
            label(xx(i), 279, f"{(i + 1) / 2:g}", white, 19)
        label(358, 312, "Reference radius", white, 20)
    elif k == "turning":

        def yy(n):
            return 249 - (n - 4.9) * 194

        def xx(z):
            return 91 + 1650 * z

        label(72, 32, "Upper bound", q, 20, "start", True)
        label(345, 32, "Achievable lower bound", p, 20, "start", True)
        for v in (5, 5.2, 5.4, 5.6, 5.8):
            rule(yy(v), 78, 668)
            label(64, yy(v) + 6, f"{v:.1f}", white, 18, "end")
        top = 5.875185818
        path([(xx(0), yy(top)), (xx(1 / 3), yy(top))], q, 3, 1, dash)
        vals = [
            (0.0001, 5.8751856),
            (0.04, 5.86747965),
            (0.08, 5.84195365),
            (0.12, 5.79438692),
            (0.16, 5.72008822),
            (0.2, 5.61409136),
            (0.24, 5.47150247),
            (0.28, 5.28802884),
            (0.32, 5.06068541),
            (1 / 3, 4.97492991),
        ]
        points = [(xx(z), yy(v)) for z, v in vals]
        path(points, p, 3.2)
        for x, y in points:
            glint(x, y, 4.7, p)
        for i in range(6):
            label(
                xx(i / 15),
                278,
                ["0", "1/15", "2/15", "1/5", "4/15", "1/3"][i],
                white,
                19,
            )
        label(360, 312, "Plateau fraction", white, 20)
    elif k == "partners":

        def xx(i):
            return 130 + 161 * i

        def yy(n):
            return 246 - 183 * n

        for x, c, t in [(50, p, "Two bodies"), (254, q, "Three"), (476, white, "Four")]:
            box(x, 18, 16, 16, c, 0.9, 3)
            label(x + 26, 33, t, c, 20, "start")
        for a, tag in [(0, 0), (1 / 3, "1/3"), (2 / 3, "2/3"), (1, 1)]:
            rule(yy(a), 89, 662)
            label(73, yy(a) + 6, tag, white, 19, "end")
        for color, m in [(p, 3), (q, 1), (white, 0)]:
            pts = [(xx(i), yy(m * (i + 1) / 12)) for i in range(4)]
            path(pts, color, 3.4)
            for x, y in pts:
                glint(x, y, 5.5, color)
        for i, a in enumerate(["1/12", "1/6", "1/4", "1/3"]):
            label(xx(i), 280, a, white, 20)
        label(370, 313, "Squeezing parameter γ", white, 20)
    elif k == "loss":

        def yy(v):
            return 237 - 57 * (v - 1)

        for c, x, t in [
            (p, 58, "One bundle"),
            (q, 266, "Cap bound"),
            (white, 457, "Separate sales"),
        ]:
            box(x, 15, 17, 17, c, 1, 3)
            label(x + 26, 31, t, c, 20, "start")
        for y in range(1, 5):
            rule(yy(y), 82, 652)
            label(62, yy(y) + 6, str(y) + "×", white, 19, "end")
        for color, vals in [
            (q, [1.125, 1.47744261, 1.99015013, 2.59142533, 3.23816586, 3.90799270]),
            (p, [1.125, 1.34895833, 1.62540309, 2.00558908, 2.44944762, 2.94319585]),
            (white, [1] * 6),
        ]:
            pts = [(90 + i * 111, yy(v)) for i, v in enumerate(vals)]
            path(pts, color, 3.6)
            for x, y in pts:
                glint(x, y, 5, color)
        for i in range(6):
            label(90 + i * 111, 276, str(2 ** (i + 1)), white, 20)
        label(367, 312, "Number of items", white, 20)
    elif k == "chords":
        for x, c, t in [(88, p, "Density error"), (356, q, "Angular signal / 2π")]:
            box(x, 14, 18, 18, c, 1, 3)
            label(x + 29, 31, t, c, 20, "start")

        def ylog(a):
            return 50 - 17.1 * log10(a)

        for e, s in [
            (0, "1"),
            (-2, "10⁻²"),
            (-4, "10⁻⁴"),
            (-6, "10⁻⁶"),
            (-8, "10⁻⁸"),
            (-10, "10⁻¹⁰"),
            (-12, "10⁻¹²"),
        ]:
            rule(ylog(10**e), 96, 663)
            label(81, ylog(10**e) + 6, s, white, 18, "end")
        vals = [
            0.08871219342,
            0.06368353558,
            0.0453567214,
            0.03218523238,
            0.02279807987,
            0.01613464914,
            0.01141384957,
            0.008072551571,
            0.005708771226,
            0.004036928321,
            0.00285461627,
        ]
        obs = [
            0.0001293271512,
            2.796411251e-5,
            5.962024573e-6,
            1.262213878e-6,
            2.662839293e-7,
            5.60780309e-8,
            1.179935131e-8,
            2.481602171e-9,
            5.21807674e-10,
            1.09708652e-10,
            2.30646754e-11,
        ]
        for color, v in [(p, vals), (q, obs)]:
            pts = [(111 + 53.5 * i, ylog(a)) for i, a in enumerate(v)]
            path(pts, color, 3.5)
            for x, y in pts:
                glint(x, y, 5, color)
        for i, t in enumerate(["2⁻⁴", "2⁻⁶", "2⁻⁸", "2⁻¹⁰", "2⁻¹²", "2⁻¹⁴"]):
            label(111 + i * 107, 283, t, white, 20)
        label(381, 315, "Shell scale", white, 20)
    elif k == "widths":

        def xrad(r):
            return 102 + 36 * (r - 1)

        def yrad(r):
            return 254 - 189 / r

        for s, t in [(0, "0"), (0.25, "¼"), (0.5, "½"), (0.75, "¾"), (1, "1")]:
            rule(254 - 189 * s, 91, 660)
            label(74, 260 - 189 * s, t, white, 19, "end")
        label(360, 33, "Relative ceiling on symplectic width", white, 21)
        path([(xrad(1 + i / 16), yrad(1 + i / 16)) for i in range(241)], p, 4)
        for r, t in [(1, "1"), (2, "½"), (4, "¼"), (8, "⅛"), (16, "1/16")]:
            glint(xrad(r), yrad(r), 6, q)
            label(xrad(r) + 17, yrad(r) - 10, t, q, 21, "start", True)
            label(xrad(r), 283, str(r) + "×", white, 18)
        label(373, 315, "Target distance relative to a reference radius", white, 19)
    elif k == "mixing":
        for i, (name, vv) in enumerate(
            [
                ("Total variation", 282),
                ("Power 1.25", 329),
                ("Power 1.5", 387),
                ("Power 2", 512),
                ("Power 3", 764),
                ("Power 5", 1269),
            ]
        ):
            cy = 32 + i * 44
            cc = q if not i else p
            label(162, cy + 7, name, white, 19, "end")
            box(181, cy - 10, 438 * vv / 1269, 20, cc, 1, 3)
            label(192 + 438 * vv / 1269, cy + 7, f"{vv:,}", cc, 20, "start", True)
        label(362, 310, "Time to fall below 0.1", white, 20)
    elif k == "induction":

        def xx(n):
            return 91 + (n - 5) * 550 / 95

        def yy(n):
            return 248 - n * 190 / 70

        for m in (0, 20, 40, 60):
            rule(yy(m), 86, 652)
            label(72, yy(m) + 6, str(m), white, 18, "end")
        v = [
            (5, 2.244),
            (6, 2.764),
            (8, 3.839),
            (10, 4.954),
            (12, 6.102),
            (16, 8.477),
            (20, 10.939),
            (25, 14.117),
            (32, 18.718),
            (40, 24.155),
            (50, 31.172),
            (64, 41.332),
            (80, 53.338),
            (100, 68.832),
        ]
        path([(xx(n), yy(m)) for n, m in v], p, 4)
        label(88, 30, "Sufficient magnetic diffusivity", white, 20, "start")
        for n, m in v:
            if n in (5, 10, 25, 50, 80, 100):
                glint(xx(n), yy(m), 5, q)
            if n in (10, 50, 100):
                label(
                    xx(n) - 9 if n > 10 else xx(n) + 16,
                    yy(m) - 19,
                    f"{m:.3f}",
                    q,
                    20,
                    "end" if n > 10 else "start",
                    True,
                )
        for n in (5, 25, 50, 75, 100):
            label(xx(n), 278, str(n), white, 19)
        label(352, 314, "Eighth root of the period mean", white, 21)
    elif k == "barriers":
        for i in range(11):
            path([(85 + i * 55, 44), (85 + i * 55, 264)], white, 1, 0.24)
        for j in range(3):
            yy = 44 + 110 * j
            path([(85, yy), (635, yy)], white, 1, 0.24)
            for i in range(11):
                xx = 85 + 55 * i
                point(xx, yy, 12.1, p, 0.19)
                oval(xx, yy, 12.1, 12.1, p, 0, 2)
                point(xx, yy, 3.1, q)
        for x in [305, 415]:
            path([(x, 286), (x, 302)], q, 2)
        path([(305, 294), (415, 294)], q, 2)
        label(438, 301, "One turn", q, 20, "start", True)
    elif k == "motions":
        from math import cos

        for i in range(5):
            yy = 251 - i * 46
            rule(yy, 90, 650)
            label(76, yy + 6, f"{i * 25}%", white, 17, "end")
            label(92 + 139 * i, 279, f"{i / 4:g}", white, 19)
        for color, name, x in [(p, "First plane", 130), (q, "Second plane", 374)]:
            box(x, 17, 17, 17, color, 0.96, 3)
            label(x + 26, 33, name, color, 21, "start", True)
        for col in (p, q):
            path(
                [
                    (
                        92 + 556 * t / 100,
                        251
                        - 184
                        * (
                            cos(1.42 * t / 100) ** 2
                            if col == p
                            else 1 - cos(1.42 * t / 100) ** 2
                        ),
                    )
                    for t in range(101)
                ],
                col,
                4,
            )
        label(367, 313, "Time", white, 20)
    elif k == "defect":
        data = [
            0.87160046563,
            0.95066357325,
            0.98119964567,
            0.99255660598,
            0.99688275257,
            0.99862041081,
            0.99936183853,
            0.99969553335,
        ]
        other = [
            0.87558996875,
            0.95181639542,
            0.98150195470,
            0.99263337470,
            0.99690204709,
            0.99862524379,
            0.99936304770,
            0.99969583574,
        ]

        def ydefect(a):
            return 66 + (1 - a) * 1280

        for a in (1, 0.95, 0.9, 0.85):
            yy = ydefect(a)
            rule(yy, 87, 652)
            label(74, yy + 6, f"{a:.2f}", white, 18, "end")
        for x0, c, txt in [(95, p, "Simulated shear"), (378, q, "First correction")]:
            label(x0 + 30, 33, txt, c, 20, "start", True)
            glint(x0 + 9, 25, 6, c)
        for i in range(8):
            label(91 + i * 79, 284, f"{10 * 2**i:,}", white, 17)
        for seq, c in ((data, p), (other, q)):
            pts = [(91 + i * 79, ydefect(val)) for i, val in enumerate(seq)]
            path(pts, c, 4 if c == p else 2, 1, "" if c == p else dash)
            for x, y in pts:
                glint(x, y, 6 if c == p else 2.7, c)
        label(370, 314, "Carrier frequency", white, 19)
    elif k == "threeprice":
        xs = [
            1.8158,
            1.8155782692290876,
            1.815405,
            1.815378547000142534,
            1.814633,
            1.8145806374,
        ]
        names = ["Xu", "Bebel", "luce442", "Coverston", "Awasthi", "This work"]

        def xtime(v):
            return 180 + (v - 1.8145) * 315 / 0.0014

        for v in (1.8145, 1.8152, 1.8159):
            xx = xtime(v)
            path([(xx, 14), (xx, 252)], white, 1, 0.26)
            label(xx, 276, f"{v:.4f}", white, 17)
        for i, (xv, name) in enumerate(zip(xs, names, strict=True)):
            y = 31 + 41 * i
            cc = p if i == 5 else q
            label(150, y + 7, name, p if i == 5 else white, 21, "end", i == 5)
            path([(180, y), (xtime(xv), y)], cc, 4, 0.65)
            glint(xtime(xv), y, 7, cc)
            label(
                680,
                y + 7,
                str(round(xv, 10)),
                p if i == 5 else white,
                21,
                "end",
                i == 5,
            )
        label(360, 315, "Time exponent · lower is better", white, 20)
    elif k == "duplex":
        from math import acos, pi, sin

        def orbitloss(e, h):
            a = acos((1 - h) / (1 - e * h))
            return 100 * (a - e * sin(a)) / pi

        def xorb(h):
            return 81 + 457 * h / 0.16

        def yorb(v):
            return 250 - 11.1 * v

        for vv in (0, 5, 10, 15, 20):
            rule(yorb(vv), 81, 538)
            label(67, yorb(vv) + 6, f"{vv}%", white, 18, "end")
        for tt in (0, 4, 8, 12, 16):
            label(xorb(tt / 100), 278, f"{tt}%", white, 18)
        for e, col in ((0, p), (0.6, q), (0.9, white)):
            path(
                [(xorb(j / 1000), yorb(orbitloss(e, j / 1000))) for j in range(161)],
                col,
                3,
            )
            for hh in (0.01, 0.04, 0.09, 0.16):
                glint(xorb(hh), yorb(orbitloss(e, hh)), 4, col)
            label(
                554,
                yorb(orbitloss(e, 0.16)) + 6,
                "Circle" if not e else f"e = {e:.1f}",
                col,
                21,
                "start",
                True,
            )
        label(328, 312, "Cutoff as a fraction of drift speed", white, 20)
    elif k == "crossing":
        for i, (name, col) in enumerate((("Direction known", p), ("Unknown", q))):
            x = 156 + 266 * i
            box(x, 19, 22, 16, col, 1, 2)
            label(x + 34, 34, name, col, 21, "start", True)
        for j, (key, v) in enumerate(
            (("Intact", 2), ("1 missing", 3), ("1 wrong", 4), ("Both", 5))
        ):
            y = 78 + 61 * j
            label(160, y + 6, key, white, 21, "end")
            for offset, m, colour in ((-12, v, p), (12, v + 2, q)):
                box(181, y + offset - 9, m * 62, 18, colour, 1, 3)
                label(194 + m * 62, y + offset + 7, m, colour, 20, "start", True)
        label(360, 317, "Minimum number of axes", white, 20)
    elif k == "noisy":

        def ny(v):
            return 256 - 11.0 * v

        def nx(x):
            return 85 + 584 * x / 0.95

        for level in (0, 5, 10, 15, 20):
            rule(ny(level), 85, 670)
            label(66, ny(level) + 6, level, white, 18, "end")
        for tick in (0, 0.2, 0.4, 0.6, 0.8, 0.95):
            label(nx(tick), 281, f"{tick:g}", white, 18)
        label(368, 315, "Energy input / dissipation threshold", white, 20)
        path([(nx(i / 400), ny(1 / (1 - i / 400))) for i in range(381)], p, 3)
        for j in range(20):
            v = j / 20
            glint(nx(v), ny(1 + 0.99 * v / (1.001 - v)), 5, q)
        path([(118, 68), (149, 68)], p, 3)
        label(165, 75, "Upper bound", p, 21, "start", True)
        glint(133, 106, 5, q)
        label(165, 113, "Energy cycle", q, 21, "start", True)
    elif k == "sparserows":
        values = (
            1.0516168,
            4742.2404885,
            4637.8923458,
            4457.7107205,
            4519.5426092,
            3604.48574,
            2723.679933,
        )
        for val in [0, 1000, 2000, 3000, 4000, 5000]:
            xp = 122 + 0.089 * val
            path([(xp, 14), (xp, 253)], white, 1, 0.25)
            label(xp, 279, format(val, ","), white, 17)
        for ix, (name, val) in enumerate(
            zip(("Root", "F1a", "F1b", "F2a", "F2b", "F3a", "F4b"), values, strict=True)
        ):
            row_y = 32 + 34 * ix
            shade = p if ix == 0 else q
            label(92, row_y + 6, name, shade, 21, "end", True)
            path([(122, row_y), (122 + 0.089 * val, row_y)], shade, 4)
            glint(122 + 0.089 * val, row_y, 6, shade)
            label(
                679,
                row_y + 6,
                "1.05" if not ix else f"{val:,.1f}",
                white,
                20,
                "end",
                True,
            )
        label(350, 315, "Unused exponent budget · millionths", white, 19)
    elif k == "matroid":
        label(
            35, 36, "Share of hindsight value in basis points", white, 22, "start", True
        )

        def xp(v):
            return 193 + 99 * v

        for j, (name, val) in enumerate(
            [
                ("Projection", 10000 / 17970),
                ("skudo492", 10000 / 2938.677692),
                ("Adaptive", 10000 / 2445),
            ]
        ):
            y = 84 + 66 * j
            col = p if j == 1 else q if j == 2 else white
            x = xp(val)
            label(165, y + 7, name, white, 21, "end")
            rule(y, 193, 645)
            path([(193, y), (x, y)], col, 5, 0.83)
            glint(x, y, 9, col)
            label(x + 16, y - 9, f"{val:.4f}", col, 22, "start", True)
        for j in range(5):
            x = xp(j)
            path([(x, 251), (x, 264)], white, 1.6, 0.7)
            label(x, 294, str(j), white, 19)
        path([(193, 253), (645, 253)], white, 1.3, 0.6)
    elif k == "incidence":

        def coeff(n, late):
            d = 10 + (n + 1) ** 2
            if late:
                z = max(1 / 3, 1 - 2 * (5 * n - 1) / ((2 * n - 1) * n))
                dc = (
                    0.5
                    + (2 * n - 1) * n * (1 - z) ** 2 / 12
                    + (n - 1) / 8
                    + z * (5 * n - 1) / 3
                )
                return 1600 * (n**4 + 2) * (dc + 1 / 120) / d**3
            h = 2 * n + 1
            z = max(0, 1 - 6 * h / (2 * d - 3 * h))
            return (
                1600
                * (n * n + 2) ** 2
                * ((2 * d - 3 * h) * (1 - z) ** 2 / 12 + (z + 1 / 6) * h)
                / d**3
            )

        def xinc(n):
            return 85 + 61 * (log2(n) - 1)

        def yinc(v):
            return 249 - 1.45 * v

        for v in (0, 40, 80, 120):
            rule(yinc(v), 85, 634)
            label(67, yinc(v) + 6, str(v), white, 18, "end")
        for n in [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]:
            label(xinc(n), 275, f"{n:,}", white, 17)
        for ref, cc, start, txt in [
            (False, q, 109, "Theorem 1"),
            (True, p, 385, "Refined bound"),
        ]:
            path([(xinc(n), yinc(coeff(n, ref))) for n in range(2, 1025)], cc, 3)
            for n in [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]:
                glint(xinc(n), yinc(coeff(n, ref)), 4, cc)
            path([(start, 23), (start + 32, 23)], cc, 4)
            label(start + 46, 30, txt, cc, 21, "start", True)
        label(359, 310, "Rows in a square table", white, 20)
    elif k == "abcflow":
        eq = [
            0.00255155724,
            0.00062814865,
            0.00015644568,
            0.00003907471,
            0.00000976639,
            0.00000244145,
            0.00000061035,
            0.00000015259,
        ]
        ne = [
            0.55368792088,
            0.54460488342,
            0.54239717101,
            0.54184904180,
            0.54171224480,
            0.54167806022,
            0.54166951499,
            0.54166737874,
        ]
        for x, c, t in ((117, p, "Equal strengths"), (377, q, "Unequal strengths")):
            glint(x, 24, 5, c)
            label(x + 15, 31, t, c, 21, "start", True)
        for i, s in enumerate(["10⁻²", "10⁻³", "10⁻⁴", "10⁻⁵", "10⁻⁶", "10⁻⁷"]):
            y = 58 + i * 38
            label(73, y + 6, s, white, 18, "end")
            rule(y, 90, 664)
        for vals, limit, col in ((eq, 0, p), (ne, 13 / 24, q)):
            pts = [
                (96 + 79 * i, 58 - 38 * (2 + log10(a - limit)))
                for i, a in enumerate(vals)
            ]
            path(pts, col, 3)
            for x, y in pts:
                glint(x, y, 5, col)
        for i in range(8):
            label(96 + i * 79, 278, f"{10 * 2**i:,}", white, 17)
        label(370, 312, "Carrier frequency", white, 20)
    elif k == "transport":
        import math

        def brownian(x):
            return 2 * sum(
                (-1) ** j * math.erfc((2 * j + 1) / (2**0.5 * x)) for j in range(18)
            )

        def txy(x):
            return 103 + 449 * (x - 0.25), 250 - 213 * brownian(x)

        for t in range(5):
            y = 250 - 213 * t / 4
            rule(y, 94, 670)
            label(80, y + 6, str(25 * t) + "%", white, 18, "end")
        path([txy(0.25 + i / 200) for i in range(251)], p, 4)
        for i in range(6):
            x, y = txy((i + 1) / 4)
            glint(x, y, 5, q)
            label(x, 279, f"{(i + 1) / 4:g}", white, 18)
        x, y = txy(1)
        label(x - 10, y - 12, "62.9%", q, 22, "end", True)
        label(379, 313, "Shear strength × launch length", white, 20)
    elif k == "flux":
        costs = [
            34.128064822,
            30.012750548,
            28.835396709,
            27.391767126,
            25.663148115,
            23.651882357,
            21.389369851,
            18.939636044,
            16.395107194,
            13.863831856,
            11.451464955,
            9.2441871957,
            7.2981519487,
            5.6375563884,
            4.2596763479,
            3.1433608827,
            2.2577673363,
            1.5694255758,
            1.0469130258,
            0.66298258548,
            0.39413114587,
            0.21823833657,
        ]

        def costpos(i):
            return (107 if i == 0 else 195 + 23 * (i - 1), 251 - 6.02 * costs[i])

        for value in range(0, 36, 7):
            y = 251 - 6.02 * value
            rule(y, 83, 664)
            label(70, y + 6, value, white, 18, "end")
        path([(151, 40), (151, 250)], white, 1.5, 0.6, dash)
        path([costpos(i) for i in range(1, 22)], p, 3)
        for name, i in zip(
            ["0", "10⁻⁵", "10⁻⁴", "10⁻³", "0.01", "0.1", "1"],
            [0, 1, 5, 9, 13, 17, 21],
            strict=True,
        ):
            x, y = costpos(i)
            glint(x, y, 6, q)
            label(x, 280, name, white, 19)
        label(107, 29, "34.13", q, 19, "middle", True)
        label(656, 223, "0.218", q, 20, "end", True)
        label(373, 314, "Delay in diffusion times", white, 20)
    elif k == "cloud":
        levels = [
            0.30381470278,
            0.59387977139,
            1.0906050121,
            1.6777296805,
            2.0282747024,
            2.1721160488,
            2.2189978927,
            2.2317260852,
            2.2349777443,
            2.2357951199,
        ]

        def ycloud(a):
            return 252 - 88 * a

        for t in (0, 0.5, 1, 1.5, 2):
            rule(ycloud(t), 75, 666)
            label(61, ycloud(t) + 6, f"{t:g}", white, 18, "end")
        path([(75, ycloud(5**0.5)), (666, ycloud(5**0.5))], q, 2, 1, dash)
        label(650, 36, "Limit  √5 ≈ 2.236", q, 20, "end", True)
        pts = [(88 + 62 * i, ycloud(a)) for i, a in enumerate(levels)]
        path(pts, p, 3)
        for (x, y), name in zip(
            pts, ["⅛", "¼", "½", "1", "2", "4", "8", "16", "32", "64"], strict=True
        ):
            glint(x, y, 5, p)
            label(x, 280, name, white, 19)
        label(368, 314, "Gaussian averaging radius", white, 20)
    elif k == "vortex":
        from math import exp

        def vxy(a, best):
            b = 2**a
            v = (
                (1 + 2 * (b - 1) * exp(-b / (b - 1))) ** 2 - 1
                if best
                else b**4 * (2 * b * b - 2 * b + 1) / (2 * b - 1) ** 3 - 1
            )
            return 99 + 108 * (a - 1), 252 - 34 * (log10(v) + 0.5)

        for i, txt in enumerate(["1", "10", "100", "1K", "10K", "100K"]):
            line = 235 - 34 * i
            label(76, line + 6, txt, white, 18, "end")
            rule(line, 90, 661)
        for j in range(1, 7):
            label(99 + 108 * (j - 1), 280, 2**j, white, 19)
        for name, col, flag, x in (
            ("Ordinary sampling", p, False, 113),
            ("Optimal weighting", q, True, 387),
        ):
            glint(x, 26, 5, col)
            label(x + 14, 33, name, col, 20, "start", True)
            path([vxy(i / 40, flag) for i in range(40, 241)], col, 3)
            for i in range(1, 7):
                glint(*vxy(i, flag), 5, col)
        label(370, 312, "Axial stretch", white, 20)
    elif k == "gravitylens":
        rows = [
            ("+++−", 6.58601),
            ("++−+", 1.64415),
            ("++−−", 5.34395),
            ("+−++", -2.40375),
            ("+−+−", 4.45754),
            ("+−−+", -0.31024),
            ("+−−−", 3.66482),
        ]
        for z in [-2, 0, 2, 4, 6]:
            x = 250 + 41 * z
            label(x, 29, z, white, 18)
            path([(x, 37), (x, 297)], white, 2 if not z else 1, 0.75 if not z else 0.2)
        for i, (signs, v) in enumerate(rows):
            y = 54 + i * 38
            col = p if v > 0 else q
            label(111, y + 7, " ".join(signs), white, 22, "end", True)
            box(250 + min(v, 0) * 41, y - 9, abs(v) * 41, 18, col, 0.93, 3)
            label(660, y + 7, f"{v:+.5f}".replace("-", "−"), col, 20, "end", True)
        label(360, 320, "Difference in the fifth reading", white, 19)
    elif k == "snapshot":
        from math import exp

        def sx(u):
            return 89 + 540 * u / 32

        def sy(y):
            return 254 - 19.5 * y

        for v in (0, 2, 4, 6, 8, 10):
            label(69, sy(v) + 6, v, white, 18, "end")
            rule(sy(v), 80, 636)
        for t in [0, 4, 8, 16, 24, 32]:
            label(sx(t), 280, t, white, 18)
        for H, cc, x in [(2, p, 130), (5, q, 301), (10, white, 474)]:
            glint(x, 25, 5, cc)
            label(x + 14, 32, f"H = {H}", cc, 20, "start", True)

            def yy(t, H=H):
                return sy(H / (1 + H) * (1 + H * (1 - exp(-t / H))))

            path([(sx(i / 8), yy(i / 8)) for i in range(257)], cc, 3)
            for t in (0, 1, 2, 4, 8, 16, 32):
                glint(sx(t), yy(t), 4, cc)
        label(358, 312, "Time in the source region", white, 19)
    elif k == "richcircles":
        rows = [
            ("Solymosi", -149 - log10(3.375), "−149.53"),
            ("MoLinG-666", -36, "−36"),
            ("This paper", -30, "−30"),
        ]

        def position(z):
            return 180 + (160 + z) * 395 / 160

        for z in [-160, -120, -80, -40, 0]:
            xx = position(z)
            path([(xx, 34), (xx, 233)], white, 1, 0.3)
            label(xx, 261, str(z).replace("-", "−"), white, 18)
        for i, (name, v, a) in enumerate(rows):
            y = 64 + 70 * i
            cc = p if i == 2 else q
            label(155, y + 7, name, p if i == 2 else white, 21, "end", i == 2)
            path([(180, y), (position(v), y)], cc, 6, 0.65)
            glint(position(v), y, 7, cc)
            label(681, y + 7, a, cc, 22, "end", True)
        label(360, 306, "Log₁₀ of exponent saving · higher is better", white, 20)
    elif k == "mesh":

        def mxy(i):
            g = i / 1000
            hval = 71 * g * g
            v = (
                4
                / 3
                * (3 * hval * (24 * g + 3 * hval / 4) + 2 * 12 * g * 0.17 + 0.17**2)
            )
            return 95 + 22.75 * (i - 1), 254 - 700 * v

        for t in [0, 0.1, 0.2, 0.3]:
            yaxis = 254 - 700 * t
            rule(yaxis, 87, 657)
            label(72, yaxis + 6, f"{t:g}", white, 18, "end")
        for i in [1, 5, 10, 15, 20, 25]:
            label(mxy(i)[0], 282, f"{i / 1000:.3f}", white, 18)
        path([(87, 135), (657, 135)], white, 2, 1, dash)
        label(98, 126, "Threshold  0.17", white, 19, "start")
        for i, cc in [(120, p), (385, q)]:
            glint(i, 16, 5, cc)
            label(
                i + 14,
                23,
                ("Passes" if cc == p else "Inconclusive"),
                cc,
                20,
                "start",
                True,
            )
        for i in range(1, 26):
            glint(*mxy(i), 5, p if i <= 17 else q)
        label(370, 315, "Shear amplitude", white, 20)
    elif k == "horizon":

        def hxy(t):
            return 88 + 8.75 * t, 252 - 26 * t**0.5

        for v in (0, 2, 4, 6, 8):
            yref = 252 - 26 * v
            label(65, yref + 6, v, white, 18, "end")
            rule(yref, 79, 661)
        label(85, 24, "Time after crossing", p, 20, "start", True)
        path([hxy((j / 32) ** 2) for j in range(257)], p, 3)
        for v in (1, 4, 16, 36, 64):
            xh, yh = hxy(v)
            path([(xh, yh), (xh, 252)], q, 1.5, 0.72, dash)
            glint(xh, yh, 5, q)
            label(xh, 280, v, white, 18)
        label(366, 314, "How much earlier the trip crosses (D)", white, 20)
    elif k == "beams":

        def bxy(f):
            c = 1 - f
            return 86 + 564 * f, 255 - 218 * max(2 * c - 1, c * c / (2 - c * c))

        for t in (0, 0.25, 0.5, 0.75, 1):
            rule(255 - 218 * t, 80, 662)
            label(67, 261 - 218 * t, f"{t:g}", white, 18, "end")
            label(bxy(t)[0], 282, f"{t:.0%}", white, 18)
        split = (3 - 5**0.5) / 2
        label(87, 20, "Minimum mismatch", white, 19, "start", True)
        path([bxy(0), bxy(split)], p, 4)
        path([bxy(split + i * (1 - split) / 120) for i in range(121)], q, 4)
        xx, yy = bxy(split)
        path([(xx, yy), (xx, 255)], white, 1.5, 0.85, dash)
        for f in (0.01, split, 0.5):
            glint(*bxy(f), 5.5, white)
        label(120, 51, "0.98 at 1%", p, 20, "start", True)
        label(333, yy - 28, "Branches meet at 38.2%", white, 19, "start")
        label(396, yy + 13, "1/7 at 50%", q, 20, "start", True)
        label(365, 318, "Fraction of sky covered", white, 20)
    elif k == "locality":
        import math as fmath

        def xy_loc(d, r):
            return (105 + 105 * (d - 3), 260 - 54 * fmath.log10(r))

        for r in (1, 10, 100, 1000, 10000):
            y = xy_loc(3, r)[1]
            rule(y, 89, 662)
            label(80, y + 5, f"{r:,}", white, 17, "end")
        for d in range(3, 9):
            label(xy_loc(d, 1)[0], 284, str(d), white, 19)
        for name, x0, clr, fn in (
            ("Earlier bound", 120, q, lambda d: 3**d),
            ("Sharp radius", 391, p, lambda d: 2 ** (d - 1) - 1),
        ):
            glint(x0, 15, 6, clr)
            label(x0 + 15, 22, name, clr, 20, "start", True)
            pts = [xy_loc(d, fn(d)) for d in range(3, 9)]
            path(pts, clr, 3)
            for d, (xx, yy) in enumerate(pts, 3):
                glint(xx, yy, 6, clr)
                label(
                    xx + 12,
                    yy + (20 if clr == q else 19),
                    f"{fn(d):,}",
                    clr,
                    17,
                    "middle",
                    True,
                )
        label(370, 316, "Maker turns", white, 20)
    elif k == "lagrangians":
        # D=39. Computed by the exact star count check.star_weighted.
        label(86, 30, "Weighted probability divided by q⁵⁻ᴰ", p, 21, "start", True)
        data = [
            (3, 2.357966959),
            (5, 1.518740824),
            (7, 1.296908920),
            (11, 1.150913353),
            (31, 1.039598887),
            (101, 1.010588377),
            (1009, 1.000997957),
        ]

        def pt(x, y):
            return 91 + 551 * log(x / 3) / log(1009 / 3), 239 - 127 * (y - 1)

        for v in (1, 1.5, 2):
            y = pt(3, v)[1]
            label(62, y + 7, v, white, 20, "end")
            rule(y, 78, 670)
        path([pt(3, 1), pt(1200, 1)], q, 2, 0.9, dash)
        path([pt(*z) for z in data], p, 3)
        for i, (field, y) in enumerate(data):
            x, t = pt(field, y)
            glint(x, t, 5, p)
            label(x, 272, f"{field:,}", white, 18)
            if i in (0, 6):
                label(
                    x + (18 if i == 0 else 4),
                    t - (14 if i == 6 else -5),
                    f"{y:.3f}",
                    q,
                    20,
                    "start" if i == 0 else "end",
                    True,
                )
        label(360, 310, "Field size q, logarithmic scale", white, 21)
    elif k == "strain":
        # Section 8. Compute the signed convolution for each specified field.
        points = [
            (0.1, 0.00251407339, 0.00541506935),
            (0.5, 0.254772832, 25.5175273),
            (0.8164966, 0.212450014, 10.3547858),
            (1.0, 0.137928147, 0.23559998),
            (1.1547005, 0.0898211169, 0.146644892),
            (1.5, 0.0325876407, 0.00765389359),
            (2.0, 0.00800532571, 0.000116372486),
        ]

        def sx(v):
            return 103 + 267 * v

        def sy(v):
            return 117 - 34 * log10(v)

        for e in (-4, -3, -2, -1, 0, 1):
            yy = sy(10**e)
            rule(yy, 105, 668)
            label(91, yy + 6, f"{10**e:g}", white, 17, "end")
        for i, clr in [(1, p), (2, q)]:
            pts = [(sx(row[0]), sy(row[i])) for row in points]
            path(pts, clr, 3.5, 1, dash if i == 2 else "")
            for x, y in pts:
                glint(x, y, 5.3, clr)
        for x in (0.1, 0.5, 1, 1.5, 2):
            label(sx(x), 280, x, white, 19)
        label(375, 313, "Initial Weissenberg number", white, 20)
        label(50, 33, "Strain response", white, 22, "start", True)
        for x, t, clr, d in [(391, "Law I", p, ""), (532, "Law II", q, dash)]:
            path([(x - 35, 26), (x - 5, 26)], clr, 4, 1, d)
            label(x + 6, 33, t, clr, 21, "start", True)
    elif k == "gridlimit":
        label(49, 32, "Starting pairs", white, 21, "start", True)
        for y in [0, 10, 20, 30, 40]:
            rule(256 - 4.8 * y, 72, 670)
            label(55, 263 - 4.8 * y, y, white, 18, "end")
        for j, y in enumerate([29, 30, 34, 35, 36, 40]):
            x = 124 + j * 97
            c = p if j < 2 else q
            top = 256 - 4.8 * y
            box(x - 27, top, 54, 256 - top, c, 0.76, 5)
            label(x, top - 10, y, white, 21, "middle", True)
            label(x, 282, j, white, 18)
        label(360, 314, "Allowed deletions", white, 21)
    elif k == "triplets":
        label(40, 36, "Energy in units of J", white, 22, "start", True)
        for j, (title, bound, c) in enumerate(
            [
                ("Earlier claim", 0.37, q),
                ("This bound", 0.392, p),
                ("Numerical estimate", 0.41048, white),
            ]
        ):
            y = 88 + 69 * j
            label(212, y + 6, title, white, 18, "end")
            end = 230 + 840 * bound
            if j == 2:
                path([(230, y), (end, y)], c, 2, 0.7, dash)
            else:
                box(230, y - 12, end - 230, 24, c, 0.9, 4)
            glint(end, y, 5, c)
            label(end + 12, y + 7, str(bound), c, 21, "start", True)
        rule(266, 230, 608)
        for v in [0, 0.1, 0.2, 0.3, 0.4]:
            label(230 + 840 * v, 293, f"{v:g}", white, 19)
    elif k == "wheels":
        label(40, 38, "Exponent of field size", white, 22, "start", True)
        rule(164, 48, 675)
        for j, value in enumerate([8, 12, 12, 8, 0, -12]):
            x = 106 + 100 * j
            y = 164 - 7.3 * value
            tint = p if value < 0 else q
            if value:
                box(x - 25, min(y, 164), 50, abs(y - 164), tint, 0.87, 4)
            else:
                glint(x, 164, 6, tint)
            label(
                x,
                y + (-12 if value >= 0 else 24),
                str(value).replace("-", "−"),
                tint,
                21,
                "middle",
                True,
            )
            label(x, 306, "D = " + str(2 * j + 2), white, 17)
    elif k == "sparsity":
        label(42, 37, "Excess dimension", white, 22, "start", True)
        rule(245, 54, 666)
        for j, v in enumerate([0, 0, 2, 4, 7]):
            x = 112 + 124 * j
            y = 245 - 24 * v
            tint = p if j >= 2 else q
            if v:
                box(x - 26, y, 52, 245 - y, tint, 0.9, 5)
            else:
                glint(x, 245, 5, tint)
            label(x, y - 13, v, tint, 22, "middle", True)
            label(x, 273, j + 5, white, 20)
        label(360, 310, "Vertices per side", white, 19)
        label(236, 168, "First failure", q, 18, "middle", True)
        path([(236, 179), (236, 204)], q, 1.7, 0.8)
    elif k == "transition":
        glint(122, 30, 6, p)
        label(138, 37, "Shared subspace", white, 21, "start", True)
        glint(406, 30, 6, q)
        label(422, 37, "Zero pairing", white, 21, "start", True)
        for d, x1, x2, y in [
            (4, 1.027445589249, 2.313657174617, 89),
            (8, 2.613379773348, 5.827760704343, 149),
            (16, 6.128790258617, 13.160670181381, 209),
        ]:
            a, b = 666 - 39 * x2, 666 - 39 * x1
            label(94, y + 7, f"D = {d}", white, 20, "end")
            path([(a, y), (b, y)], white, 2, 0.7)
            glint(a, y, 7, q)
            glint(b, y, 7, p)
        rule(240, 120, 666)
        for j, tag in [
            (14, "10⁻¹⁴"),
            (10, "10⁻¹⁰"),
            (6, "10⁻⁶"),
            (2, "10⁻²"),
            (0, "1"),
        ]:
            x = 666 - 39 * j
            path([(x, 240), (x, 247)], white, 1)
            label(x, 269, tag, white, 17)
        label(360, 307, "Extra probability of a dependent pair", white, 21)
    elif k == "spinflux":
        label(40, 38, "Upper bound on total variation", white, 22, "start", True)
        f = lambda s: 94 + 6.4 * (s - 66)
        h = lambda s: 61 + 29 * (s * 0.074 + log(2) - 5.5)
        for v in (3, 4, 5):
            y = 61 + 29 * (v * log(10) - 5.5)
            label(75, y + 6, "10⁻" + "³⁴⁵"[v - 3], white, 17, "end")
            rule(y, 88, 658)
        path([(f(s), h(s)) for s in (66, 150)], p, 3)
        for s, v in [(66, "0.003784"), (100, "0.000306"), (150, "0.00000756")]:
            glint(f(s), h(s), 6, q)
            label(
                f(s) + (16 if s < 140 else -15),
                h(s) - 4,
                v,
                white,
                18,
                "start" if s < 140 else "end",
                True,
            )
            label(f(s), 284, s, white, 18)
        label(360, 314, "Sites in the shorter arc", white, 19)
    elif k == "tilts":
        label(38, 36, "Depth-two wire exponent", white, 22, "start", True)

        def xp(v):
            return 203 + (v - 1.377) * 469000

        for j, (name, val, stamp) in enumerate(
            [
                ("Ye", 1.377857665035446, "1.377858"),
                ("Ordinary", 1.377309784085, "1.377310"),
                ("Conditioned", 1.377017273549, "1.377017"),
            ]
        ):
            y = 87 + 66 * j
            col = p if j == 0 else q
            x = xp(val)
            label(166, y + 7, name, white, 21, "end")
            rule(y, 203, 672)
            glint(x, y, 10, col)
            label(
                x + (-21 if j == 0 else 21),
                y - 10,
                stamp,
                col,
                22,
                "end" if j == 0 else "start",
                True,
            )
        for j, stamp in enumerate(["1.3770", "1.3775", "1.3780"]):
            x = 203 + 234.5 * j
            path([(x, 250), (x, 265)], white, 1.6, 0.7)
            label(x, 294, stamp, white, 19)
        path([(203, 252), (672, 252)], white, 1.3, 0.6)
    elif k == "disorder":
        label(42, 35, "Allowed operator norm per position", white, 21, "start", True)
        for i, tick in enumerate(["10⁻⁵", "10⁻⁶", "10⁻⁷", "10⁻⁸", "10⁻⁹", "10⁻¹⁰"]):
            y = 65 + i * 33
            rule(y, 118, 670)
            label(96, y + 6, tick, white, 19, "end")
        pts = []
        for r in range(2, 14):
            size = 9e-5 / sum(9 ** min(i, r - i) for i in range(1, r))
            x = 124 + (r - 2) * 49
            pts.append((x, 65 + 33 * (-5 - log10(size))))
            label(x, 272, str(r), white, 19)
        path(pts, p, 3)
        for x, y in pts:
            glint(x, y, 5.5, q)
        label(390, 310, "Number of spins touched by each error", white, 19)
    elif k == "grading":

        def x(j):
            return 97 + 33 * (j - 4436)

        def y(v):
            return 159 - 86 * v

        def raw(m, j):
            return 1 if j < m else -0.5 if j == m else -1

        def mean(j):
            return sum(raw(m, j) for m in range(4441, 4449)) / 8

        for t in [-1, -0.5, 0, 0.5, 1]:
            rule(y(t), 97, 625)
            label(81, y(t) + 6, str(t).replace("-", "−"), white, 18, "end")
        for j in range(4436, 4453, 4):
            label(x(j), 282, j, white, 19)
        for col, f, sz, name, j in [
            (p, lambda u: raw(4444, u), 6, "One width", 158),
            (q, mean, 4.5, "Eight widths", 424),
        ]:
            pts = [(x(i), y(f(i))) for i in range(4436, 4453)]
            path(pts, col, sz, 0.95)
            for u, v in pts[4:14]:
                glint(u, v, 4.5, col)
            path([(j - 53, 32), (j - 10, 32)], col, sz)
            label(j, 39, name, white, 21, "start", True)
        label(364, 319, "Grade j", white, 19)
    elif k == "powerlaw":

        def y(v):
            return 84 - 22.7 * log2(v)

        label(50, 37, "Gap at inverse-square decay", white, 22, "start", True)
        label(660, 37, "Field 0.05", q, 21, "end", True)
        for j, t in enumerate(["1", "1/4", "1/16", "1/64", "1/256"]):
            rule(y(4**-j), 109, 664)
            label(92, y(4**-j) + 6, t, white, 18, "end")
        path([(109, 84), (664, 84)], p, 3.3)
        label(385, 74, "Zero-field lower bound", p, 19)
        pts = []
        for i, L in enumerate([64, 128, 256, 512]):
            x = 151 + 153 * i
            cutoff = 8192
            # Integral from the first omitted term, with a half-step correction.
            gap = L * (
                sum(r**-3 for r in range(L // 2, cutoff))
                + 0.5 * (cutoff**-2 + cutoff**-3)
            )
            pts.append((x, y(gap)))
            label(x, y(gap) - 16, f"{gap:.4f}", q, 19, "middle", True)
            label(x, 293, L, white, 19)
        path(pts, q, 3)
        for x, v in pts:
            glint(x, v, 6, q)
        label(380, 319, "Number of sites", white, 18)
    elif k == "splice":
        from math import pi, sin

        def xx(n):
            return 116 + 84 * (log2(n) - 3)

        def yy(v):
            return 68 - 44 * (log10(v) + 1)

        for t, name in enumerate(["0.1", "0.01", "0.001", "0.0001", "0.00001"]):
            rule(68 + 44 * t, 109, 651)
            label(97, 74 + 44 * t, name, white, 17, "end")
        for k0 in range(3, 10):
            label(xx(2**k0), 292, 2**k0, white, 18)
        for col, txt, off, a0 in [(p, "Band center", 2, 150), (q, "First gap", 1, 435)]:
            pts = []
            for k0 in range(3, 10):
                n = 2**k0 + off
                z = sin(pi / n) / 4 if off == 2 else sin(pi / (2 * n)) ** 2 / 2
                pts.append((xx(n), yy(z)))
            path(pts, col, 3.8)
            for x0, y0 in pts:
                glint(x0, y0, 5.5, col)
            path([(a0 - 48, 30), (a0 - 13, 30)], col, 4)
            label(a0, 37, txt, col, 22, "start", True)
        label(365, 320, "Ring length", white, 18)
    elif k == "twosided":
        from math import expm1

        a = expm1(0.025)

        def old(t):
            b = expm1(t * 0.025)
            c = (b - a + 1 / (1 + a) - 1 / (1 + b)) / 0.072
            r = (1 + a) / a**2
            return r * b * b / (1 + b) / (1 - c * r * 0.000003)

        def new_fee(t):
            b = expm1(t * 0.025)
            return b / (a - (1 + b) * 0.000003 / 0.072)

        def x(t):
            return 93 + 31.2 * (t - 1)

        def y(v):
            return 260 - 0.655 * v

        for z in (0, 100, 200, 300):
            rule(y(z), 93, x(16.4))
            label(77, y(z) + 6, z, white, 18, "end")
        for t in (1, 4, 8, 12, 16.4):
            label(x(t), 286, t, white, 19)
        assert round(old(16.4), 2) == 287.96 and round(new_fee(16.4), 2) == 20.07
        for col, f, n, a0 in [
            (p, old, "Earlier", 201),
            (q, new_fee, "Inverse fees", 388),
        ]:
            path([(a0 - 48, 28), (a0 - 12, 28)], col, 4)
            label(a0, 35, n, white, 20, "start", True)
            path([(x(i / 10), y(f(i / 10))) for i in range(10, 165)], col, 4)
            glint(x(16.4), y(f(16.4)), 5, col)
            label(594, y(f(16.4)) + 7, f"{f(16.4):.2f}×", col, 21, "start", True)
        label(355, 317, "Ratio of log fee increases", white, 19)
    elif k == "dispersion":
        from math import cos, pi

        def dx(t):
            return 78 + 1110 * (t - 0.5)

        def dy(e):
            return 259 - 62 * (e - 25)

        label(365, 29, "Energy by momentum", white, 22, "middle", True)

        def edge(t):
            return 28 - 4 * cos(t * pi / 2)

        def pair(t):
            return 27 - 4 * cos(t * pi / 2) ** 2

        for i in range(300):
            t = 0.5 + i / 600
            box(dx(t), 51, 1.87, dy(edge(t)) - 51, p, 0.18)
        for h in range(25, 29):
            rule(dy(h), 78, 633)
            label(64, dy(h) + 6, h, white, 17, "end")
        for t, s in [(0.5, "π/2"), (2 / 3, "2π/3"), (5 / 6, "5π/6"), (1, "π")]:
            label(dx(t), 288, s, white, 20)
        path([(dx(i / 600), dy(edge(i / 600))) for i in range(300, 601)], p, 4)
        path([(dx(i / 600), dy(pair(i / 600))) for i in range(400, 601)], q, 4)
        label(232, 98, "Continuum", p, 22, "middle", True)
        label(519, 180, "Bound pair", q, 22, "middle", True)
        path([(dx(2 / 3), dy(26) + 10), (dx(2 / 3), 263)], white, 1, 0.65, dash)
        glint(dx(2 / 3), dy(26), 6, q)
        label(357, 317, "Absolute momentum", white, 18)
    elif k == "isolated":
        from decimal import Decimal, localcontext

        def ix(n):
            return 95 + 10.45 * (n - 9)

        def iy(v):
            return 49 - 7.2 * log10(v)

        for j in range(3, 28, 6):
            rule(49 + 7.2 * j, 95, 641)
            label(
                82,
                55 + 7.2 * j,
                "10⁻" + str(j).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")),
                white,
                18,
                "end",
            )
        for n in (9, 21, 33, 45, 57):
            label(ix(n), 286, n, white, 18)
        pairs = []
        with localcontext() as prec:
            prec.prec = 82
            for n in range(9, 62, 2):
                lo, hi = Decimal(0), Decimal(1) / 3
                for _ in range(250):
                    z = (lo + hi) / 2
                    if 1 - 3 * z > (3 - z) * z ** (n - 1):
                        lo = z
                    else:
                        hi = z
                energy = 20 - z - 1 / z
                weight = (1 + z ** (n - 2)) ** 2 / (
                    (1 - z ** (2 * n - 2)) / (1 - z * z) + (n - 1) * z ** (n - 2)
                )
                v = Decimal(3) ** (-n)
                a, b = Decimal(50) / 3 - energy, Decimal(8) / 9 - weight
                assert 21 * v < a < 22 * v and 4 * n * v < b < 8 * n * v
                pairs.append((n, a, b))
        for j, col, name, x0 in [
            (1, p, "Energy deficit", 169),
            (2, q, "Intensity deficit", 424),
        ]:
            path([(x0 - 47, 27), (x0 - 10, 27)], col, 4)
            label(x0, 34, name, col, 21, "start", True)
            path([(ix(w[0]), iy(float(w[j]))) for w in pairs], col, 3.2)
            for w in pairs[::4]:
                glint(ix(w[0]), iy(float(w[j])), 3, col)
        label(364, 317, "Sites on the ring", white, 19)
    elif k == "magnon":
        values = [
            (4, 1, 4),
            (5, 0.9643900276, 2.7376630929),
            (6, 0.7206273626, 4.9153023711),
            (7, 0.8568079329, 3.3396631309),
            (8, 0.5935552544, 5.5957926919),
            (9, 0.7701977163, 3.8472012301),
            (10, 0.5248079504, 6.1094402173),
            (11, 0.7044678888, 4.2806688505),
            (12, 0.4841964699, 6.4955984544),
        ]
        for x0, title, col in [(252, "Even", p), (415, "Odd", q)]:
            path([(x0 - 48, 24), (x0 - 12, 24)], col, 3)
            glint(x0 - 30, 24, 4, col)
            label(x0, 31, title, col, 20, "start", True)
        for idx, off, title, low, high, ticks in [
            (1, 73, "Energy", 0.4, 1.0, (0.4, 0.6, 0.8, 1.0)),
            (2, 419, "One-site weight", 2, 7, (2, 3, 4, 5, 6, 7)),
        ]:
            label(off + 124, 69, title, white, 21, "middle", True)

            def mx(n, off=off):
                return off + 30.5 * (n - 4)

            def my(v, low=low, high=high):
                return 256 - (v - low) * 158 / (high - low)

            for v in ticks:
                rule(my(v), off - 3, off + 250)
                label(off - 12, my(v) + 6, str(v), white, 17, "end")
            for n in [4, 6, 8, 10, 12]:
                label(mx(n), 282, n, white, 18)
            for parity, col in enumerate((p, q)):
                pts = [(mx(w[0]), my(w[idx])) for w in values if w[0] % 2 == parity]
                path(pts, col, 3.3)
                for xp, yp in pts:
                    glint(xp, yp, 5, col)
        label(360, 316, "Sites on the ring", white, 19)
    elif k == "gapped":
        vals = [
            [0.000001600625, 1.460398e-10, 3.687702e-15],
            [0.00001279573, 4.733674e-9, 4.373315e-13],
            [0.00004315294, 3.641227e-8, 6.860245e-12],
            [0.0001022076, 1.55435e-7, 4.666249e-11],
            [0.0001994592, 4.805286e-7, 1.992304e-10],
            [0.0003443675, 0.000001211314, 6.27883e-10],
            [0.0005463478, 0.000002652354, 1.586391e-9],
            [0.0008147667, 0.000005238891, 3.355524e-9],
            [0.001158936, 0.000009564355, 6.04579e-9],
            [0.001588106, 0.00001640968, 9.181223e-9],
            [0.002111462, 0.00002677453, 1.095585e-8],
            [0.002738113, 0.0000419104, 7.029184e-9],
        ]
        cols = [p, q, "#7ae9dd"]

        def mx(i):
            return 98 + i * 47.5

        def my(d):
            return 44 - 14.1 * log10(d)

        for m in (3, 6, 9, 12, 15):
            h = 44 + 14.1 * m
            rule(h, 96, 629)
            label(
                82,
                h + 5,
                "10⁻" + str(m).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")),
                white,
                18,
                "end",
            )
        for j, col in enumerate(cols):
            x0 = 145 + 169 * j
            path([(x0 - 42, 24), (x0 - 4, 24)], col, 3)
            glint(x0 - 24, 24, 4, col)
            label(x0 + 8, 31, "Order " + str((j + 1) * 2), col, 19, "start", True)
            pts = [(mx(i), my(row[j])) for i, row in enumerate(vals)]
            path(pts, col, 3.5)
            for x0, y0 in pts:
                glint(x0, y0, 4.3, col)
        for i in [0, 2, 5, 8, 11]:
            label(mx(i), 282, str(round((i + 1) / 60, 3)), white, 18)
        label(362, 316, "Coupling strength", white, 19)
    elif k == "flagrows":

        def fx(n):
            return 219 + (n - 2.849) * 72900

        rows = [
            ("Liu", 2.8543, "2.8543"),
            ("Bebel", 2.85320838, "2.853208…"),
            ("Shared rows", 2.8508883801, "2.8508883801"),
            ("Signed flags", 2.8490655, "2.8490655"),
        ]
        for i, (name, value, fmt) in enumerate(rows):
            j = 45 + 58 * i
            c = q if i == 3 else p
            label(190, j + 6, name, c, 21, "end", i == 3)
            rule(j, 219, 656)
            glint(fx(value), j, 7, c)
            label(
                fx(value) + (14 if i > 1 else -14),
                j + 7,
                fmt,
                c,
                20,
                "start" if i > 1 else "end",
                True,
            )
        for d in [0, 2, 4, 6]:
            label(fx(2.849 + d * 0.001), 268, f"{2.849 + d * 0.001:.3f}", white, 18)
        label(418, 307, "Time exponent", white, 20)
    elif k == "bandflow":
        vals = [
            [40, 0.000722876122493, 0.213951835404],
            [60, 0.0000213972489002, 0.0504596466034],
            [80, 0.00000398900849056, 0.00070381212603],
            [100, 1.26536819632e-7, 0.000580457508993],
            [120, 1.33318092357e-8, 0.0000625276979457],
            [140, 1.45998848281e-9, 0.00000188516619491],
            [160, 1.7433494744e-11, 7.46929960881e-7],
            [180, 8.00388754892e-12, 4.54747645878e-8],
            [200, 5.86968620049e-13, 4.22652241982e-9],
            [220, 1.11024244227e-14, 8.58592884423e-10],
            [240, 4.68638560417e-15, 1.87823103229e-11],
            [260, 2.23808235296e-16, 5.5670987588e-12],
            [280, 1.67308604291e-17, 6.73486991987e-13],
            [300, 2.64302409033e-18, 6.19780883379e-15],
        ]

        def mx(L):
            return 104 + (L - 40) * (532 / 260)

        def my(x):
            return 49 - 11.45 * log10(x)

        for m in (0, 4, 8, 12, 16):
            y0 = 49 + 11.45 * m
            rule(y0, 104, 638)
            v = (
                "1"
                if not m
                else "10⁻" + str(m).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
            )
            label(87, y0 + 6, v, white, 18, "end")
        for j, col in enumerate([p, q]):
            x0 = [122, 349][j]
            path([(x0 - 13, 24), (x0 + 23, 24)], col, 3)
            glint(x0 + 5, 24, 4, col)
            label(
                x0 + 36, 30, ["Response", "Mixed derivative"][j], col, 19, "start", True
            )
            pts = [(mx(r[0]), my(r[j + 1])) for r in vals]
            path(pts, col, 3)
            for x0, y0 in pts:
                glint(x0, y0, 4.2, col)
        for i in [40, 100, 160, 220, 300]:
            label(mx(i), 282, str(i), white, 18)
        label(367, 317, "Sites on the ring", white, 20)
    elif k == "counting":
        label(52, 29, "Probability of each outcome", white, 20, "start", True)
        for y0 in (0, 10, 20, 30, 40):
            h = 236 - 4.12 * y0
            rule(h, 100, 645)
            label(82, h + 6, f"{y0}%", white, 17, "end")
        for out, prob in ((-3, 40), (1, 40), (2, 10), (6, 10)):
            x = 135 + (out + 3) * 52.5
            c = q if out < 0 else p
            h = 236 - 4.12 * prob
            box(x - 17, h, 34, 236 - h, c, 0.91, 4)
            label(x, h - 10, f"{prob}%", c, 18, "middle", True)
        x0 = 135 + 3 * 52.5
        path([(x0, 43), (x0, 236)], white, 1.5, 0.6, dash)
        for i in range(-3, 7):
            label(135 + (i + 3) * 52.5, 262, str(i).replace("-", "−"), white, 18)
        label(368, 310, "Measurement minus its mean", white, 20)
    elif k == "ordered":
        label(58, 29, "Copy density ÷ (edit fraction)³", white, 20, "start", True)
        for r in range(5):
            y0 = 236 - 43 * r
            rule(y0, 92, 651)
            label(73, y0 + 6, str(r), white, 18, "end")
        for i, t in enumerate((2, 3, 5, 9, 17, 33, 65)):
            x = 126 + 81 * i
            r = 4 / (t - 1)
            h = 236 - 43 * r
            box(x - 21, h, 42, 236 - h, p, 0.95, 1)
            label(x, h - 10, f"{r:g}", p, 18, "middle", True)
            label(x, 265, str(t), white, 18)
        label(370, 307, "Number of row batches", white, 20)
    elif k == "fluxgap":
        samples = [
            [0.5, 2.4606661375022, 2.4626854500477, 2.4626874247781],
            [1, 2.4455533002228, 2.4476878853758, 2.4476899736637],
            [1.5, 2.4188728867185, 2.4211816477479, 2.4211839083552],
            [2, 2.3795835202535, 2.3820954149426, 2.3820978778908],
            [2.5, 2.3269150947749, 2.3296140809538, 2.3296167327013],
            [3, 2.2604750645702, 2.263285685446, 2.2632884544967],
            [4, 2.087135923109, 2.0896570281924, 2.0896595350659],
            [5, 1.8667464798295, 1.8678258740045, 1.8678269869332],
            [6, 1.6145721408036, 1.612723559237, 1.6127217977527],
            [8, 1.0951958010088, 1.0840687033924, 1.0840577012604],
            [10, 0.66483613056621, 0.64489296609789, 0.64487307715994],
            [12, 0.3729111824006, 0.34933405904614, 0.34931051421722],
            [15, 0.14367732631144, 0.12364779290032, 0.12362801961895],
            [18, 0.052781702927418, 0.03992331135191, 0.039911000911453],
            [20, 0.02686747861065, 0.01815404509966, 0.018145974859446],
        ]

        def sx(u):
            return 82 + 28.2 * u

        def sy(value):
            return 245 - 73 * value

        label(46, 31, "Energy shift × L²", white, 20, "start", True)
        for v in (0, 0.5, 1, 1.5, 2, 2.5):
            rule(sy(v), 82, 646)
            label(63, sy(v) + 6, f"{v:g}", white, 18, "end")
        for u in range(0, 21, 4):
            label(sx(u), 272, u, white, 18)
        path([(sx(u), sy(limit)) for u, small, large, limit in samples], p, 4)
        for u, small, large, limit in samples:
            glint(sx(u), sy(large), 4, q)
        path([(334, 24), (370, 24)], p, 4)
        label(384, 31, "Limit", p, 19, "start", True)
        glint(496, 24, 5, q)
        label(511, 31, "512 sites", q, 19, "start", True)
        label(366, 311, "Binding strength × ring length", white, 20)
    else:
        raise ValueError(k)
