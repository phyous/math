"""Study-specific diagrams for the illustrated index. No network or third-party art."""

from html import escape
from itertools import product
from math import cos, pi, sin, sqrt


def draw_plate(k, p, q, rng, elem, point, glint, path, oval):
    white = "#fff7de"

    def label(x, y, t, c=white, size=18, anchor="middle"):
        elem(
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-family="Helvetica,Arial,sans-serif" text-anchor="{anchor}">{escape(str(t))}</text>'
        )

    def rect(x, y, w, h, col, alpha=1, r=0):
        elem(
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" opacity="{alpha:.3f}" fill="{col}"/>'
        )

    def divider(x=360):
        path([(x, 42), (x, 287)], white, 1, 0.35)

    if k == "shells":
        divider()
        for change, x in enumerate([188, 532]):

            def turn(a, b, c, x=x):
                v, w = a * 0.8 - b * 0.6, a * 0.6 + b * 0.8
                return (x + 41 * v, 150 + 41 * (c * 0.89 - 0.456 * w), w * 0.89 + c * 0.456)

            for t in (0, 0.5, 1):
                arc = [
                    turn(
                        3 * cos(a * pi / 96),
                        3 * sin(a * pi / 96) * cos(pi * t / 2),
                        3 * sin(a * pi / 96) * sin(pi * t / 2),
                    )[:2]
                    for a in range(193)
                ]
                path(arc, p, 0.9, 0.42)
            oval(x, 150, 123, 123, p, 0, 1.3, 0.85)
            pts = [
                (*turn(a, b, c), max(map(abs, (a, b, c))) == 3)
                for a, b, c in product(range(-3, 4), repeat=3)
                if a * a + b * b + c * c == 9
            ]
            for u, v, z, axis in sorted(pts, key=lambda row: row[2]):
                r = 5.4 * sqrt((1.625 if axis else 0.84375) if change else 1)
                if change and axis:
                    glint(u, v, r, q)
                else:
                    point(u, v, r, white if axis else p, 0.96)
            label(x, 306, ["Equal weights", "Adjusted weights"][change])
    elif k == "shadow":
        divider()
        for i, (x, levels) in enumerate(
            zip(
                (185, 535),
                ((0, 1, 0, 1, 0, 1, 0), (0.11648, 0.46771, 1, 0.01309, 0.53847, 0.84642, 0.01782)),
            )
        ):
            point(x, 151, 152, "url(#light)")
            point(x, 151, 118, "url(#sun)")
            for j, alpha in enumerate(levels):
                rect(x - 85, 81 + 20 * (6 - j), 170, 20, "#08141d", alpha)
            for j in (-1, 1):
                path([(x + 85 * j, 80), (x + 85 * j, 221)], white, 1.4, 0.85)
            label(x, 305, ["Opaque bands", "Mixed opacity"][i])
    elif k == "updates":
        for i, gaps in enumerate(([1] * 10 + [2] * 10, [1, 2] * 10)):
            y = 105 + i * 132
            color = p if i == 0 else q
            path([(55, y), (655, y)], color, 1.5, 0.7)
            for j in range(31):
                x = 55 + 20 * j
                path([(x, y - 9), (x, y + 9)], white, 1, 0.46)
            label(55, y - 43, ["Grouped", "Alternating"][i], color, 21, "start")
            label(655, y - 43, ["2.78 s", "1.28 s"][i], white, 26, "end")
            n = 0
            for gap in gaps:
                n += gap
                point(55 + 20 * n, y, 6.7, color)
                point(55 + 20 * n, y, 3, white)
            for j in (0, 10, 20, 30):
                label(55 + 20 * j, y + 34, str(j) + " s", white, 15)
    elif k == "triangle":
        divider()
        for side, x in [(1, 182), (-1, 539)]:
            for i, j, h in product(range(2), repeat=3):
                a = side * (i - 0.5) + 2 * (h - 0.5)
                b = -side * (j - 0.5) + 3 * (h - 0.5)
                u = x + 65 * (a - b / 2)
                v = 152 + 65 * b * sqrt(3) / 2
                w = (2 - i) * (2 - j) * (3 - 2 * h)
                glint(u, v, 3.8 * sqrt(w), q)
            label(x, 306, "Map A" if side == 1 else "Map B")
    elif k == "talbot":
        for i, (distance, name) in enumerate(
            [(243.659215, "Short return"), (2027.5186, "Square branch")]
        ):
            y = 88 + 154 * i
            end = 64 + distance * 590 / 2027.5186
            path([(64, y), (654, y)], white, 0.8, 0.42, 'stroke-dasharray="3 6"')
            for mode in range(-4, 5):
                path(
                    [
                        (64 + (end - 64) * j / 110, y + mode * 11 * sin(j * pi / 110))
                        for j in range(111)
                    ],
                    p if mode % 2 else q,
                    1.8,
                    0.9,
                )
            for x in (64, end):
                path([(x, y - 48), (x, y + 48)], white, 2.6, 0.83)
                glint(x, y, 5.5, q)
            label(64, y - 58, name, white, 19, "start")
            label(654, y - 58, f"{distance:,.0f} wavelengths", q, 20, "end")
    elif k == "lensmap":
        label(360, 42, "Eight patches in the same foreground lens", white, 20)
        for i in range(8):
            x = 154 + i * 71
            path([(x, 81), (x, 245)], white, 1, 0.28, 'stroke-dasharray="4 8"')
            for row in range(2):
                c = (q, p)[(i.bit_count() + row) % 2]
                y = 114 + 104 * row
                point(x, y, 28, c, 0.13)
                oval(x, y, 22, 22, c, 0, 1.3, 0.9)
                glint(x, y, 8, c)
        label(72, 121, "Map A", white, 19)
        label(72, 225, "Map B", white, 19)
        for x, c, s in [(218, q, "Added mass"), (443, p, "Removed mass")]:
            point(x - 13, 290, 6, c)
            label(x, 297, s, c, 18, "start")
    elif k == "polarfly":
        label(96, 55, "Cable loss", white, 20)
        label(397, 55, "Guaranteed chance of short routes", white, 20)
        for i, (fail, prob) in enumerate([(50, 99.91), (52, 99.51), (55, 93.30)]):
            y = 111 + 68 * i
            label(96, y + 7, str(fail) + "%", white, 22)
            rect(175, y - 12, 391, 24, white, 0.19, 5)
            rect(175, y - 12, 391 * prob / 100, 24, (p, p, q)[i], 0.81, 5)
            label(634, y + 7, f"{prob:.2f}%", (p, p, q)[i], 21)
    elif k == "radial":
        divider()
        for j, (n, c) in enumerate([(3, p), (5, q)]):
            x = 180 + 360 * j
            label(x, 51, "Even split" if not j else "Crowded line", white, 21)
            glint(x, 95, 7, c)
            for dx, h in [(-67, n), (67, 6 - n)]:
                path([(x, 95), (x + dx, 119), (x + dx, 173)], c, 2 + h * 1.2, 0.87)
                label(x + dx + (21 if dx < 0 else -21), 154, str(h), white, 21)
                for t in range(h):
                    u = x + dx + (t - (h - 1) / 2) * 24
                    path([(x + dx, 173), (u, 216)], c, 1.5, 0.75)
                    point(u, 216, 6, c)
            label(x, 281, f"{n}² + {6 - n}² = {n**2 + (6 - n) ** 2}", c, 24)
    elif k == "mobius":
        y = lambda v: 259 - 234 * v
        for level in (0, 0.25, 0.5, 0.75, 1):
            path([(104, y(level)), (642, y(level))], white, 1, 0.25)
            label(87, y(level) + 5, f"{level * 100:.0f}%", white, 16, "end")
        pts = [
            (138 + 150 * i, y(v)) for i, v in enumerate((0.337014, 0.512711, 0.655461, 0.820977))
        ]
        path(pts, q, 3)
        for i, (a, b) in enumerate(
            [(0.33738, 0.33892), (0.5145, 0.5142), (0.65856, 0.65796), (0.82120, 0.82128)]
        ):
            x, z = pts[i]
            for dx, val in [(-6, a), (6, b)]:
                point(x + dx, y(val), 5, p)
            label(x, z - 18, str([33.7, 51.3, 65.5, 82.1][i]) + "%", q, 19)
            label(x, 282, 2**i, white, 17)
        label(361, 313, "Width ÷ length", white, 17)
    elif k == "neutrinos":
        for y, tag, r, c in [
            (83, "Counts and mean direction", 1, p),
            (201, "Add the spread in each direction", 0.12237973, q),
        ]:
            label(69, y, tag, white, 21, "start")
            rect(69, y + 20, 573, 29, white, 0.16, 6)
            rect(69, y + 20, 573 * r, 29, c, 0.93, 6)
            label(644, y, f"{100 * r:.2f}%" if r < 1 else "100%", c, 23, "end")
        label(357, 296, "Maximum possible overlap", white, 18)
    elif k == "radiopair":

        def phase(u):
            return 254 - 117 * (u / 2.241) ** 2

        for cycles in (0, 0.5, 1, 1.5):
            y = 254 - cycles * 117
            path([(90, y), (632, y)], white, 1, 0.25)
            label(68, y + 5, f"{cycles:g}", white, 17, "end")
        path([(360 + 91 * u, phase(u)) for u in [i / 40 for i in range(-120, 121)]], p, 3)
        for u in (-2.241, 2.241):
            x = 360 + 91 * u
            glint(x, phase(u), 5, q)
            path([(x, 144), (x, 254)], q, 1, 0.8, 'stroke-dasharray="4 4"')
            label(x, 279, f"{u:+.2f}", q, 18)
        label(360, 279, 0)
        label(360, 44, "Change in relative phase · cycles", white, 20)
        label(360, 310, "Offset from 1 GHz · MHz", white, 17)
    elif k == "fixture":
        for i, (a, b) in enumerate([(382, 372), (526, 514), (744, 688), (1172, 896)]):
            x = 126 + i * 155
            for d, num, tone in [(-27, a, q), (27, b, p)]:
                h = num * 0.154
                rect(x + d - 23, 246 - h, 46, h, tone, 0.86, 4)
                label(x + d, 236 - h, f"{num:,}", tone, 18)
            label(x, 277, str(14 + 2 * i) + " teams", white, 17)
        for u, t, col in [(219, "Published", q), (400, "This study", p)]:
            point(u - 15, 304, 6, col)
            label(u, 311, t, col, 18, "start")
    elif k == "powder":
        x = lambda n: 161 + (n - 1) * 106
        for n, (y, tag, col) in enumerate([(138, "Square", q), (280, "Triangular", p)]):
            path([(148, y), (662, y)], white, 1, 0.42)
            label(79, y - 24, tag, col, 20)
            for u, h in [
                (1, 1),
                (10 / 9, 2),
                (1.5, 1),
                (5 / 3, 2),
                (2, 1),
                (20 / 9, 2),
                (9 / 4, 1),
                (3, 1),
                (10 / 3, 2),
                (4, 1),
                (40 / 9, 2),
                (4.5, 1),
                (5, 2),
                (50 / 9, 4 * (1 - n)),
            ]:
                if h:
                    path([(x(u), y), (x(u), y - h * 23)], col, 2.2)
                if u == 50 / 9:
                    glint(x(u), y - h * 23, 5, col)
        path([(x(50 / 9), 56), (x(50 / 9), 271)], white, 1, 0.4, 'stroke-dasharray="4 6"')
        label(615, 32, "50/9", white, 18)
        label(354, 64, "13 matching rings", white, 19)
        for i in range(1, 6):
            label(x(i), 302, i, white, 15)
        label(387, 323, "Squared radius", white, 15)
    elif k == "ripples":
        y = lambda h: 206 - 144 * h
        path([(56, y(0)), (661, y(0))], white, 1.4, 0.64, 'stroke-dasharray="6 5"')
        values = [0, 1, 0.248719231, -0.350784220]
        for i, title in enumerate(("First crest", "First trough", "Second trough")):
            x = 112 + 181 * i
            a, b = values[i : i + 2]
            rect(x, y(max(a, b)), 129, abs(a - b) * 144, p if i == 0 else q, 0.8, 4)
            if i < 2:
                path([(x + 129, y(b)), (x + 181, y(b))], white, 1.3, 0.82)
            label(
                x + 65, y(max(a, b)) - 12, ["+1.000", "−0.751", "−0.600"][i], p if i == 0 else q, 20
            )
            label(x + 65, 303, title, white, 18)
        label(639, 262, "−0.351", q, 18)
        label(67, 198, "0", white, 17)
    else:
        raise ValueError(k)
