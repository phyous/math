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
    else:
        raise ValueError(k)
