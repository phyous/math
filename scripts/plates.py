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
        for x, c, s in [(207, q, "Longer delay"), (443, p, "Shorter delay")]:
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
    elif k == "pose":
        # Semiaxes 1.7 and 3.6 in units of the tag-circle radius.
        oval(360, 164, 254, 120, p, 0, 1.7, 0.76)
        oval(399, 158, 70, 70, q, 0, 1.6, 0.85)
        for i in range(5):
            t = 2 * pi * i / 5 + 0.14
            x, y = 360 + 254 * cos(t), 164 + 120 * sin(t)
            u, v = 399 + 70 * cos(t - 0.59), 158 + 70 * sin(t - 0.59)
            path([(x, y), (u, v)], white, 1.7, 0.84, 'stroke-dasharray="4 4"')
            glint(x, y, 5, p)
            point(u, v, 5.5, q)
        path([(399, 158), (439, 131), (424, 132), (439, 131), (433, 145)], q, 3)
        label(118, 44, "Fixed anchors", p, 19)
        label(583, 294, "Robot tags", q, 19)
    elif k == "pulsars":
        divider()
        for n in range(2):
            x = 182 + 357 * n
            for i in range(3):
                a = 2 * pi * i / 3 - pi / 2 + (pi if n and i == 0 else 0)
                col = p if i or not n else q
                dx, dy = cos(a), sin(a)
                at = (x + 80 * dx, 148 + 80 * dy)
                path([(x, 148), at], col, 3.5)
                for t in [-0.44, 0.44]:
                    path([at, (at[0] - 15 * cos(a + t), at[1] - 15 * sin(a + t))], col, 3.5)
            point(x, 148, 6, white)
            label(x, 268, ("Balanced", "One reversed")[n], white, 18)
            label(x, 300, ("Below 0.052%", "1.76% in test")[n], (p, q)[n], 22)
    elif k == "leakage":
        path([(63, 241), (658, 241)], white, 1, 0.48)
        for i in range(5):
            energy = 100 / 2**i
            x = 114 + 123 * i
            rect(x - 34, 241 - 1.70 * energy, 68, 1.7 * energy, [q, p, p, p, p][i], 0.91, 4)
            label(x, 228 - 1.7 * energy, f"{energy:g}%", white, 19)
            label(x, 270, 2**i, p, 19)
        label(355, 308, "Possible forecast messages", white, 18)
    elif k == "shaping":
        label(361, 38, "Fraction of the full command", white, 20)
        path([(66, 251), (654, 251)], white, 1.1, 0.61)
        for i in range(9):
            x = 92 + 67 * i
            a = 5 - abs(4 - i)
            y = 251 - 33 * a
            path([(x, 251), (x, y)], p, 4)
            glint(x, y, 5, q)
            label(x, y - 16, f"{a}/25", q, 17)
            if i % 2 == 0:
                label(x, 277, f"{i / 5:g}", white, 16)
        label(360, 311, "Time in fundamental periods", white, 17)
    elif k == "alias":
        from math import log10

        def horizon(lg):
            return 96 + 88 * (lg - 8)

        path([(96, 158), (624, 158)], white, 1, 0.75)
        for i in range(8, 15):
            x = horizon(i)
            path([(x, 149), (x, 166)], white, 1.2, 0.82)
            label(x, 189, ["100M", "1B", "10B", "100B", "1T", "10T", "100T"][i - 8], white, 16)
        for i, (v, t, r, c) in enumerate(
            [
                (3.6e8, "Two delays", "360 million suffice", p),
                (6e13, "One delay", "60 trillion fall short", q),
            ]
        ):
            x = horizon(log10(v))
            a = 158 + 394 * i
            path([(x, 158), (x, 102 + 110 * i), (a, 102 + 110 * i)], c, 2)
            glint(x, 158, 6, c)
            label(a, 56 + 193 * i, t, c, 18)
            label(a, 84 + 193 * i, r, white, 21)
    elif k == "compass":
        divider()
        for i in range(2):
            x, y = 182 + i * 358, 147
            oval(x, y, 108, 108, p, 0, 1.5, 0.7)
            path([(x - 122, y), (x + 122, y)], white, 1, 0.27)
            path([(x, y - 122), (x, y + 122)], white, 1, 0.27)
            for s in [-1, 1]:
                for t in [-1, 1]:
                    dx, dy = s / sqrt(24), t * sqrt(23 / 24)
                    if i:
                        if s < 0:
                            continue
                        dx, dy = dx * dx - dy * dy, 2 * dx * dy
                    u, v = x + 108 * dx, y + 108 * dy
                    path([(x, y), (u, v)], q, 2 + 2 * i, 0.91)
                    glint(u, v, 5, q)
                    if i:
                        label(u - 23, v + 6, "×2", q, 17)
            point(x, y, 4, white)
            label(x, 296, ["Four points", "Doubled angles"][i], white, 20)
    elif k in ("albedo", "horizons"):
        if k == "albedo":
            rows = [("Planet A", 0.54, "54%"), ("Planet B", 0.41, "≈41%")]
            msg = "Share of sunlight absorbed"
            maxbar = 1
        else:
            rows = [("Ionization fixed", 0.22305, "22.3%"), ("Gas responds", 0.1435, "14.35%")]
            msg = "Added share of total energy"
            maxbar = 0.30
        label(360, 51, msg, white, 21)
        for i, (tag, nm, show) in enumerate(rows):
            y = 97 + 103 * i
            col = [q, p][i]
            label(90, y, tag, white, 20, "start")
            rect(90, y + 17, 539, 28, white, 0.17, 5)
            rect(90, y + 17, 539 * nm / maxbar, 28, col, 0.9, 5)
            label(628, y, show, col, 21, "end")
        for x, s in [(90, "0%"), (360, f"{50 * maxbar:g}%"), (628, f"{100 * maxbar:g}%")]:
            label(x, 282, s, white, 16)
    elif k == "traps":
        for x in range(8):
            for y in range(4):
                a, b = 144 + x * 55, 50 + y * 55
                pale = (x + y) % 2
                rect(a, b, 53, 53, p, 0.12 + 0.45 * pale, 4)
                if x % 2 == 0 and y == x % 4:
                    glint(a + 26, b + 26, 8, q)
                    oval(a + 26, b + 26, 17, 17, q, 0, 1.4, 0.9)
        for x in (103, 620):
            path([(x, 73), (x, 245)], p, 1, 0.55, 'stroke-dasharray="4 6"')
        label(360, 308, "Opposite edges connect", white, 18)
    elif k == "diode":
        for i, col in enumerate((p, q, white, "#d6a0db")):
            u = 78 + 140 * i
            rect(u, 58, 138, 197, col, 0.085, 2)
            label(u + 70, 40, "Layer " + str(i + 1), col, 18)
            path(
                [
                    (78 + 560 * t, 255 - 244 * ((t - (i + 0.5) / 4) ** 2 + 1 / 192))
                    for t in [j / 160 for j in range(161)]
                ],
                col,
                2.5,
                0.87,
            )
            glint(u + 70, 255 - 244 / 192, 4, col)
        path([(78, 51), (78, 262), (640, 262)], white, 1, 0.67)
        for x, t in [(78, "Cold"), (358, "Temperature"), (638, "Hot")]:
            label(x, 298, t, white, 17)
    elif k == "cusp":
        for y, stop, caption in [
            (86, 0.54, "Just past the transition"),
            (230, 0.82, "Closer to the threshold"),
        ]:
            label(360, y - 59, caption, white, 18)
            for d, c in [(-1, p), (1, q)]:
                for j in range(34):
                    t = j / 33
                    r = 46 / (1 + 3.25 * t * t)
                    f = 1 / (1 + 2.71828 ** (-29 * (t - stop)))
                    oval(
                        360 + d * 298 * t,
                        y,
                        8,
                        r,
                        c,
                        a=0.19 + 0.65 * f,
                        w=1.3,
                        fill=c if f > 0.6 else "none",
                    )
                for a in [-1, 1]:
                    path(
                        [
                            (360 + d * 298 * t / 90, y + a * 46 / (1 + 3.25 * (t / 90) ** 2))
                            for t in range(91)
                        ],
                        c,
                        1.7,
                        0.91,
                    )
                glint(360 + d * 298 * stop, y, 4.7, c)
    elif k == "timetable":
        A = (270, 167)
        B = (450, 167)
        path([A, B], q, 2, 0.9)
        for j, x in enumerate([112, 208, 305, 415, 512, 608]):
            for y in [72, 262]:
                if j < 4:
                    path([(x, y), A], p, 1.8, 0.7)
                if j >= 2:
                    path([(x, y), B], p, 1.8, 0.7)
                point(x, y, 9, p)
        for x, y in [A, B]:
            glint(x, y, 12, q)
        label(360, 36, "Arrival and departure times", white, 18)
        label(360, 311, "Every rule touches a gold event", q, 17)
    elif k in ("spectra", "coronagraph"):
        is_line = k == "spectra"
        bars = (
            [
                ("All eleven lines", 0.983, "0.983 ppm"),
                ("Without the Werner line", 23.715, "23.715 ppm"),
            ]
            if is_line
            else [
                ("Correct radius • limiting ratio", 34.26, "34.26×"),
                ("Star extends 20% farther • edge test", 4.573, "4.57×"),
            ]
        )
        scale = 430 / max(z for _, z, _ in bars)
        for j, (name, z, sz) in enumerate(bars):
            col = (p, q)[j]
            y = 70 + 127 * j
            label(76, y, name, white, 20, "start")
            rect(76, y + 20, 430, 35, col, 0.1, 5)
            rect(76, y + 20, scale * z, 35, col, 0.89, 5)
            label(648, y + 45, sz, col, 21, "end")
        label(
            360,
            302,
            "Smaller error is better" if is_line else "Higher means less glare in the new filter",
            white,
            17,
        )
    elif k == "laminate":
        word = "0123023011011032123223033210122301033032321012302011011223031032"
        palette = [p, q, white, "#cd9afa"]
        for j, a in enumerate(map(int, word)):
            x = 70 + 9.08 * j
            rect(x, 96, 7.95, 119, palette[a], 0.93, 2)
            if j in (5, 48, 49, 60):
                path([(x - 0.6, 210), (x - 0.6, 230)], q, 1.75)
                point(x - 0.6, 232, 4, q)
        for j, tx in enumerate(["0°", "+45°", "90°", "−45°"]):
            x = 138 + j * 136
            point(x, 47, 7, palette[j])
            label(x + 16, 53, tx, palette[j], 18, "start")
        label(68, 277, "Center", white, 18, "start")
        label(654, 277, "Face", white, 18, "end")
        label(360, 277, "64 layers", q, 19)
    elif k == "twist":
        start = 81
        stop = 629

        def xt(t):
            return stop + 342 * t

        path([(start, 164), (stop, 164)], white, 2, 0.66)
        for t in (-1.5, -1, -0.5, 0):
            x = xt(t)
            path([(x, 156), (x, 172)], white, 1.8)
            label(x, 199, str(t).replace("-", "−"), white, 17)
        for x, tx in [(xt(-1.4), "Wave saved"), (xt(-0.1), "Wave lost")]:
            glint(x, 164, 7, p)
            label(x, 124, tx, p, 18)
        u = xt(-0.75)
        path([(u, 90), (u, 236)], q, 2.4)
        label(u, 68, "Repair deadline", q, 19)
        path([(u, 236), (u, 246), (stop, 246), (stop, 236)], q, 1.6)
        label((u + stop) / 2, 277, "0.75 coupling times", q, 17)
        label(stop + 14, 68, "Half turn", white, 18, "end")
        path([(stop, 85), (stop, 235)], white, 1, 0.75, 'stroke-dasharray="4 5"')
    elif k == "watch":
        divider()
        for n, cx in [(9, 188), (10, 533)]:

            def xy(i, j, n=n, cx=cx):
                return cx + 22 * (i - (n - 1) / 2), 158 + 22 * (j - (n - 1) / 2)

            for i, j in product(range(n), repeat=2):
                point(*xy(i, j), 2.5, p, 0.66)
            if n == 9:
                route = [(i, 3) for i in range(2, 7)] + [(i, 4) for i in reversed(range(2, 7))]
            else:
                route = [(i, j if i % 2 == 0 else 1 - j) for i in range(10) for j in [0, 1]]
            if n == 10:
                route = [(i, j + 4) for i, j in route]
            path(
                [xy(i, j) for i, j in route + route[:1]]
                if n == 9
                else [xy(i, j) for i, j in route],
                q,
                2.7,
            )
            if n == 10:
                for i, t in [(0, -1), (9, 10)]:
                    path([xy(i, 4), xy(t, 4)], q, 2.5, 1, 'stroke-dasharray="4 5"')
            for i, j in route:
                point(*xy(i, j), 4.5, q)
            label(
                cx,
                299,
                str(n) + " × " + str(n) + " grid   ·   " + str(len(route)) + " steps",
                white,
                18,
            )
    elif k == "plasma":
        for y, x, c, title in [
            (88, 183, p, "First atmosphere"),
            (220, 537, q, "Second atmosphere"),
        ]:
            label(78, y - 31, title, white, 20, "start")
            path([(76, y), (644, y)], c, 2.2, 0.7)
            for i in range(15):
                a = 76 + i * 568 / 14
                path([(a, y - 6), (a, y + 6)], c, 1, 0.66)
            glint(x, y, 8, c)
            path([(x, y), (x, 154)], c, 1, 0.75, 'stroke-dasharray="4 4"')
        path([(183, 145), (183, 157), (537, 157), (537, 145)], white, 1.6)
        label(360, 142, "766 meters", q, 19)
        label(644, 283, "Increasing height  →", white, 18, "end")
    elif k == "hall":
        divider()
        for i, (x0, t, radius) in enumerate(
            ((159, 0.8773826753, 0.8773826753), (514, 1.0959618716, 0.7749620713))
        ):
            for eps, eta in product([-1, 1], repeat=2):
                path(
                    [
                        (x0 + eps * 58 * v, 152 - eta * 58 / v)
                        for v in [0.5 + j / 80 for j in range(121)]
                    ],
                    p,
                    2.5,
                )
                for _ in range(116):
                    a, b = rng.uniform(0.5, 2), rng.uniform(0.5, 2)
                    if a * b > 1:
                        point(x0 + 58 * eps * a, 152 - 58 * eta * b, 1.4, p, 0.34)
            if i:
                path([(x0 - 116, 268), (x0 + 116, 36)], q, 2)
                for v in range(-8, 9):
                    point(x0 + v * 7, 152 - v * 7, 2.2, q)
            glint(x0, 152, 3.8, q)
            point(x0 + 58 * t, 152, 58 * radius, white, 0.09)
            oval(x0 + 58 * t, 152, 58 * radius, 58 * radius, white, 0, 2)
            label(x0 + 58 * t, 158, f"{radius:.3f}", white, 17)
            label(x0 + 18, 304, ("Large cells only", "All cell sizes")[i], white, 20)
    elif k == "shearlayers":
        stops = [0.17, 0.42, 0.88, 1.24, 1.83, 2.89]

        def gap(t):
            g = sin(t)
            for a in stops:
                g *= cos(t) - cos(a)
            return abs(g)

        peak = 2.3510569386

        def loc(t):
            return (68 + 592 * t / pi, 247 - 184 * gap(t) / gap(peak))

        for n in range(5):
            y = 247 - 46 * n
            path([(68, y), (660, y)], white, 1, 0.24)
        label(68, 39, "Disagreement", white, 18, "start")
        label(660, 292, "Frequency →", white, 19, "end")
        path([loc(i * pi / 800) for i in range(801)], p, 3)
        for t in stops:
            x, y = loc(t)
            glint(x, y, 4.4, q)
        x, y = loc(peak)
        glint(x, y, 5.1, white)
        label(x - 19, y, "Full mismatch", white, 17, "end")
    elif k == "magnet":
        divider()
        for j, w in enumerate(["AABABBAABBAB", "AABABBABAABB"]):
            x0 = 182 + 355 * j
            pts = [(x0 + 108 * sin(i * pi / 6), 149 - 108 * cos(i * pi / 6)) for i in range(12)]
            for i, c in enumerate(w):
                path([pts[i], pts[(i + 1) % 12]], q if c == "A" else p, 7)
            for i, (x, y) in enumerate(pts):
                if i in [0, 3]:
                    glint(x, y, 8, white)
                else:
                    point(x, y, 4, "#173143")
            path([pts[0], pts[3]], white, 1.5, 0.7, 'stroke-dasharray="5 5"')
            label(x0, 163, "3 links", white, 19)
            label(x0, 299, ("First ring", "Second ring")[j], q, 20)
    elif k == "averaging":
        for i, (case, n) in enumerate(
            [("No misses", 10), ("One round missed", 11), ("One pair missed", 20)]
        ):
            y = 85 + 80 * i
            label(224, y + 6, case, white, 19, "end")
            for j in range(n):
                rect(250 + 19 * j, y - 17, 15, 34, p if j < 10 else q, 1, 3)
            label(270 + 19 * n, y + 7, n, white, 22)
    elif k == "helicity":
        divider()
        for n, s in enumerate([-1, 1]):
            x = 178 + 362 * n
            for t in range(8):
                u = t * pi / 4
                a, b = x + 98 * cos(u), 149 + 98 * sin(u)
                path(
                    [(a - 12 * cos(u), b - 12 * sin(u)), (a + 12 * cos(u), b + 12 * sin(u))],
                    white,
                    0.9,
                    0.35,
                )
            oval(x, 149, 98, 98, p, 0, 3)
            for h in [1, -1]:
                a, b = x + h * 98, 149
                path([(a - 11, b - 14 * s * h), (a, b + 4 * s * h), (a + 11, b - 14 * s * h)], q, 4)
            label(x, 163, "+" if s < 0 else "−", q, 48)
            label(x, 299, ("Counterclockwise", "Clockwise")[n], white, 19)
    elif k == "faircuts":
        for j in range(6):
            x = 97 + j * 105
            a = j in (1, 5)
            col = p if a else q
            rect(x - 41, 108, 82, 106, col, 0.13, 8)
            rect(x - 41, 108, 82, 9, col, 1, 3)
            label(x, 178, 1 + 2 * (j % 2), white, 34)
            if j in (1, 2, 5):
                path([(x - 52, 71), (x - 52, 248)], white, 2, 0.84, 'stroke-dasharray="5 5"')
            label(x, 250, "A" if a else "B", col, 19)
        label(360, 55, "6 units each", white, 20)
    elif k == "collapse":
        for j in range(4):
            x = 114 + j * 164
            point(x, 108, 44, p, 0.13)
            oval(x, 108, 44, 44, p, 0, 2.2)
            point(x - 16, 92, 6, white, 0.52)
            if j < 3:
                path([(x + 52, 108), (x + 112, 108)], q, 1.5)
                label(x + 82, 92, "ABC"[j], q, 22)
        path([(47, 154), (673, 154)], white, 1, 0.45)
        for j, t in enumerate("ABABCBCB"):
            x = 111 + j * 71
            rect(x - 26, 208, 52, 50, p if j < 4 else q, 0.14, 7)
            label(x, 241, t, p if j < 4 else q, 24)
        label(360, 296, "One cycle", white, 18)
    elif k == "supports":
        divider()
        for n, r in enumerate([0.35355339, 0.27781593]):
            x = 182 + 355 * n
            oval(x, 149, 112, 112, white, 0, 1, 0.6)
            for j in range(8):
                a = j * pi / 4
                if n:
                    path(
                        [
                            (x + 112 * cos(a + b * pi / 180), 149 + 112 * sin(a + b * pi / 180))
                            for b in range(-5, 6)
                        ],
                        q,
                        7,
                        0.68,
                    )
                point(x + 112 * cos(a), 149 + 112 * sin(a), 5, q)
            point(x, 149, 112 * r, p, 0.21)
            oval(x, 149, 112 * r, 112 * r, p, 0, 2)
            label(x, 155, f"{r:.1%}", white, 16)
            label(x, 301, ("Exact placement", "±5° allowed")[n], white, 20)
    elif k == "origami":
        for j in range(12):
            a = (j - 3) * pi / 6
            col = q if j <= 3 else p
            x, y = 332 + 135 * cos(a), 162 + 135 * sin(a)
            path([(332, 162), (x, y)], col, 2.1)
            if j in (0, 1, 2, 4, 6, 8, 10):
                b = a + pi / 12
                glint(332 + 99 * cos(b), 162 + 99 * sin(b), 5.3, col)
                path(
                    [
                        (332 + 131 * cos(a + t * pi / 120), 162 + 131 * sin(a + t * pi / 120))
                        for t in range(21)
                    ],
                    col,
                    4,
                    0.87,
                )
        label(509, 93, "4 creases", q, 20, "start")
        label(509, 120, "3 switches", white, 18, "start")
        path([(454, 112), (494, 112)], q, 1.2, 0.72)
        label(150, 211, "4 pairs", p, 20, "end")
        label(150, 238, "4 switches", white, 18, "end")
        path([(170, 215), (206, 215)], p, 1.2, 0.72)
    elif k == "rockloss":
        for i, (limit, n) in enumerate([("1%", 4), ("0.1%", 6), ("0.01%", 7), ("0.001%", 8)]):
            x = 145 + 144 * i
            y = 244 - n * 23
            rect(x - 34, y, 68, 244 - y, q if i == 1 else p, 0.9, 4)
            label(x, y - 13, n, white, 21)
            label(x, 283, limit, white, 19)
        path([(69, 245), (651, 245)], white, 1, 0.56)
    elif k == "blockade":
        for i, word in enumerate(["VBBVV", "VBVBV"]):
            y = 96 + 129 * i
            for j, c in enumerate(word):
                x = 136 + 112 * j
                col = q if c == "B" else p
                rect(x - 49, y - 38, 98, 76, col, 0.20 if c == "B" else 0.08, 8)
                for dx in [-18, 18]:
                    oval(x + dx, y, 11, 11, col, 0, 1.5, 0.9)
                if c == "B":
                    glint(x - 18, y, 6, q)
            if i == 0:
                path([(x0, 146) for x0 in [199, 409]], q, 1.7)
                path([(266, y), (342, y)], q, 1.6, 0.8, 'stroke-dasharray="4 4"')
                label(304, 43, "An extra move", q, 18)
            else:
                label(360, 296, "Separated", white, 18)
    elif k == "darkwind":
        oval(350, 162, 214, 104, p, 0, 2.8)
        for j in range(18):
            t = 2 * pi * j / 18
            x = 350 + 214 * cos(t)
            y = 162 + 104 * sin(t)
            oval(x, y, 34, 14, q, -46, 1.6, 0.83)
            point(x, y, 2.7, white)
        path([(357, 173), (438, 95)], white, 0.8, 0.5, 'stroke-dasharray="3 4"')
        label(350, 152, "Annual orbit", white, 21)
        label(350, 186, "Daily spin", q, 21)
    elif k == "rainflow":
        divider()
        for j in [0, 1]:
            x = 182 + 356 * j
            for i in range(64):
                a, b = x - 108 + i % 8 * 27, 33 + i // 8 * 27
                rect(a, b, 23, 23, white, 0.11, 3)
                f = min(1, max(0, (4095 if j == 0 else 176) / 64 - i))
                if f:
                    rect(a, b + 23 * (1 - f), 23, 23 * f, p if j == 0 else q, 0.94, 3)
            label(x, 293, "4,095 bits" if j == 0 else "176 bits", white, 22)
    elif k == "pump":
        divider()
        for j in [0, 1]:
            x = 182 + j * 355
            pts = [(x, 161), (x, 41), (x - 112, 236), (x + 112, 236)]
            for a in range(4):
                for b in range(a + 1, 4):
                    path([pts[a], pts[b]], q if a == 0 and j else p, 4 if a == 0 and j else 2.4)
            for a, b in pts:
                glint(a, b, 7.3, white)
            label(x, 293, ("2 settings", "3 settings")[j], white, 21)
    elif k == "dustscreen":
        divider()
        for j, (t, values) in enumerate(
            [("Perfect data", (7.665, 2.722)), ("5 nK error", (34.465, 34.465))]
        ):
            x = 179 + 360 * j
            label(x, 43, t, white, 20)
            for i, v in enumerate(values):
                x1 = x - 65 + 130 * i
                y = 245 - v * 4.35
                rect(x1 - 38, y, 76, 245 - y, (p, q)[i], 0.92, 4)
                label(x1, y - 10, f"{v:.3f}", white, 18)
                label(x1, 282, ("4 bands", "+270 GHz")[i], white, 18)
    elif k == "scatter":

        def cont(t):
            return (25 + 35 * t) / 18

        def disc(t):
            return min((563 + 732 * t / max(0.000001, 1 - t)) / 441, 197 / 75)

        def xy(t, v):
            return (68 + 575 * t, 258 - 101 * (v - 1.15))

        for t in (0, 0.25, 0.5, 0.75, 1):
            x, _ = xy(t, 0)
            path([(x, 35), (x, 258)], white, 0.8, 0.25)
            label(x, 284, f"{t:.0%}", white, 17)
        rect(68 + 575 * 99 / 343, 35, 575 * (557 / 875 - 99 / 343), 223, q, 0.08)
        for func, c in [(cont, p), (disc, q)]:
            path([xy(t / 500, func(t / 500)) for t in range(501)], c, 3)
        for t in [99 / 343, 557 / 875]:
            glint(*xy(t, disc(t)), 4.5, white)
        label(274, 91, "Grid 13", q, 19)
        label(562, 208, "Continuous", p, 19)
        path([(537, 190), (517, 111)], p, 1.2, 0.75)
        label(355, 314, "Stress retained", white, 18)
    elif k == "stump":
        for i, (name, n) in enumerate(
            [("Absolute error", 2), ("Squared error", 3), ("Fourth powers", 13.48025)]
        ):
            y = 84 + i * 81
            label(210, y + 6, name, white, 19, "end")
            rect(233, y - 16, 26 * n, 32, q if i == 2 else p, 0.96, 4)
            label(249 + 26 * n, y + 7, "13.48×" if i == 2 else f"{n}×", white, 21, "start")
    elif k == "corridors":
        divider()
        for i, x0 in enumerate([184, 536]):
            s = 66
            for a, b in product(range(4), range(4)):
                x = x0 + s * (a - 1.5)
                y = 151 + s * (b - 1.5)
                rr = (0.4 if i == 0 else 0.25) * s
                point(x, y, rr, p, 0.22)
                oval(x, y, rr, rr, p, 0, 1.5, 0.87)
            path([(x0 - 144, 151), (x0 + 144, 151)], white, 2)
            if i:
                path([(x0 - 142, 260), (x0 + 99, 19)], q, 2.8)
            label(x0, 302, ("Larger obstacles", "Smaller obstacles")[i], white, 19)
    elif k == "visible":
        divider(334)
        counts = 0
        for i, j in product(range(15), repeat=2):
            good = not ((i % 3 < 2 and j % 3 == 0) or (i % 5 < 2 and j % 5 == 0))
            counts += int(good)
            point(
                60 + 16 * i,
                45 + 16 * j,
                4.8 if good else 2.4,
                p if good else white,
                0.96 if good else 0.22,
            )
        assert counts == 161
        label(172, 302, "161 of 225 cells", p, 18)
        label(526, 66, "Intensity numerator", white, 20)
        for j, (val, col, name) in enumerate(
            [(2.618034, q, "Printed"), (0.381966, p, "Direct count")]
        ):
            y = 131 + 96 * j
            label(379, y - 11, name, col, 19, "start")
            label(670, y - 11, f"{val:.3f}", white, 20, "end")
            rect(379, y, 291, 23, white, 0.08, 4)
            rect(379, y, 291 * val / 2.618034, 23, col, 0.95, 4)
    elif k == "induced":
        rect(360, 40, 284, 230, p, 0.07, 5)
        for j in range(5):
            x = 76 + 142 * j
            path([(x, 40), (x, 270)], white, 1, 0.29, 'stroke-dasharray="4 7"')
            label(x, 298, f"{j / 2:g}")
        for y, start, stop, name, col in [
            (85, 0.35, 0.6, "Where inputs differ", q),
            (166, 0.1, 1, "Full input", p),
            (247, 0, 1.6, "Where signals can differ", q),
        ]:
            label(80, y - 18, name, col, 19, "start")
            rect(76 + 284 * start, y, 284 * (stop - start), 11, col, 0.84, 5)
            point(76 + 284 * stop, y + 5.5, 7, col)
            label(91 + 284 * stop, y + 12, f"{stop:g}", white, 20, "start")
    elif k == "slide":
        for j, (n, name, col) in enumerate(
            [(36840, "Two tokens  ·  upper bound", p), (72695, "Three tokens  ·  forced moves", q)]
        ):
            y = 91 + j * 134
            label(65, y - 21, name, white, 21, "start")
            label(656, y - 20, f"{n:,}", col, 27, "end")
            path([(69, y + 16), (655, y + 16)], white, 1, 0.32)
            for v in range(19):
                x = 69 + 586 * v / 18
                point(x, y + 16, 2.4, white, 0.6)
            path([(69, y + 16), (69 + 586 * n / 72695, y + 16)], col, 5, 0.84)
            glint(69 + 586 * n / 72695, y + 16, 8, col)
        label(360, 299, "Board size  ·  9,210 spaces")
    elif k == "spiders":
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            path([(228, 165), (228 + 132 * a, 165 + 132 * b)], white, 2, 0.5)
            for idx in range(1, 7):
                x, y = 228 + a * idx * 22, 165 + b * idx * 22
                if (a, idx) == (1, 1):
                    glint(x, y, 7, q)
                    oval(x, y, 10, 10, q, 0, 1, 0.9)
                elif idx <= (5 if a == 1 else 3):
                    point(x, y, 6, p)
                else:
                    oval(x, y, 6, 6, white, 0, 1.5, 0.8, fill="#08141d")
        point(228, 165, 6, p)
        for j, (name, col) in enumerate(
            [("First call", q), ("Reached", p), ("Still waiting", white)]
        ):
            y = 100 + 65 * j
            if j == 2:
                oval(480, y, 7, 7, white, 0, 1.5, 0.8)
            else:
                point(480, y, 7, col)
            label(506, y + 7, name, white, 21, "start")
    elif k == "ladder":
        for j, holes in enumerate([(), (3, 7)]):
            y = 101 + j * 146
            col = (p, q)[j]
            label(78, y - 49, f"{10 - len(holes)} guests", col, 20, "start")
            rect(76, y - 5, 568, 10, white, 0.12, 5)
            used = 0
            for i in range(1, 11):
                x = 99 + 58 * (i - 1)
                if i in holes:
                    rect(x - 20, y - 42, 40, 84, q, 0.1, 18)
                for r in (0, 1):
                    z = y - 25 + 50 * r
                    if i not in holes and r == used % 2:
                        point(x, z, 12, col)
                    else:
                        oval(x, z, 12, 12, white, 0, 1.3, 0.45)
                if i not in holes:
                    used += 1
    elif k == "hyperhole":
        for y, name, c, v in [(92, "Neumann", p, 0.3812056), (217, "Dirichlet", q, 0.0077327)]:
            label(72, y - 20, name, c, 23, "start")
            label(648, y - 20, f"{v:.5f}", white, 23, "end")
            rect(72, y, 576, 26, white, 0.11, 3)
            rect(72, y, v * 1440, 26, c, 0.96, 3)
        for j in range(5):
            x = 72 + 144 * j
            path([(x, 254), (x, 263)], white, 1, 0.6)
            label(x, 288, f"{j / 10:g}", white, 17)
    elif k == "siting":
        for idx, (name, n, col) in enumerate(
            [
                ("Earlier individual bound", 3 / (2 - sqrt(3)), white),
                ("One customer", 4, p),
                ("Group guarantee", 7, q),
            ]
        ):
            y = 74 + 95 * idx
            label(65, y - 14, name, col, 20, "start")
            label(655, y - 13, ("11.20" if idx == 0 else str(n)) + " ×", white, 23, "end")
            rect(65, y, 590, 20, white, 0.08, 4)
            rect(65, y, 590 * n / 12, 20, col, 0.83, 4)
    elif k == "phonons":
        for i, n in enumerate((35, 63, 49)):
            y = 76 + 90 * i
            label(57, y + 7, f"{n} particles", white, 21, "start")
            for j in range(9):
                x = 220 + 44 * j
                if j < 7:
                    point(x, y, 11, p)
                elif j < 7 + i:
                    glint(x, y, 11, q)
                else:
                    oval(x, y, 11, 11, white, 0, 1, 0.35)
            label(658, y + 8, str(7 + i), white, 26)
    elif k == "clockwalk":

        def sx(v):
            return 75 + (v - 0.35) * 570 / 0.27

        b = sx(0.484846237)
        rect(75, 141, b - 75, 47, p, 0.28, 5)
        rect(b, 141, 645 - b, 47, q, 0.28, 5)
        path([(75, 165), (b, 165)], p, 3)
        path([(b, 165), (645, 165)], q, 3)
        path([(b, 64), (b, 241)], white, 1.7, 0.9, 'stroke-dasharray="6 5"')
        label(b, 48, "≈ 0.485", white, 24)
        for t, col, desc in [(0.45, p, "Possible"), (0.52, q, "Impossible")]:
            glint(sx(t), 165, 8, col)
            label(sx(t), 124, str(t), col, 20)
            label(sx(t) + (-56 if t < 0.48 else 56), 230, desc, col, 22)
        label(360, 292, "Timing uncertainty", white, 19)
    elif k == "warehouse":
        for x in (187, 533):
            h = x - 101
            for i in range(4):
                for y in (80, 182):
                    rect(h + 15 + 47 * i, y, 31, 48, p, 0.18, 3)
            path([(h, 254), (h, 56), (h + 205, 56), (h + 205, 254), (h, 254)], p, 4, 0.95)
            path([(h, 150), (x + 23, 150)], q, 4, 0.96)
            path([(x - 8, 144), (x, 150), (x - 8, 156)], q, 2.5)
            if x > 300:
                path([(x + 23, 150), (x + 23, 163), (h, 163)], q, 4, 0.96)
                path([(x - 53, 157), (x - 61, 163), (x - 53, 169)], q, 2.5)
            glint(x + 23, 150, 7, q)
            point(h, 254, 7, white)
            label(h, 281, "Depot", white, 16)
            label(x + 23, 32, "One way" if x < 300 else "Out and back", white, 20)
        divider()
    elif k == "crescent":
        divider()
        for x, angle, t in [(182, 90, "1×"), (534, 9.5, "25.7×")]:
            oval(x, 149, 114, 114, p, 0, 1, 0.58, "#091722")
            for d in (-64, -28, 28, 64):
                w = sqrt(114**2 - d * d)
                path([(x - w, 149 + d), (x + w, 149 + d)], p, 0.8, 0.28)
            for r in (42, 82):
                oval(x, 149, r, 114, p, 0, 1, 0.27)
            boundaries = [
                (x + 114 * cos(a * pi / 160) * f, 149 + 114 * sin(a * pi / 160))
                for f, s in [(1, 1), (cos(angle * pi / 180), -1)]
                for a in range(-80 * s, 81 * s, s)
            ]
            coords = " ".join(f"{u:.2f},{v:.2f}" for u, v in boundaries)
            elem(f'<polygon points="{coords}" fill="{q}" stroke="{q}" stroke-width=".9"/>')
            label(x, 302, t + " information", white, 21)
    elif k == "flyby":
        for x, n, t in [(135, 94, "One flyby"), (360, 118, "Two arcs"), (585, 121, "With spin")]:
            label(x, 53, t, white, 20)
            for j in range(121):
                a, b = x + (j % 11 - 5) * 16, 158 + (j // 11 - 5) * 16
                if j < n:
                    point(a, b, 5.2, p if j < 94 else q)
                else:
                    oval(a, b, 4.6, 4.6, white, 0, 1.1, 0.62)
            label(x, 285, str(n) + " / 121", white, 23)
    elif k == "scaffolds":
        divider()
        for x in (181, 539):
            xs = [x + 13.5 * (i - 3.5) for i in range(8)]
            y = 49
            rect(x - 104, 265, 208, 7, white, 0.52, 2)
            rect(x - 68, 31, 136, 16, white, 0.18, 5)
            for t in xs:
                point(t, y, 4, white)
            if x > 300:
                for gap in (9, 18, 36):
                    nxt = []
                    for i in range(0, len(xs), 2):
                        c = (xs[i] + xs[i + 1]) / 2
                        path([(xs[i], y), (c, y + gap), (xs[i + 1], y)], q, 3)
                        nxt.append(c)
                    y += gap
                    xs = nxt
            for t in xs:
                path([(t, y), (t, 265)], p if x < 300 else q, 3.1, 0.98)
            label(x, 302, "192 units" if x < 300 else "47 units", white, 22)
    elif k == "pickup":
        divider()
        for x, t in ((185, "Growing"), (535, "Fading")):
            path([(x - 141, 169), (x + 141, 169)], white, 1, 0.48)
            col = q if x == 185 else p
            for sign in (-1, 1, 0):
                trace = []
                for i in range(501):
                    v = i / 500
                    amp = 112 * 12 ** (v - 1 if x == 185 else -v)
                    trace.append((x - 141 + 282 * v, 169 + amp * (sign or sin(10 * pi * v))))
                if sign:
                    path(trace, col, 1.6, 0.62, 'stroke-dasharray="4 6"')
                else:
                    path(trace, col, 3.1, 0.96)
            label(x, 35, t, col, 21)
    elif k == "corner":
        for i, (n, d) in enumerate(zip(("3", "4", "5–27", "28–52", "53+"), (17, 13, 11, 9, 7))):
            x = 106 + 127 * i
            rect(x - 43, 245 - d * 11, 86, d * 11, p if i != 1 else q, 0.76, 4)
            label(x, 235 - d * 11, d, white, 22)
            label(x, 274, n, white, 18)
        label(360, 311, "Number of coordinates", white, 18)
    elif k == "polyspectra":
        for i, n in enumerate((2, 20, 30, 37)):
            x = 135 + 150 * i
            rect(x - 43, 52, 86, 200, white, 0.1, 5)
            rect(x - 43, 252 - 5 * n, 86, 5 * n, p if i < 3 else q, 0.85, 4)
            label(x, 240 - 5 * n, f"{n} / 40", white, 20)
            label(x, 282, f"{12 * 2**i} points", white, 17)
    elif k == "tides":
        x = 229
        oval(x, 164, 133, 133, p, 0, 2, 0.88, p)
        for i in range(67, 0, -1):
            point(x, 164, i, "#071623", 0.025 if i < 67 else 0.34)
        oval(x, 164, 66.5, 66.5, white, 0, 1.5, 0.95)
        for r, t, y in [(42, "Dense interior", 122), (103, "Uniform outer layer", 219)]:
            b = 164 + (-0.4 if y < 164 else 0.4) * r
            a = x + sqrt(r**2 - (b - 164) ** 2)
            path([(a, b), (375, y), (415, y)], white, 1.7, 0.95)
            point(a, b, 4.2, white)
            label(433, y + 6, t, white, 20, "start")
    elif k == "catalyst":
        label(57, 37, "Efficiency", white, 18, "start")
        label(661, 37, "States in the helper", white, 18, "end")
        for i, (t, f) in enumerate(
            zip(("1–2", "3–10", "11–18", "19–41"), (0.5, 2 / 3, 15 / 22, 13 / 19))
        ):
            x = 83 + 151 * i
            y = 258 - 242 * f
            rect(x, y, 100, 258 - y, q if i in (0, 1) else p, 0.76, 4)
            label(x + 50, 293, t, white, 20)
            label(x + 50, y - 13, f"{100 * f:.1f}%", white, 22)
    elif k == "coverage":

        def guarantee(t):
            return 100 if t == 50 else min(3 * t, 2 * t + 20, t + 50)

        def position(t):
            return (84 + t * 11, 268 - guarantee(t) * 2.2)

        for n in (0, 25, 50, 75, 100):
            y = 268 - n * 2.2
            path([(84, y), (634, y)], p, 1, 0.35)
            label(68, y + 6, n, white, 16, "end")
        path([position(t) for t in range(51)], p, 2, 0.95)
        for t in range(51):
            a, b = position(t)
            point(a, b, 3, p)
            if t % 10 == 0:
                label(a, 293, t, white, 16)
        a, b = position(35)
        glint(a, b, 6, q)
        path([(a, b + 8), (a, 162), (a + 20, 162)], q, 1.5, 0.95)
        label(a + 29, 168, "35 reach 85", q, 18, "start")
        label(85, 31, "People reached", white, 17, "start")
        label(634, 318, "Messengers", white, 16, "end")
    elif k == "ford":
        from math import gcd

        y = 272
        path([(58, y), (662, y)], white, 1.5, 0.72)
        for d in range(5, 16):
            for n in range(1, d):
                a = 360 + 900 * (n / d - 0.5)
                if 58 < a < 662 and gcd(n, d) == 1:
                    r = 450 / (d * d)
                    oval(a, y - r, r, r, p, 0, 0.95, 0.36)
        for u, d, s in [(1, 4, "1/4"), (1, 3, "1/3"), (1, 2, "1/2"), (2, 3, "2/3"), (3, 4, "3/4")]:
            a = 360 + 900 * (u / d - 0.5)
            r = 450 / (d * d)
            oval(a, y - r, r, r, p, 0, 2, 0.94)
            label(a, 302, s, white, 18)
        h = 39
        path([(56, y - h), (664, y - h)], white, 1.35, 0.72, 'stroke-dasharray="3 5"')
        for u, d in [(1, 4), (1, 3), (1, 2), (2, 3), (3, 4)]:
            a = 360 + 900 * (u / d - 0.5)
            c = sqrt(2 * 450 * h / d**2 - h * h)
            path([(a - c, y - h), (a + c, y - h)], q, 5.4)
            for t in (-c, c):
                point(a + t, y - h, 3.8, white)
    elif k == "traffic":
        times = [1 + j / 20 for j in range(301)]
        pts = [(83 + 36 * (t - 1), 273 - 220 / sqrt(t)) for t in times]
        path(pts, p, 3.4, 0.95)
        path([(83, 273), (623, 273)], white, 1, 0.64)
        for t in (1, 4, 16):
            a, b = pts[20 * (t - 1)]
            path([(a, b), (a, 273)], white, 1, 0.58, 'stroke-dasharray="5 6"')
            label(a, 299, str(t) + "×", white, 18)
            label(a, b - 18, f"{100 / sqrt(t):.0f}%", q, 22)
            glint(a, b, 6, q)
        label(623, 48, "Gap to steady flow", white, 19, "end")
        label(623, 75, "as time passes", white, 17, "end")
    elif k == "dispatch":
        scale = 8.1
        for v in range(0, 61, 15):
            x = 76 + scale * v
            path([(x, 55), (x, 254)], white, 1, 0.30)
            label(x, 285, str(v) + "%", white, 16)
        for y, col, gap, t in [
            (108, p, 50 * (sqrt(5) - 1), "Earlier guarantee"),
            (211, q, 100 / sqrt(3), "New guarantee"),
        ]:
            label(76, y - 30, t, white, 19, "start")
            rect(76, y - 16, scale * gap, 32, col, 0.9, 3)
            label(76 + scale * gap + 17, y + 7, ["61.81%", "57.74%"][gap < 60], col, 21, "start")
    elif k == "lattice":
        divider()
        for sign, x, col in ((1, 183, p), (-1, 537, q)):

            def grid(i, j, x=x, sign=sign):
                return x + 44 * (i + 0.257 * sign * j), 153 - 44 * 1.14 * j

            for i in range(-2, 3):
                path([grid(i, -2), grid(i, 2)], col, 1.2, 0.64)
                path([grid(-2, i), grid(2, i)], col, 1.2, 0.64)
            for i, j in product(range(-2, 3), repeat=2):
                point(*grid(i, j), 4.5, white)
            path([grid(0, 0), grid(sign, 0), grid(sign, 1), grid(0, 1), grid(0, 0)], col, 3.5)
            glint(*grid(0, 0), 6, col)
            label(x, 301, "+0.0780" if sign == 1 else "−0.0780", col, 24)
    elif k == "conecenters":
        for sign in [-1, 1]:
            for j in range(1, 7):
                r = j / 6
                oval(353, 165 + sign * 108 * r, 154 * r, 28 * r, "#87e4f5", 0, 1, 0.55)
            for j in range(16):
                a = j * pi / 8
                path(
                    [(353, 165), (353 + 154 * cos(a), 165 + sign * 108 + 28 * sin(a))],
                    "#87e4f5",
                    1.4,
                    0.67,
                )
                for r in [0.333, 0.667, 1]:
                    point(
                        353 + 154 * r * cos(a),
                        165 + sign * 108 * r + 28 * r * sin(a),
                        2.5,
                        white,
                        0.76,
                    )
        for x, y, t in [(604, 110, "B"), (134, 201, "A")]:
            glint(x, y, 8, q)
            label(x, y - 22, t, white, 22)
    elif k == "bose":
        divider()
        for x, y, r, n, col in [(125, 151, 52, 3, p), (254, 151, 52, 3, p), (536, 151, 94, 5, q)]:
            oval(x, y, r, r, col, 0, 2.5, 0.86)
            for i in range(n):
                a = 2 * pi * i / n
                glint(x + r * sin(a), y - r * cos(a), 8, col)
            label(x, y + 9, n, col, 27)
        label(188, 290, "6 particles", p, 22)
        label(536, 290, "5 particles", q, 22)
    elif k == "formation":
        for x2, y, m, col in [(480, 93, 8, p), (560, 240, 9, q)]:
            path([(92, y), (x2, y)], white, 1.3, 0.55)
            for x, w, h in [(92, 1, 2), (286, 4, 3), (x2, 1, 2)]:
                rect(x - 11 * w - 4, y - 11 * h - 4, 22 * w + 8, 22 * h + 8, col, 0.14, 12)
                for i, j in product(range(w), range(h)):
                    point(x + 22 * (i - (w - 1) / 2), y + 22 * (j - (h - 1) / 2), 7.4, col)
            label(637, y + 1, m, white, 30)
            label(637, y + 26, "programs", white, 16)
        path([(50, 166), (670, 166)], white, 0.9, 0.3)
    elif k == "dissipation":
        for y, divisions, col in [(120, 2, p), (256, 1, q)]:
            for i in range(divisions):
                left = 90 + 540 * i / divisions
                right = 90 + 540 * (i + 1) / divisions
                path(
                    [
                        (left + 9, y - 15),
                        (left + 9, y - 37),
                        (right - 9, y - 37),
                        (right - 9, y - 15),
                    ],
                    col,
                    2.3,
                    0.78,
                )
                label(
                    (left + right) / 2,
                    y - 52,
                    "Half weight" if divisions == 2 else "Full weight",
                    col,
                    20,
                )
            path([(90, y), (630, y)], white, 1.7, 0.75)
            for x in [90, 630]:
                glint(x, y, 7, col)
                label(x, y + 31, "Visit", white, 17)
            for i in (1, 2, 4, 5, 7, 8, 10, 11):
                point(90 + 45 * i, y, 3.4, white, 0.5)
        path([(360, 104), (376, 120), (360, 136), (344, 120), (360, 104)], q, 3)
        label(360, 160, "Jump", q, 17)
    elif k == "orbitclock":
        # Instantaneous range derivative in the synchronous example in the paper.
        def trace(t):
            e = t
            for _ in range(10):
                e -= (e - 0.6 * sin(e) - t) / (1 - 0.6 * cos(e))
            u, v = (0.6, 0, 0.8), (-0.64, 0.6, 0.48)
            s, h = (1.4 * cos(t), 1.4 * sin(t), 2.45), (-1.4 * sin(t), 1.4 * cos(t), 0)
            dr = [10 * ((cos(e) - 0.6) * a + 0.8 * sin(e) * b) - r for a, b, r in zip(u, v, s)]
            dv = [
                10 * (-sin(e) * a + 0.8 * cos(e) * b) / (1 - 0.6 * cos(e)) - r
                for a, b, r in zip(u, v, h)
            ]
            return sum(x * y for x, y in zip(dr, dv)) / sqrt(sum(x * x for x in dr))

        gridt = [(i / 600 - 0.5) * 3.7 for i in range(601)]
        peak = max(abs(trace(t)) for t in gridt)

        def curve(t):
            return 360 + t * 161, 149 - 108 * trace(t) / peak

        for y in [49, 99, 149, 199, 249]:
            path([(55, y), (665, y)], white, 1, 0.52 if y == 149 else 0.18)
        path([curve(t) for t in gridt], p, 2.6)
        for j in range(19):
            t = (j + 0.5 + 0.32 * sin(2.25 * j)) * 3.7 / 19 - 1.85
            x, y = curve(t)
            path([(x, 149), (x, y)], q, 1, 0.42)
            point(x, y, 5, q)
            point(x, y, 2, white)
        label(360, 302, "Observation time  →", white, 18)
    elif k == "massscan":

        def xpos(v):
            return 120 + 61 * v

        for freq in (2, 4):
            x = xpos(freq)
            path([(x, 54), (x, 273)], q, 1.8, 0.72, 'stroke-dasharray="4 6"')
        for j, first in enumerate((1, 2, 4)):
            y = 93 + 80 * j
            path([(158, y), (640, y)], white, 1, 0.47)
            label(42, y - 4, "Layer " + str(j + 1), white, 19, "start")
            for f, col in ((first, p), (2 * first, q)):
                x = xpos(f)
                path([(x, y), (x, y - 42)], col, 4.4)
                glint(x, y - 42, 5.2, col)
        for f in range(1, 9):
            label(xpos(f), 289, f, white, 17)
        label(390, 318, "Frequency", white, 17)
    elif k == "scar":
        for i, (n, num, est, col) in enumerate([(4, 4439, 4436.14, p), (6, 8874, 8872.28, q)]):
            y = 90 + 126 * i
            r = 34
            oval(88, y, r, r, col, 0, 1.3, 0.69)
            for j in range(n):
                glint(88 + r * sin(2 * j * pi / n), y + r * cos(2 * j * pi / n), 4.7, col)
            rect(161, y - 11, 0.046 * num, 22, col, 0.64, 3)
            label(162, y - 30, str(n) + " sites", white, 19, "start")
            point(161 + 0.046 * est, y, 6, white)
            label(182 + 0.046 * num, y + 7, f"{num:,}", white, 22, "start")
        label(361, 302, "Iterations to halve the error", white, 19)
    elif k == "queue":
        for j in range(8):
            x = 85 + 77 * j
            col = q if j == 7 else p
            rect(x - 28, 112, 56, 81, col, 0.88 if j == 7 else 0.24, 5)
            label(x, 160, "8" if j == 7 else str(j + 1), "#0B1E29" if j == 7 else white, 24)
            if j != 7:
                path([(x - 26, 192), (x + 26, 113)], p, 2, 0.78)
        path([(58, 206), (58, 224), (576, 224), (576, 206)], p, 1.8, 0.92)
        label(318, 258, "Discard seven", white, 21)
        path([(624, 105), (624, 65)], q, 2)
        path([(616, 74), (624, 64), (632, 74)], q, 2)
        label(624, 48, "Send", q, 20)
        label(57, 91, "First in line", white, 18, "start")
    elif k == "ghost":
        for j, (name, peak) in enumerate(
            [
                ("1 frame", 3.231896),
                ("32 frames", 0.878672),
                ("256 frames", 0.602485),
                ("Mean image", 0.4861656),
            ]
        ):
            y = 62 + 67 * j
            percent = 100 * peak / 45.2438
            col = q if j == 3 else p
            label(157, y + 7, name, white, 19, "end")
            rect(180, y - 13, percent * 55, 26, col, 0.9, 3)
            label(196 + 55 * percent, y + 7, f"{percent:.2f}%", white, 20, "start")
        path(
            [
                (180 + 55 * 0.4861656 / 45.2438 * 100, 34),
                (180 + 55 * 0.4861656 / 45.2438 * 100, 291),
            ],
            white,
            1.5,
            0.9,
            'stroke-dasharray="4 5"',
        )
    elif k == "starbands":
        for x, col, txt in ((129, q, "One filter"), (389, p, "Two filters")):
            point(x, 42, 7, col)
            label(x + 20, 49, txt, white, 22, "start")
        for j in (0, 30, 60, 90):
            y = 251 - j * 1.76
            path([(82, y), (661, y)], white, 1, 0.48 if not j else 0.14)
        for x, level, v in [(174, 6, 2), (371, 12, 20), (568, 22, 90)]:
            top = 251 - 1.76 * v
            rect(x - 63, top, 57, 251 - top, q, 0.86, 1.5)
            label(x - 34, top - 12, v, q, 24)
            point(x + 34, 251, 6, p)
            label(x + 34, 230, 0, p, 22)
            label(x, 294, "Degree " + str(level), white, 22)
    elif k == "heading":
        # Horizontal axis measures time divided by log area.
        for n in range(4):
            x = 66 + 178 * n
            path([(x, 43), (x, 247)], white, 1, 0.27)
            label(x, 275, n, white, 21)
        for y, ratio, msg, col in (
            (109, 2.47, "Yes-or-no test", p),
            (217, 2.95, "Squared error", q),
        ):
            stop = 66 + 178 * ratio
            path([(66, y), (651, y)], white, 2, 0.33)
            path([(66, y), (stop, y)], col, 5, 0.91)
            for n in range(27):
                x = stop + (646 - stop) * n / 27
                point(x, y, 2.3, col, 0.45 * (1 - n / 27))
            glint(stop, y, 9, col)
            label(85, y - 24, msg, white, 24, "start")
            label(stop, y - 25, f"{ratio:.2f}", col, 27)
        label(358, 313, "Time  /  log area", white, 19)
    elif k == "selection":
        # Worst-case loss ratios, measured from zero, for six predictors.
        for n, y in [(0, 239), (1, 139)]:
            path(
                [(66, y), (671, y)],
                white,
                1.25,
                0.31 if not n else 0.57,
                dash='stroke-dasharray="5 6"' if n else "",
            )
            label(46, y + 7, ("1×" if n else "0"), white, 17)
        for j, mark in enumerate(("5/3", "3/2", "4/3", "7/6", "1")):
            x = 128 + j * 119
            color = p if j else q
            y = 239 - 100 * (10 - j) / 6
            rect(x - 33, y, 66, 239 - y, color, 0.82, 3)
            label(x, y - 14, mark + "×", color, 24)
            label(x, 272, j + 8, white, 21)
        label(364, 309, "Training examples", white, 21)
    else:
        raise ValueError(k)
