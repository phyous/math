"""Draw original illustrative covers for the studies, without remote assets."""

import csv
import itertools
import random
from math import cos, pi, sin, sqrt, tau

from library import records, root

out = root / "docs/assets"
out.mkdir(exist_ok=True)


def rows(f):
    with (root / "studies" / f).open() as fp:
        return list(csv.DictReader(fp))


colors = [
    ("#0A2731", "#125460", "#8DEADC", "#FFCA88"),
    ("#171B38", "#353360", "#ADA8FF", "#FFCF87"),
    ("#261C29", "#734134", "#FFBC7C", "#FFF1C7"),
    ("#081925", "#1B414B", "#73C9D5", "#F9BD7C"),
    ("#0A242A", "#165358", "#8FE7CC", "#FFD283"),
    ("#181831", "#51395C", "#E8A9E7", "#FFC17A"),
    ("#0A1C33", "#1E4262", "#99D2F8", "#FFD591"),
    ("#211C36", "#443658", "#D6B2FC", "#FFDB90"),
    ("#28192B", "#763B45", "#FE9987", "#FFD592"),
]


def n(v):
    return str(round(v, 1)).removesuffix(".0")


def elem(t):
    part.append(t)


def point(x, y, r, col, a=1):
    elem(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" opacity="{n(a)}" fill="{col}"/>')


def glint(x, y, r, col):
    point(x, y, 6 * r, "url(#light)", 0.85)
    point(x, y, r, col)
    point(x, y, 0.6 * r, "#FFF7D9")


def path(points, c, w=1, a=1, dash=""):
    d = " ".join(n(x) + "," + n(y) for x, y in points)
    elem(
        f'<polyline points="{d}" stroke="{c}" stroke-width="{w}" opacity="{n(a)}" fill="none" {dash}/>'
    )


def oval(x, y, rx, ry, col, angle=0, w=1, a=1, fill="none"):
    elem(
        f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry)}" fill="{fill}" transform="rotate({n(angle)} {n(x)} {n(y)})" stroke="{col}" stroke-width="{w}" opacity="{n(a)}"/>'
    )


def ticks(x, y, r, col, div=90):
    for j in range(div):
        a = tau * j / div
        s = r + (12 if j % 10 == 0 else 6 if j % 5 == 0 else 3)
        path([(x + r * cos(a), y + r * sin(a)), (x + s * cos(a), y + s * sin(a))], col, 1, 0.65)


def disk(r=128, counts=4):
    for j in range(1, counts + 1):
        oval(X, Y, r * j / counts, r * j / counts, p, 0, 1.2, 0.18)
    ticks(X, Y, r + 7, p)
    for i in range(12):
        a = tau * i / 12
        path([(X, Y), (X + r * cos(a), Y + r * sin(a))], p, 0.7, 0.18)


def v3(x, y, z):
    x, y = x * 0.819 - y * 0.574, x * 0.574 + y * 0.819
    y, z = 0.843 * y - 0.538 * z, 0.538 * y + 0.843 * z
    return X + x, Y + y, z


def sphere(r):
    for j in range(-5, 6):
        z = r * j / 5.5
        a = sqrt(r * r - z * z)
        path([v3(a * cos(t / 20 * pi), a * sin(t / 20 * pi), z)[:2] for t in range(41)], p, 1, 0.34)
    for j in range(7):
        b = pi * j / 7
        path(
            [
                v3(
                    r * cos(t / 20 * pi) * cos(b),
                    r * cos(t / 20 * pi) * sin(b),
                    r * sin(t / 20 * pi),
                )[:2]
                for t in range(41)
            ],
            p,
            1,
            0.33,
        )
    oval(X, Y, r, r, p, 0, 1.8, 0.7)


def star(x, y, r, c):
    point(x, y, r * 2.7, "url(#light)", 0.52)
    for dx, dy, b in [(0, 1, 1), (1, 0, 0.7)]:
        path([(x - dx * r * b, y - dy * r * b), (x + dx * r * b, y + dy * r * b)], c, 1.4, 0.9)
    point(x, y, r / 5.2, "#fff")


