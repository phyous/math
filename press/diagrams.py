import csv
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
    c.setTitle("Comparison of timing plans")
    c.setAuthor("OpenAI Codex")
    return c


def ball(c, x, y, r, col):
    c.setFillColor(C(col))
    c.circle(x, y, r, fill=1, stroke=0)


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
