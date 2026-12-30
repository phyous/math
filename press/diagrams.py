import csv
import math
from pathlib import Path

from reportlab.lib.colors import HexColor as C
from reportlab.pdfgen.canvas import Canvas

root = Path(__file__).resolve().parent.parent
tmp = root / "tmp/pdfs"
ink = "#18352F"
green = "#006750"
rust = "#AA4517"
light = "#C5D3CE"
muted = "#526964"
cream = "#EEF4F1"


def text(c, x, y, t, size=9, col=ink, align=0, bold=False):
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.setFillColor(C(col))
    (c.drawString, c.drawCentredString, c.drawRightString)[align](x, y, t)


def line(c, x, y, x1, y1, col=light, w=0.55):
    c.setStrokeColor(C(col))
    c.setLineWidth(w)
    c.line(x, y, x1, y1)


def data(name):
    return list(csv.DictReader(open(root / "studies" / name)))


def figure(k, h):
    c = Canvas(str(tmp / (k + "-fig.pdf")), pagesize=(450, h), invariant=1)
    c.setTitle("Comparison of timing plans" if k == "cadence" else "Placing two exits")
    c.setAuthor("OpenAI Codex")
    return c


def ball(c, x, y, r, col):
    c.setFillColor(C(col))
    c.circle(x, y, r, fill=1, stroke=0)


def billiards():
    c = figure("billiards", 162)
    a = (3 - math.sqrt(5)) / 2
    text(c, 3, 148, "A   Displaced opening", 9, ink, 0, True)
    text(c, 168, 148, "B   Reduction in late survivors", 9, ink, 0, True)
    x, y, r = 65, 76, 49
    c.setStrokeColor(C(ink))
    c.setFillColor(C(cream))
    c.setLineWidth(2.4)
    c.circle(x, y, r, fill=1)
    c.setDash([2, 2])
    line(c, x, y - r - 7, x, y + r + 3, muted, 0.75)
    c.setDash()
    alpha = 38
    for ang, col in [(90, green), (270 - a * alpha, rust)]:
        for width, shade in [(7, "#ffffff"), (4.5, col)]:
            c.setStrokeColor(C(shade))
            c.setLineWidth(width)
            c.arc(x - r, y - r, x + r, y + r, ang - alpha / 2, alpha)
    text(c, x, 133, "Fixed", 9, green, 1)
    text(c, 50, 9, "Shifted", 9, rust, 1)
    text(c, 73, 58, "0.382", 8.5, rust, 0, True)
    text(c, 73, 49, "widths", 8, rust)
    line(c, 71, 53, 53, 29, rust, 0.75)
    ball(c, 53, 29, 2, rust)
    line(c, 145, 9, 145, 139)
    X = lambda t: 195 + 242 * t
    Y = lambda t: 31 + t * 6.75
    for v in (0, 4, 8, 12):
        line(c, X(0), Y(v), X(1), Y(v), light if v else muted)
        text(c, X(0) - 5, Y(v) - 3, str(v) + "%", 8, muted, 2)
    for u in (0, 0.25, 0.5, 0.75, 1):
        text(c, X(u), 18, f"{u:g}", 8.5, muted, 1)
    text(c, X(0.5), 5, "Shift in opening widths", 8.5, ink, 1)
    rows = data("billiards/profiles.csv")[:201]
    for i, (lab, col, dash) in enumerate(
        [
            ("near_half", green, []),
            ("near_third", rust, [4, 2]),
            ("near_quarter", muted, [1.5, 1.5]),
        ]
    ):
        c.setDash(dash)
        c.setLineWidth(1.5)
        c.setStrokeColor(C(col))
        v = c.beginPath()
        for j, d in enumerate(rows):
            (v.lineTo if j else v.moveTo)(X(float(d["offset"])), Y(100 * (1 - 2 * float(d[lab]))))
        c.drawPath(v)
        x = 185 + 88 * i
        line(c, x, 133, x + 15, 133, col, 1.4)
        text(c, x + 19, 130, ["1/2 turn", "1/3 turn", "1/4 turn"][i], 8.3, col)
        c.setDash()
    ball(c, X(a), Y(100 * (3 - math.sqrt(5)) / 6), 2.75, green)
    text(c, X(a) + 7, 119, "12.73%", 8, green, 0, True)
    c.save()


def cadence():
    c = figure("cadence", 152)
    text(c, 3, 139, "A   Daily observations", 9, ink, 0, True)
    text(c, 236, 139, "B   Fewer than three transits in one year", 9, ink, 0, True)
    data1 = data("cadence/summary.csv")[0]
    configs = [
        ("Even", [0, 8, 16], "even", muted),
        ("Uneven", [0, 4, 12], "shift", green),
        ("Close pair", [0, 1, 12], "close", rust),
        ("Variable", [], "random", "#3A5A81"),
    ]
    for v in (0, 0.5, 1, 1.5):
        x = 242 + 122 * v
        line(c, x, 22, x, 125)
        text(c, x, 7, f"{v:g}%", 8, muted, 1)
    for v in (0, 8, 16, 24):
        text(c, 63 + 6 * v, 7, str(v) + "h", 8, muted, 1)
    for i, (label, t, k, color) in enumerate(configs):
        y = 110 - 26 * i
        text(c, 3, y - 3, label, 8.7, color, 0, True)
        line(c, 63, y, 207, y, light, 1.6)
        if t:
            for u in t:
                ball(c, 63 + 6 * u, y, 2.55, color)
        else:
            for a in [0, 8, 16]:
                c.setFillColor(C("#E0E8F0"))
                c.rect(63 + 6 * a, y - 7, 46, 14, fill=1, stroke=0)
                text(c, 86 + 6 * a, y - 2.5, "1 draw", 7.5, color, 1)
        v = float(data1[k]) * 100
        x = 242 + v * 122
        line(c, 242, y, x, y, color, 8)
        text(c, x + 5, y - 3, f"{v:.3f}%", 8.5, color, 0, True)
    line(c, 220, 11, 220, 127)
    c.save()


if __name__ == "__main__":
    cadence()
    billiards()
