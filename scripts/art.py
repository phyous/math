"""Draw original illustrative covers for the studies, without remote assets."""

import csv
import itertools
import random
from math import cos, exp, pi, sin, sqrt, tau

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
    if k in {"cell", "paths", "antennas", "crystal", "waves", "geodesic"}:
        elem('<rect width="720" height="330" fill="url(#grid)"/>')
    else:
        for j in range(95 if k != "roman" else 300):
            point(
                rng.random() * 720,
                rng.random() * 330,
                0.45 + rng.random() ** 5 * 1.26,
                p,
                rng.uniform(0.25, 0.8),
            )
    if k in {"echo", "rossby", "photon"}:
        for j in range(37):
            t = j / 36
            points = []
            for x in range(-2, 726, 5):
                u = x / 720
                if k == "echo":
                    v = (
                        78 * sin(u * tau * 1.8 + t * 2.6) * sin(u * pi)
                        + 37 * cos(u * 5 * pi - t * 4.6)
                        + 44 * (t - 0.5)
                    )
                elif k == "rossby":
                    v = 84 * (t - 0.5) + 53 * sin(u * 13 + 3 * t) + 24 * cos(u * 25 - 2 * t)
                else:
                    v = (
                        76
                        * sin(u * 47 - t * 3.4)
                        * (exp(-150 * (u - 0.3) ** 2) + 1.37 * exp(-125 * (u - 0.7) ** 2))
                        + (t - 0.5) * 48
                    )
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
        if k == "echo":
            for x in (188, 530):
                for a in range(4):
                    oval(x, 165, 33 + 32 * a, 33 + 32 * a, p, 0, 1, 0.28)
        if k == "photon":
            for x in range(50, 720, 49):
                point(x, 165, 2.25, q)
    elif k == "billiards":
        disk(127)
        oval(X, Y, 127, 127, p, 0, 2.2)
        for t in (pi * 1.5, pi * 0.5 - 0.085):
            path(
                [
                    (X + 127 * cos(t + j * 0.011), Y + 127 * sin(t + j * 0.011))
                    for j in range(-9, 10)
                ],
                q,
                9,
                1,
                'stroke-linecap="round"',
            )
        coords = [
            (X + 126 * cos(-1.94 + 2.384 * j), Y + 126 * sin(-1.94 + 2.384 * j)) for j in range(20)
        ]
        for j, (a, b) in enumerate(itertools.pairwise(coords)):
            path([a, b], q if j > 11 else p, 1.8 if j > 11 else 1.15, 0.2 + 0.78 * j / 18)
            point(*a, 2.4, p, 0.8)
        glint(*coords[-1], 5.9, q)
    elif k == "cadence":
        point(X, Y, 215, "url(#light)")
        point(X, Y, 101, "url(#sun)")
        for a in range(3):
            oval(X, Y, 106 + 5 * a, 106 + 5 * a, q, 0, 0.96, 0.59 - a * 0.13)
        for j in range(580):
            a = rng.random() * tau
            r = 100 * sqrt(rng.random())
            point(X + r * cos(a), Y + r * sin(a), 0.8, "#fff", 0.25)
        path([(58, 211), (661, 119)], q, 1.4, 0.73, 'stroke-dasharray="5 7"')
        for j in range(7):
            x = 127 + 83 * j
            y = 211 - (x - 58) * 92 / 603
            oval(x, y, 17, 17, q, 0, 1.5, 1 if j == 3 else 0.36, "#0c1b2a")
        path(
            [
                (45, 55),
                (196, 55),
                (204, 72),
                (250, 72),
                (258, 55),
                (451, 55),
                (459, 72),
                (505, 72),
                (513, 55),
                (675, 55),
            ],
            q,
            1.6,
            0.85,
        )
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
    elif k == "antennas":
        b = [
            65 + int(x) * 8.2 for x in rows("antennas/census/reliability.csv")[0]["layout"].split()
        ]
        y = 241
        path([(35, y), (688, y)], p, 1.4, 0.84)
        for j, x in enumerate(b):
            for v in b[j + 1 :]:
                if v - x >= 110 and rng.random() < 0.48:
                    elem(
                        f'<path d="M{n(x)} {y}q{n((v - x) / 2)} {n(-0.64 * (v - x))} {n(v - x)} 0" fill="none" stroke="{p}" opacity=".24" stroke-width="1.25"/>'
                    )
        for j, x in enumerate(b):
            path([(x, y - 25), (x, y + 15)], q, 2, 0.86)
            if j != 10:
                point(x, y - 25, 3.6, q)
            else:
                for sign in (-1, 1):
                    path(
                        [(x - 10, y - 25 - 10 * sign), (x + 10, y - 25 + 10 * sign)],
                        "#ff8b62",
                        3.2,
                        1,
                    )
        glint(b[0], y - 25, 4.7, q)
        glint(b[-1], y - 25, 4.7, q)
        for j in range(73):
            path(
                [(65 + 8.2 * j, y + 26), (65 + 8.2 * j, y + (37 if j % 6 == 0 else 31))], p, 1, 0.8
            )
    elif k in {"waves", "spin", "sky", "pulses"}:
        radius = 112 if k == "sky" else 126
        sphere(radius)
        if k == "waves":
            samples = [
                v3(*(float(t[z]) * radius / 9 for z in ["kx", "ky", "kz"]))
                for t in rows("waves/shell81.csv")
            ]
            for x, y, z in sorted(samples, key=lambda u: u[2]):
                point(x, y, 3 + z / 92, q if z >= 0 else p, 0.94 if z > 0 else 0.68)
        if k == "sky":
            for a, b in itertools.combinations(itertools.product((-98, 98), repeat=3), 2):
                if sum(x != y for x, y in zip(a, b)) == 1:
                    c, d = v3(*a), v3(*b)
                    path([c[:2], d[:2]], q, 1.6, 0.85 if c[2] + d[2] > 0 else 0.48)
                    point(*d[:2], 3, q)
            for j in range(120):
                a = rng.random() * tau
                r = 112 * sqrt(rng.random())
                point(
                    X + r * cos(a),
                    Y + r * sin(a),
                    rng.uniform(1.3, 7.2),
                    p if sin(2 * a) > 0 else q,
                    0.37,
                )
        elif k in {"spin", "pulses"}:
            for a in range(2):
                b = 0.46 + a * 1.22 + (0.38 if k == "pulses" else 0)
                rr = 189 - 44 * a
                oval(X, Y, rr, 48, q if a else p, b * 180 / pi, 1.9)
                glint(X + rr * cos(b), Y + rr * sin(b), 5, q)
            dest = v3(0, 126, 0)
            path([(X, Y), dest[:2]], q, 3, 1)
            glint(*dest[:2], 6, q)
            glint(X, Y, 4, q)
        if k == "pulses":
            path(
                [
                    (54, 238),
                    (74, 238),
                    (74, 144),
                    (103, 144),
                    (103, 238),
                    (135, 238),
                    (135, 184),
                    (164, 184),
                    (164, 238),
                    (189, 238),
                ],
                q,
                2.3,
                0.91,
            )
            path(
                [
                    (528, 238),
                    (554, 238),
                    (554, 125),
                    (583, 125),
                    (583, 238),
                    (614, 238),
                    (614, 171),
                    (643, 171),
                    (643, 238),
                    (678, 238),
                ],
                p,
                2.3,
                0.92,
            )
    elif k == "ring":
        ticks(X, Y, 144, p, 74)
        for j in range(148):
            a = tau * j / 148
            x, y = X + 134 * cos(a), Y + 134 * sin(a)
            b = a * 7
            path([(x, y), (X + 134 * cos(b), Y + 134 * sin(b))], p if j % 7 else q, 1, 0.56)
            point(x, y, 1.76, q)
        for j in range(6):
            a = tau * j / 6
            glint(X + 134 * cos(a), Y + 134 * sin(a), 4, q)
    elif k == "cell":
        for c, step, rot in [(p, 45, -18), (q, 47, 19)]:
            elem(f'<g transform="translate(360 165) rotate({rot})">')
            for j in range(-6, 7):
                y = j * step * 0.866
                for start, end in [
                    ((-400, y), (400, y)),
                    ((j * step * 2 - 200, -346), (j * step * 2 + 200, 346)),
                    ((j * step * 2 + 200, -346), (j * step * 2 - 200, 346)),
                ]:
                    path([start, end], c, 0.92, 0.44)
                for b in range(-8, 9):
                    point((b + 0.5 * (j % 2)) * step, y, 2, c, 0.78)
            if c == q:
                path(
                    [
                        (-94, 0),
                        (-47, -81.4),
                        (47, -81.4),
                        (94, 0),
                        (47, 81.4),
                        (-47, 81.4),
                        (-94, 0),
                    ],
                    q,
                    3,
                )
                for a in range(6):
                    glint(94 * cos(tau * a / 6), 94 * sin(tau * a / 6), 4, q)
            elem("</g>")
    elif k == "cavity":
        for col, j in itertools.product(range(60), range(28)):
            x = 6 + 12 * col
            y = 3 + 12 * j
            amp = (cos(0.034 * x + 0.012 * y) * cos(0.053 * y) + sin(0.037 * x - 0.024 * y)) * 0.5
            point(x, y, 0.58 + 4.3 * abs(amp), q if amp > 0 else p, 0.24 + 0.76 * abs(amp))
        oval(376, 169, 89, 89, ivory, 0, 2.2, 0.89)
        oval(376, 169, 94, 94, ivory, 0, 0.85, 0.4)
        point(376, 169, 5, ivory, 0.96)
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
    elif k == "flight":
        disk(130)
        for j in range(24):
            angle = tau * j / 24
            v = [(X, Y)]
            b = angle
            for r in range(15, 141, 15):
                b += rng.uniform(-0.27, 0.27)
                v.append((X + r * cos(b), Y + r * sin(b)))
            path(v, q if j % 5 == 0 else p, 2.2 if j % 5 == 0 else 1, 0.91 if j % 5 == 0 else 0.4)
            point(*v[-1], 3.5, q)
        glint(X, Y, 5, ivory)
    elif k == "roman":
        for j in range(23):
            star(715 * rng.random(), 330 * rng.random(), rng.uniform(7, 19), p if j % 4 else q)
        path([(86, 275), (590, 49)], q, 1.15, 0.7, 'stroke-dasharray="7 6"')
        for j in range(9):
            x = 142 + 49 * j
            y = 250 - 21.99 * j
            glint(x, y, 4.4 + j * 0.2, q)
            if j in (0, 4, 8):
                oval(x, y, 26, 26, p, 0, 1.6, 0.85)
                for a in (0, pi * 0.5, pi, pi * 1.5):
                    path(
                        [(x + 17 * cos(a), y + 17 * sin(a)), (x + 36 * cos(a), y + 36 * sin(a))],
                        p,
                        1.5,
                        0.76,
                    )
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