def generate(k, study_number):
    global part, X, Y, p, q
    part = []
    X = 360
    Y = 165
    rng = random.Random(study_number)
    night, mid, p, q = colors[(study_number - 1) % len(colors)]
    elem(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 330" width="720" height="330">
<defs>
<radialGradient id="bg" r="74%"><stop stop-color="{mid}"/><stop offset="100%" stop-color="{night}"/></radialGradient>
<radialGradient id="light"><stop stop-color="{q}" stop-opacity=".62"/><stop offset=".43" stop-color="{q}" stop-opacity=".17"/><stop offset="1" stop-color="{q}" stop-opacity="0"/></radialGradient>
<radialGradient id="sun" cx="58%" cy="45%"><stop stop-color="#fff6b2"/><stop offset=".72" stop-color="#ffc477"/><stop offset="1" stop-color="#c45c32"/></radialGradient>
<pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="{p}" stroke-opacity=".24" stroke-width="1"/><circle r="1.7" fill="{p}" opacity=".65"/></pattern>
</defs><rect width="720" height="330" fill="url(#bg)"/>''')
    if k in {"paths", "crystal", "geodesic"}:
        elem('<rect width="720" height="330" fill="url(#grid)"/>')
    else:
        for j in range(95):
            point(
                rng.random() * 720,
                rng.random() * 330,
                0.45 + rng.random() ** 5 * 1.26,
                p,
                rng.uniform(0.25, 0.8),
            )
    if k == "rossby":
        for j in range(37):
            t = j / 36
            points = []
            for x in range(-2, 726, 5):
                u = x / 720
                v = 84 * (t - 0.5) + 53 * sin(u * 13 + 3 * t) + 24 * cos(u * 25 - 2 * t)
                points.append((x, Y + v))
            path(
                points,
                p if j < 26 else q,
                1.3 if j in (0, 26, 36) else 0.95,
                0.44 if j % 5 else 0.88,
            )
            if j in [6, 21, 31]:
                a, b = points[26 + j * 3]
                glint(a, b, 5, q)
                path([(a, b - 59), (a, b + 59)], q, 0.8, 0.7, 'stroke-dasharray="3 5"')
    elif k == "kerr":
        ticks(X, Y, 145, p, 120)
        point(X, Y, 147, "url(#light)")
        for j in range(18):
            a = tau * j / 18
            oval(
                X + 41 * cos(a),
                Y + 41 * sin(a),
                96,
                87,
                q if j % 6 == 1 else p,
                j * 20,
                1.8 if j % 6 == 1 else 1,
                0.7 if j % 6 == 1 else 0.4,
            )
        for j in range(7):
            oval(X, Y, 72 + j * 3, 8 + j * 1.2, q, -16, 1, 0.53)
        point(X, Y, 33, "#fff2d8")
        point(X, Y, 30, "#060c14")
        glint(X + 137 * cos(13 * pi / 9), Y + 137 * sin(13 * pi / 9), 5, q)
    elif k == "paths":
        for j in range(55):
            points = [(108, 288)]
            for dx, dy in [(1, 0), (1, 1), (1, 2), (2, 1), (3, 1), (3, 2), (4, 1), (2, 3), (1, 3)]:
                if rng.random() < 0.26:
                    continue
                x, y = points[-1]
                if y - 36 * dy >= 36 and x + 36 * dx <= 612:
                    points.append((x + 36 * dx, y - 36 * dy))
            points.append((612, 36))
            path(points, p, 0.92, 0.17)
        for pairs, col in [
            ([(0, 0), (6, 0), (10, 1), (13, 3), (14, 5), (14, 7)], q),
            ([(0, 0), (7, 0), (11, 2), (14, 5), (14, 7)], p),
        ]:
            points = [(108 + a * 36, 288 - b * 36) for a, b in pairs]
            path(points, col, 3.3)
            for x, y in points:
                glint(x, y, 4.6, col)
    elif k == "crystal":
        for column, j in itertools.product(range(-1, 7), range(-2, 7)):
            x = 157 * column + 23 * j
            y = 77 * j
            for t in (0, 1):
                a = x + t * 78.5
                b = y + t * 38
                for x1, y1 in [
                    (x + 23, y + 77),
                    (x + 78.5, y + 38),
                    (x + 157, y),
                    (x + 101.5, y + 115),
                ]:
                    path([(a, b), (x1, y1)], p, 1.34, 0.54)
                point(a, b, 8.1, p if t else q)
                point(a - 2, b - 2, 4.3, ivory, 0.78)
        for x, y in [
            (337, 77),
            (415.5, 115),
            (360, 154),
            (438.5, 192),
            (517, 154),
            (461.5, 269),
            (383, 231),
        ]:
            glint(x, y, 7, q)
    elif k == "geodesic":
        for i in range(2):
            for h in range(-12, 13):
                pts = []
                for j in range(-65, 66):
                    x = j * 4 if i == 0 else h * 22.5
                    y = h * 22.5 if i == 0 else j * 4
                    pts.append(
                        (
                            X + 0.94 * (x - y * 0.68),
                            Y + 0.36 * (y + x * 0.46) - 0.0018 * (x * x - y * y),
                        )
                    )
                path(pts, (p, q)[i], 1.02 if h else 2.9, 0.56 if h else 1)
        glint(X, Y, 5.3, q)
    else:
        from plates import draw_plate

        draw_plate(k, p, q, rng, elem, point, glint, path, oval)
    elem("</svg>")
    (out / (k + ".svg")).write_text("\n".join(part) + "\n")


ivory = "#FFF6DF"
if __name__ == "__main__":
    for i, d in enumerate(records, 1):
        generate(d["id"], i)

    part = []
    elem('<svg xmlns="http://www.w3.org/2000/svg" width="850" height="680" viewBox="0 0 850 680">')
    rng = random.Random(4)
    for i in range(640):
        point(
            rng.random() * 850,
            rng.random() * 680,
            0.2 + rng.random() ** 3 * 1.35,
            "#bfe5e8",
            rng.random() * 0.64,
        )
    elem("</svg>")
    (out / "stars.svg").write_text("".join(part) + "\n")
