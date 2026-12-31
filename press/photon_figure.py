from diagrams import ball, data, figure, green, ink, light, line, muted, rust, text


def photon():
    c = figure("photon", 153)
    c.setTitle("Optimal harmonic estimates of the click probability")
    first = float(".65284256914316959855")
    b = float(".0213166821347137528")
    sol = {r["name"]: float(r["interval"].split()[0][1:]) for r in data("photon/bounded.csv")}

    def fun1(y):
        return (b + first * y * (1 + 2 * y + 3 * y * y) / (1 + y + y * y + y**3) - y) / b

    def fun2(y):
        return (
            sol["intercept"]
            + sum(sol["coefficient_" + str(j)] * y**j / (1 - y**j) for j in range(1, 5))
            - y
        ) / sol["bias"]

    for i, (fun, title, pts, scale, col) in enumerate(
        [
            (
                fun1,
                "Two harmonics, no ceiling",
                [0, 0.253553801375342, 0.77115201264041],
                "2.132",
                green,
            ),
            (
                fun2,
                "Four harmonics, limited temperature",
                [0, sol["u"], sol["v"], sol["w"], 0.5],
                "0.00853",
                rust,
            ),
        ]
    ):
        x = 44 + 224 * i
        text(c, x - 36, 142, chr(65 + i) + "   " + title, 9, ink, 0, True)
        text(c, x - 36, 127, "Error in percentage points", 8.2, muted)
        H = 35
        y = 77
        s = 170
        for j, label in [(1, "+" + scale), (0, "0"), (-1, "-" + scale)]:
            if j:
                c.setDash([2, 2])
            line(c, x, y + j * H, x + s, y + j * H, muted if j else light, 0.65)
            c.setDash([])
            text(c, x - 5, y + j * H - 2.7, label, 8, muted, 2)
        for k in range(5):
            t = k / (4 * (1 + i))
            xx = x + s * k / 4
            line(c, xx, y - H - 3, xx, y - H - 6, muted, 0.7)
            text(c, xx, y - H - 15, f"{t:g}", 8, muted, 1)
        text(c, x + s / 2, 9, "Click probability at one temperature", 8, ink, 1)
        vx, vy = x, y + H * fun(0)
        for j in range(1, 501):
            xx = x + s * j / 500
            yy = y + H * fun(j / (500 * (1 + i)))
            line(c, vx, vy, xx, yy, col, 1.45)
            vx, vy = xx, yy
        for t in pts:
            ball(c, x + s * t * (1 + i), y + H * fun(t), 2.6, col)
    c.save()
